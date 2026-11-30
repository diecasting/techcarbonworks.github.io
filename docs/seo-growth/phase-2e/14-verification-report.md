# Phase 2E Verification Report

## Verification summary

| Check | Result |
| --- | --- |
| Repository identity and remote `main` | PASS |
| Phase 2E branch isolated from production | PASS |
| Production commit unchanged | PASS |
| Priority production URLs | PASS - all selected URLs HTTP 200 |
| Full sitemap URL availability | PASS - 74 of 74 HTTP 200 |
| Sitemap index and child counts | PASS - 5 children and 74 page URLs |
| Canonical and robots configuration | PASS in generated artifact |
| Internal-link audit | PASS - no sitemap URL with zero inbound links |
| Hugo rebuild in this session | BLOCKED by local application-control policy |
| Existing built artifact audits | PASS |
| SEO check | PASS - 107 pages, 0 issues |
| Schema check | PASS - 144 files, 0 issues |
| Growth audit | PASS - 107 routes, 0 warnings |
| Release check | PASS - 0 errors |
| New inventory tool self-test | PASS |
| Inventory generation | PASS - 107 rows |
| CSV structure and URLs | PASS |
| Search Console property availability | BLOCKED - property not exposed |
| Current search performance data | UNAVAILABLE |
| Current indexing verdicts | UNKNOWN |
| Bing Webmaster data | NOT CONFIGURED |
| GA4 access | NOT CONNECTED |
| External RFQ delivery | NOT TESTED |

## Production build results

The production source was unchanged from deployed commit `49c5d8d`; Phase 2E
only adds documentation and an audit script. Two attempts to run the local
Hugo executable were blocked by the host application-control policy before the
binary started. The last GitHub Actions build for the identical production
source passed, and all repository audits below were run against the existing
generated `public/` artifact.

- English pages: 70
- German pages: 19
- Japanese pages: 19
- French pages: 19
- Spanish pages: 19
- English aliases: 25
- Three aliases per translated language

## SEO and growth results

- Files checked by SEO audit: 107
- SEO issues: 0
- Hreflang tags: 514
- Expected warning: English-only content creates language page-count disparity
- Files checked by schema audit: 144
- Schema issues: 0
- Indexable routes in growth audit: 107
- JSON-LD blocks: 485
- Growth-audit warnings: 0
- Redirect pages: 37

## Inventory validation

- Rows: 107
- Bad production URLs: 0
- Missing canonicals: 0
- Sitemap-included rows: 74
- Noindex rows: 33
- Sitemap URLs with zero inbound links: 0

## Search Console errors

- GSC Wizard sitemap query for the URL-prefix property returned
  `INVALID_ARGUMENT`.
- Direct Search Analytics query returned an execution error.
- Cross-site summary returned six unrelated properties and no TechCarbonWorks
  property.
- No repeated retry loop was performed after the cause was established.

## Limitations

- Search Console access remains the principal blocker.
- Existing historical performance rows cannot be refreshed.
- No post-release ranking, traffic, indexing or RFQ result is claimed.
- External search results are incomplete observations.
- No AI citation platform was available.
- Management evidence remains unavailable.
