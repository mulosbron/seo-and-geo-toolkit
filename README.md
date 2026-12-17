# SEO and GEO Toolkit

A modular, **six-agent toolkit** for evidence-based search visibility across technical SEO, content, generative search, site architecture, local search, and platform discovery.

The toolkit routes each request to a focused specialist rather than loading every guide at once. It avoids unsupported ranking promises, fabricated metrics, and stale one-size-fits-all rules. All user-facing documentation is in English.

## Repository structure

```text
seo-and-geo-toolkit/
├── SKILL.md
├── README.md
├── agents/       Six specialist Markdown prompts
├── references/   Flat reusable guides and templates
├── scripts/      Flat Python utilities
└── tools/        Flat sample data, templates, and local content studio
```

There are no nested subdirectories under `agents/`, `references/`, `scripts/`, or `tools/`.

## Agent map

| Agent | Focus | Key references and local files |
|---|---|---|
| `agents/technical-seo-audit.md` | Evidence-led technical/site audits, indexation, metadata, schema, rendering, performance | Technical references and `scripts/seo_checker.py`, `scripts/geo_checker.py` |
| `agents/content-strategy-and-writing.md` | Search-informed research, content planning/writing/refresh, comparisons, free-tool planning | Content references and local editorial scripts |
| `agents/generative-search-visibility.md` | Google AI features, answer engines, citation visibility, GEO/AEO claims | `references/official-search-documentation.md`, `scripts/geo_checker.py` |
| `agents/site-architecture-and-programmatic-seo.md` | Hierarchy, internal links, international targeting, programmatic pages, schema placement | Site-architecture references and `references/programmatic-page-review.md` |
| `agents/platform-search-optimization.md` | App stores, YouTube, Next.js, WordPress | Platform references, ASO tools, and `scripts/youtube_title_analyzer.py` |
| `agents/local-seo-and-incident-response.md` | Local/regulated-service SEO and unexplained traffic changes | `references/local-search-and-regulated-services.md`, `references/programmatic-page-review.md` |

Start at [`SKILL.md`](SKILL.md) for routing, shared constraints, and the default workflow. Each agent front matter lists its relevant references, scripts, and tools.

## References

All files are flat under `references/`:

- `official-search-documentation.md` — authoritative starting points and a freshness-check process for changing rules.
- `web-performance-and-image-seo.md` and `framework-and-cms-seo.md` — technical, image, Next.js, and WordPress migration checks.
- `youtube-and-video-discovery.md` — platform-specific discovery work that must be rechecked against current policies.
- `international-search.md` — localized URL mapping and hreflang review.
- `programmatic-page-review.md` — quality review for template-driven page sets; not a search-engine threshold.
- `search-led-free-tools.md` — product-adjacent free tool planning without traffic guarantees.
- `local-search-and-regulated-services.md` — local presence and regulated-claim checklist.
- `aso-workflow.md` — app-store listing workflow and script limitations.
- `brand-voice-guide.md`, `content-frameworks.md`, and `headless-cms-guide.md` — search-focused editorial and publishing aids.
- `jsonld-templates.md` — illustrative structured-data examples; verify current eligibility before use.
- `navigation-patterns.md`, `site-hierarchy-templates.md`, `site-map-diagrams.md` — adaptable site-planning examples, not ranking formulas.

## Scripts

Requires Python 3.9+; local scripts use the Python standard library. Run from the repository root. Outputs are heuristic observations unless stated otherwise.

| Script | Purpose / invocation |
|---|---|
| `seo_checker.py` | Inspect likely HTML/JSX/TSX pages for literal metadata and markup signals: `python scripts/seo_checker.py ./site` |
| `geo_checker.py` | Report basic page-structure observations; does not score or predict AI citations: `python scripts/geo_checker.py ./site` |
| `content_structure_analyzer.py` | Report text structure and optional phrase counts: `python scripts/content_structure_analyzer.py draft.md "primary topic"` |
| `brand_voice_analyzer.py` | Lightweight language-pattern analysis: `python scripts/brand_voice_analyzer.py draft.md text`. Its readability estimate is English-oriented and not suitable for every language. |
| `format_for_paste.py` | Format text into one sentence per line: `python scripts/format_for_paste.py draft.md` |
| `youtube_title_analyzer.py` | Summarize title patterns from CSV columns `title` and `views`; writes `<csv-name>-title-analysis.md` beside the input unless `-o` is supplied: `python scripts/youtube_title_analyzer.py titles.csv` |
| `aso_keyword_analyzer.py`, `aso_metadata_optimizer.py`, `aso_competitor_analyzer.py`, `aso_scorer.py`, `aso_experiment_planner.py`, `aso_localization_helper.py`, `aso_review_analyzer.py`, `aso_launch_checklist.py` | Local ASO planning helpers. They do not retrieve live store metrics; scores/thresholds are heuristic and must be reviewed against current platform evidence. The experiment planner is not an agent-routing mode. |

## Tools and sample data

- `tools/aso-sample-input.json` and `tools/aso-expected-output.json` demonstrate input/output shape; they are not verified benchmarks.
- `tools/seo-editorial-calendar-template.md` is an editable search-focused content planning aid.
- `tools/content-studio.html` is a standalone local HTML utility. Review its generated copy before publishing.

## Requirements and limitations

- Python 3.9+ for the Python scripts; no external package installation is expected for the bundled scripts.
- Static scans cannot confirm rendered behavior, indexation, rankings, or citations. Verify with raw responses, browser/rendering tests, Search Console, analytics, and current platform documentation.
- DataForSEO access is available only when an authorized MCP integration is present; calls may incur charges.
- Check [`references/official-search-documentation.md`](references/official-search-documentation.md) before presenting time-sensitive rules as current.
