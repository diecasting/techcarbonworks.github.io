# Measurement and Monitoring Plan

## Data sources

| Source | Purpose | Current state |
| --- | --- | --- |
| Google Search Console | Queries, pages, countries, devices, CTR, position, indexing, sitemap | Property unavailable |
| GA4 | On-site behavior and RFQ event reach | Not connected to analysis account |
| Formspree/provider | Delivery state | No test authorized |
| CRM | Qualification, opportunity, won business | Unavailable |
| Hosting/analytics | 5xx, 404, asset and deployment health | Public checks available |
| AI-search observation log | Platform-specific citation evidence | Not established |

## Day 0

Record:

- production commit `49c5d8d`;
- deployment date and run;
- current 74-URL sitemap inventory;
- all sitemap HTTP results;
- canonical/robots configuration;
- priority URL inventory;
- Search Console access state;
- analytics and RFQ limitations;
- evidence register status;
- data-source export timestamps.

The current Day 0 search and conversion baseline is **UNAVAILABLE**.

Historical Phase 2A rows may be attached as a pre-release reference, clearly
labelled by their original dates.

## Day 7

When Search Console access exists:

- sitemap downloaded and pending/error state;
- URL Inspection for the seven priority URLs;
- indexing verdicts;
- newly observed query-page rows;
- crawl or canonical issues;
- country/device anomalies.

Until then:

- recheck critical HTTP status;
- confirm robots, sitemap and evidence noindex;
- confirm analytics remains disabled;
- record any code or content changes.

## Day 28

Compare equal-length settled windows:

- clicks;
- impressions;
- CTR;
- average position;
- visible query count;
- priority commercial pages;
- engineering guides;
- query-page ownership;
- country and device split;
- RFQ events only if approved and active;
- delivery and qualification only from approved provider/CRM sources.

Apply the CTR framework rather than assuming deployment caused a change.

## Day 56

Evaluate:

- sustained index coverage;
- commercial query ownership;
- cluster-level growth;
- cannibalization changes;
- guide-to-service progression;
- RFQ behavior;
- qualified inquiry trend where measurable;
- earned mentions and referral quality;
- AI-search citation observations;
- seasonal or release-change confounders.

## Monitoring cadence

| Cadence | Check |
| --- | --- |
| Daily | Critical uptime, 5xx/404, sitemap accessibility |
| Weekly | Search Console anomalies, indexing changes, RFQ technical health |
| Monthly | Query/page opportunities, CTR review, cannibalization, country/device |
| Quarterly | URL inventory, orphan links, evidence register, backlink prospects |
| Per release | Build, schema, SEO, growth, release checks and post-deploy verification |

## Reporting rules

- Name every source, date range and metric unit.
- CTR is a percentage in reports.
- Lower average position is better.
- Search Console rows are top/anonymised rows, not complete demand.
- Estimates must be labelled as estimates.
- Observations must be separated from interpretation.
- Do not claim causal SEO impact without a credible comparison and change log.
