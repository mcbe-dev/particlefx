import json
import unittest

import feedback
from packs import approved


class FeedbackTests(unittest.TestCase):
    def test_sources(self):
        self.assertEqual(feedback.checks("검기"), feedback.checks("slash"))
        self.assertEqual(feedback.checks("slash")[0]["example"], "gale_cut")
        self.assertFalse(feedback.checks("not-a-topic"))
        for check in feedback.checks():
            approved(check["example"])
            file, anchor = check["source"].split("#")
            headings = (feedback.SKILL / file).read_text(encoding="utf8").splitlines()
            self.assertIn(anchor, [line.lstrip("# ").lower().replace(" ", "-") for line in headings if line.startswith("#")])
            self.assertTrue(check["exception"] and check["check"])

    def test_private_counts(self):
        def decision(note, revision="a"):
            return {"item":{"revision":"a", "name":"draft"}, "vote":{"verdict":"수정","revision":revision,"note":note}}
        data = {"closed":{"a":decision("private   note"), "b":decision("private note"),
                          "c":decision(None), "d":decision("old", "b")}, "active":{"e":decision("pending")}}
        summary = feedback.summarize(data)
        self.assertEqual(summary, {"verdicts":{"수정":3}, "skipped":1, "with_note":2})
        self.assertNotIn("private", json.dumps(summary))
        self.assertEqual(feedback.summarize(data, True)["notes"], [{"verdict":"수정","note":"private note","count":2}])


if __name__ == "__main__":
    unittest.main()
