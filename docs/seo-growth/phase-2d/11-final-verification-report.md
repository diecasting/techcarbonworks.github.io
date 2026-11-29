# Phase 2D Final Verification Report

## Status

**COMPLETE WITH VERIFICATION GAPS**

The controlled release is live and technically verified. Search Console,
external form delivery and post-release performance remain unavailable or
unverified.

## Production release

- Commit: `49c5d8df3bfd9f819c53bcdc7d13e60766e9d665`
- Deployment run: `46244477723`
- Final deployment time: 2026-11-29 16:50:43 Asia/Shanghai
- Working branch for this evidence package:
  `codex/seo-geo-phase-2d-controlled-release`

## Integration

| Phase | PR | CI | Deployment |
| --- | ---: | --- | --- |
| Phase 1 | #1 | PASS | PASS |
| Phase 2A | #2 | PASS | PASS |
| Phase 2B | #3 | PASS | PASS |
| Phase 2C | #4 | PASS | PASS |

## Verification summary

| Check | Result |
| --- | --- |
| Hugo production build | PASS: 70 English, 19 pages per translated language |
| SEO metadata/canonical | PASS: 107 pages, 0 issues, 514 hreflang tags |
| Schema | PASS: 144 files, 0 issues |
| Open Graph/Twitter metadata | PASS on representative production pages |
| Growth audit | PASS: 107 routes, 485 JSON-LD blocks, 0 warnings |
| Cumulative release check | PASS: 0 errors |
| Production critical URLs | PASS: all selected URLs HTTP 200 |
| Production sitemap URLs | PASS: 74 of 74 HTTP 200 |
| Sitemap index/children | PASS: root plus five child sitemaps |
| Static images | PASS: 28 of 28 HTTP 200 |
| Mobile 319px | PASS: no page-level overflow |
| Mobile 390px | PASS: no page-level overflow |
| Desktop 1280px | PASS: no page-level overflow |
| Multilingual navigation/RFQ metadata | PASS |
| RFQ form contract | PASS at code/browser level |
| RFQ external delivery | NOT TESTED |
| RFQ analytics disabled | PASS |
| Evidence page noindex | PASS |
| Evidence page sitemap exclusion | PASS |
| Search Console indexing/performance | UNAVAILABLE |
| Rollback required | NO |

## SEO

The production sitemap contains 74 page URLs. Every URL returned 200. All
rendered sitemap pages had exactly one H1 and a self-canonical. The evidence and
confirmation pages are absent from the sitemap, and confirmation/evidence pages
remain noindex.

The local audit found 37 generated redirect pages. Browser checks confirmed the
principal legacy aliases resolve to the intended new URLs through Hugo's
meta-refresh redirect pages.

## RFQ

Six required RFQ routes each expose one Formspree form with:

- POST and multipart encoding;
- name, company, email and project details required;
- email validation;
- `_language`, `source_page` and localized `_next`;
- PDF, STEP, STP, IGES and DXF file acceptance;
- honeypot protection.

No test submission was sent. Formspree delivery is not claimed.

## Analytics and evidence

- Existing GA4 base configuration remains present.
- RFQ event instrumentation remains disabled.
- The staged event script is absent across all 74 sitemap pages.
- `/quality-documentation/` is live but noindex.
- Evidence register remains 0 verified, 11 pending and one not approved.

## Search Console

The connected Google account lists six properties but no TechCarbonWorks
property. Search Analytics and URL Inspection calls therefore fail. Sitemap
submission and Google indexing status remain outside verified evidence.

## Remaining gaps

- Search Console property access.
- GA4 property connection and approved event QA.
- Formspree delivery test with an approved internal recipient.
- CRM qualification and closed-business reporting.
- Management verification of legal, certificate, equipment, process, tolerance,
  lead-time, facility and customer claims.
- Reliable AI-assistant and citation measurement.
- Day 28 and Day 56 performance evidence.

## Next growth phase

The recommended next phase is search activation and controlled measurement:

1. grant the owning Search Console account access to GSC Wizard;
2. inspect and submit the sitemap through the property owner;
3. verify indexing for the seven priority URLs after reasonable crawl time;
4. approve a non-production analytics test and then a production activation
   decision;
5. run a controlled Formspree delivery test with a named internal recipient;
6. acquire traceable management evidence before changing evidence-page
   indexability;
7. establish the first settled 28-day measurement window before making content
   or conversion decisions.
