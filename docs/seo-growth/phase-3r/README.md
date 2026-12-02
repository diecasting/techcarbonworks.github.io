# Phase 3R — CI Verification, Rendered Audit and GSC Reconciliation

Status: **PHASE 3R VALIDATION COMPLETE — PENDING HUMAN RELEASE REVIEW**

## Release identity

- Repository: `diecasting/techcarbonworks.github.io`
- Branch: `codex/seo-geo-data-driven-growth-20261202`
- Original candidate commit:
  `3bb1f5fd76908c89a8023a323070dad62de02d4d`
- Production baseline:
  `91fb9fdc4bbcacf7eb1519df4bf93ee8f04ecfdb`
- Validation PR:
  `https://github.com/diecasting/techcarbonworks.github.io/pull/6`
- Pull request state: open draft
- Merge/deploy authorization: none

## GitHub Actions validation

| Item | Result | Evidence |
| --- | --- | --- |
| Workflow | PASS | Existing `Hugo Build & Deploy` workflow |
| Event | PASS | `pull_request`, not push to `main` |
| Run | PASS | `46890817574` |
| Build job | PASS | `143494108626` |
| Deploy job | PASS | `143494249302` — skipped as expected |
| Run URL | PASS | `https://github.com/diecasting/techcarbonworks.github.io/actions/runs/46890817574` |

Hugo `0.163.3` extended completed the production minified build in 227 ms.
The workflow checked out the exact PR merge of candidate `3bb1f5f` into
production baseline `91fb9fd`.

Generated page counts:

| Language | Hugo output |
| --- | ---: |
| English | 70 |
| German | 19 |
| Japanese | 19 |
| French | 19 |
| Spanish | 19 |

## Generated-site audit results

### Schema

- PASS — 144 generated HTML files checked.
- PASS — 0 files with issues.
- PASS — 0 total issues.
- PASS — 485 JSON-LD blocks parsed successfully in the growth audit.
- PASS — Schema types observed: Organization, WebSite, BreadcrumbList,
  Service, FAQPage, WebPage, Article, ManufacturingBusiness, Place and
  ItemList.

The generated Service and Article entities are valid JSON. The source-defined
`schema.mentions` references resolve to existing canonical routes, and the
schema checker reports no duplicate top-level `@type` problems.

Representative Article relationship shape:

```json
{
  "@type": "Article",
  "headline": "Forged Carbon Fiber: What It Is, Strength & Uses",
  "about": {
    "@type": "Thing",
    "url": "https://techcarbonworks.com/blog/"
  },
  "mentions": [
    { "@id": "https://techcarbonworks.com/carbon-fiber-manufacturing-services/" },
    { "@id": "https://techcarbonworks.com/carbon-fiber-mold-making-service/" },
    { "@id": "https://techcarbonworks.com/custom-carbon-fiber-parts-manufacturer/" }
  ]
}
```

Representative Service schema relationship shape:

```json
{
  "@type": "Service",
  "name": "Carbon Fiber Parts Manufacturing & OEM Services",
  "url": "https://techcarbonworks.com/carbon-fiber-manufacturing-services/",
  "provider": {
    "@id": "https://techcarbonworks.com/#organization"
  }
}
```

### Multilingual SEO

- PASS — 107 generated files checked.
- PASS — 0 files with issues.
- PASS — 0 total issues.
- PASS — 514 rendered hreflang tags found.
- PASS — canonical tags found on all 144 generated HTML files.
- PASS — every indexable page has one H1, title, description, canonical and
  Open Graph fields.
- PASS — no generated image without an `alt` attribute.

The workflow's shell-only hreflang summary reports 182 matching HTML lines and
zero `"x-default"` matches because the minified generated HTML does not quote
the attribute in the pattern used by that shell check. The dedicated
multilingual checker parses attributes and confirms the complete hreflang sets,
including `x-default`; it reports zero issues. The shell summary is therefore a
grep limitation, not evidence that x-default is absent.

### Growth and release audits

- PASS — 144 HTML files.
- PASS — 107 indexable checks and 107 unique routes.
- PASS — 485 JSON-LD blocks.
- PASS — 0 growth-audit errors and 0 warnings.
- PASS — 79 sitemap URLs.
- PASS — 13 required routes, 6 representative RFQ routes and 67 RFQ forms.
- PASS — 5 confirmation pages.

The language-count warning remains informational: English has more translated
R&D pages than the four secondary locales. No multilingual route was removed
or added by this candidate.

## Page-level candidate checks

The nine edited content pages were checked in source and in the generated-site
audits:

- `/blog/forged-carbon-fiber-guide/`
- `/custom-carbon-fiber-parts-manufacturer/`
- `/carbon-fiber-prototyping-services/`
- `/carbon-fiber-manufacturing-services/`
- `/carbon-fiber-surface-finishing-coating-service/`
- `/blog/carbon-fiber-surface-finishes/`
- `/blog/prepreg-vs-wet-layup/`
- `/blog/carbon-fiber-vs-aluminum-parts/`
- `/blog/how-carbon-fiber-parts-are-made/`

All rendered with one H1, a title, a meta description, a canonical URL and
valid JSON-LD according to the generated-site audit. The candidate title and
description lengths remain within the intended ranges.

## RFQ regression

- PASS — 67 generated RFQ forms inspected.
- PASS — no file input or `attachment` field.
- PASS — email attachment instructions remain present.
- PASS — Formspree endpoint, POST/multipart behavior, required fields and
  localized confirmation URLs are unchanged.
- PASS — five confirmation pages remain available and noindexed.
- PASS — no live RFQ or email was submitted.

No RFQ, confirmation, Formspree, GA4, GTM or analytics source changed in this
candidate.

## GSC CSV reconciliation

The raw export is now available locally at:

`docs/seo-input/gsc_query_page_3months.csv`

It is intentionally not committed or published.

### File integrity

- PASS — UTF-8 with BOM.
- PASS — SHA-256: `D588AC06DA5F6D7E50D5B8CE8F0510365EA17015FB0034FE6137219ABF8719DB`.
- PASS — exact headers: `Query`, `Page`, `Clicks`, `Impressions`, `CTR`,
  `Position`.
- PASS — 866 data rows, 699 unique queries and 63 unique pages.
- PASS — no duplicate query-page keys.
- PASS — all numeric fields parse successfully.
- PASS — clicks never exceed impressions; CTR reconciles to clicks divided by
  impressions; all page URLs use the TechCarbonWorks host.
- BLOCKED — no date, date-range, country, device, search-type or filter columns
  are present in the CSV. Those settings cannot be independently established
  from the file.

Recomputed totals exactly match the supplied summary:

| Metric | Recomputed |
| --- | ---: |
| Records | 866 |
| Unique queries | 699 |
| Unique pages | 63 |
| Clicks | 4 |
| Impressions | 9,281 |
| CTR | 0.04310% |
| Impression-weighted position | 32.45286 |

### Important aggregation correction

The previously supplied top-page and top-query positions are arithmetic means
of query-page rows, not impression-weighted positions. For example:

| Entity | Reported position | Unweighted row mean | Impression-weighted position |
| --- | ---: | ---: | ---: |
| Forged guide page | 18.87 | 18.869 | 17.428 |
| Custom-parts page | 25.96 | 25.955 | 32.365 |
| Prototyping page | 26.50 | 26.501 | 29.797 |
| Surface service page | 31.06 | 31.057 | 40.597 |
| `carbon fiber factory custom` | 71.47 | 71.467 | 47.072 |
| `carbon fiber shapes` | 41.72 | 41.722 | 21.334 |
| `carbon fiber prototyping` | 36.00 | 36.003 | 30.848 |

The recommendation is still directionally valid, but future reporting should
quote impression-weighted positions or explicitly label unweighted row means.

### Click discrepancy

The four exported clicks come from:

| Query | Landing page | Clicks | Impressions | Position |
| --- | --- | ---: | ---: | ---: |
| `a website` | Carbon fiber vs aluminum guide | 1 | 1 | 1.00 |
| `carbon fiber vs aluminum` | Carbon fiber vs aluminum guide | 1 | 16 | 20.06 |
| `forged carbon fiber pattern` | Forged carbon guide | 1 | 6 | 11.17 |
| `sources` | Prepreg vs wet layup guide | 1 | 1 | 5.00 |

The four-click total is therefore internally consistent. It cannot be
reconciled with the previously documented 47-click period because the CSV has
no date range or filter metadata and the prior dataset is not present for
row-level comparison.

### Query-page opportunities

| Query | Rows / landing pages | Clicks | Impressions | Weighted position | Finding |
| --- | --- | ---: | ---: | ---: | --- |
| `carbon fiber factory custom` | 6 | 0 | 933 | 47.07 | Custom-parts page carries 616 impressions at 29.67; other pages are weaker |
| `carbon fiber shapes` | 3 | 0 | 661 | 21.33 | Forged guide receives 519 impressions at 18.77; shapes hub receives 137 at 28.99 |
| `carbon fiber prototyping` | 9 | 0 | 624 | 30.85 | Prototyping page carries 476 impressions at 30.28; French page carries 107 |
| `forged carbon fiber` | 1 | 0 | 618 | 14.47 | Exclusive landing page is the forged guide |
| `carbon fiber finish` | 2 | 0 | 345 | 33.90 | Guide carries 253 at 31.39; service carries 92 at 40.79 |
| `forged carbon` | 1 | 0 | 340 | 19.47 | Forged guide is the exclusive page |
| `what is forged carbon fiber` | 1 | 0 | 162 | 12.93 | Strong question match to the updated forged guide |
| `carbon fiber coating solutions` | 2 | 0 | 161 | 28.57 | Service carries 120 impressions at 16.23 |
| `carbon fiber parts manufacturing` | 3 | 0 | 138 | 50.85 | How-it-is-made guide carries 130 impressions at 52.65; manufacturing service is not yet the observed page |

The export supports the Phase 3 changes, while showing that
`carbon fiber parts manufacturing` still needs post-deployment monitoring
rather than another immediate content expansion.

### Query classification

The following broad grouping is a heuristic review of the raw query strings:

- Commercial or supplier-selection intent: 301 rows, 4,315 impressions.
- Explicit informational intent: 66 rows, 538 impressions.
- Ambiguous or context-dependent intent: 498 rows, 4,427 impressions.
- One 776-character prompt-injection-like query: 1 impression, 0 clicks,
  treated as untrusted data and excluded from business analysis.
- Obvious non-target fragments include `a website`, `sources`, `yes`, `both`,
  `comparing`, `outdoors`, `gambar` and unrelated conversational queries. They
  have negligible impression volume and do not justify content changes.

### Legacy URLs

Nine URLs in the export are absent from the current source and sitemap and
return HTTP 404. Together they account for 13 query-page rows and 38
impressions, with no clicks. Examples include former tube, sheet, prepreg,
compression-molding, molded-component and stainless-steel comparison pages.

These legacy URLs are not introduced by the Phase 3 candidate. Redirect mapping
would change URL strategy and therefore needs separate authorization.

## Changes after the original Phase 3 commit

Only validation documentation changed:

- added this Phase 3R report;
- added a note to the Phase 3 report explaining that the raw CSV was supplied
  after implementation and pointing to the reconciliation above.

No page content, metadata, schema, RFQ, analytics or production source was
changed during Phase 3R.

## Remaining gaps

- The PR workflow does not upload the generated `public/` directory as an
  artifact. Generated-site validation is therefore demonstrated through the
  existing checks that directly scan every generated HTML file, not through a
  downloadable HTML artifact.
- The CSV has no date-range or filter metadata.
- The connected Search Console account does not expose the TechCarbonWorks
  property, so the CSV cannot be independently compared with the current
  property configuration.
- The legacy 404 URLs need a separate redirect/content decision.

## Recommended release decision

**READY FOR HUMAN RELEASE REVIEW**

The candidate builds successfully, passes the generated SEO/schema/growth/
release regression checks, preserves multilingual and RFQ behavior, and has no
identified candidate defect. Merge and deployment remain explicitly outside
this authorization.
