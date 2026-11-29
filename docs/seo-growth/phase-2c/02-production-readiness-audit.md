# Production Readiness Audit

## Production state

The live site was read on 2026-11-29 without authentication or state change.

| URL | Status | Effective URL |
| --- | ---: | --- |
| `/` | 200 | `/` |
| `/robots.txt` | 200 | `/robots.txt` |
| `/sitemap.xml` | 200 | `/sitemap.xml` |
| `/thank-you/` | 200 | `/thank-you/` |
| `/carbon-fiber-design-for-manufacturability/` | 404 | unchanged |
| `/carbon-fiber-robotic-arm-components/` | 404 | unchanged |
| `/carbon-fiber-uav-frames-and-structures/` | 404 | unchanged |
| `/blog/carbon-fiber-robot-arm-design/` | 404 | unchanged |

The six Phase 2A/2B new URLs are not present in production, which confirms that
the candidate has not been silently deployed.

## Production versus candidate metadata

| Item | Production | Cumulative candidate |
| --- | --- | --- |
| Homepage title | `TechCarbonWorks` | `Custom Carbon Fiber Parts Manufacturer | TechCarbonWorks` |
| Quote page title | Existing quote title | Existing concept retained with improved language metadata |
| Homepage canonical | self-referencing | self-referencing |
| Quote canonical | self-referencing | self-referencing |
| Quote form source-page field | absent | present |
| Quote form language field | absent | present |
| Company required | need browser/backend review | required |
| Localized confirmation pages | English plus older behavior | five language confirmation routes |

## Production sitemap versus candidate

The live sitemap index and five language sitemaps contained 93 page URLs.
The cumulative candidate sitemaps contain 79 URLs.

Candidate additions:

- `/carbon-fiber-robotic-arm-components/`
- `/carbon-fiber-uav-frames-and-structures/`
- `/carbon-fiber-design-for-manufacturability/`
- `/blog/carbon-fiber-robot-arm-design/`
- `/blog/carbon-fiber-drone-frame-design/`
- `/blog/carbon-fiber-material-selection-guide/`

Intentional removals:

- tag and category archive URLs;
- thank-you pages;
- the noindex quality-documentation page.

These removals follow the Phase 1 decision to keep thin taxonomy and
confirmation pages out of the sitemap. They are not page deletions; the HTML
routes still exist.

## Production risks to verify after deployment

1. Hugo Pages deployment must publish the exact candidate artifact.
2. Existing legacy URLs must retain aliases or valid redirects.
3. New canonical URLs must use `https://techcarbonworks.com/`, not localhost.
4. Sitemap index child URLs must resolve.
5. Thank-you and evidence pages must remain noindex.
6. RFQ submission must redirect to the correct localized confirmation page.
7. The Formspree endpoint must remain available; no test submission is authorized.
8. GA4 should not receive the staged RFQ events until activation approval.
9. Existing analytics configuration must remain unchanged.
10. Mobile layout and tables must remain free of page-level horizontal scroll.

## Confirmations

- HTTPS: PASS in live URL checks.
- robots.txt: available.
- sitemap: available.
- canonical production host: PASS in live and generated candidate HTML.
- Candidate new URLs: correctly absent from live production.
- No deployment status is claimed.
