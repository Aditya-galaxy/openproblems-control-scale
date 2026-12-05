"""Build the masked coding sheet for control polarity.

Protocol, "Classification of controls": controls are identified by the platform's own
`type == "control_method"` field, never by name matching. Polarity is coded from the
name, label, summary and description fields ONLY, with the coder masked to every score.

This script therefore reads method_info.json and nothing else. It never opens
results.json. That is the point, and it is why the two are separated.

Output: data/coding/controls_to_code.csv, rows shuffled with a fixed seed, with an
empty `polarity` column for the coder to fill in as negative / positive / ambiguous.
"""
import csv
import json
import os
import random
import glob

HERE = os.path.dirname(__file__)
FROZEN = os.path.join(HERE, "..", "data", "frozen")
OUT = os.path.join(HERE, "..", "data", "coding")
SEED = 20261205


def main():
    files = sorted(glob.glob(os.path.join(FROZEN, "*__method_info.json")))
    if not files:
        raise SystemExit("no method_info files; run fetch_frozen.py first")

    seen, rows = set(), []
    for path in files:
        stem = os.path.basename(path).replace("__method_info.json", "")
        task, release = stem.split("__", 1)
        for m in json.load(open(path)):
            if m.get("type") != "control_method":
                continue
            key = (task, m.get("name"))
            if key in seen:
                continue
            seen.add(key)
            rows.append({
                "task": task,
                "first_seen_release": release,
                "name": m.get("name"),
                "label": m.get("label"),
                "summary": (m.get("summary") or "").replace("\n", " ").strip(),
                "description": (m.get("description") or "").replace("\n", " ").strip(),
                "polarity": "",
                "coder_note": "",
            })

    random.Random(SEED).shuffle(rows)
    os.makedirs(OUT, exist_ok=True)
    dest = os.path.join(OUT, "controls_to_code.csv")
    with open(dest, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    print(f"{len(rows)} distinct controls across {len({r['task'] for r in rows})} tasks")
    print(f"shuffled with seed {SEED} -> {dest}")
    print("\npolarity values: negative | positive | ambiguous")
    print("ambiguous is treated as positive in the primary analysis (conservative).")


if __name__ == "__main__":
    main()
