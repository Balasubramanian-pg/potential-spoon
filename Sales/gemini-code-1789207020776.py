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
         