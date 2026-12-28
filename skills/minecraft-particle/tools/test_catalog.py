"""Run from the repository root with python skills/minecraft-particle/tools/test_catalog.py."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import catalog
import fx
from fx import Recipe

ROOT = catalog.SKILL.parents[1]
sys.path.insert(0, str(ROOT / "web"))
import build


class CatalogTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = list(catalog.approved())
        index, cls.terms = catalog.compile_catalog(cls.rows)
        cls.entries = {e["id"]: e for e in index["entries"]}
        cls.pilot = catalog.read(catalog.SKILL / "docs/pilot-cases.json")

    def test_preview_anchors(self):
        for recipe, _ in self.rows:
            if recipe.preview.front:
                self.assertTrue(recipe.preview.body, recipe.name + ": frame the trail with focus_z")

    def test_body_and_contact_positions(self):
        # Sample visible sprites through the cast, excluding parked atlas slots.
        recipes = {r.name: r for r, _ in self.rows}
        for name, reach in (("blood_brand", .001), ("chill_shroud", .5), ("endless_nock", .4),
                            ("staff_butt", 1.4), ("coil_punch", 1.25), ("cross_fang", 1.5)):
            with self.subTest(name=name):
                recipe = recipes[name]
                scene = fx.Scene(recipe.module.PARTICLE, recipe.preview, seed=42)
                depths = []
                for _ in range(round(recipe.preview.every / fx.TICK)):
                    scene.step()
                    depths.extend(abs(p.position[2]) for p in scene.particles
                                  if abs(p.size[0] * p.size[1]) > 1e-7 and p.color[3] > .01)
                self.assertTrue(depths)
                self.assertLessEqual(max(depths), reach)

    def test_technique_guides(self):
        import techniques
        guides = self.terms["guides"]
        self.assertEqual(techniques.GUIDE.read_text(encoding="utf8"), techniques.document(guides))
        for topic, guide in guides.items():
            with self.subTest(topic=topic):
                self.assertIn(guide["effect"], self.entries)
                source = (ROOT / guide["source"]).read_text(encoding="utf8")
                for line in guide["code"].splitlines():
                    self.assertIn(line.strip(), source)
                with fx.Image.open(techniques.IMAGES / (topic + ".png")) as image:
                    self.assertEqual(image.width, len(guide["times"]) * 194)
                    image.verify()

    def test_bedrock_revision_and_warnings(self):
        import bedrock
        recipe = Recipe("frost_shatter")
        study = catalog.observations()[recipe.name]
        self.assertEqual(bedrock.match(study, recipe, [])["status"], "partial")
        with patch.object(recipe, "texture", fx.Image.new("RGBA", (2, 2))):
            self.assertEqual(bedrock.match(study, recipe, [])["status"], "unknown")
        gaps = bedrock.web_gaps({"particle_effect": {"components": {
            "minecraft:unknown": "math.atan2(q.life_time, math.sin(0))"}}})
        self.assertEqual(len(gaps), 3)

    def test_paired_frames(self):
        samples = [e for e in catalog.observations().values() if "comparison" in e]
        self.assertTrue(samples)
        for study in samples:
            file = catalog.SKILL / study["comparison"]["file"]
            data = catalog.read(file.with_suffix(".json"))
            self.assertEqual(study["version"], data["version"])
            frame = next(f for f in data["frames"] if f["time"] == study["comparison"]["seconds"])
            self.assertGreater(min(frame["game"]["pixels"], frame["web"]["pixels"]), 0)

    def test_scope(self):
        self.assertTrue(all(e["metadata"] and e["particle_license"] == "CC0-1.0" for e in self.entries.values()))
        self.assertNotIn("verdant_return", self.entries)
        self.assertEqual(self.entries["verdant_reap"]["technical"]["dependencies"], ["mcfx:verdant_return"])
        self.assertEqual(self.entries["twin_shackle"]["technical"]["dependencies"], ["mcfx:chain_bind"])
        self.assertEqual(self.entries["flame"]["review"]["vanilla_reference"], "minecraft:basic_flame_particle")
        self.assertEqual(self.entries["gale_cut"]["review"]["bedrock"]["status"], "partial")
        self.assertTrue(all(e["review"]["status"] == "approved" for e in self.entries.values()))
        for study in catalog.read(catalog.SKILL / "observations.json"):
            source = (ROOT / study["evidence"].split("#")[0]).read_text(encoding="utf-8")
            for name in study["effects"]:
                self.assertIn(name, source)

    def test_candidate_isolation(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            drafts = root / "candidates"
            drafts.mkdir()
            (drafts / "flame.py").write_text('raise RuntimeError("draft loaded")', encoding="utf-8")
            with patch.object(build, "ROOT", root), patch.object(build, "Recipe", lambda path: path):
                self.assertIn(catalog.LIBRARY / "flame.py", build.recipes())
                self.assertIn(drafts / "flame.py", build.recipes(drafts=True))
            with self.assertRaisesRegex(ValueError, "Private"):
                build.build(selection=[], public_dir=root)
            self.assertFalse((root / "catalog.json").exists())
            draft = Recipe("flame")
            draft.path = drafts / "flame.py"
            for row in [(draft, []), (Recipe("heart"), [draft])]:
                with self.assertRaisesRegex(ValueError, "non-library"):
                    catalog.compile_catalog([row])

    def test_reject_invalid_metadata(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "sample.json"
            for change in ({"style": ["glow"]}, {"purpose": ["wrong"]}, {"shape": ["line", "line"]},
                           {"name": {"en": "Flame"}}, {"description": {"en": "x", "ko": "  "}}):
                data = self.entries["flame"]["metadata"] | change
                path.write_text(json.dumps(data), encoding="utf-8")
                with self.assertRaisesRegex(ValueError, "sample.json"):
                    catalog.metadata(self.terms["groups"], path.parent)
            path.write_text('{"name":1,"name":2}', encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "duplicate"):
                catalog.read(path)

    def test_check_and_accept_pair(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            library = root / "library"
            path = root / "flame.py"
            sidecar = path.with_suffix(".meta.json")
            path.write_bytes((catalog.LIBRARY / path.name).read_bytes())
            target = root / "metadata/flame.json"

            def run(*args):
                with patch.object(sys, "argv", ["fx.py", *args, str(path)]), patch("builtins.print"):
                    return fx.main()

            with patch.object(fx, "LIBRARY", library):
                self.assertEqual(run("check", "--recipe-only"), 0)
                self.assertEqual(run("check"), 1)
                self.assertEqual(run("accept"), 1)
                self.assertFalse(library.exists())
                sidecar.write_text("{}", encoding="utf-8")
                self.assertEqual(run("accept"), 1)
                self.assertFalse(library.exists())
                sidecar.write_bytes((catalog.SKILL / "metadata/flame.json").read_bytes())
                self.assertEqual(run("check"), 0)
                self.assertEqual(run("accept"), 0)
                self.assertEqual(target.read_bytes(), sidecar.read_bytes())
                self.assertEqual((library / path.name).read_bytes(), path.read_bytes())

                (library / path.name).write_bytes(b"previous")
                copy = fx.shutil.copyfile

                def fail_second(source, dest):
                    if dest == target:
                        raise OSError("metadata unavailable")
                    return copy(source, dest)

                with patch.object(fx.shutil, "copyfile", side_effect=fail_second), self.assertRaises(OSError):
                    run("accept")
                self.assertEqual((library / path.name).read_bytes(), b"previous")
                self.assertEqual(target.read_bytes(), sidecar.read_bytes())

    def test_pack_notice(self):
        with tempfile.TemporaryDirectory() as tmp:
            pack = Path(tmp)
            (pack / "LICENSE").write_bytes(b"existing pack")
            recipe = Recipe("verdant_reap")
            doc, texture = fx.export(recipe, pack)
            self.assertTrue((pack / "particles/verdant_return.json").is_file())
            self.assertEqual(catalog.read(doc), recipe.particle)
            with fx.Image.open(texture) as actual:
                self.assertEqual(actual.convert("RGBA").tobytes(), recipe.texture.convert("RGBA").tobytes())
            self.assertEqual((pack / "LICENSE").read_bytes(), b"existing pack")
            notice = pack / "ParticleFX-CC0.txt"
            self.assertEqual(notice.read_bytes(), (catalog.LIBRARY / "LICENSE").read_bytes())
            self.assertIn(b"CC0-1.0", notice.read_bytes())
            notice.write_bytes(b"custom notice")
            fx.export(recipe, pack)
            self.assertEqual(notice.read_bytes(), b"custom notice")

    def test_pilot(self):
        sample = self.pilot["sample"]
        self.assertEqual(len(set(sample)), 50)
        self.assertEqual({self.entries[n]["style"][0] for n in sample}, set(self.terms["groups"]["style"]))
        # Each input is already segmented. Test taxonomy coverage independently of future ranking.
        inverted = {}
        for name in sample:
            record = self.entries[name]
            self.assertIsNotNone(record["metadata"], name)
            fields = record["metadata"] | {"style": record["style"], "technique": record["technical"]["features"]}
            for group, terms in self.terms["groups"].items():
                for key, term in terms.items():
                    for value in (key, *term["label"].values(), *term["aliases"]["en"], *term["aliases"]["ko"]):
                        bucket = inverted.setdefault(value.casefold(), set())
                        if key in fields[group]:
                            bucket.add(name)
                    if key in fields[group]:
                        inverted.setdefault(f"{group}:{key}", set()).add(name)
        for term, filters in self.terms["phrases"].items():
            inverted[term] = set.intersection(*(inverted.get(f, set()) for f in filters))
        for case in self.pilot["cases"]:
            for words in case["terms"]:
                with self.subTest(words=words):
                    hits = set.intersection(*(inverted[word] for word in words))
                    self.assertEqual(sorted(hits), case["expected"])

    def test_browser_techniques(self):
        script = """
        const rig = require('./web/rig.js');
        const rows = JSON.parse(require('node:fs').readFileSync(0,'utf8'));
        console.log(JSON.stringify(rows.map(e => [
          e.technique ? (rig.requiresScript(e.technique) ? 'required' : 'optional') : 'none',
          rig.features(e).slice(e.technique ? 1 : 0).map(([name]) => name.toLowerCase().replaceAll(' ', '_'))
        ])));
        """
        payload = [{"particle": recipe.particle, "technique": getattr(recipe.module, "TECHNIQUE", None),
                    "children": [child.name for child in children]} for recipe, children in self.rows]
        result = subprocess.run(["node", "-e", script], input=json.dumps(payload), cwd=ROOT,
                                capture_output=True, text=True, check=True)
        for (recipe, _), (script_mode, features) in zip(self.rows, json.loads(result.stdout), strict=True):
            technical = self.entries[recipe.name]["technical"]
            self.assertEqual(technical["script"], script_mode, recipe.name)
            # The catalog groups both web tiling variants under one search term.
            common = {"tiling" if f in {"pixel_tiling", "adaptive_tiling"} else f for f in features}
            self.assertEqual(set(technical["features"]) - {"molang"}, common, recipe.name)


if __name__ == "__main__":
    unittest.main()
