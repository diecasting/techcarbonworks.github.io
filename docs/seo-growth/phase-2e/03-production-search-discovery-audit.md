# Production Search Discovery Audit

## Scope

The audit revalidated the deployed production site on 2026-11-30. It separates
accessibility, crawlability, discovery and Google indexing because those are not
equivalent states.

## Sitemap and HTTP results

| Sitemap | Page URLs |
| --- | ---: |
| `/en/sitemap.xml` | 26 |
| `/de/sitemap.xml` | 12 |
| `/ja/sitemap.xml` | 12 |
| `/fr/sitemap.xml` | 12 |
| `/es/sitemap.xml` | 12 |
| **Total** | **74** |

All 74 sitemap page URLs returned HTTP 200. The root sitemap and all five child
sitemaps returned 200.

## Crawl and indexability configuration

- `robots.txt` allows all user agents and references the root sitemap.
- Sitemap pages are canonical to their production HTTPS URLs.
- Every sitemap page has one H1 in the local audit.
- No sitemap URL had zero inbound internal links in the inventory parser.
- Tag and category pages are intentionally noindex.
- Confirmation pages are intentionally noindex and excluded.
- `/quality-documentation/` is intentionally noindex and excluded.
- The RFQ analytics event extension is absent from emitted HTML.

## Discovery-state matrix

| State | Evidence | Current result |
| --- | --- | --- |
| URL accessible | Direct HTTP status | 74 of 74 return 200 |
| URL crawlable | `robots.txt` and page robots directive | Allowed for sitemap URLs |
| URL in sitemap | Five generated child sitemaps | 74 included |
| URL discovered by Google | Search Console crawl/index data | **UNKNOWN** |
| Sitemap submitted | Search Console property and Sitemaps report | **UNKNOWN** |
| URL indexed by Google | URL Inspection | **UNKNOWN** |
| URL ranking | Search Console query-page data | **UNKNOWN currently** |
| URL generating clicks | Search Console clicks | **UNKNOWN currently** |

## Priority URL inventory

`04-priority-url-inventory.csv` contains 107 non-redirect pages produced from
the Hugo build.

| Priority | Count | Meaning |
| --- | ---: | --- |
| P0 | 2 | Homepage and RFQ conversion page |
| P1 | 14 | English commercial service, industry and component pages |
| P2 | 48 | Engineering support and localized commercial pages |
| P3 | 10 | Informational pages |
| EXCLUDED | 33 | Taxonomy, confirmation, evidence or other noindex pages |

No sitemap URL was an orphan in the internal-link graph. This does not guarantee
that Google has discovered every page.

## Commercial page coverage

Verified P1 commercial inventory includes:

- custom carbon fiber parts manufacturing;
- manufacturing and autoclave services;
- CNC machining;
- prototyping and rapid tooling;
- mold making;
- surface finishing;
- carbon fiber shapes, tubes and profiles;
- robotics category and robotic-arm child page;
- UAV category and UAV structures child page;
- DFM review;
- aerospace and motorsport industry pages.

## Engineering support coverage

- robot-arm design;
- drone-frame design;
- material selection;
- prepreg versus wet layup;
- forged carbon;
- part cost;
- manufacturing process;
- surface finishes;
- carbon fiber versus aluminum.

## Internal-link observations

- Commercial hubs carry strong inbound-link counts in the generated site.
- The DFM page links to manufacturing, prototyping, CNC, mold making and
  material selection.
- Robot and UAV guides link to their focused commercial children.
- The quote page is reachable from every major commercial cluster and the
  localized navigation.

High inbound counts include repeated multilingual navigation and footer links.
They indicate a connected site architecture, not necessarily ranking value.

## Public search-surface observation

A web-search query for `site:techcarbonworks.com` on 2026-11-30 returned result
snippets for:

- the part-cost guide;
- English, German and French quote pages;
- the prepreg-versus-wet-layup guide.

A brand query returned German custom-parts, aerospace, robotics and UAV URLs.

These results show that some URLs are publicly discoverable through the search
surface used by the research tool. They are not a complete Google index report,
do not prove Search Console indexing, and do not establish rank or traffic.

## Search discovery conclusion

The production artifact is technically accessible and coherent. Google
indexing, sitemap submission and query ownership remain **UNKNOWN** until the
correct Search Console property is available.
