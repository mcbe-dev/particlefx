"""Integration tests for the optional local SDK and MCP server."""
import base64
import io
import json
from pathlib import Path
import subprocess
import sys
import threading
import unittest
import zipfile

from PIL import Image

import packs
import particle_api as api


class IntegrationTests(unittest.TestCase):
    def test_input_boundary(self):
        source = packs.entry("verdant_reap")
        external = api.resolve(source)
        self.assertTrue(external["external"])
        self.assertEqual(len(api.validation(external)["layers"]), 2)
        with self.assertRaisesRegex(ValueError, "event child"):
            api.resolve({**source, "children":[]})
        with self.assertRaisesRegex(ValueError, "PNG"):
            api.resolve({**source, "texture":"file:///private.png"})
        with self.assertRaises(ValueError):
            api.resolve("../recipe.py")
        with self.assertRaises(ValueError):
            api.capture(["flame"], view="../file")
        with self.assertRaises(ValueError):
            api.capture(["flame"], times=[float("nan")])

    def test_stdio(self):
        with subprocess.Popen([sys.executable, "-X", "utf8", str(Path(__file__).with_name("fx.py")), "mcp"],
                              stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, encoding="utf8") as process:
            timeout = threading.Timer(150, process.kill)
            timeout.start()
            self.addCleanup(timeout.cancel)

            def request(method, params, number=1):
                message = dict(jsonrpc="2.0", method=method, params=params)
                if number:
                    message["id"] = number
                process.stdin.write(json.dumps(message) + "\n")
                process.stdin.flush()
                if number:
                    response = json.loads(process.stdout.readline())
                    self.assertNotIn("error", response)
                    return response["result"]

            def call(tool, **args):
                result = request("tools/call", dict(name="particle_" + tool, arguments=args))
                self.assertFalse(result.get("isError"), str(result)[:400])
                return result["content"][0]

            request("initialize", dict(protocolVersion="2025-11-25", capabilities={},
                                       clientInfo={"name":"integration", "version":"1"}))
            request("notifications/initialized", {}, None)
            self.assertEqual(len(request("tools/list", {})["tools"]), 7)
            self.assertIn("healing_field", call("search", query="회복 장판", limit=2)["text"])
            self.assertIn("CC0-1.0", call("inspect", name="gale_cut")["text"])
            source = packs.entry("verdant_reap")
            self.assertIn("verdant_return", call("validate", source=source)["text"])
            for result in [call("render", source=source, times=[0.2, 0.4]),
                           call("compare", sources=["flame", "gale_cut"], times=[0.25])]:
                self.assertEqual(result["type"], "image")
                Image.open(io.BytesIO(base64.b64decode(result["data"]))).verify()
            report = json.loads(call("analyze", sources=["gale_cut"], times=[0.25])["text"])
            self.assertGreater(report["tracks"][0]["metrics"]["peak_visible_pixels"], 0)
            self.assertIn("diagonal", report["tracks"][0]["quality"]["peak_coverage"])
            export = json.loads(call("export", scene=packs.selection(["flame"]), namespace="apitest")["text"])
            path = Path(export["path"])
            self.assertEqual(path.parent, api.OUTPUT.resolve())
            self.addCleanup(path.unlink)
            self.assertTrue(zipfile.is_zipfile(path))
            invalid = request("tools/call", dict(name="particle_validate", arguments={"source":"../../draft.py"}))
            self.assertTrue(invalid["isError"])
            self.assertIn("approved effect ID", invalid["content"][0]["text"])
            process.stdin.close()
            self.assertEqual(process.wait(timeout=15), 0)


if __name__ == "__main__":
    unittest.main()
