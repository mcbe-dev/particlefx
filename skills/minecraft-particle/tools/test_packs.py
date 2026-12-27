import io
import json
import unittest
import uuid
import zipfile

import packs


def pack(*names):
    return zipfile.ZipFile(io.BytesIO(packs.archive(packs.selection(names), "demo")))


class PackTests(unittest.TestCase):
    def test_pack(self):
        with pack("twin_shackle", "verdant_reap") as archive:
            self.assertIsNone(archive.testzip())
            manifest = json.loads(archive.read("manifest.json"))
            self.assertNotEqual(uuid.UUID(manifest["header"]["uuid"]), uuid.UUID(manifest["modules"][0]["uuid"]))
            self.assertIn(b"CC0-1.0", archive.read("ParticleFX-CC0.txt"))
            self.assertIn(b"demo:twin_shackle", archive.read("examples/layer1.js"))
            self.assertNotIn("examples/scene.js", archive.namelist())
            self.assertEqual(len(archive.namelist()), len(set(archive.namelist())))
            for name in ("twin_shackle", "chain_bind", "verdant_reap", "verdant_return"):
                particle = archive.read(f"particles/demo/{name}.json")
                self.assertNotIn(b"mcfx:", particle)
                desc = json.loads(particle)["particle_effect"]["description"]
                self.assertEqual(desc["identifier"], "demo:" + name)
                self.assertTrue(archive.read(desc["basic_render_parameters"]["texture"] + ".png").startswith(b"\x89PNG"))
            self.assertIn(b"demo:verdant_return", archive.read("particles/demo/verdant_reap.json"))

    def test_repeated_layers(self):
        scene = packs.selection(["verdant_reap", "verdant_reap"])
        scene["layers"][1].update(start=0.5, tint="#ccffff")
        with zipfile.ZipFile(io.BytesIO(packs.archive(scene, "demo"))) as archive:
            doc = archive.read("particles/demo/verdant_reap_layer2.json")
            self.assertIn(b"demo:verdant_return_layer2", doc)
            self.assertIn(b"#ccffff", doc)
            self.assertIn(b'"tick": 10', archive.read("examples/scene.js"))

    def test_palette_and_motion(self):
        from PIL import Image
        scene = packs.selection(["gale_cut"])
        scene["layers"][0].update(hue=-135, amount=1.65, speed=.85, spread=.7, every=.3)
        with pack("gale_cut") as original, zipfile.ZipFile(io.BytesIO(packs.archive(scene, "demo"))) as edited:
            png = "textures/particle/demo/gale_cut.png"
            images = [Image.open(io.BytesIO(z.read(png))).convert("RGBA") for z in (original, edited)]
            self.assertNotEqual(images[0].tobytes(), images[1].tobytes())
            self.assertEqual(images[0].getchannel("A").tobytes(), images[1].getchannel("A").tobytes())
            self.assertNotEqual(original.read("particles/demo/gale_cut.json"), edited.read("particles/demo/gale_cut.json"))
            self.assertIn(b'"tick": 6', edited.read("examples/scene.js"))

    def test_invalid(self):
        for namespace in ("../test", "minecraft", "BAD"):
            with self.assertRaises(ValueError):
                packs.archive(packs.selection(["flame"]), namespace)
        for name in ("verdant_return", "../test", "draft.py"):
            with self.assertRaises(ValueError):
                packs.approved(name)


if __name__ == "__main__":
    unittest.main()
