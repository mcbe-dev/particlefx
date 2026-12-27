"""Exercise review state in a temporary queue without touching a real remote."""
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import rounds


class ReviewQueueTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        paths = patch.multiple(rounds, QUEUE=root, INDEX=root / "index.json", PAGE=root / "review.html")
        paths.start()
        self.addCleanup(paths.stop)
        self.folder = root / "worker" / "001"
        self.folder.mkdir(parents=True)
        self.items = [dict(name=f"demo_{i}", title=f"시안 {i}", desc="미리보기") for i in range(5)]
        self.ready = self.folder / "READY"
        self.ready.touch()
        rounds.dump(self.folder / "batch.json", {"items": self.items})

    def seed(self):
        with patch.object(rounds, "snapshot", side_effect=lambda item, _: dict(item, revision="v1")), \
                patch.object(rounds, "render", return_value="page"):
            rounds.sync()
            rounds.sync()
        return rounds.index()

    def test_atomic_round_and_capacity(self):
        state = self.seed()
        self.assertEqual(len(state["active"]), 5)
        self.assertEqual(state["rounds"], ["worker/001"])
        next_ready = self.folder.parent / "002" / "READY"
        for occupied in (496, 499, 500):
            with patch.object(rounds, "read", side_effect=AssertionError("accepted over capacity")):
                rounds.ingest({"active": dict.fromkeys(range(occupied)), "rounds": []}, next_ready)

    def test_accepts_whole_round_up_to_500(self):
        for occupied in (299, 300, 495):
            with self.subTest(occupied=occupied):
                active = {f"mcfx:old_{i}": {"title": str(i)} for i in range(occupied)}
                with patch.object(rounds, "snapshot", side_effect=lambda item, _: item), \
                        patch.object(rounds, "publish") as publish:
                    rounds.ingest({"active": active, "closed": {}, "rounds": []}, self.ready)
                publish.assert_called_once()
                result = publish.call_args.args[0]
                self.assertEqual(len(result["active"]), occupied + 5)
                self.assertEqual(result["rounds"], ["worker/001"])

    def test_no_partial_import(self):
        with patch.object(rounds, "snapshot", side_effect=[{}, {}, ValueError("bad sprite")]):
            rounds.sync()
        self.assertEqual(rounds.index()["active"], {})
        self.assertTrue((self.folder / "ERROR.txt").is_file())

    def test_busy_version_file_does_not_drop_a_round(self):
        replace = Path.replace
        attempts = []

        def busy_once(tmp, target):
            if target == rounds.QUEUE / "version" and target.exists():
                attempts.append(target)
                if len(attempts) == 1:
                    raise PermissionError("version is open in a reader")
            return replace(tmp, target)

        with patch.object(Path, "replace", busy_once), \
                patch.object(rounds, "snapshot", side_effect=lambda item, _: dict(item, revision="v1")), \
                patch.object(rounds, "render", return_value="page"):
            rounds.sync()
        state = rounds.index()
        self.assertEqual(len(attempts), 2)
        self.assertEqual((rounds.QUEUE / "version").read_text(), state["version"])
        self.assertEqual(len(state["active"]), 5)
        self.assertFalse((self.folder / "ERROR.txt").exists())

    def test_completed_round_clears_stale_error_on_sync(self):
        self.seed()
        error = self.folder / "ERROR.txt"
        error.write_text("version was locked")
        rounds.sync()
        self.assertFalse(error.exists())
        self.assertEqual(len(rounds.index()["active"]), 5)

    def test_builder_changes_during_live_review(self):
        script = self.folder / "build.py"
        script.write_text("# newer builder")
        with patch.object(rounds, "_builder_source", b"# old builder"), \
                patch.object(rounds.build, "__file__", str(script)), \
                patch("importlib.reload", side_effect=lambda module: module) as reload:
            self.seed()
            reload.assert_called_once_with(rounds.build)

    def test_full_id_revision_and_push_gate(self):
        state = self.seed()
        state["active"] = dict(reversed(state["active"].items()))
        content = b"published recipe\n"
        state["active"]["mcfx:demo_0"]["revision"] = rounds.digest(content)
        rounds.dump(rounds.INDEX, state)
        votes = {
            "mcfx:demo_0": dict(verdict="승인", revision=rounds.digest(content)),
            "mcfx:demo_1": dict(verdict="거절", revision="v1"),
            "mcfx:demo_2": dict(verdict="수정", revision="v1", note="크기"),
            "mcfx:demo_3": dict(verdict="거절", revision="older"),
        }
        rounds.finish(votes)
        self.assertEqual(rounds.index(), state)
        with patch.object(rounds.subprocess, "check_output", return_value=b"different"):
            with self.assertRaises(ValueError):
                rounds.finish(votes, True)
        self.assertEqual(rounds.index(), state)
        with patch.object(rounds.subprocess, "check_output", return_value=content), \
                patch.object(rounds, "render", return_value="page"):
            rounds.finish(votes, True)
            rounds.finish(votes, True)
        result = rounds.index()
        self.assertEqual(list(result["active"]), ["mcfx:demo_4", "mcfx:demo_3", "mcfx:demo_2"])
        self.assertEqual(result["requests"]["mcfx:demo_2"]["note"], "크기")

    def test_snapshot_covers_annotation_and_detects_tampering(self):
        name = "flame"
        path = self.folder / (name + ".py")
        path.write_bytes((rounds.build.LIBRARY / path.name).read_bytes())
        item = dict(self.items[0], name=name)
        with self.assertRaises(FileNotFoundError):
            rounds.snapshot(item, self.folder)
        data = rounds.read(rounds.catalog.SKILL / "metadata/flame.json")
        sidecar = path.with_suffix(".meta.json")
        rounds.dump(sidecar, data)
        a = rounds.snapshot(item, self.folder)
        data["description"]["en"] += " Test."
        rounds.dump(sidecar, data)
        b = rounds.snapshot(item, self.folder)
        self.assertNotEqual(a["revision"], b["revision"])
        frozen = rounds.source(a).with_suffix(".meta.json")
        self.assertNotEqual(rounds.read(frozen), data)
        rounds.dump(frozen, data)
        batch = dict(id="tamper", title="test", items=[dict(a, number=1)])
        with self.assertRaisesRegex(ValueError, "Frozen revision"):
            rounds.render(batch, {name: rounds.source(a)})

    def test_legacy_revision_only_for_frozen_sources(self):
        path = self.folder / "flame.py"
        content = (rounds.build.LIBRARY / path.name).read_bytes()
        path.write_bytes(content)
        item = dict(self.items[0], name="flame", number=1)
        batch = dict(id="demo", title="Legacy", items=[item])
        with self.assertRaisesRegex(ValueError, "Missing metadata"):
            rounds.render(batch, {"flame": path})
        item["revision"] = rounds.content_revision(content)
        page = rounds.render(batch, {"flame": path})
        payload = json.JSONDecoder().raw_decode(page.split("const batch=", 1)[1])[0]
        self.assertNotIn("metadata", payload["items"][0])
        self.assertEqual(item["revision"], rounds.digest(content.replace(b"\r\n", b"\n")))

    def test_finish_checks_the_published_annotation(self):
        state = self.seed()
        key = "mcfx:demo_0"
        recipe, metadata = b"source", b"annotation"
        revision = rounds.content_revision(recipe, metadata)
        state["active"][key].update(revision=revision, annotated=True)
        rounds.dump(rounds.INDEX, state)
        votes = {key: dict(verdict="승인", revision=revision)}
        with patch.object(rounds.subprocess, "check_output", side_effect=[recipe, b"different"]):
            with self.assertRaisesRegex(ValueError, "reviewed content missing"):
                rounds.finish(votes, True)
        self.assertEqual(rounds.index(), state)
        with patch.object(rounds.subprocess, "check_output", side_effect=[recipe, metadata]) as show, \
                patch.object(rounds, "render", return_value="page"):
            rounds.finish(votes, True)
        self.assertTrue(show.call_args.args[0][-1].endswith("/metadata/demo_0.json"))
        self.assertNotIn(key, rounds.index()["active"])

    def test_revision_feedback_stays_bound_to_the_old_content(self):
        state = self.seed()
        key = "mcfx:demo_0"
        vote = dict(verdict="수정", revision="v1", reasons=["stiff"], note="private")
        with self.assertRaisesRegex(ValueError, "reasons"):
            rounds.finish({key: dict(vote, reasons=["original"])}, True)
        self.assertEqual(rounds.index(), state)
        with patch.object(rounds, "render", return_value="page"), \
                patch.object(rounds, "snapshot", side_effect=lambda item, _: dict(item, revision="v2")):
            rounds.finish({key: vote}, True)
            rounds.revise(self.folder)
            rounds.finish({key: vote}, True)
        updated = rounds.index()
        self.assertEqual(updated["active"][key]["revision"], "v2")
        self.assertNotIn(key, updated["requests"])
        self.assertEqual(updated["feedback"], [dict(item=state["active"][key], vote=vote)])
        self.assertEqual(rounds.feedback.summarize(updated)["with_reasons"], 1)

    def test_report_uses_identifiers(self):
        names = ["watchful_gaze", "split_current"]
        batch = dict(id="test", title="검토", items=[
            dict(item, name=name, number=i + 7) for i, (item, name) in enumerate(zip(self.items, names))
        ])
        html = rounds.render(batch)
        payload = json.JSONDecoder().raw_decode(html.split("const batch=", 1)[1])[0]
        self.assertEqual([i["identifier"] for i in payload["items"]], ["mcfx:" + n for n in names])


if __name__ == "__main__":
    unittest.main()
