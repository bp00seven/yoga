#!/usr/bin/env python3
"""Merge enriched explanations into pada JSON files."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXPL_DIR = Path(__file__).resolve().parent / "explanations"


def merge(pada_id: int):
    src = ROOT / "data" / "sutras" / f"pada-{pada_id:02d}.json"
    enrich = EXPL_DIR / f"pada-{pada_id:02d}.json"
    if not enrich.exists():
        print(f"Missing {enrich}")
        return False
    with open(src, encoding="utf-8") as f:
        data = json.load(f)
    with open(enrich, encoding="utf-8") as f:
        new_explanations = json.load(f)
    updated = 0
    for sutra in data["sutras"]:
        key = str(sutra["number"])
        if key in new_explanations:
            sutra["explanation"] = new_explanations[key]
            updated += 1
    with open(src, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"Pada {pada_id}: updated {updated}/{len(data['sutras'])} sutras")
    return updated == len(data["sutras"])


def main():
    ids = [int(x) for x in sys.argv[1:]] if len(sys.argv) > 1 else [1, 2, 3, 4]
    ok = all(merge(i) for i in ids)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
