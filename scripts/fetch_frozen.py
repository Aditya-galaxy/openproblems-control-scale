"""Download the Open Problems deposited results at the frozen commit.

Writes to data/frozen/. Pinned by SHA, so this is reproducible and cannot drift
if the platform republishes. Touches no scores: this is acquisition only.
"""
import json
import os
import urllib.request

RESULTS_SHA = "dbf9aaf75cd4beb26f14f273c9e83056c7b3dce5"
TREE = f"https://api.github.com/repos/openproblems-bio/results/git/trees/{RESULTS_SHA}?recursive=1"
RAW = f"https://raw.githubusercontent.com/openproblems-bio/results/{RESULTS_SHA}"
OUT = os.path.join(os.path.dirname(__file__), "..", "data", "frozen")

WANT = {
    "results.json",
    "method_info.json",
    "metric_info.json",
    "dataset_info.json",
    "task_info.json",
    "quality_control.json",
}


def main():
    os.makedirs(OUT, exist_ok=True)
    tree = json.load(urllib.request.urlopen(TREE))
    if tree.get("truncated"):
        raise SystemExit("tree truncated; paginate before trusting this")

    paths = [
        f["path"]
        for f in tree["tree"]
        if f["type"] == "blob" and f["path"].split("/")[-1] in WANT
    ]
    print(f"frozen commit {RESULTS_SHA[:10]}: {len(paths)} files")

    manifest = []
    for p in sorted(paths):
        dest = os.path.join(OUT, p.replace("/", "__"))
        if not os.path.exists(dest):
            urllib.request.urlretrieve(f"{RAW}/{p}", dest)
        manifest.append({"path": p, "local": os.path.basename(dest),
                         "bytes": os.path.getsize(dest)})
        print(f"  {p}")

    with open(os.path.join(OUT, "MANIFEST.json"), "w") as fh:
        json.dump({"results_commit": RESULTS_SHA, "files": manifest}, fh, indent=2)
    print(f"\nwrote {len(manifest)} files + MANIFEST.json")


if __name__ == "__main__":
    main()
