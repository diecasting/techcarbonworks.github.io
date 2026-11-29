# Search and Indexing Status

## Production accessibility

- Root sitemap returns 200.
- Five child sitemaps return 200.
- All 74 page URLs in those sitemaps returned 200.
- No sitemap page returned a GitHub Pages 404 document.
- Robots policy allows crawling and references the root sitemap.
- Confirmation and evidence pages are excluded from sitemaps.

These results prove crawlable production URLs, not Google indexing.

## Search Console access

The connected Search Console account exposes six properties for other domains.
It does not include:

- `https://techcarbonworks.com/`;
- `sc-domain:techcarbonworks.com`.

Direct Search Analytics and URL Inspection calls for TechCarbonWorks therefore
failed. No clicks, impressions, CTR, position, query, country, device, coverage
or indexing value is available for this release.

## Sitemap submission

No sitemap submission was made in this phase. Submission cannot be represented
as completed without access to the TechCarbonWorks Search Console property.

Do not infer indexing from:

- a successful GitHub Pages deployment;
- a 200 sitemap response;
- successful URL rendering;
- the presence of canonical/hreflang tags.

## Manual verification after access is granted

1. Confirm the exact verified property type.
2. Open Sitemaps and record submitted date, status and discovered URL count.
3. Compare the submitted sitemap with the current 74 page URLs.
4. Inspect representative URLs:
   - `/carbon-fiber-design-for-manufacturability/`
   - `/carbon-fiber-robotic-arm-components/`
   - `/carbon-fiber-uav-frames-and-structures/`
   - `/blog/carbon-fiber-robot-arm-design/`
   - `/blog/carbon-fiber-drone-frame-design/`
   - `/blog/carbon-fiber-material-selection-guide/`
5. Record Google-selected canonical, crawl time, indexing verdict and any
   discovered errors.
6. Submit or resubmit the sitemap only through the release owner's approved
   account and process.
7. Recheck after Google has had time to crawl; do not treat immediate "URL is
   not indexed" as a release failure.

## Current priority indexing set

1. Homepage.
2. Custom carbon fiber parts manufacturer.
3. Robotics category and robotic-arm child.
4. UAV category and UAV structures child.
5. DFM guide.
6. Three engineering guides.
7. CNC, prototyping, manufacturing and mold-making service pages.

`/quality-documentation/` is intentionally not an indexing priority while the
evidence register has no verified publication item.
