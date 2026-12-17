#!/usr/bin/env python3
"""
Summarize supplied YouTube title/view data and generate a channel-informed title guide.
Input CSV columns: title, views
View-count patterns are descriptive; they do not establish causation or predict performance.
"""

import argparse
import csv
import math
import re
from pathlib import Path


def analyze_patterns(titles):
    avg_len = round(sum(len(t) for t in titles) / max(1, len(titles)), 1)
    has_num = sum(1 for t in titles if re.search(r"\d", t))
    has_brackets = sum(1 for t in titles if re.search(r"[\(\[\|:]", t))
    return {
        "avg_chars": avg_len,
        "pct_with_numbers": round(100 * has_num / max(1, len(titles)), 1),
        "pct_with_separators": round(100 * has_brackets / max(1, len(titles)), 1),
    }


def main():
    p = argparse.ArgumentParser(description="Summarize YouTube title patterns from CSV data.")
    p.add_argument("csv_file", type=Path, help="CSV with 'title' and 'views' columns")
    p.add_argument("-o", "--output", type=Path, help="Output Markdown path (default: beside the CSV input)")
    args = p.parse_args()

    rows = []
    with open(args.csv_file, encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            title = (r.get("title") or r.get("Title") or "").strip()
            views_s = (r.get("views") or r.get("Views") or "0").replace(",", "").strip()
            if title:
                rows.append({"title": title, "views": int(float(views_s or 0))})

    if not rows:
        raise SystemExit("No valid title rows found in CSV.")

    rows.sort(key=lambda x: x["views"], reverse=True)
    top_n = max(1, math.ceil(len(rows) * 0.10))
    top_sample = rows[:top_n]
    remaining_sample = rows[top_n:]
    top_stats = analyze_patterns([r["title"] for r in top_sample])

    out = [
        "---",
        "name: youtube-titles-personalized",
        "description: Summarizes title patterns in supplied channel data; observed view counts are not causal or predictive.",
        "---",
        "",
        "# Channel-Informed YouTube Title Guide",
        "",
        f"## Higher-View Reference Sample (Top {top_n} of {len(rows)} by supplied view count)",
        f"- Average character length: **{top_stats['avg_chars']} chars**",
        f"- Titles containing numbers: **{top_stats['pct_with_numbers']}%**",
        f"- Titles using brackets/colons/pipes: **{top_stats['pct_with_separators']}%**",
        "",
        "## Top-Decile Title Examples (Descriptive, Not Predictive)",
    ]
    for r in top_sample:
        out.append(f"- **[{r['views']:,} views]** {r['title']}")

    out += ["", "## Remaining Titles in This Sample (Not Labeled as Failures)"]
    for r in remaining_sample[:25]:
        out.append(f"- [{r['views']:,} views] {r['title']}")

    out += [
        "",
        "## Instructions When Invoked",
        "1. Research the requested topic on the web if it is a new tool or release.",
        "2. Generate 10 title ideas informed by the observed patterns; treat them as hypotheses, not performance predictions.",
        "3. List 3 topic-specific risks or weak angles and explain the reasoning.",
        "4. Suggest 3 relevant adjacent video ideas without claiming they will perform well.",
        "",
    ]

    output_path = args.output or args.csv_file.with_name(f"{args.csv_file.stem}-title-analysis.md")
    output_path.write_text("\n".join(out), encoding="utf-8")
    print(f"Generated title guide from {len(rows)} videos -> {output_path}")


if __name__ == "__main__":
    main()
