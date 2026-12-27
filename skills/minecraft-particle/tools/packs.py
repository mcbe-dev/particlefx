"""Shared resource-pack exporter. Only approved library IDs are resolved."""
import json
from pathlib import Path
import re
import subprocess
import sys

from fx import LIBRARY, Recipe, dependencies

WEB = LIBRARY.parents[2] / "web"


def approved(name):
    if not isinstance(name, str) or not re.fullmatch(r"[a-z0-9_]+", name):
        raise ValueError("Expected an approved effect ID")
    path = LIBRARY / (name + ".py")
    if not path.is_file() or path.resolve().parent != LIBRARY.resolve():
        raise ValueError(f"Unknown effect {name}")
    recipe = Recipe(path)
    if getattr(recipe.module, "INTERNAL", False):
        raise ValueError("Choose a public effect")
    return recipe


def entry(name):
    if str(WEB) not in sys.path:
        sys.path.insert(0, str(WEB))
    from build import render_entry
    recipe = approved(name)
    return render_entry(recipe, dependencies(recipe))


def selection(names):
    return {"format": "particlefx.scene/1", "layers": [{"id": name} for name in names]}


def archive(scene, namespace):
    layers = scene.get("layers") if isinstance(scene, dict) else None
    if not isinstance(layers, list) or not 1 <= len(layers) <= 4 or not all(isinstance(r, dict) for r in layers):
        raise ValueError("Choose 1–4 approved layers")
    payload = dict(scene=scene, namespace=namespace, entries=[entry(row.get("id")) for row in layers],
                   notice=(LIBRARY / "LICENSE").read_text(encoding="utf8"))
    result = subprocess.run(["node", str(WEB / "pack.cjs")], input=json.dumps(payload, allow_nan=False).encode(),
                            capture_output=True, timeout=30)
    if result.returncode:
        raise ValueError(result.stderr.decode("utf8", errors="replace").strip())
    return result.stdout


def register(commands):
    parser = commands.add_parser("pack", help="build a namespaced .mcpack from approved effects or a scene")
    parser.add_argument("ids", nargs="*")
    parser.add_argument("--scene", type=Path)
    parser.add_argument("--namespace", required=True)
    parser.add_argument("--out", type=Path, required=True)


def run(args):
    if bool(args.scene) == bool(args.ids):
        raise SystemExit("Pass approved IDs or --scene")
    try:
        scene = json.loads(args.scene.read_text(encoding="utf8")) if args.scene else selection(args.ids)
        data = archive(scene, args.namespace)
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_bytes(data)
    except (OSError, ValueError, subprocess.TimeoutExpired) as exc:
        raise SystemExit(str(exc))
    print(args.out)
    return 0
