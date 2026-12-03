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
            print(f"[warn] Rate limited. Sleep