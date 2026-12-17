#!/usr/bin/env python3
"""Report basic content-structure observations from local web page source.

The checks do not estimate AI citation likelihood, ranking, or eligibility.
"""

import argparse
import json
import re
import sys
from pathlib import Path

SKIP_DIRS = {
    ".git", ".next", ".venv", "venv", "node_modules", "dist", "build",
    "coverage", "__pycache__", "tests", "test", "__tests__", "spec",
}
PAGE_DIRS = {"pages", "app", "routes", "views", "screens"}
PAGE_NAMES = {"page", "index", "home", "about", "contact", "blog", "post", "article", "product", "landing"}
EXTENSIONS = {".html", ".htm", ".jsx", ".tsx"}
MAX_FILES = 100


def is_likely_page(path: Path, root: Path) -> bool:
    relative_parts = {part.lower() for part in path.relative_to(root).parts[:-1]}
    if path.suffix.lower() in {".html", ".htm"} or relative_parts & PAGE_DIRS:
        return True
    return any(name in path.stem.lower() for name in PAGE_NAMES)


def find_pages(root: Path) -> list[Path]:
    pages = []
    for path in root.rglob("*"):
        if not path.is_file() or path.suffix.lower() not in EXTENSIONS:
            continue
        if {part.lower() for part in path.relative_to(root).parts} & SKIP_DIRS:
            continue
        if is_likely_page(path, root):
            pages.append(path)
        if len(pages) >= MAX_FILES:
            break
    return pages


def inspect_page(path: Path, root: Path) -> dict:
    text = path.read_text(encoding="utf-8", errors="replace")
    visible_source = re.sub(r"<(script|style)\b[^>]*>.*?</\1\s*>", " ", text, flags=re.I | re.S)
    visible_source = re.sub(r"<[^>]+>", " ", visible_source)
    visible_source = re.sub(r"\s+", " ", visible_source).strip()
    jsonld_blocks = re.findall(
        r"<script\b[^>]*type\s*=\s*['\"]application/ld\+json['\"][^>]*>(.*?)</script\s*>",
        text,
        flags=re.I | re.S,
    )
    jsonld_valid = 0
    jsonld_unparsed = 0
    for block in jsonld_blocks:
        try:
            json.loads(block.strip())
            jsonld_valid += 1
        except (json.JSONDecodeError, TypeError):
            jsonld_unparsed += 1

    return {
        "file": path.relative_to(root).as_posix(),
        "title_tags": len(re.findall(r"<title\b", text, re.I)),
        "description_tags": len(re.findall(r"<meta\b[^>]*\bname\s*=\s*['\"]description['\"]", text, re.I)),
        "h1_elements": len(re.findall(r"<h1\b", text, re.I)),
        "heading_elements": len(re.findall(r"<h[1-6]\b", text, re.I)),
        "paragraph_elements": len(re.findall(r"<p\b", text, re.I)),
        "list_elements": len(re.findall(r"<(ul|ol)\b", text, re.I)),
        "table_elements": len(re.findall(r"<table\b", text, re.I)),
        "author_or_byline_markers": bool(re.search(r"author|byline|rel\s*=\s*['\"]author['\"]", text, re.I)),
        "date_markers": bool(re.search(r"datePublished|dateModified|datetime\s*=|article:published_time", text, re.I)),
        "jsonld_blocks": len(jsonld_blocks),
        "jsonld_blocks_parsed_as_json": jsonld_valid,
        "jsonld_blocks_not_parsed_as_json": jsonld_unparsed,
        "text_visible_in_source_characters": len(visible_source),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Report content-structure observations from local web page source.")
    parser.add_argument("project_path", nargs="?", default=".", type=Path)
    args = parser.parse_args()
    root = args.project_path.resolve()
    if not root.is_dir():
        parser.error(f"not a directory: {root}")

    results = []
    for path in find_pages(root):
        try:
            results.append(inspect_page(path, root))
        except OSError as error:
            results.append({"file": path.relative_to(root).as_posix(), "error": str(error)})
    output = {
        "tool": "geo_checker",
        "project": str(root),
        "files_checked": len(results),
        "file_limit": MAX_FILES,
        "limit_reached": len(results) >= MAX_FILES,
        "observations": results,
        "notice": "These source-level observations are not requirements, a GEO score, or a prediction of visibility/citations in any search or answer engine.",
    }
    print(json.dumps(output, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
