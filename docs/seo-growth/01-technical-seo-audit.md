# Technical SEO Audit

## Result

The repository builds successfully with Hugo 0.163.3 Extended. The expanded
local audit reports 0 errors after the Phase 1 fixes.

## Findings and disposition

| Priority | Finding | Evidence | Disposition |
| --- | --- | --- | --- |
| P0 | Product rich-result errors | Search Console URL Inspection flagged missing `offers`, `review` or `aggregateRating` on service/material pages | Removed unjustified Product entities from service pages; Service and WebPage entities remain |
| P0 | Broken legacy blog route | 43 rendered links targeted `/carbon-fiber-manufacturing-blog/`, which returned HTTP 404 | Replaced internal links with `/blog/` and added a Hugo alias for legacy external links |
| P0 | Schema checker missed all schemas | Minified output used unquoted `type=application/ld+json`; the old regex reported 0 types | Replaced regex extraction with an HTML parser |
| P1 | Legacy indexed URLs return 404 | `/sitemap_index.xml`, `/page-sitemap.xml` and older article URLs returned 404 | Added aliases for the two confirmed old article/content paths found in inspections; stale Search Console sitemaps need review in the UI |
| P1 | Duplicate indexable pagination | Stale pagination routes duplicated the homepage at `/page/2/` | Increased pager size above the current corpus and noindexed future pagination pages |
| P1 | Pagination canonical mismatch | A taxonomy page 2 canonical pointed to its parent | Canonicals now follow paginator page URL |
| P1 | Taxonomy index bloat | Tag and category pages were indexable with generic duplicated descriptions | Taxonomy and term pages are now `noindex, follow` and excluded from the generated sitemap |
| P1 | Thank-you pages indexable in sitemap | Confirmation pages inherit default metadata and were listed in the sitemap | `noindex` retained; sitemap template excludes noindex pages |
| P1 | Content images lacked dimensions | Markdown images had no width/height, risking layout shift | Added dimensions from intrinsic WebP metadata and a render hook |
| P1 | Mobile page-level horizontal overflow | A 319px browser viewport produced 498px page width from wide tables, long German headings and header controls | Tables now scroll inside their column; heading wrapping and compact mobile navigation reduce page width below the viewport |
| P2 | Page-specific hero dimensions inaccurate | Every hero declared 1920x1080 although assets use several aspect ratios | Hero dimensions now come from `data/image_dimensions.toml` |
| P2 | Social metadata incomplete | No image alt, locale alternates, or fallback Twitter description | Added complete Open Graph/Twitter metadata and locale alternates |
| P2 | Non-article pages used Article schema | Quote, confirmation and list pages were described as articles | Added explicit WebPage schema and limited Article schema to blog posts |
| P2 | Organization references were page-local orphans | Service pages referenced an Organization entity not emitted on the page | Organization JSON-LD is now present once on every page |
| P2 | Footer duplicated rights text | Rendered “All rights reserved.. All rights reserved.” | Removed the duplicated strings |

## Current crawl and indexing controls

- Canonical links are self-referencing except pagination, where the canonical
  follows the pager URL.
- Existing languages emit `hreflang` and `x-default`.
- Taxonomy/term and submission-confirmation pages are excluded from the new
  sitemap.
- `robots.txt` remains deliberately simple and allows crawling.
- No existing image assets were deleted.

## Performance evidence

- CSS output: one 15,184-byte minified stylesheet.
- Static images: 28 WebP files, 3.42 MiB total.
- Largest static images: 322 KB, 304 KB and 276 KB.
- PageSpeed Insights API returned 429; no Lighthouse performance score is
  claimed.
- The next performance task is deployed Core Web Vitals/field-data review once
  a PageSpeed or CrUX source is available.

## Data and verification gaps

- GSC URL Inspection states are cached Google-index views, not live rendering.
- Google rich-result status will only update after the branch is deployed and
  Google recrawls.
- Legacy Search Console sitemap submissions could not be listed with the
  available GSC Wizard connection because `list_sitemaps` returned
  `INVALID_ARGUMENT`.
- DNS, hosting, CDN and repository security settings were not changed.
