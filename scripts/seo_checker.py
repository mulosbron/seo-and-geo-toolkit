#!/usr/bin/env python3
"""Heuristic scan of likely public HTML, JSX, and TSX page files.

This local utility reports markup observations for human review. It is not a
crawler, renderer, Search Console replacement, or ranking-factor evaluator.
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
    if path.suffix.lower() in {".html", ".htm"}:
        return True
    if relative_parts & PAGE_DIRS:
        return True
    stem = path.stem.lower()
    return any(name in stem for name in PAGE_NAMES)


def find_pages(root: Path) -> list[Path]:
    pages = []
    for path in root.rglob("*"):
        if not path.is_file() or path.suffix.lower() not in EXTENSIONS:
            continue
        relative_parts = {part.lower() for part in path.relative_to(root).parts}
        if relative_parts & SKIP_DIRS:
            continue
        if is_likely_page(path, root):
            pages.append(path)
        if len(pages) >= MAX_FILES:
            break
    return pages


def inspect_page(path: Path, root: Path) -> dict:
    text = path.read_text(encoding="utf-8", errors="replace")
    issues = []
    title_count = len(re.findall(r"<title\b", text, re.I))
    description_count = len(re.findall(r"<meta\b[^>]*\bname\s*=\s*['\"]description['\"]", text, re.I))
    canonical_count = len(re.findall(r"<link\b[^>]*\brel\s*=\s*['\"]canonical['\"]", text, re.I))
    h1_count = len(re.findall(r"<h1\b", text, re.I))

    if title_count == 0:
        issues.append("No literal <title> tag found; verify framework-generated metadata in rendered HTML.")
    elif title_count > 1:
        issues.append(f"Found {title_count} literal <title> tags; inspect the rendered document for duplicates.")
    if description_count > 1:
        issues.append(f"Found {description_count} literal description tags; inspect the rendered document for duplicates.")
    if canonical_count > 1:
        issues.append(f"Found {canonical_count} literal canonical tags; inspect the rendered document for duplicates.")
    if h1_count > 1:
        issues.append(f"Found {h1_count} literal H1 elements; review the page outline in rendered output.")

    missing_alt = 0
    for image in re.findall(r"<img\b[^>]*>", text, re.I):
        if not re.search(r"\balt\s*=", image, re.I):
            missing_alt += 1
    if missing_alt:
        issues.append(f"{missing_alt} image element(s) have no alt attribute; determine whether each needs descriptive or empty alt text.")

    return {
        "file": path.relative_to(root).as_posix(),
        "title_tags": title_count,
        "description_tags": description_count,
        "canonical_tags": canonical_count,
        "h1_elements": h1_count,
        "images_missing_alt_attribute": missing_alt,
        "review_notes": issues,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Heuristically inspect local HTML/JSX/TSX page files.")
    parser.add_argument("project_path", nargs="?", default=".", type=Path)
    args = parser.parse_args()
    root = args.project_path.resolve()
    if not root.is_dir():
        parser.error(f"not a directory: {root}")

    pages = find_pages(root)
    results = []
    for path in pages:
        try:
            results.append(inspect_page(path, root))
        except OSError as error:
            results.append({"file": path.relative_to(root).as_posix(), "error": str(error)})

    output = {
        "tool": "seo_checker",
        "project": str(root),
        "files_checked": len(results),
        "file_limit": MAX_FILES,
        "limit_reached": len(results) >= MAX_FILES,
        "results": results,
        "notice": "Static heuristic only. Verify findings in rendered pages and first-party search data; this tool does not determine ranking or indexation.",
    }
    print(json.dumps(output, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
