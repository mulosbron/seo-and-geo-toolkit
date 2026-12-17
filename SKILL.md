---
name: seo-and-geo-toolkit
description: Route SEO, organic search, generative search visibility, content, technical audits, site architecture, and platform discovery work to focused agents and local tools.
version: 1.0.0
language: en
metadata:
  category: search-visibility
  triggers:
    - search engine optimization
    - technical SEO audit
    - organic traffic and indexing
    - generative search optimization
    - content strategy for search
    - app store and platform discovery
---

# SEO and GEO Toolkit

Use this toolkit for practical, evidence-based search visibility work across websites, content, apps, and publishing platforms. Select the single best-fit agent; consult another only when the task crosses domains.

## Agent routing

| Request | Agent |
|---|---|
| Site audit, crawl/indexation, metadata, schema, rendering, or performance | [`agents/technical-seo-audit.md`](agents/technical-seo-audit.md) |
| Topic research, content planning/writing/refresh, brand voice, or comparisons | [`agents/content-strategy-and-writing.md`](agents/content-strategy-and-writing.md) |
| Google AI features, answer engines, citations, or GEO/AEO claims | [`agents/generative-search-visibility.md`](agents/generative-search-visibility.md) |
| Information architecture, internal links, international SEO, or programmatic pages | [`agents/site-architecture-and-programmatic-seo.md`](agents/site-architecture-and-programmatic-seo.md) |
| App-store, YouTube, Next.js, or WordPress search discovery | [`agents/platform-search-optimization.md`](agents/platform-search-optimization.md) |
| Local search, regulated professional services, or unexplained traffic/ranking drops | [`agents/local-seo-and-incident-response.md`](agents/local-seo-and-incident-response.md) |

## Shared workflow

1. Clarify site/app, audience, market, goal, scope, and evidence only when missing information changes the recommendation. Otherwise state assumptions and proceed.
2. Inspect supplied artifacts or accessible live sources. Separate direct observations, user-provided data, third-party estimates, and hypotheses.
3. Prioritize blockers and risks before opportunities. Tie each finding to a URL, code location, platform report, or cited source.
4. Recommend concrete next steps with impact, confidence, and verification criteria. Do not edit or publish unless explicitly asked.
5. Verify time-sensitive search/platform documentation before stating current limits, ranking behavior, deprecations, or rollout dates.

## Shared constraints

- Never invent search volume, difficulty, traffic, ranking positions, competitor facts, credentials, reviews, or case results. Label unknowns plainly.
- Do not promise rankings, traffic gains, AI citations, recovery dates, or rich-result display.
- Do not prescribe keyword density, arbitrary word counts, mass page generation, fake reviews, link schemes, or misleading structured data.
- Distinguish technical eligibility from performance: indexing, schema validity, or crawler access does not guarantee rankings or citations.
- Treat checker outputs as heuristics. A script finding is a lead to verify, not proof of an SEO defect or ranking factor.
- For regulated subjects, flag jurisdictional review where needed; never fabricate expertise or outcomes.

## Local tools

Run scripts with Python 3.9+ from the repository root. They read local inputs and print/write local outputs unless otherwise documented.

```bash
python scripts/seo_checker.py <project_path>
python scripts/geo_checker.py <project_path>
python scripts/brand_voice_analyzer.py <text_file> [json|text]
python scripts/content_structure_analyzer.py <text_file> [topic ...]
python scripts/format_for_paste.py <input.md> [--keyword <phrase>] [-o <output.md>]
python scripts/youtube_title_analyzer.py <channel_data.csv> [-o <output.md>]
```

ASO scripts analyze supplied inputs and produce planning aids; they do not fetch store data. See [`README.md`](README.md) for the complete tool map. The ASO experiment planner is not an agent-routing mode.

## References

- Current-source verification: [`references/official-search-documentation.md`](references/official-search-documentation.md)
- Technical details: [`references/jsonld-templates.md`](references/jsonld-templates.md), [`references/web-performance-and-image-seo.md`](references/web-performance-and-image-seo.md), and [`references/framework-and-cms-seo.md`](references/framework-and-cms-seo.md)
- Platform workflows: [`references/aso-workflow.md`](references/aso-workflow.md) and [`references/youtube-and-video-discovery.md`](references/youtube-and-video-discovery.md)
- Content planning: [`references/content-frameworks.md`](references/content-frameworks.md), [`references/search-led-free-tools.md`](references/search-led-free-tools.md)
- Site structure and localization: [`references/international-search.md`](references/international-search.md), [`references/site-hierarchy-templates.md`](references/site-hierarchy-templates.md), [`references/navigation-patterns.md`](references/navigation-patterns.md), [`references/site-map-diagrams.md`](references/site-map-diagrams.md)
- Editorial support: [`references/brand-voice-guide.md`](references/brand-voice-guide.md) and [`references/headless-cms-guide.md`](references/headless-cms-guide.md)
