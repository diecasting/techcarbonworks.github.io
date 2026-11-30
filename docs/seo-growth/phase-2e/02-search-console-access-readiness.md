# Search Console Access Readiness

## Current access status

| Item | Status |
| --- | --- |
| GSC Wizard account | Active paid/trial access |
| Google Search Console scope | Connected for `webmasters` |
| TechCarbonWorks property in GSC Wizard | **Not present** |
| TechCarbonWorks URL-prefix property | Not exposed |
| TechCarbonWorks domain property | Not exposed |
| Current Search Analytics query | Failed |
| Current sitemap listing | Rejected as invalid for this property |
| URL Inspection | Unavailable without the property |
| Bing Webmaster Tools | Not configured |

The account portfolio returned six properties for other domains and none for
TechCarbonWorks. The property therefore has an access blocker; it is not a
sitemap or crawl failure.

## Historical evidence distinction

Earlier Phase 2A documentation contains direct Search Console rows for
TechCarbonWorks covering 2026-10-01 to 2026-11-26. Those rows are preserved as
historical pre-release evidence and are used cautiously in this phase.

They cannot be refreshed through the current connector and are not current
post-release measurements.

## Recommended property choice

### Domain property

`sc-domain:techcarbonworks.com`

Preferred when the owner controls DNS. It covers HTTP and HTTPS plus all
subdomains. DNS TXT verification should be performed by the authorized domain
owner.

### URL-prefix property

`https://techcarbonworks.com/`

Appropriate when DNS verification is unavailable. It covers only the exact
scheme and host prefix. Verification can use a DNS record, HTML file/meta tag or
an existing authorized mechanism in Google Search Console.

If both exist, use the domain property for consolidated reporting and keep the
URL-prefix property as a separately labelled source where useful.

## Owner enablement steps

1. Sign in to Google Search Console with an account that owns or manages the
   verified property.
2. Select the existing property or create the preferred property.
3. Complete Google's verification flow without sharing DNS credentials in this
   repository.
4. Confirm the verified property can read Search Analytics and URL Inspection.
5. In GSC Wizard, connect the same Google identity with the Search Console
   scope.
6. Register the exact property identifier.
7. For read-only analysis, grant read-only access where sufficient.
8. For sitemap submission or property creation through GSC Wizard, use full
   Search Console access under the owner's normal approval process.
9. Confirm a 28-day performance read and a sitemap listing after registration.

Do not grant edit, ownership or DNS access merely to run this analysis.

## Access verification checklist

| Check | Required evidence |
| --- | --- |
| Correct property identifier | Exact URL-prefix or domain property visible |
| Ownership/access level | Owner or least-privilege delegated access shown |
| Search Analytics | Non-error response with a settled date range |
| Search type | Web selected explicitly |
| Sitemap report | Submitted sitemap and last-download state visible |
| URL Inspection | Quota shown and representative URL inspectable |
| GSC Wizard registration | Exact property returned by the property list |
| Source date | Latest settled date recorded for every report |

## Current sitemap URL to validate

`https://techcarbonworks.com/sitemap.xml`

Do not submit it until the correct property is confirmed and the property owner
approves the external write.

## Export fallback

If direct MCP registration remains unavailable, the owner can export:

1. Performance by Queries.
2. Performance by Pages.
3. Query + Page rows where available.
4. Countries.
5. Devices.
6. Search appearance.
7. Sitemaps report.
8. URL Inspection results for priority pages.

Use explicit start/end dates and label the export time. A CSV can be analyzed
with:

```powershell
python scripts/search-intelligence.py gsc --input queries-and-pages.csv --output ctr-opportunities.csv --cannibalization-output cannibalization-candidates.csv
```

Required columns: `query,page,clicks,impressions,ctr,position`.
