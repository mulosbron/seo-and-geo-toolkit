# Site Map Diagram Templates

Use Mermaid diagrams to communicate proposed page relationships. Replace example labels with verified pages and distinguish current, proposed, redirected, and retired URLs in the accompanying notes.

## Basic hierarchy

```mermaid
graph TD
    HOME[Homepage] --> PRODUCT[Product]
    HOME --> RESOURCES[Resources]
    HOME --> ABOUT[About]
    PRODUCT --> FEATURE[Feature page]
    RESOURCES --> GUIDE[Guide]
    RESOURCES --> ARTICLE[Article]
```

## Hub and related pages

```mermaid
graph TD
    HUB[Topic hub] --> GUIDE1[Guide: task one]
    HUB --> GUIDE2[Guide: task two]
    HUB --> GUIDE3[Guide: task three]
    GUIDE1 -. related .-> GUIDE2
    GUIDE2 -. related .-> GUIDE3
```

## Migration map

```mermaid
graph LR
    OLD[Old URL] -->|301 redirect| NEW[Replacement URL]
    OLD2[Retired URL] -->|410 or relevant alternative| END[No equivalent]
```

Diagrams show relationships, not crawl depth guarantees or ranking weights. Validate the final URL set, response codes, and links against the live site.
