# Day 0 Production Baseline

## Release identity

| Item | Value |
| --- | --- |
| Production commit | `49c5d8df3bfd9f819c53bcdc7d13e60766e9d665` |
| Previous production baseline | `60dbe0b101a17fb79d399f6eaad5673ae2a04a7f` |
| Final deployment completed | 2026-11-29 16:50:43 Asia/Shanghai |
| Deployment run | `46244477723` |
| Homepage | `https://techcarbonworks.com/` |

## Technical baseline

| Measure | Observed value |
| --- | ---: |
| Sitemap page URLs | 74 |
| Sitemap index child files | 5 |
| Root + child sitemap HTTP checks | all 200 |
| Sitemap page HTTP checks | 74 of 74 return 200 |
| Production static images | 28 of 28 return 200 |
| Local non-redirect HTML pages | 107 |
| Local redirect pages | 37 |
| Local JSON-LD blocks | 485 |
| Hreflang tags in local SEO audit | 514 |
| Schema errors | 0 |
| Growth-audit errors | 0 |
| Growth-audit warnings | 0 |
| Release-check errors | 0 |

## Page inventory by language sitemap

| Language | Page URLs |
| --- | ---: |
| English | 26 |
| German | 12 |
| Japanese | 12 |
| French | 12 |
| Spanish | 12 |
| **Total** | **74** |

The lower translated count reflects the intentional English-only expansion
content introduced in Phases 2A and 2B. It is a known coverage gap, not a
missing-page failure.

## Commercial baseline

Verified live commercial routes:

- `/custom-carbon-fiber-parts-manufacturer/`
- `/carbon-fiber-manufacturing-services/`
- `/cnc-machining-carbon-fiber-parts/`
- `/carbon-fiber-prototyping-services/`
- `/carbon-fiber-mold-making-service/`
- `/carbon-fiber-surface-finishing-coating-service/`
- `/carbon-fiber-shapes/`
- `/robotics-carbon-fiber-parts-manufacturer/`
- `/carbon-fiber-robotic-arm-components/`
- `/uav-carbon-fiber-components-manufacturer/`
- `/carbon-fiber-uav-frames-and-structures/`
- `/carbon-fiber-design-for-manufacturability/`

## Content-cluster baseline

Verified live:

- `/blog/carbon-fiber-robot-arm-design/`;
- `/blog/carbon-fiber-drone-frame-design/`;
- `/blog/carbon-fiber-material-selection-guide/`.

The pages link to commercial counterparts and use distinct commercial-versus-
engineering intent.

## RFQ baseline

- Six RFQ routes verified.
- One form per route.
- Formspree endpoint and POST contract verified.
- Required fields and accepted file types verified.
- Localized language and confirmation fields verified.
- Mobile and desktop form containment verified.
- External delivery not verified.
- RFQ analytics disabled.

## Evidence baseline

- `/quality-documentation/` returns 200.
- Robots directive: `noindex, follow`.
- Sitemap presence: none.
- Evidence register: 12 items.
- `VERIFIED`: 0.
- `PENDING MANAGEMENT VERIFICATION`: 11.
- `NOT APPROVED FOR PUBLICATION`: 1.

## Search baseline

**Unavailable.**

The connected Search Console account has no TechCarbonWorks property. No
credible clicks, impressions, CTR, average position, query, landing-page,
country, device or indexing count can be recorded.

No substitute estimate is used in this baseline.

## Conversion baseline

| Source | Status |
| --- | --- |
| RFQ form starts | Unavailable; event extension disabled |
| RFQ submit events | Unavailable; event extension disabled |
| Confirmation-page events | Unavailable; event extension disabled |
| Formspree deliveries | Not tested |
| CRM-qualified inquiries | Unavailable |
| Organic revenue | Unavailable |

## Baseline rule

The first day of deployment is not evidence of SEO improvement. Day 7, 28 and
56 comparisons must use settled search data and distinguish observed,
calculated and interpreted results.
