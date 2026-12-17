# International Search and Hreflang Review

Verify the current search-engine documentation before changing international targeting. This checklist applies only when equivalent localized or regional pages genuinely exist.

## Page and URL mapping

- Inventory the language/region version of each page and its canonical URL.
- Localize content and user experience for the intended audience; do not treat a translated keyword list as complete localization.
- Choose a consistent URL and language-selection strategy that users can understand. Avoid forcing redirects solely from IP or browser language when they prevent access to alternatives.

## Alternate-language annotations

- Use valid language/region tags with language first and region only when relevant.
- Each page should identify itself and its real equivalents; references should be reciprocal.
- Point to canonical URLs and keep protocol, host, and URL format consistent.
- Use `x-default` only when there is a meaningful fallback/selector page.
- Choose a supported implementation method (HTML, HTTP headers, or sitemap) based on the content type and site architecture; avoid conflicting sets that can drift.

## Verification

Inspect representative URL sets in both directions, check HTTP status and canonical targets, validate locale tags, and confirm sitemaps include only intended canonical/indexable URLs. Record missing translations rather than creating placeholder alternates.
