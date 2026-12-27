"""Exercise the actual CLI, offline Chromium and WebGL renderer."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from PIL import Image

FX = Path(__file__).with_name("fx.py")


class CaptureTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.out = Path(temp.name)

    def capture(self, command, *args):
        result = subprocess.run([sys.executable, "-X", "utf8", FX, command, *args, "--size", "112",
                                 "--out", self.out, "--json"], check=True, encoding="utf8", stdout=subprocess.PIPE)
        report = json.loads(result.stdout)
        self.assertEqual(report, json.loads((self.out / "manifest.json").read_text("utf8")))
        return report

    def test_rewind_and_visible_pixels(self):
        data = self.capture("preview", "mcfx:gale_cut", "--at", "0.26,0,0.26", "--seed", "127")
        track = data["tracks"][0]
        a, b, c = track["samples"]
        self.assertEqual(set(a["views"]), {"front", "top", "diagonal", "first"})
        self.assertGreater(a["views"]["front"]["pixels"], 0)
        self.assertTrue(all(view["pixels"] == 0 for view in b["views"].values()))
        self.assertTrue((self.out / track["sheet"]).is_file())
        for key, frame in a["views"].items():
            self.assertEqual((self.out / frame["file"]).read_bytes(),
                             (self.out / c["views"][key]["file"]).read_bytes())

    def test_linked_transparent_capture(self):
        data = self.capture("preview", "twin_shackle", "--at", "0.75,1.3", "--transparent",
                            "--views", "first", "--span", "4")
        track = data["tracks"][0]
        self.assertEqual(track["textures"], ["1-twin_shackle-texture.png", "1-chain_bind-texture.png"])
        frame = track["samples"][1]
        self.assertEqual(frame["span"], 4)
        with Image.open(self.out / frame["views"]["first"]["file"]) as img:
            self.assertEqual(img.getchannel("A").getextrema(), (0, 255))
            self.assertIsNotNone(frame["views"]["first"]["box"])

    def test_compare_same_stem_before_and_after(self):
        draft = self.out / "gale_cut.py"
        draft.write_bytes((FX.parent.parent / "library/gale_cut.py").read_bytes())
        data = self.capture("compare", "gale_cut", draft, "--views", "front", "--at", "0.2,0.3")
        a, b = data["tracks"]
        self.assertNotEqual(a["source"], b["source"])
        self.assertGreater(a["metrics"]["peak_visible_pixels"], 0)
        self.assertFalse(any(b["difference_from_first"].values()))
        self.assertNotEqual(a["textures"], b["textures"])
        self.assertTrue((self.out / data["comparisons"]["front"]).exists())

    def test_invalid_views_rejected(self):
        proc = subprocess.run([sys.executable, FX, "preview", "flame", "--views", "../test"],
                              capture_output=True, text=True)
        self.assertEqual(proc.returncode, 2)
        self.assertIn("distinct views", proc.stderr)


if __name__ == "__main__":
    unittest.main()
