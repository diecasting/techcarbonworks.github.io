# Baseline Audit - 2026-11-29

## Executive assessment

TechCarbonWorks has a technically functional, unusually content-rich Hugo site
with five language variants. Google has indexed the sampled commercial pages,
canonical URLs resolve to themselves, and crawl access is allowed. The main
near-term problem is not indexability: it is weak commercial capture from a
large informational and manufacturing footprint.

Across the latest comparable 28-day web windows, clicks fell from 70 to 47
while impressions were broadly stable. Average position worsened by 4.36
positions. The named query and page rows show strong impressions around forged
carbon, carbon fiber shapes, prototyping and finishes, but most of that
visibility is below page one and produced few or no clicks.

## Data window

- Current: 2026-10-29 through 2026-11-26, PT.
- Comparison: 2026-10-01 through 2026-10-28, PT.
- Search type: Google Web.
- Property: `https://techcarbonworks.com/`.
- Search Console data may lag by roughly two to three days and excludes some
  anonymised query rows.

## Search Console baseline

| Metric | Current 28 days | Previous 28 days | Change |
| --- | ---: | ---: | ---: |
| Clicks | 47 | 70 | -23 (-32.9%) |
| Impressions | 6,282 | 6,824 | -542 (-7.9%) |
| CTR | 0.748% | 1.026% | -0.278 percentage points |
| Average position | 21.525 | 17.164 | 4.36 positions worse |

Image search for the current window produced 3 clicks and 872 impressions at
an average position of 50.61.

### Device split

| Device | Clicks | Impressions | CTR | Average position |
| --- | ---: | ---: | ---: | ---: |
| Desktop | 30 | 4,545 | 0.660% | 25.054 |
| Mobile | 17 | 1,708 | 0.995% | 12.371 |
| Tablet | 0 | 29 | 0.000% | 7.517 |

### Country split

| Country | Clicks | Impressions | CTR | Average position |
| --- | ---: | ---: | ---: | ---: |
| United States | 18 | 4,196 | 0.429% | 21.162 |
| Australia | 5 | 106 | 4.717% | 17.896 |
| Germany | 4 | 254 | 1.575% | 31.996 |
| Spain | 4 | 78 | 5.128% | 10.808 |
| United Kingdom | 3 | 223 | 1.345% | 31.188 |
| Japan | 3 | 91 | 3.297% | 14.791 |

The United States supplies two thirds of current clicks and the largest
impression base, but its CTR and average position are weak relative to the
local-language markets at the head of the country table.

## Repository and site baseline

- Default branch: `main`.
- Starting commit: `60dbe0b101a17fb79d399f6eaad5673ae2a04a7f`.
- Starting commit date: 2026-10-17.
- Architecture: standalone Hugo 0.163.3 Extended static site on GitHub Pages.
- Source content before this phase: 69 Markdown files.
- Languages: English, German, Spanish, French and Japanese.
- Static images: 28 WebP files, 3,588,246 bytes total.
- Live robots.txt: crawl allowed; sitemap declared.
- Live `sitemap.xml`: HTTP 200 and a multilingual sitemap index.
- No repository AGENTS.md instructions were present.

## Indexing sample

URL Inspection reported `Submitted and indexed`, `INDEXING_ALLOWED`,
successful fetch and matching user/Google canonicals for:

- `/`
- `/carbon-fiber-manufacturing-services/`
- `/custom-carbon-fiber-parts-manufacturer/`
- `/carbon-fiber-prototyping-services/`
- `/cnc-machining-carbon-fiber-parts/`
- `/aerospace-carbon-fiber-parts-manufacturer/`
- `/motorsport-carbon-fiber-parts-manufacturer/`
- `/robotics-carbon-fiber-parts-manufacturer/`
- `/uav-carbon-fiber-components-manufacturer/`
- `/request-a-quote/`
- `/blog/forged-carbon-fiber-guide/`

This is a representative sample, not a claim that every URL is indexed.

## Highest-value baseline findings

1. The site emits `Product` schema on service/material pages without offer,
   price, review or rating data. Search Console reported rich-result failures
   for Product snippets on the manufacturing-services and custom-parts pages.
2. Forty-three rendered internal links pointed to the nonexistent
   `/carbon-fiber-manufacturing-blog/` URL.
3. Google still references legacy WordPress pages and sitemap files that now
   return 404, including `/page-sitemap.xml`,
   `/sitemap_index.xml`, and older prepreg article URLs.
4. Informational pages attract impressions but weak CTR. The forged carbon
   guide had 1,734 impressions and 2 clicks; carbon-fiber-shapes queries
   produced 362 impressions in aggregate with no named query click.
5. The strongest named commercial pages are custom carbon fiber parts,
   prototyping, UAV components and the quote page, but the quote page generated
   only 1 click from 30 impressions.
6. Search measurements for AI citations and assistant referrals are not
   available because the connected GSC Wizard account has no GA4 scope.

## Baseline limitations

- GA4 traffic, key events and RFQ conversion data are unavailable.
- PageSpeed Insights returned HTTP 429, so a Lighthouse score could not be
  captured in this pass.
- No actual inquiry values, CRM qualification data or customer pipeline data
  were supplied.
- Certification and capability claims in existing content still require
  company document-level verification.
