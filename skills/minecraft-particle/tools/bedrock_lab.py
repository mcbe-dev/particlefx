"""Reproducible single-cast studies. Keep raw game captures in a local work folder."""
import argparse
import base64
import json
import math
from pathlib import Path
import re
import subprocess
import time
import urllib.request
import uuid

from PIL import Image, ImageChops, ImageStat

from fx import export
import bedrock
import catalog
import packs

HERE = Path(__file__).resolve().parent


def dump(path, obj):
    path.write_text(json.dumps(obj, separators=(",", ":"), allow_nan=False) + "\n", encoding="utf8")


def camera(entry):
    p = entry["preview"]
    radius = max(1.55, p["width"], p["height"]) * .88
    h = p["height"] * .36
    angle = math.radians(24)
    c, s = math.cos(angle), math.sin(angle)
    return [[-s*radius*c, h+radius*s, c*radius*c], [0, h, 0]]


def recipe_info(name):
    r = packs.approved(name)
    p = r.preview
    if (getattr(r.module, "TECHNIQUE", None) or r.particle["particle_effect"].get("events")
            or p.variables or p.burst != 1 or max(p.width, p.height) >= 16 or r.seconds > 6):
        raise ValueError(f"{name} needs a custom fixture")
    return dict(revision=bedrock.revision(r, []), floor=p.floor, front=p.front, camera=camera(packs.entry(name)))


def prepare(folder, names, limit):
    if not names:
        prior = catalog.observations()
        names = [r.name for r, children in catalog.approved() if not children and not bedrock.match(
            prior.get(r.name), r, children)["version"]]
    items = {}
    for name in names:
        try:
            items[name] = recipe_info(name)
        except ValueError as exc:
            print(exc)
        if len(items) >= limit:
            break
    if not items:
        raise ValueError("No eligible recipes")
    root = folder / "world-files"
    root.mkdir()
    resource_id = str(uuid.uuid4())
    for kind in ["resource", "behavior"]:
        target = root / (kind + "_packs") / "particlefx_lab"
        target.mkdir(parents=True)
        uid = resource_id if kind == "resource" else str(uuid.uuid4())
        version = [1, 0, 0]
        manifest = dict(format_version=2, header=dict(name="ParticleFX Lab " + kind, version=version,
                        uuid=uid, min_engine_version=[1,21,90], description="Private capture fixture"),
                        modules=[dict(type="resources" if kind == "resource" else "data",
                                      version=version, uuid=str(uuid.uuid4()))])
        if kind == "resource":
            for name in items:
                export(packs.approved(name), target)
        else:
            manifest["dependencies"] = [dict(uuid=resource_id, version=version),
                                        dict(module_name="@minecraft/server", version="2.0.0")]
            manifest["modules"].append(dict(type="script", language="javascript", entry="scripts/main.js",
                                            uuid=str(uuid.uuid4()), version=version))
            (target / "scripts").mkdir()
            script = (HERE / "chamber.js").read_text(encoding="utf8").replace("/*PLAN*/{}", json.dumps(items))
            (target / "scripts/main.js").write_text(script, encoding="utf8")
        dump(target / "manifest.json", manifest)
        dump(root / ("world_" + kind + "_packs.json"), [dict(pack_id=uid, version=version)])
    dump(folder / "plan.json", items)


def collect(folder, instance):
    def call(name, **args):
        args["instance"] = instance
        body = dict(jsonrpc="2.0", method="tools/call", id=1, params=dict(name=name, arguments=args))
        request = urllib.request.Request("http://127.0.0.1:18081/mcp", json.dumps(body).encode(),
                                         {"Content-Type":"application/json"})
        with urllib.request.urlopen(request, timeout=60) as response:
            reply = json.load(response)["result"]
        data = reply["content"][0]
        if reply.get("isError"):
            raise RuntimeError(data.get("text", name))
        return data

    version = re.search(r"release ([0-9.]+)", call("game_status", launch=False)["text"])
    if not version or "screen: hud_screen" not in call("ui_screen")["text"]:
        raise ValueError("Open the isolated fixture world in the selected Bedrock instance")
    version = version[1].rstrip(".")
    stamp = folder / "version.txt"
    if stamp.exists() and stamp.read_text().strip() != version:
        raise ValueError("Start a separate study for this game version")
    stamp.write_text(version)
    plan = catalog.read(folder / "plan.json")
    for i, name in enumerate(plan):
        if recipe_info(name)["revision"] != plan[name]["revision"]:
            raise ValueError(f"Changed recipe {name}. Prepare a new fixture.")
        if not re.fullmatch("[a-z0-9_]+", name):
            raise ValueError("Bad effect ID")
        if (folder / f"{name}.json").exists():
            continue

        def shot(k):
            content = call("screenshot", width=640, format="png")
            (folder / f"{name}{k}.png").write_bytes(base64.b64decode(content["data"]))

        call("send_chat", text=f"/scriptevent fx:run blank {i} {name}")
        time.sleep(.42)
        shot(0)
        call("send_chat", text=f"/scriptevent fx:run diag {i} {name}")
        start = time.perf_counter()
        times = [-1]
        for k, t in enumerate((.15,.4,.74,1.19), 1):
            time.sleep(max(0, start + .75 + t - time.perf_counter()))
            times.append(round(time.perf_counter() - start - .75, 3))
            shot(k)
        dump(folder / f"{name}.json", times)
        print(name, times[1:], flush=True)


def measure(image, background=None):
    rgb = (ImageChops.difference(image.convert("RGB"), background.convert("RGB")) if background
           else Image.alpha_composite(Image.new("RGBA",image.size,"black"),image.convert("RGBA")).convert("RGB"))
    w, h = rgb.size
    # Omit the tutorial notification area in both images.
    rgb.paste((0,0,0), (int(w*.617),0,w,round(h*.25)))
    red, green, blue = rgb.split()
    mask = ImageChops.lighter(ImageChops.lighter(red, green), blue).point(lambda v:255 if v>5 else 0)
    n = mask.histogram()[255]
    if n < 5:
        return None, rgb
    x,y,r,b = mask.getbbox()
    data = mask.crop((x,y,r,b)).tobytes()
    sx = sy = xx = yy = xy = 0
    for i, value in enumerate(data):
        if value:
            u, v = i % (r-x), i // (r-x)
            sx += u
            sy += v
            xx += u*u
            yy += v*v
            xy += u*v
    angle = math.degrees(math.atan2(2*(xy-sx*sy/n), xx-yy-(sx*sx-sy*sy)/n))/2
    color = [round(a) for a in ImageStat.Stat(rgb, mask).mean]
    return dict(center=[round(x+sx/n,1),round(y+sy/n,1)], size=[r-x,b-y], axis=round(angle,1),
                pixels=n, rgb=color), rgb


def delta(a, b):
    if not a or not b:
        return {"visibility": bool(a) != bool(b)}
    return dict(center=round(math.dist(a["center"], b["center"]),1),
                size=[abs(x-y) for x,y in zip(a["size"],b["size"])],
                axis=round(abs((a["axis"]-b["axis"]+90)%180-90),1),
                rgb=round(math.dist(a["rgb"],b["rgb"]),1))


def replay(folder, plan):
    jobs = []
    path = folder / "render"
    path.mkdir(exist_ok=True)
    for name, row in plan.items():
        if recipe_info(name)["revision"] != row["revision"]:
            raise ValueError(f"Changed recipe {name}. Start a new study.")
        jobs.append(dict(entry=packs.entry(name), times=row["times"], size=row["size"], camera=row["camera"]))
    subprocess.run(["node", str(packs.WEB / "bedrock.cjs")], input=json.dumps(dict(
        jobs=jobs, folder=str(path.resolve()))).encode(), check=True)
    return path

def compare(folder):
    version = (folder / "version.txt").read_text().strip()
    if not re.fullmatch(r"\d+(?:\.\d+)+", version):
        raise ValueError("Missing version")
    plan = catalog.read(folder / "plan.json")
    for name, row in plan.items():
        row["times"] = catalog.read(folder / f"{name}.json")[1:]
        with Image.open(folder / f"{name}0.png") as bg:
            row["size"] = list(bg.size)
    path = replay(folder, plan)
    dest = folder / "study" / version
    dest.mkdir(parents=True, exist_ok=True)
    for name, row in plan.items():
        frames = []
        with Image.open(folder / f"{name}0.png") as bg:
            for i, t in enumerate(row["times"]):
                with Image.open(folder / f"{name}{i+1}.png") as a, Image.open(path / f"{name}-{i}.png") as b:
                    game, left = measure(a, bg)
                    web, right = measure(b)
                frames.append((dict(time=t, game=game, web=web, delta=delta(game, web)), left, right))
        shared = [f for f in frames if f[0]["game"] and f[0]["web"]]
        if not shared:
            print("No shared visible frame", name)
            continue
        sample, left, right = max(shared, key=lambda f:min(f[0]["game"]["pixels"], f[0]["web"]["pixels"]))
        w,h = left.size
        pair = Image.new("RGB",(2*w,h))
        pair.paste(left)
        pair.paste(right,(w,0))
        pair.thumbnail((800,300), Image.Resampling.LANCZOS)
        pair.save(dest / f"{name}.webp", lossless=True)
        item = dict(**row, version=version, selected=sample["time"], frames=[f[0] for f in frames])
        dump(dest / f"{name}.json", item)
        print(name, sample["time"], sample["delta"])


def regress(folder, baseline, names):
    plan = {p.stem:catalog.read(p) for p in sorted(baseline.glob("*.json")) if not names or p.stem in names}
    if not plan or set(names) - plan.keys():
        raise ValueError("Choose an existing study and recorded IDs")
    path = replay(folder, plan)
    differences = []
    for name, row in plan.items():
        for i, frame in enumerate(row["frames"]):
            with Image.open(path / f"{name}-{i}.png") as image:
                web, _ = measure(image)
            old = frame["web"]
            d = delta(old, web)
            if (d.get("visibility") or d.get("center", 0) > 3 or max(d.get("size", [0])) > 6 or
                    d.get("rgb",0) > 12 or d.get("axis",0) > 12 or
                    (web and old and abs(web["pixels"]-old["pixels"]) > max(12,.15*old["pixels"]))):
                differences.append(dict(name=name,time=frame["time"],delta=d,expected=old,actual=web))
    dump(folder / "regressions.json", differences)
    print(len(plan), "effects,", len(differences), "flagged samples")
    return int(bool(differences))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["prepare","collect","compare","regress"])
    parser.add_argument("names", nargs="*")
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--limit", type=int, default=100)
    parser.add_argument("--instance", type=int)
    parser.add_argument("--baseline", type=Path)
    args = parser.parse_args()
    args.out.mkdir(exist_ok=True, parents=True)
    if args.action == "prepare":
        prepare(args.out, args.names, args.limit)
    elif args.action == "collect":
        if not args.instance or args.instance < 1:
            parser.error("Specify the isolated lab --instance")
        collect(args.out, args.instance)
    elif args.action == "compare":
        compare(args.out)
    else:
        if not args.baseline:
            parser.error("Provide a version directory with --baseline")
        return regress(args.out, args.baseline, args.names)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
