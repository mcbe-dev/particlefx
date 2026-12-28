"""Maintain the private rolling review. Run 'rounds.py serve' from the project."""
import argparse
import hashlib
import importlib
import json
import re
import subprocess
import sys
import threading
import time
from contextlib import contextmanager
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import feedback
from review import ROOT, build, render, revision as content_revision
import catalog
from fx import problems

OUT = ROOT / "out"
QUEUE = OUT / "rounds"
INDEX = QUEUE / "index.json"
PAGE = OUT / "Field-Live.html"
LIMIT = 500
SIZE = 5
_builder_source = Path(build.__file__).read_bytes()


def read(path):
    return json.loads(path.read_text("utf-8-sig"))


def atomic(path, data):
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_bytes(data)
    # A Windows reader can briefly hold the destination open during a refresh.
    for delay in (.02, .05, .1, .2, .4):
        try:
            tmp.replace(path)
            return
        except PermissionError:
            time.sleep(delay)
    tmp.replace(path)


def dump(path, data):
    atomic(path, json.dumps(data, ensure_ascii=False, indent=2).encode())


def digest(data):
    return hashlib.sha256(data).hexdigest()[:16]


def index():
    return read(INDEX) if INDEX.exists() else {"active": {}, "closed": {}, "rounds": []}


@contextmanager
def writer():
    QUEUE.mkdir(parents=True, exist_ok=True)
    lock = QUEUE / ".writing"
    for _ in range(600):
        try:
            lock.touch(exist_ok=False)
            break
        except FileExistsError:
            time.sleep(.2)
    else:
        raise TimeoutError(f"Check active writer at {lock}")
    try:
        yield
    finally:
        lock.unlink()


def snapshot(item, folder):
    name = item["name"]
    if not re.fullmatch("[a-z][a-z0-9_]*", name):
        raise ValueError(name)
    contents = (folder / (name + ".py")).read_bytes().replace(b"\r\n", b"\n")
    metadata = (folder / (name + ".meta.json")).read_bytes().replace(b"\r\n", b"\n")
    revision = content_revision(contents, metadata)
    path = QUEUE / "sources" / revision / (name + ".py")
    path.parent.mkdir(parents=True, exist_ok=True)
    atomic(path, contents)
    atomic(path.with_suffix(".meta.json"), metadata)
    recipe = build.Recipe(path)
    catalog.annotation(recipe, catalog.taxonomy()["groups"])
    if (recipe.particle["particle_effect"]["description"]["identifier"] != "mcfx:" + name
            or not recipe.tags or recipe.texture.getbbox() is None):
        raise ValueError(f"Check identifier, style tags or texture for {name}")
    errors = problems(recipe)
    if errors:
        raise ValueError(f"{name}: {errors}")
    return {**item, "revision": revision, "annotated": True}


def source(item):
    return QUEUE / "sources" / item["revision"] / (item["name"] + ".py")


def publish(state):
    # The server lives across edits. Keep the builder in sync with the HTML
    # template it reads from disk on each render.
    global _builder_source
    source_bytes = Path(build.__file__).read_bytes()
    if source_bytes != _builder_source:
        importlib.reload(build)
        _builder_source = source_bytes
    active = state["active"]
    items = [dict(item, number=i) for i, item in enumerate(active.values(), 1)]
    # Refresh open reviews on simulation changes without invalidating votes.
    engine = (ROOT / "web" / "engine.js").read_bytes().replace(b"\r\n", b"\n")
    version = digest(json.dumps(items, sort_keys=True).encode() + engine)
    if items:
        batch = dict(id="Field-Live", version=version, title="실전 효과 · 상시 검토", items=items)
        page = render(batch, {item["name"]: source(item) for item in items})
    else:
        page = ('<!doctype html><meta charset=utf-8><title>실전 효과</title>'
                '<style>body{color:#e8fff9;background:#10151e;font:18px system-ui;padding:10vw}</style>'
                '<h2>검토를 마쳤습니다.</h2>새 시안을 기다리는 중입니다.'
                '<script>if(location.hostname==="127.0.0.1") setInterval(async()=>{'
                'if((await (await fetch("/version")).text())!=="' + version +
                '") location.reload()},8000)</script>')
    state["version"] = version
    dump(INDEX, state)
    atomic(PAGE, page.encode())
    atomic(QUEUE / "version", version.encode())
    print(f"{len(active)}/{LIMIT} pending · {len(state['rounds'])} rounds", flush=True)


def ingest(state, ready):
    folder = ready.parent
    key = folder.relative_to(QUEUE).as_posix()
    if key in state["rounds"] or len(state["active"]) + SIZE > LIMIT:
        return
    items = read(folder / "batch.json")["items"]
    if len(items) != SIZE or len({x["name"] for x in items}) != SIZE:
        raise ValueError(f"{key}: expected five distinct recipes")
    taken = set(state["active"]) | set(state["closed"])
    taken.update(state.get("withdrawn", {}))
    taken.update("mcfx:" + p.stem for p in build.LIBRARY.glob("*.py"))
    taken.update("mcfx:" + p.stem for p in (ROOT / "candidates").rglob("*.py"))
    titles = {v["title"] for v in state["active"].values()}
    for item in items:
        if "mcfx:" + item["name"] in taken:
            raise ValueError(f"{key}: identifier in use: {item['name']}")
        if item["title"] in titles:
            raise ValueError(f"{key}: title in use: {item['title']}")
        titles.add(item["title"])
    additions = {"mcfx:" + a["name"]: snapshot(a, folder) for a in items}
    result = {**state, "active": {**state["active"], **additions}, "rounds": state["rounds"] + [key]}
    publish(result)
    print(key, *additions, flush=True)


def sync(rebuild=False):
    with writer():
        state = index()
        if rebuild or not PAGE.exists() or not (QUEUE / "version").exists() or (
                (QUEUE / "version").read_text() != state.get("version")):
            publish(state)
    for ready in sorted(QUEUE.glob("*/[0-9][0-9][0-9]/READY"), key=lambda p: p.stat().st_mtime_ns):
        error = ready.parent / "ERROR.txt"
        if ready.parent.relative_to(QUEUE).as_posix() in state["rounds"]:
            if error.exists():
                error.unlink(missing_ok=True)
            continue
        if (QUEUE / "STOP").exists() or len(state["active"]) + SIZE > LIMIT:
            break
        if error.exists() and error.stat().st_mtime_ns >= ready.stat().st_mtime_ns:
            continue
        try:
            with writer():
                ingest(index(), ready)
                state = index()
                error.unlink(missing_ok=True)
        except Exception as exc:
            error.write_text(str(exc), "utf8")
            print(ready, exc, file=sys.stderr, flush=True)


def finish(report, apply=False):
    with writer():
        state = index()
        for key, vote in report.items():
            item = state["active"].get(key)
            if not item and key in state["closed"]:
                if vote == state["closed"][key]["vote"]:
                    continue
            if not item or item["revision"] != vote.get("revision"):
                print(f"{key}: skipped unknown or superseded review", file=sys.stderr)
                continue
            verdict = vote["verdict"]
            if verdict not in ("승인", "수정", "거절"):
                raise ValueError(verdict)
            codes = feedback.validate_reasons(vote)
            print(verdict, key, source(item), *codes, vote.get("note", ""))
            if verdict == "수정":
                state.setdefault("requests", {})[key] = vote
                continue
            if apply and verdict == "승인":
                path = (build.LIBRARY / source(item).name).relative_to(ROOT).as_posix()
                pushed = subprocess.check_output(["git", "show", "origin/main:" + path], cwd=ROOT)
                sidecar = None
                if item.get("annotated"):
                    meta_path = (catalog.SKILL / "metadata" / (source(item).stem + ".json")).relative_to(ROOT)
                    sidecar = subprocess.check_output(["git", "show", "origin/main:" + meta_path.as_posix()], cwd=ROOT)
                if content_revision(pushed, sidecar) != item["revision"]:
                    raise ValueError(f"{key}: reviewed content missing from origin/main")
            state["closed"][key] = {"item": state["active"].pop(key), "vote": vote}
            state.get("requests", {}).pop(key, None)
        if apply:
            publish(state)


def revise(folder):
    with writer():
        state = index()
        for item in read(folder / "batch.json")["items"]:
            key = "mcfx:" + item["name"]
            old = item.pop("replaces", key)
            if old not in state["active"]:
                raise ValueError(old)
            if key != old:
                if (key in state["active"] or key in state["closed"] or
                        (build.LIBRARY / (item["name"] + ".py")).exists()):
                    raise ValueError(f"Identifier in use: {key}")
                state.setdefault("withdrawn", {})[old] = state["active"][old]
                state["active"] = {key if k == old else k: v for k, v in state["active"].items()}
            if old in state.get("requests", {}) or state["active"][key].get("group") == "수정안":
                item["origin"] = item.get("group", "실전 효과")
                item["group"] = "수정안"
            previous = state["active"][key]
            updated = snapshot(item, folder)
            if old in state.get("requests", {}) and updated["revision"] != previous["revision"]:
                request = state["requests"].pop(old)
                state.setdefault("feedback", []).append({"item": previous, "vote": request})
            state["active"][key] = updated
        publish(state)


class Viewer(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.headers.get("Host") != "127.0.0.1:" + str(self.server.server_port):
            return self.send_error(403)
        if self.path not in ("/", "/version"):
            return self.send_error(404)
        html = self.path == "/"
        body = (PAGE if html else QUEUE / "version").read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", ("text/html" if html else "text/plain") + ";charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


def serve(port):
    with ThreadingHTTPServer(("127.0.0.1", port), Viewer) as server:
        if not PAGE.exists():
            with writer():
                publish(index())
        threading.Thread(target=server.serve_forever, daemon=True).start()
        print(f"http://127.0.0.1:{port}/", flush=True)
        sync(True)
        while not (QUEUE / "SHUTDOWN").exists():
            if not (QUEUE / "STOP").exists() and len(index()["active"]) <= LIMIT - SIZE:
                sync()
            time.sleep(4)
        server.shutdown()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("sync", "serve", "plan", "finish", "revise", "status"))
    parser.add_argument("path", type=Path, nargs="?")
    parser.add_argument("--port", type=int, default=8741)
    args = parser.parse_args()
    if args.action == "serve":
        serve(args.port)
    elif args.action == "sync":
        sync(True)
    elif args.action in ("plan", "finish"):
        finish(read(args.path), args.action == "finish")
    elif args.action == "revise":
        revise(args.path)
    else:
        state = index()
        print(len(state["active"]), "pending,", len(state["closed"]), "closed,", len(state["rounds"]), "rounds")
        for path in QUEUE.glob("*/*/ERROR.txt"):
            print(path, path.read_text("utf8"))
