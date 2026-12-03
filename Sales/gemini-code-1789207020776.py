"""
find_duplicate_md.py

Scans a GitHub repository for all Markdown (.md) files (recursively, across
the whole repo — including both root-level nested folders and the `Solved/`
subdirectory), fetches their raw content via the GitHub REST API, and runs an
all-pairs similarity comparison using difflib.SequenceMatcher.

Tiering:
    > 0.80            -> AUTO-MATCH   (near-certain duplicates)
    0.30 - 0.80        -> MANUAL REVIEW (flagged with exact score)
    < 0.30             -> AUTO-REJECT (not printed individually, just counted)

Usage:
    export GITHUB_TOKEN=ghp_xxx        # recommended (60/hr -> 5000/hr limit)
    python find_duplicate_md.py

Config knobs are in the CONFIG block below.
"""

import os
import sys
import time
import base64
import difflib
import requests
from dataclasses import dataclass
from typing import List, Dict, Optional

# --------------------------------------------------------------------------
# CONFIG
# --------------------------------------------------------------------------
OWNER = "Balasubramanian-pg"
REPO = "Data-Lemur"
BRANCH = "main"                 # change to "master" if that's the default branch
AUTO_MATCH_THRESHOLD = 0.80
AUTO_REJECT_THRESHOLD = 0.30
OUTPUT_CSV = "similarity_report.csv"
REQUEST_TIMEOUT = 30
# --------------------------------------------------------------------------

GITHUB_TOKEN = os.environ.get("GITHUB_TOKEN")
API_ROOT = f"https://api.github.com/repos/{OWNER}/{REPO}"

SESSION = requests.Session()
SESSION.headers.update({"Accept": "application/vnd.github+json"})
if GITHUB_TOKEN:
    SESSION.headers.update({"Authorization": f"Bearer {GITHUB_TOKEN}"})
else:
    print("[warn] No GITHUB_TOKEN set — you get 60 unauthenticated requests/hour. "
          "Set one if the repo has many files.", file=sys.stderr)


@dataclass
class MdFile:
    path: str          # full path within repo, e.g. "Solved/Easy/foo.md"
    sha: str
    content: Optional[str] = None


def _get(url: str, params: Optional[dict] = None) -> requests.Response:
    """GET with basic rate-limit handling/retry."""
    for attempt in range(5):
        resp = SESSION.get(url, params=params, timeout=REQUEST_TIMEOUT)
        if resp.status_code == 403 and "rate limit" in resp.text.lower():
            reset = int(resp.headers.get("X-RateLimit-Reset", time.time() + 60))
            wait = max(reset - time.time(), 1)
            print(f"[warn] Rate limited. Sleeping {wait:.0f}s...", file=sys.stderr)
            time.sleep(wait + 1)
            continue
        resp.raise_for_status()
        return resp
    raise RuntimeError(f"Failed to GET {url} after retries")


def get_default_branch_sha() -> str:
    """Resolve the commit SHA for BRANCH so we can use the git trees API (recursive=1)."""
    url = f"{API_ROOT}/branches/{BRANCH}"
    data = _get(url).json()
    return data["commit"]["sha"]


def list_all_md_files() -> List[MdFile]:
    """
    Uses the Git Trees API with recursive=1 to get the ENTIRE file tree of the
    repo in a single call (much cheaper than manually recursing the Contents API
    directory by directory). Filters down to .md files.
    """
    commit_sha = get_default_branch_sha()
    url = f"{API_ROOT}/git/trees/{commit_sha}"
    data = _get(url, params={"recursive": "1"}).json()

    if data.get("truncated"):
        print("[warn] Tree response was truncated by GitHub (repo very large). "
              "Some files may be missing — consider a manual per-directory crawl.",
              file=sys.stderr)

    md_files = [
        MdFile(path=item["path"], sha=item["sha"])
        for item in data.get("tree", [])
        if item["type"] == "blob" and item["path"].lower().endswith(".md")
    ]
    return md_files


def fetch_blob_content(sha: str) -> str:
    """Fetch raw file content via the Git Blobs API (base64-encoded)."""
    url = f"{API_ROOT}/git/blobs/{sha}"
    data = _get(url).json()
    raw = base64.b64decode(data["content"])
    return raw.decode("utf-8", errors="replace")


def load_all_contents(files: List[MdFile]) -> None:
    total = len(files)
    for i, f in enumerate(files, 1):
        f.content = fetch_blob_content(f.sha)
        if i % 10 == 0 or i == total:
            print(f"[info] Fetched {i}/{total} files...", file=sys.stderr)


def similarity(a: str, b: str) -> float:
    return difflib.SequenceMatcher(None, a, b).ratio()


def compare_all_pairs(files: List[MdFile]):
    """
    Compares every file against every other file (i < j, no self-pairs,
    no duplicate reverse pairs). Returns three buckets.
    """
    auto_match, manual_review, auto_reject = [], [], []
    n = len(files)
    total_pairs = n * (n - 1) // 2
    done = 0

    for i in range(n):
        for j in range(i + 1, n):
            f1, f2 = files[i], files[j]
            score = similarity(f1.content, f2.content)
            row = (f1.path, f2.path, round(score, 4))

            if score > AUTO_MATCH_THRESHOLD:
                auto_match.append(row)
            elif score < AUTO_REJECT_THRESHOLD:
                auto_reject.append(row)
            else:
                manual_review.append(row)

            done += 1
            if done % 2000 == 0:
                print(f"[info] Compared {done}/{total_pairs} pairs...", file=sys.stderr)

    return auto_match, manual_review, auto_reject


def write_csv(auto_match, manual_review, auto_reject, path=OUTPUT_CSV):
    import csv
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["file_a", "file_b", "similarity_score", "tier"])
        for a, b, s in auto_match:
            writer.writerow([a, b, s, "AUTO_MATCH"])
        for a, b, s in manual_review:
            writer.writerow([a, b, s, "MANUAL_REVIEW"])
        for a, b, s in auto_reject:
            writer.writerow([a, b, s, "AUTO_REJECT"])


def main():
    print(f"[info] Fetching file tree for {OWNER}/{REPO}@{BRANCH} ...")
    files = list_all_md_files()
    print(f"[info] Found {len(files)} markdown files (root + Solved/ + all nested dirs).")

    if len(files) < 2:
        print("[info] Not enough files to compare.")
        return

    print("[info] Downloading file contents...")
    load_all_contents(files)

    print("[info] Running pairwise similarity comparisons "
          f"({len(files)*(len(files)-1)//2} pairs)...")
    auto_match, manual_review, auto_reject = compare_all_pairs(files)

    print("\n" + "=" * 70)
    print(f"AUTO-MATCH  (> {AUTO_MATCH_THRESHOLD:.0%})  — likely duplicates: {len(auto_match)}")
    print("=" * 70)
    for a, b, s in sorted(auto_match, key=lambda r: -r[2]):
        print(f"  [{s:.2%}]  {a}  <->  {b}")

    print("\n" + "=" * 70)
    print(f"MANUAL REVIEW ({AUTO_REJECT_THRESHOLD:.0%}–{AUTO_MATCH_THRESHOLD:.0%}): {len(manual_review)}")
    print("=" * 70)
    for a, b, s in sorted(manual_review, key=lambda r: -r[2]):
        print(f"  [{s:.2%}]  {a}  <->  {b}")

    print("\n" + "=" * 70)
    print(f"AUTO-REJECT (< {AUTO_REJECT_THRESHOLD:.0%}) — not shown individually: {len(auto_reject)} pairs")
    print("=" * 70)

    write_csv(auto_match, manual_review, auto_reject)
    print(f"\n[info] Full report (all tiers, all pairs) written to {OUTPUT_CSV}")


if __name__ == "__main__":
    main()