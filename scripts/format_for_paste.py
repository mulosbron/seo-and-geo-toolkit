#!/usr/bin/env python3
"""
SEO & Clean-Paste Formatter.
Formats Markdown/text articles into 1-sentence-per-line readability, checks whether the
primary keyword is front-loaded in the first body sentence, and strips messy spacing.
"""

import argparse
import re
from pathlib import Path


def format_one_sentence_per_line(text: str) -> str:
    out_lines = []
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#") or stripped.startswith("- ") or stripped.startswith("* ") or re.match(r"^\d+\.\s", stripped):
            out_lines.append(line)
            continue
        sentences = re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\"'“])", stripped)
        out_lines.append("\n\n".join(sentences))
    return re.sub(r"\n{3,}", "\n\n", "\n".join(out_lines)).strip() + "\n"


def main():
    p = argparse.ArgumentParser(description="Format text to 1-sentence-per-line and verify SEO keyword front-loading.")
    p.add_argument("input_file", type=Path, help="Input .md or .txt file")
    p.add_argument("--keyword", default="", help="Primary SEO keyword to check in 1st sentence")
    p.add_argument("-o", "--output", type=Path, default=None, help="Output file (defaults to <stem>_formatted<ext>)")
    args = p.parse_args()

    raw = args.input_file.read_text(encoding="utf-8")
    formatted = format_one_sentence_per_line(raw)
    out_path = args.output or args.input_file.with_name(f"{args.input_file.stem}_formatted{args.input_file.suffix}")
    out_path.write_text(formatted, encoding="utf-8")

    words = len(formatted.split())
    first_body = next((l.strip() for l in formatted.splitlines() if l.strip() and not l.strip().startswith("#")), "")
    kw_ok = bool(args.keyword and args.keyword.lower() in first_body.lower())

    print(f"Formatted -> {out_path} ({words} words)")
    if args.keyword:
        print(f"Keyword '{args.keyword}' front-loaded in 1st sentence: {'PASS' if kw_ok else 'MISSING'}")


if __name__ == "__main__":
    main()
