# JSON-LD Examples

These examples are illustrative and may need fields or types changed. Schema.org validity does not guarantee a search feature or ranking benefit. Check the current Google Search feature documentation for supported types, eligibility, and policies before recommending markup.

Render structured data so it accurately describes the visible page. Use absolute URLs and real values; remove placeholders before publication. Validate syntax and test with the current relevant validator. Do not mark up fabricated ratings, hidden content, or information that users cannot see.

## Organization

```json
{
  "@context": "https://schema.org",
  "@type": "Organization",
  "name": "Example Organization",
  "url": "https://www.example.com/",
  "logo": "https://www.example.com/logo.png"
}
```

## Article

```json
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Example article headline",
  "url": "https://www.example.com/articles/example",
  "datePublished": "2026-01-15",
  "dateModified": "2026-03-20",
  "author": {
    "@type": "Person",
    "name": "Author Name",
    "url": "https://www.example.com/authors/author-name"
  },
  "publisher": {
    "@type": "Organization",
    "name": "Example Organization"
  }
}
```

## BreadcrumbList

```json
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    { "@type": "ListItem", "position": 1, "name": "Home", "item": "https://www.example.com/" },
    { "@type": "ListItem", "position": 2, "name": "Guides", "item": "https://www.example.com/guides" },
    { "@type": "ListItem", "position": 3, "name": "Example guide" }
  ]
}
```

## Safe JSON serialization in React

Prefer the framework's supported metadata/JSON-LD pattern. If embedding serialized JSON in a script element, escape `<` (for example as `\\u003c`) and test the generated HTML to prevent markup/script injection.
