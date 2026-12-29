#!/usr/bin/env python3
"""Score a filled 50-point game-feel/retention audit.

Input: JSON file like {"scores": {"1": 2, "2": 1, ...}} (keys 1-25,
values 0/1/2), a bare JSON list of 25 scores, or simple `key: value`
lines. See checklists/game-feel-retention-audit.md for the rubric.

Usage: python3 tools/audit_score.py audit.json [--json]
"""
import json
import sys

CATEGORIES = [
    "First 60 Seconds",
    "Core Feel and Forgiveness",
    "Loop Depth and Pacing",
    "Narrative Cohesion",
    "Ethics, Accessibility, Storefront",
]
ITEMS_PER_CATEGORY = 5
TOTAL_ITEMS = 25


def parse_input(text):
    text = text.strip()
    if text.startswith("{") or text.startswith("["):
        data = json.loads(text)
        if isinstance(data, dict):
            data = data.get("scores", data)
        if isinstance(data, list):
            return {i + 1: v for i, v in enumerate(data)}
        return {int(k): v for k, v in data.items()}
    scores = {}
    for line in text.splitlines():
        line = line.strip().strip(",")
        if not line or line.startswith("#"):
            continue
        for sep in (":", "="):
            if sep in line:
                key, _, value = line.partition(sep)
                scores[int(key.strip().strip('"').strip("'"))] = int(value.strip())
                break
    return scores


def score(scores):
    missing = [i for i in range(1, TOTAL_ITEMS + 1) if i not in scores]
    if missing:
        raise ValueError(f"missing scores for items: {missing}")
    bad = {i: v for i, v in scores.items()
           if i < 1 or i > TOTAL_ITEMS or v not in (0, 1, 2)}
    if bad:
        raise ValueError(f"invalid item/score pairs (items 1-25, scores 0-2): {bad}")
    total = sum(scores.values())
    categories = {}
    for idx, name in enumerate(CATEGORIES):
        start = idx * ITEMS_PER_CATEGORY + 1
        categories[name] = sum(scores[start + j]
                               for j in range(ITEMS_PER_CATEGORY))
    zeros = sorted(i for i, v in scores.items() if v == 0)
    weakest = sorted(categories.items(), key=lambda kv: kv[1])
    if total >= 44:
        grade = "Ready for public demo / festival (44-50)"
    elif total >= 35:
        grade = "Internal milestone pass (35-43): remediate every 0 before expanding scope"
    else:
        grade = "Pause content production and fix the core loop (<35)"
    return {"total": total, "max": 50, "grade": grade,
            "categories": categories, "zeros": zeros,
            "weakest_categories": [name for name, _ in weakest[:2]]}


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    as_json = "--json" in argv
    paths = [a for a in argv if not a.startswith("--")]
    if len(paths) != 1:
        print(__doc__)
        return 2
    with open(paths[0], encoding="utf-8") as fh:
        result = score(parse_input(fh.read()))
    if as_json:
        print(json.dumps(result, indent=2))
    else:
        print(f"Total: {result['total']} / {result['max']}")
        print(f"Grade: {result['grade']}")
        for name, value in result["categories"].items():
            print(f"  {name}: {value} / 10")
        print(f"Zero-scored items: {result['zeros'] or 'none'}")
        print(f"Weakest areas: {', '.join(result['weakest_categories'])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
