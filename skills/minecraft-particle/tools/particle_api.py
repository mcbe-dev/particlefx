"""Data-only entry points for local integrations and the stdio server."""
import base64
from functools import lru_cache
import io
import json
from pathlib import Path
import subprocess
import tempfile

from PIL import Image

import bedrock
import feedback
import packs
import preview
import quality
import search

OUTPUT = preview.ROOT / "out" / "mcp"


@lru_cache(maxsize=1)
def index():
    return search.Index(*search.load())


def lookup(query, limit):
    if not 1 <= limit <= 25:
        raise ValueError("Use a limit from 1 to 25")
    catalog = index()
    results = catalog.search(query)
    return dict(total=len(results), results=[dict(hit, summary=catalog.rows[hit["id"]][0]["summary"])
                                             for hit in results[:limit]])


def inspect(name):
    item = index().rows.get(name.removeprefix("mcfx:"))
    if not item:
        raise ValueError("Unknown public ID")
    return dict(record=item[0], checks=feedback.checks(item[0]["id"]))


def resolve(source):
    if isinstance(source, str):
        return packs.entry(source.removeprefix("mcfx:"))
    if not isinstance(source, dict):
        raise ValueError("Pass an approved ID or a particle and PNG object")
    data = json.dumps(source, allow_nan=False).encode()
    if len(data) > 8 * 1024 * 1024:
        raise ValueError("External input exceeds 8 MiB")
    result = subprocess.run(["node", str(preview.WEB / "normalize.cjs")], input=data, capture_output=True, timeout=10)
    if result.returncode:
        raise ValueError(result.stderr.decode("utf8", errors="replace").strip())
    entry = json.loads(result.stdout)
    for layer in [entry, *entry["children"]]:
        content = base64.b64decode(layer["texture"].split(",", 1)[1], validate=True)
        with Image.open(io.BytesIO(content), formats=["PNG"]) as image:
            if image.size != (layer["width"], layer["height"]) or getattr(image, "is_animated", False):
                raise ValueError("Use a static PNG")
            image.verify()
    return entry


def validation(entry):
    layers = [entry, *entry.get("children", [])]
    return {"scope": "Preview input and supported features", "approved": not entry.get("external", False),
            "layers": [{"id": e["particle"]["particle_effect"]["description"]["identifier"],
                        "warnings": bedrock.web_gaps(e["particle"])} for e in layers]}


def capture(sources, times=None, view="diagonal", seed=42):
    times = [0.15, 0.35, 0.65, 1.0] if times is None else times
    if not 1 <= len(sources) <= 4 or view not in preview.VIEWS or not 0 <= seed <= 0xffffffff:
        raise ValueError("Use 1–4 inputs, a supported view and a uint32 seed")
    if not 1 <= len(times) <= 8 or not all(0 <= t <= 10 for t in times) or times != sorted(set(times)):
        raise ValueError("Use 1–8 increasing timestamps between zero and ten seconds")
    entries = [resolve(source) for source in sources]
    settings = dict(views=[view], at=times, fps=60, size=192, seed=seed, model="auto",
                    scenery="dusk", span=4, zoom=1, transparent=False, audit=True)
    with tempfile.TemporaryDirectory() as temp:
        folder = Path(temp)
        try:
            report = preview.render(entries, settings, folder)
        except SystemExit as exc:
            raise ValueError(str(exc)) from exc
        report["settings"] = settings
        for entry, track in zip(entries, report["tracks"], strict=True):
            track.update(name=entry["name"], validation=validation(entry))
            track["quality"] = quality.signals(track["samples"], settings["size"], [view])
        preview.compare(report, folder)
        image = (folder / report.pop("comparisons")[view]).read_bytes()
        for track in report["tracks"]:
            for sample in track["samples"]:
                sample["views"][view].pop("file")
        return report, image


def export(scene, namespace):
    data = packs.archive(scene, namespace)
    OUTPUT.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=OUTPUT, suffix=".mcpack", delete=False) as f:
        f.write(data)
        return dict(path=str(Path(f.name).resolve()), bytes=len(data), particle_license="CC0-1.0")
