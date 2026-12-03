#!/usr/bin/env python3
"""Split a Markdown document into linked, topic-sized Markdown files.

First run:
  python scripts/markdown_splitter.py --source data_warehouse.md --output docs/data_warehouse

The source file becomes a generated index. The original Markdown is preserved as
<output>/_source.md and is the canonical input on subsequent runs. Edit that
file (or the generated topic files) rather than editing the generated index.

No third-party packages are required.
"""
from __future__ import annotations


import argparse
import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Iterable


INDEX_MARKER = "<!-- markdown-splitter:index -->"
MANIFEST_NAME = "_manifest.json"
SOURCE_COPY_NAME = "_source.md"

HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*#*\s*$")
FENCE_RE = re.compile(r"^\s*(```|~~~)")



def slugify(value: str) -> str:
    value = value.lower().strip()
    value = re.sub(r"[`*_~]", "", value)
    value = re.sub(r"[^a-z0-9]+", "_", value)
    return value.strip("_") or "topic"


def sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def word_count(text: str) -> int:
    return len(re.findall(r"\b[\w'-]+\b", text))


def safe_relative(path: Path, base: Path) -> str:
    return Path(path).relative_to(base).as_posix()


def parse_sections(markdown: str) -> tuple[str, list[dict]]:
    """Split at H2 headings, respecting fenced code blocks.


    H1 is retained as document title/intro. Content before the first H2 is
    returned as preamble. Each H2 section stays intact, including its H3/H4s,
    code blocks, tables, lists and paragraphs.
    """
    lines = markdown.splitlines()
    preamble: list[str] = []
    sections: list[dict] = []
    current: dict | None = None
    fence_char: str | None = None
    fence_len = 0


    for line in lines:
        fence_match = FENCE_RE.match(line)
        if fence_match:
            fence = fence_match.group(1)
            if fence_char is None:
                fence_char = fence[0]
                fence_len = len(fence)
            elif fence[0] == fence_char and len(fence) >= fence_len:
                fence_char = None
                fence_len = 0
            (current["lines"] if current else preamble).append(line)
            continue


        heading_match = HEADING_RE.match(line) if fence_char is None else None
        if heading_match and len(heading_match.group(1)) == 2:
            if current:
                sections.append(current)
            current = {
                "heading": heading_match.group(2).strip(),
                "lines": [line],
            }
        else:
            (current["lines"] if current else preamble).append(line)


    if current:
        sections.append(current)

    return "\n".join(preamble).strip(), sections



def category_for(heading: str, body: str) -> str:
    # Categorize from the heading, not the entire body. Body-based matching
    # causes unrelated sections to be classified as dimensions/facts merely
    # because they mention those concepts.
    text = heading.lower()
    if any(word in text for word in ("requirement", "business domain", "geography", "time horizon", "scale", "conversion logic", "product mix")):
        return "requirements"
    if re.search(r"\bdim(?:ension)?[_\s-]", text) or "dimension table" in text:
        return "dimensions"
    if re.search(r"\bfact[_\s-]", text) or any(word in text for word in ("billing", "enquiries", "production", "delivery challan", "gst invoice")):
        return "facts"
    if any(word in text for word in ("hidden trend", "analytical", "rural", "metro", "season", "dealer performance", "funnel physics", "data quality")):
        return "analytical_patterns"
    if any(word in text for word in ("warehouse structure", "warehouse overview", "architecture