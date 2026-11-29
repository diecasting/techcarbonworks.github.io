# Production Verification

## Verification basis

- Release commit: `49c5d8df3bfd9f819c53bcdc7d13e60766e9d665`
- Production host: `https://techcarbonworks.com/`
- Verification date: 2026-11-29
- Deployment:
  `https://github.com/diecasting/techcarbonworks.github.io/actions/runs/46244477723`

The checks combined direct HTTP requests, browser rendering, DOM inspection and
the local production artifact audits. Values below are observed facts unless
explicitly labelled otherwise.

## Availability

| URL | HTTP status |
| --- | ---: |
| `/` | 200 |
| `/robots.txt` | 200 |
| `/sitemap.xml` | 200 |
| `/request-a-quote/` | 200 |
| `/quality-documentation/` | 200 |
| `/carbon-fiber-design-for-manufacturability/` | 200 |
| `/carbon-fiber-robotic-arm-components/` | 200 |
| `/carbon-fiber-uav-frames-and-structures/` | 200 |
| `/blog/carbon-fiber-robot-arm-design/` | 200 |
| `/blog/carbon-fiber-drone-frame-design/` | 200 |
| `/blog/carbon-fiber-material-selection-guide/` | 200 |
| `/thank-you/` | 200 |
| `/de/thank-you/` | 200 |
| `/es/thank-you/` | 200 |
| `/fr/thank-you/` | 200 |
| `/ja/thank-you/` | 200 |

All 74 page URLs listed in the five child sitemaps returned HTTP 200.

## Robots and sitemap

`robots.txt` contains:

```text
User-agent: *
Allow: /

Sitemap: https://techcarbonworks.com/sitemap.xml
```

The sitemap index references five child sitemaps:

- `/en/sitemap.xml`: 26 page URLs;
- `/de/sitemap.xml`: 12 page URLs;
- `/ja/sitemap.xml`: 12 page URLs;
- `/fr/sitemap.xml`: 12 page URLs;
- `/es/sitemap.xml`: 12 page URLs.

Total page URLs: 74. The release checker reports 79 because it also counts the
five child-sitemap references in the index.

No tag, category, confirmation or evidence-hub URL appears in any child
sitemap.

## Metadata and indexability

The production crawl and DOM checks found:

- 74 sitemap pages rendered;
- self-referencing canonicals on all 74 after query parameters are removed;
- one H1 on every sitemap page;
- no "Page not found" production URLs;
- no staged RFQ event script on any sitemap page;
- localized canonical and hreflang paths for German, Japanese, French and
  Spanish;
- confirmation pages remain `noindex`;
- `/quality-documentation/` remains `noindex, follow`.

The final local artifact audit reported:

- 107 non-redirect indexable pages;
- 37 redirect pages;
- 514 hreflang tags;
- 0 metadata/canonical errors.

## Structured data

Representative production pages produced valid JSON-LD:

| Page | Blocks | Observed types |
| --- | ---: | --- |
| Homepage | 6 | ManufacturingBusiness, Organization, WebSite, Place, ItemList, FAQPage |
| DFM guide | 5 | Service, Organization, BreadcrumbList, FAQPage, WebSite |
| Robot-arm guide | 4 | Article, WebPage, Person, Organization, BreadcrumbList, WebSite |
| Quote page | 5 | WebPage, WebSite, Organization, BreadcrumbList, FAQPage |

No JSON parse error was observed.

## Open Graph and Twitter metadata

Representative homepage, DFM, robot-arm guide, quote and evidence pages expose
page-specific `og:title`, `og:description`, `og:url` and `og:type`, plus the
shared 1200x630 WebP social image and Twitter card metadata.

## Images and internal links

- All 28 deployed files under `/images/` returned HTTP 200.
- DOM checks found no missing alt attributes or intrinsic dimensions on
  rendered content images.
- A direct WebP request returned `image/webp` and rendered successfully.
- The local growth audit checked internal links and found 0 errors.

## Legacy URL behavior

Browser-level checks confirmed that Hugo alias pages resolve to:

| Legacy URL | Destination |
| --- | --- |
| `/carbon-fiber-manufacturing-blog/` | `/blog/` |
| `/how-to-choose-carbon-fiber-prepreg-for-your-project/` | `/blog/prepreg-vs-wet-layup/` |
| `/small-batch-carbon-fiber-prototyping-services-expert-guide/` | `/carbon-fiber-prototyping-services/` |
| `/en/` | `/` |

These are client-side refresh aliases, not HTTP 301 redirects.

## Multilingual verification

German, Japanese, French and Spanish homepages, quote pages and confirmation
pages all loaded under the correct language prefix. Each page exposed localized
titles, six hreflang links, a self-canonical and the correct language document
attribute.

## Responsive verification

Browser viewport checks covered the homepage, shapes table, DFM guide, quote
page and evidence page:

| Viewport | Observed page width | Result |
| --- | ---: | --- |
| 319px | 304px | No page-level overflow; navigation toggle visible; forms inside viewport |
| 390px | 375px | No page-level overflow; navigation toggle visible; forms inside viewport |
| 1280px | 1265px | No page-level overflow; desktop navigation visible |

Technical tables scroll inside their content column on narrow screens.

## Unavailable verification

- Search Console data is unavailable because the connected account has no
  TechCarbonWorks property.
- No live Formspree submission was made.
- GA4 event QA cannot run while the RFQ event extension is disabled.
- No claim is made about indexed URL count or crawl status.
