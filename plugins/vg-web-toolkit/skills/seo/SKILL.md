---
name: seo
description: Improve technical SEO for web pages intended for search indexing. Use for crawlability, titles and descriptions, social metadata, canonicals, sitemaps, robots directives, structured data, or indexing diagnostics on those pages.
license: MIT
metadata:
  author: web-quality-skills
  version: "2.0"
---

# Technical SEO

1. Determine which pages should appear in search and their production URLs. Scope the review to those pages and the redirects, metadata, robots directives, and sitemaps that affect them. Use existing public or authorized evidence.
2. Inspect status codes, redirects, rendered HTML, canonical URLs, sitemap entries, `robots.txt`, and indexing directives. Ensure the signals agree. A crawl block can prevent a crawler from seeing a page-level `noindex`. Keep private content behind access controls.
3. Check page-specific titles, descriptions, headings, internal links, and Open Graph metadata. Validate structured data against visible content and applicable eligibility rules. On Next.js, use the installed version's Metadata API and metadata file conventions for the active router.
4. Use existing Lighthouse or Search Console data when relevant and authorized. Compare equivalent routes after changes. Distinguish verified markup and crawl signals from observed indexing. Report uncertainty where search-engine evidence is unavailable.

- [Crawlability, canonicals, and on-page examples](references/TECHNICAL-SEO.md)
- [Structured data examples](references/STRUCTURED-DATA.md)
- [Google Search Central](https://developers.google.com/search/docs/fundamentals/seo-starter-guide)
- [Next.js Metadata and Open Graph](https://nextjs.org/docs/app/getting-started/metadata-and-og-images)
