"""Retrieve explicit public guidance and optionally summarize private, finalized decisions."""
import json
import sys
from collections import Counter
from functools import cache
from itertools import chain
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1]


def checks(query=""):
    rules = json.loads((SKILL / "feedback.json").read_text(encoding="utf8"))
    tokens = query.casefold().split()
    def score(rule):
        terms = [rule["id"], rule["example"], *rule["terms"]]
        return sum(term in tokens for term in terms)
    return sorted((r for r in rules if not tokens or score(r)), key=score, reverse=True)


@cache
def reasons():
    return json.loads((SKILL / "review-reasons.json").read_text(encoding="utf8"))


def validate_reasons(vote):
    codes = vote.get("reasons", [])
    if (not isinstance(codes, list)
            or any(not isinstance(code, str) or code not in reasons()
                   or vote["verdict"] not in reasons()[code]["verdicts"] for code in codes)
            or len(set(codes)) != len(codes)):
        raise ValueError("Invalid or duplicate review reasons for this verdict")
    return codes


def summarize(index, show_notes=False, match="", reason=None):
    counts = Counter()
    tagged = 0
    verdicts, notes = Counter(), Counter()
    skipped = 0
    for decision in chain(index["closed"].values(), index.get("feedback", [])):
        item, vote = decision["item"], decision["vote"]
        verdict = vote.get("verdict")
        if (not item.get("revision") or item["revision"] != vote.get("revision")
                or verdict not in ("승인", "거절", "수정")):
            skipped += 1
            continue
        try:
            codes = validate_reasons(vote)
        except ValueError:
            skipped += 1
            continue
        if reason and reason not in codes:
            continue
        fields = ("name", "title", "group", "origin", "desc")
        if match and not any(match.casefold() in str(item.get(k, "")).casefold() for k in fields):
            continue
        verdicts[verdict] += 1
        tagged += bool(codes)
        counts.update((verdict, code) for code in codes)
        text = vote.get("note")
        if isinstance(text, str) and text.strip():
            notes[verdict, " ".join(text.split())] += 1
    result = dict(verdicts=dict(verdicts), skipped=skipped, with_note=sum(notes.values()))
    if counts:
        result["with_reasons"] = tagged
        result["reasons"] = [dict(verdict=v, code=code, count=count, check=reasons()[code]["check"])
                             for (v, code), count in counts.most_common()]
    if show_notes:
        result["notes"] = [dict(verdict=v, note=text, count=count) for (v, text), count in notes.most_common()]
    return result


def register(commands):
    p = commands.add_parser("feedback", help="look up curated checks and optionally count local, closed decisions")
    p.add_argument("topic", nargs="?", default="")
    p.add_argument("--local", type=Path, metavar="INDEX")
    p.add_argument("--match", default="", help="filter local decisions by name, title, group, origin or description")
    p.add_argument("--reason", choices=tuple(reasons()), help="filter local decisions by a selected reason")
    p.add_argument("--show-notes", action="store_true")
    p.add_argument("--json", action="store_true")


def run(args):
    if (args.show_notes or args.match or args.reason) and not args.local:
        raise SystemExit("Specify a private --local index for notes or decision filters")
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf8")
    data = {"checks": checks(args.topic)}
    if args.local:
        index = json.loads(args.local.read_text(encoding="utf8"))
        data["private_summary"] = summarize(index, args.show_notes, args.match, args.reason)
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
