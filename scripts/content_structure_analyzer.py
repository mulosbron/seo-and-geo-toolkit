#!/usr/bin/env python3
"""Describe basic structure in a local text or Markdown file; no SEO score."""

import argparse
import json
import re
from pathlib import Path


def analyze(text: str, topics: list[str]) -> dict:
    words = re.findall(r"\b[\w'-]+\b", text, flags=re.UNICODE)
    headings = [line.strip() for line in text.splitlines() if re.match(r"^#{1,6}\s+", line.strip())]
    paragraphs = [part.strip() for part in re.split(r"\n\s*\n", text) if part.strip()]
    topic_mentions = {
        topic: len(re.findall(re.escape(topic), text, flags=re.I))
        for topic in topics
    }
    return {
        "word_count_approximate": len(words),
        "heading_count": len(headings),
        "headings": headings,
        "paragraph_count": len(paragraphs),
        "markdown_link_count": len(re.findall(r"\[[^\]]+\]\([^)]*\)", text)),
        "markdown_image_count": len(re.findall(r"!\[[^]]*\]\([^)]*\)", text)),
        "list_item_count": len(re.findall(r"^\s*(?:[-*+]\s+|\d+\.\s+)", text, flags=re.M)),
        "topic_occurrence_counts_not_density": topic_mentions,
        "notice": "Counts are simple text observations. They do not measure helpfulness, search demand, or ranking potential.",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Inspect local text structure without calculating an SEO score.")
    parser.add_argument("input_file", type=Path)
    parser.add_argument("topics", nargs="*", help="Optional phrases; report literal occurrence counts only.")
    args = parser.parse_args()
    text = args.input_file.read_text(encoding="utf-8", errors="replace")
    result = {"file": str(args.input_file), **analyze(text, args.topics)}
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
