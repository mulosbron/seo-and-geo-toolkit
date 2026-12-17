# Web Performance and Image SEO Review

Use this as an evidence checklist, not a fixed optimization recipe. Verify current metric definitions and thresholds against the linked official documentation and the target platform.

## Technical page signals

- Inspect the initial HTTP response and rendered page separately. Record status, redirect chain, canonical, robots directives, title/description, social metadata, and visible content.
- Ensure each public page's metadata is deliberate and not duplicated by competing framework/plugin layers. Use an absolute canonical only when the URL is the preferred version; do not pair a conflicting canonical with `noindex`.
- Use Open Graph/social-preview fields for pages intended to be shared. Image URL, dimensions, file type, accessibility text, and size must be checked against current destination-platform documentation.
- Ensure language/region alternates point to real, reciprocal equivalents and match canonical URLs. Do not generate hreflang tags for nonexistent translations.

## Image accessibility and performance

- Give informative images concise alt text that conveys relevant information; use empty alt for decorative images. Do not use alt text as a keyword field.
- Declare image dimensions or a stable aspect ratio where appropriate to reduce layout shifts.
- Do not lazy-load the current Largest Contentful Paint candidate. Use prioritization and preload behavior only after confirming it is appropriate for the page.
- Consider responsive sizing and modern formats based on browser support, visual quality, and actual transfer savings. Do not impose universal byte limits without examining dimensions, purpose, and delivery context.
- Static audits cannot see CSS backgrounds or runtime-created images. Inspect rendered output before reporting missing assets.

## Performance investigation

1. Separate field data from lab diagnostics and record device, page group, period, and percentile.
2. Identify the largest measured bottleneck before proposing changes.
3. Check image discovery/prioritization, render-blocking resources, font loading, long main-thread tasks, layout shifts, third-party scripts, and bundle/network costs.
4. Change one high-confidence cause at a time; verify with the same field/lab method and regression-check metadata and page behavior.
5. Treat security headers as a security/configuration concern; test them carefully because an incorrect CSP or COOP policy can break the site.

Reference: [Core Web Vitals documentation](https://web.dev/articles/vitals) and [official search documentation](official-search-documentation.md).
