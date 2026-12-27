"""Retrieve explicit public guidance and optionally summarize private, finalized decisions."""
import json
import sys
from collections import Counter
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1]


def checks(query=""):
    rules = json.loads((SKILL / "feedback.json").read_text(encoding="utf8"))
    tokens = query.casefold().split()
    def score(rule):
        terms = [rule["id"], rule["example"], *rule["terms"]]
        return sum(term in tokens for term in terms)
    return sorted((r for r in rules if not tokens or score(r)), key=score, reverse=True)


def summarize(index, show_notes=False):
    verdicts, notes = Counter(), Counter()
    skipped = 0
    for decision in index["closed"].values():
        item, vote = decision["item"], decision["vote"]
        verdict = vote.get("verdict")
        if (not item.get("revision") or item["revision"] != vote.get("revision")
                or verdict not in ("승인", "거절", "수정")):
            skipped += 1
            continue
        verdicts[verdict] += 1
        text = vote.get("note")
        if isinstance(text, str) and text.strip():
            notes[verdict, " ".join(text.split())] += 1
    result = dict(verdicts=dict(verdicts), skipped=skipped, with_note=sum(notes.values()))
    if show_notes:
        result["notes"] = [dict(verdict=v, note=text, count=count) for (v, text), count in notes.most_common()]
    return result


def register(commands):
    p = commands.add_parser("feedback", help="look up curated checks and optionally count local, closed decisions")
    p.add_argument("topic", nargs="?", default="")
    p.add_argument("--local", type=Path, metavar="INDEX")
    p.add_argument("--show-notes", action="store_true")
    p.add_argument("--json", action="store_true")


def run(args):
    if args.show_notes and not args.local:
        raise SystemExit("Specify a private --local index to see notes")
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf8")
    data = {"checks": checks(args.topic)}
    if args.local:
        data["private_summary"] = summarize(json.loads(args.local.read_text(encoding="utf8")), args.show_notes)
    if args.json:
        print(json.dumps(data, ensure_ascii=False, indent=2))
    else:
        for rule in data["checks"]:
            print(rule["id"], "·", rule["example"], "·", rule["source"])
            print(rule["check"], rule["exception"])
        if not data["checks"]:
            print("No matching check. Omit the topic to list all checks.")
        if args.local:
            print(json.dumps(data["private_summary"], ensure_ascii=False, indent=2))
    return 0
