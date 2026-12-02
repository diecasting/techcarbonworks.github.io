# Phase 3 — Data-Driven SEO and GEO Growth

Status: **LOCAL SEO/GEO IMPLEMENTATION COMPLETE — PENDING HUMAN REVIEW**

Branch: `codex/seo-geo-data-driven-growth-20261202`

Production baseline: `91fb9fdc4bbcacf7eb1519df4bf93ee8f04ecfdb`

No merge, push, deployment, RFQ submission, email, analytics activation or
external account change was performed.

## 1. Data availability and validation

> Phase 3R update: the raw CSV was supplied after the original Phase 3
> implementation. The statements below record the evidence available during
> implementation. The reconciled raw-data findings are documented in
> [`../phase-3r/README.md`](../phase-3r/README.md).

### Received evidence

The task supplied an aggregate summary for an undated three-month Query + Page
export:

- 866 query-page records;
- 699 unique queries;
- 63 unique pages;
- 9,281 impressions;
- 4 clicks;
- reported impression-weighted CTR approximately 0.043%;
- reported impression-weighted average position approximately 32.45.

The reported CTR is consistent with `4 / 9,281 = 0.0431%`.

### Missing inputs

The expected raw file `docs/seo-input/gsc_query_page_3months.csv` was not
present. It was also absent from the repository root, the workspace root, the
downloads folder and the Codex attachment directory.

`techcarbonworks.com` was not present in the readable properties returned by
the connected Search Console integration. The live property, date range,
search type, filters and query-page row details therefore could not be
independently verified.

### What could not be validated

Without the raw CSV or property access, the following checks remain blocked:

- exact start and end dates;
- row-level duplicate detection;
- query-page aggregation behavior;
- numeric field formatting and precision;
- filtering by page, country, device or search type;
- query-page relationships behind the supplied totals;
- full classification of irrelevant, malformed or prompt-injection-like
  query strings;
- recomputation of average position;
- a complete relevant/commercial query inventory.

The supplied query examples are all topically relevant to carbon-fiber
manufacturing, but no claim is made that they represent the full query
universe.

### Four-click discrepancy

Previous project documentation records a different 28-day dataset with 47
clicks. The current summary reports 4 clicks over an undated three-month
window. These figures are not compatible for comparison because the date
ranges, filters, search type, property and export scope are not confirmed.

This discrepancy is unresolved. This phase did not combine the datasets or use
either period as a forecast.

## 2. Production baseline audit

### Inventory and indexability

- The English source inventory contains 25 page-content files, excluding
  localized duplicates and confirmation pages.
- The production sitemap index contains five language sitemaps.
- The five child sitemaps contain 74 localized URLs plus five sitemap-index
  entries.
- All seven audited priority URLs are present in the production sitemaps.
- `robots.txt` allows crawling with `User-agent: * / Allow: /` and references
  `https://techcarbonworks.com/sitemap.xml`.
- No AI-crawler-specific access restriction was found in `robots.txt`.
- Canonical and hreflang templates were reviewed and not changed.

### Metadata and headings

Across the 25 English source pages:

- all titles are within 30–60 characters;
- all meta descriptions are within 110–165 characters;
- no duplicate English titles were found;
- no duplicate English descriptions were found;
- no heading-level jumps were found in Markdown heading hierarchy.

### Internal linking

- No broken internal source links were found.
- All seven priority pages have multiple inbound links.
- `/quality-documentation/` is the only English page without an inbound source
  link; it is intentionally `noindex, follow` and is a controlled evidence
  draft, not an indexing opportunity.

### Structured data and images

- Service-catalog routes resolve to existing content pages.
- Front-matter schema references added in this phase resolve to existing URLs.
- Existing FAQ schema remains tied to visible FAQ question-and-answer content.
- No unsupported FAQ markup was added.
- No new images were added; changed pages retain their existing descriptive alt
  text.

### Performance and real-user data

No current CrUX or Search Console property data was available for
`techcarbonworks.com`. No performance or conversion improvement is claimed.

## 3. Opportunity map

| Target URL | Relevant queries / evidence | Intent | Identified problem | Change | Priority | Status | Verification |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `/blog/forged-carbon-fiber-guide/` | `forged carbon fiber`; `forged carbon`; `what is forged carbon fiber`; supplied top page: 3,086 impressions, 1 click, position 18.87 | Informational and material selection | High visibility but weak answer-first extraction and question-oriented headings | Added short definition, key practical facts, exact question headings, clearer title and Article schema relationships | P1 | Implemented with build gap | Source, link, metadata and browser-preview checks |
| `/custom-carbon-fiber-parts-manufacturer/` | `carbon fiber factory custom`; supplied page: 775 impressions, 0 clicks, position 25.96 | Commercial supplier selection | Strong manufacturing depth, but no concise checklist for distinguishing a factory from a broker | Clarified factory/build-to-print positioning and added evidence criteria with contextual links | P1 | Implemented with build gap | Source, link, metadata and browser-preview checks |
| `/carbon-fiber-prototyping-services/` | `carbon fiber prototyping`; supplied page: 572 impressions, 0 clicks, position 26.50 | Commercial prototype service | Long page lacked a compact statement of deliverables and decision fit | Added at-a-glance scope and revised section heading | P2 | Implemented with build gap | Source, link, metadata and browser-preview checks |
| `/carbon-fiber-manufacturing-services/` | `carbon fiber parts manufacturing`; related process and curing queries | Commercial manufacturing | Title emphasized autoclave services more than parts manufacturing | Aligned visible title, meta description, introductory copy and Service schema with carbon-fiber parts manufacturing | P1 | Implemented with build gap | TOML, source, metadata and browser-preview checks |
| `/carbon-fiber-surface-finishing-coating-service/` | `carbon fiber finish`; `carbon fiber coating solutions`; supplied page: 541 impressions, 0 clicks, position 31.06 | Commercial finishing service | Title omitted the high-intent phrase “surface finishing” and intent boundary with the guide was implicit | Expanded title, clarified service scope and linked selection guidance | P2 | Implemented with build gap | Source, metadata and browser-preview checks |
| `/blog/carbon-fiber-surface-finishes/` | `carbon fiber finish`; supplied page: 495 impressions, 0 clicks, position 30.06 | Informational finish selection | Useful long-form guide, but no concise recommendation or explicit commercial handoff near the introduction | Added quick answer and guide-versus-service intent boundary | P2 | Implemented with build gap | Source, link, metadata and browser-preview checks |
| `/blog/prepreg-vs-wet-layup/` | `prepreg vs wet layup`; supplied page: 257 impressions, 1 click, position 32.10 | Informational process selection | Deep comparison lacked an immediate concise answer | Added short answer and Article schema relationships | P3 | Implemented with build gap | Source, link, metadata and browser-preview checks |
| `/blog/carbon-fiber-vs-aluminum-parts/` | Material comparison and density intent; supplied page: 371 impressions, 2 clicks, position 33.28 | Informational material selection | Deep comparison lacked a concise use-case decision summary | Added short answer and Article schema relationships | P3 | Implemented with build gap | Source, link, metadata and browser-preview checks |
| `/blog/how-carbon-fiber-parts-are-made/` | Manufacturing-process intent; supplied page: 496 impressions, 0 clicks, position 45.55 | Informational manufacturing process | Detailed walkthrough lacked a compact process and quality-gate summary | Added in-brief process chain and Article schema relationships | P3 | Implemented with build gap | Source, link, metadata and browser-preview checks |
| `/carbon-fiber-shapes/` | `carbon fiber shapes`: 661 impressions, approximate position 41.72 | Commercial shape sourcing | Existing page already owns tubes, plates, profiles, manufacturing routes and RFQ intent | No new page or duplicate content added | Investigate later | Recommended but not implemented | Reassess with raw query-page CSV |
| Existing custom-parts and manufacturing pages | `carbon fiber factory custom`: 933 impressions, approximate position 71.47 | Broad commercial factory query | Evidence is insufficient to justify a third factory/manufacturing page; ranking is deep and may reflect weak query-page attribution | Keep the custom-parts page as commercial owner and manufacturing page as process owner | Investigate later | Recommended but not implemented | Needs raw query-page mapping |

## 4. New content decision

No new page was created.

The high-impression `carbon fiber shapes` query already has a dedicated
commercial hub with shape-selection guidance, manufacturing routes, examples
and RFQ pathways. The `carbon fiber factory custom` phrase overlaps the
existing custom-parts and manufacturing pages. Adding pages before inspecting
the raw query-page relationships would increase cannibalization and thin-content
risk.

The implementation therefore expands existing pages only.

## 5. Before and after metadata

### Titles

| URL | Before | After |
| --- | --- | --- |
| `/blog/forged-carbon-fiber-guide/` | `Forged Carbon Fiber: Strength, Uses & Process` | `Forged Carbon Fiber: What It Is, Strength & Uses` |
| `/carbon-fiber-manufacturing-services/` | `Carbon Fiber Manufacturing & Autoclave Services` | `Carbon Fiber Parts Manufacturing & OEM Services` |
| `/carbon-fiber-surface-finishing-coating-service/` | `Carbon Fiber Finishing & Coating Services` | `Carbon Fiber Surface Finishing & Coating Services` |

Other modified page titles were retained because they already matched observed
query intent within the target length.

### Descriptions

- `/blog/forged-carbon-fiber-guide/`
  - Before: `Learn how forged carbon fiber is made, where its strength and isotropy help, and when a woven or unidirectional laminate is the better choice.`
  - After: `Forged carbon fiber explained: chopped-fiber construction, marbled appearance, directional strength limits, applications and comparison with laminates.`
- `/custom-carbon-fiber-parts-manufacturer/`
  - Before: `Custom carbon fiber parts manufacturer in Huizhou since 2013: prepreg molding, CNC machining, ISO 9001 quality and full material traceability.`
  - After: `Custom carbon fiber parts manufacturer and build-to-print factory in Huizhou since 2013: prepreg molding, CNC machining, ISO 9001 quality and traceability.`
- `/carbon-fiber-manufacturing-services/`
  - Before: `Carbon fiber manufacturing services: prepreg molding, autoclave curing, CNC machining and mold making for OEM programs from prototype to production.`
  - After: `Carbon fiber parts manufacturing services: prepreg molding, autoclave curing, CNC machining and tooling for OEM programs from prototype to production.`

Other retained descriptions remain within 110–165 characters.

### Heading changes

- Forged guide:
  - `What forged carbon fiber is` → `What is forged carbon fiber?`
  - `Chopped tow molding and compression molding` → `How is forged carbon fiber made?`
  - `Isotropy versus woven laminates` → `Is forged carbon fiber isotropic?`
  - `Strength caveats` → `How strong is forged carbon fiber?`
  - `When forged carbon is the wrong choice` → `When should you avoid forged carbon fiber?`
- Manufacturing:
  - `About Our Carbon Fiber Manufacturing Services` → `About Our Carbon Fiber Parts Manufacturing Services`
- Prototyping:
  - `Carbon Fiber Prototyping Services` → `What Carbon Fiber Prototyping Services Include`
- Surface service:
  - `Carbon Fiber Surface Finishing Services` → `Carbon Fiber Surface Finishing at a Glance`

The remaining changes add concise answer paragraphs without introducing
unsupported tolerances, certifications, lead times, equipment, customer names
or performance claims.

## 6. GEO improvements

- Added concise answer-first paragraphs to the highest-impression educational
  pages.
- Added one compact “at a glance” explanation to each core commercial service.
- Made finish-selection and production-finishing intent boundaries explicit.
- Connected technical articles to relevant service and engineering entities in
  Article schema.
- Added explicit Service schema relationships for the affected commercial
  pages.
- Aligned the English manufacturing Service schema name and description with
  the visible page content.
- Preserved the existing Organization, WebSite, Breadcrumb, Service and
  Article rendering architecture.

No author credentials, AI citation status, external endorsement or unsupported
commercial evidence was added.

## 7. Verification

### Passed

- English source metadata:
  - all titles within 30–60 characters;
  - all descriptions within 110–165 characters;
  - no duplicate titles or descriptions.
- Internal Markdown links:
  - no broken internal targets;
  - 29 schema mention references resolve;
- all 14 service-catalog routes resolve.
- TOML parsing passed for `data/schema/services.toml`.
- Python validation scripts compile.
- `assets/js/analytics-events.js` passes `node --check`.
- Protected RFQ, confirmation-page, analytics and JavaScript files are
  unchanged.
- No secret patterns were found in the working diff.

### Browser preview

Because the local Hugo executable is blocked by Windows application-control
policy, a source-derived preview was assembled from the changed Markdown,
production CSS and marked Markdown rendering. It is not a Hugo build.

Nine changed pages were rendered at:

- 390 x 844 px;
- 1280 x 800 px.

All nine pages passed:

- no document-level horizontal overflow;
- no clipped or off-canvas headings, paragraphs, list items or tables;
- readable title, description and answer-first content;
- correct page title and H1 output.

Representative mobile and desktop screenshots were visually inspected for the
forged guide, custom-parts page, manufacturing page and surface-finishing
service.

### Verification gaps

- Hugo 0.163.3 could not be run locally. The executable at
  `../.tools/hugo/hugo.exe` is blocked by the host application-control policy.
- The repository’s generated-site SEO, schema, growth and release scripts
  therefore could not be run against a candidate `public/` build.
- Rendered canonical, hreflang, sitemap and JSON-LD output for the candidate is
  not available until an approved build environment renders this branch.
- The browser check used a source-derived visual harness, not the unavailable
  Hugo build.
- The raw GSC CSV and readable Search Console property remain unavailable, as
  documented above.

## 8. Recommended next actions

1. Place `gsc_query_page_3months.csv` at
   `docs/seo-input/gsc_query_page_3months.csv` and verify its date range,
   filters and search type.
2. Run the normal approved Hugo CI build for this isolated branch and rerun the
   repository SEO, schema, growth and release checks.
3. After human review and deployment, establish a fresh Search Console baseline
   before judging CTR or ranking changes.
4. Prioritize further work using the raw query-page CSV:
   forged-carbon definition and comparison intent first, custom factory and
   manufacturing intent second, finish-selection and process-selection intent
   third.
5. Do not create separate “carbon fiber factory” or “carbon fiber shapes”
   pages unless the raw query-page data shows an intent that the existing
   commercial pages cannot satisfy.
