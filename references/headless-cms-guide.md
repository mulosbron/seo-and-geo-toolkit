# Headless CMS Planning Guide

Use this as an architecture checklist. Vendor features, pricing, API limits, and plan tiers change; verify them from current vendor documentation before making a product comparison.

## When a headless CMS may fit

- Several channels need to consume the same structured content.
- The team can build and operate a separate frontend and preview workflow.
- Editors benefit from reusable content models and controlled publishing.

A traditional CMS or hosted site builder may be simpler for a small site, limited engineering capacity, or a strong visual-editing requirement. Compare total maintenance, previewing, accessibility, localization, permissions, and operational cost—not only frontend flexibility.

## Content model principles

1. Model reusable content types and relationships around editorial needs.
2. Keep content separate from presentation; define clear ownership for SEO fields.
3. Avoid excessive nesting that makes content difficult to query and maintain.
4. Include author, locale, publication state, source, and review metadata where needed.
5. Design preview, permissions, scheduled publishing, and correction workflows before implementation.

## Page-level fields to consider

- Title and description for search/social previews.
- Slug and optional canonical override.
- Robots/indexation control for appropriate page types.
- Open Graph image and alt text.
- Structured data only where it accurately reflects visible content.
- Locale/translation relationships and material update timestamps.

Verify current framework and CMS behavior, render metadata into initial HTML where appropriate, and test published and preview responses separately.
