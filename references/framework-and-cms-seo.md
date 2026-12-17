# Framework and CMS SEO Checks

Framework APIs evolve. Check the current Next.js or WordPress documentation and the project's installed version before making code changes.

## Next.js

- Inspect the final rendered HTML, not only source components. Confirm title, description, robots, canonical, Open Graph, and primary content are present in the response expected by the target page.
- Review App Router `metadata` and `generateMetadata` behavior and ensure client-only components are not expected to supply server metadata.
- Check root-layout robots settings carefully; an inherited `noindex` can affect more routes than intended. Verify environment-specific settings do not leak from preview to production.
- Check canonical URLs are absolute and consistent with the site's host and trailing-slash policy.
- Inspect sitemap and robots routes using the APIs supported by the project's Next.js version. Verify returned URL sets, HTTP status, and content type.
- For dynamic routes, inspect the production build/rendering strategy and ensure critical content and metadata are not unintentionally client-only.
- Review redirects as a map; avoid chains and preserve relevant destinations during slug or domain changes.

## WordPress and CMS migrations

- Inventory source routes, title/description, canonical/robots, social metadata, headings, image alternatives, structured data, internal links, and redirects before migration.
- Preserve the site's intended design and semantics without treating exact DOM/class preservation as more important than accessibility or maintainability.
- Ensure the active theme calls required WordPress head/footer hooks and template functions so plugins and core metadata can render. Verify the actual response after theme activation.
- Replace static content/assets with appropriate CMS fields and theme asset URLs; avoid introducing duplicated or empty metadata fields.
- Test templates for posts, pages, taxonomies, and any custom content types. Check canonical/robots behavior, navigation, mobile layout, and redirect coverage after migration.

## Verification

Use the project's build and test commands, inspect HTTP responses and rendered HTML, and compare representative pages before/after. Do not report a migration as SEO-preserving based only on source-level similarity.
