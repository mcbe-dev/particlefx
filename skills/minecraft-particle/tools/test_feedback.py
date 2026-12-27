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

    def test_private_reasons_filter_and_history(self):
        def decision(verdict, codes, revision="a"):
            item = dict(name="Sunburst", group="타격", revision="a")
            return dict(item=item, vote=dict(verdict=verdict, revision=revision, reasons=codes, note="private"))
        good = decision("승인", ["clear", "original"])
        change = decision("수정", ["similar", "unclear"])
        data = dict(closed={"a": good, "b": decision("거절", ["clear"]),
                            "c": decision("거절", ["similar"], "old")},
                    feedback=[change], requests={"a": change["vote"]})
        result = feedback.summarize(data, match="SUN")
        self.assertEqual(result["with_reasons"], 2)
        self.assertEqual(result["skipped"], 2)
        self.assertEqual(result["verdicts"], {"승인":1, "수정":1})
        self.assertEqual(len(result["reasons"]), 4)
        self.assertNotIn("private", json.dumps(result))
        self.assertNotIn("Sunburst", json.dumps(result))
        self.assertTrue(all(r["check"] for r in result["reasons"]))
        self.assertEqual(feedback.summarize(data, match="타격", reason="similar")["verdicts"], {"수정":1})
        self.assertEqual(feedback.summarize(data, match="no match")["verdicts"], {})
        for invalid in ("similar", ["similar", "similar"], ["bad"], [None], None):
            with self.assertRaises(ValueError):
                feedback.validate_reasons(decision("거절", invalid)["vote"])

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
