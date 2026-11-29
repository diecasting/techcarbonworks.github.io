# Post-Release Search Measurement Plan

## Evidence rules

- Search Console query rows are top rows and omit anonymised queries.
- GSC Wizard metrics are unavailable until the connector accepts the property.
- GA4 and CRM data are currently unavailable.
- Observed data, derived calculations and interpretations must be labelled
  separately.
- Low-volume query movement should not drive sweeping conclusions.

## Day 0 release baseline

Capture:

- merged commit and deployment timestamp;
- production sitemap URL and last-modified response;
- status/canonical/robots for every critical URL;
- sitemap URL count by language;
- new indexable URL count;
- noindex URL list;
- representative JSON-LD types;
- RFQ field state and confirmation destination;
- GA4 measurement ID and analytics flag state;
- Search Console 28-day and 56-day pre-release baseline;
- stored form lead count only if available from an authorized internal report.

## Day 7 technical window

Review:

- 4xx/5xx requests from hosting or logs where available;
- Search Console URL Inspection for representative new pages;
- sitemap discovery and language child sitemap health;
- robots and canonical regressions;
- crawl anomalies;
- RFQ rendering;
- analytics event syntax/load errors if activated;
- unexpected content or redirect changes.

Do not infer ranking success from initial crawl status.

## Day 28 search window

Compare the same settled 28-day length before and after:

- impressions;
- clicks;
- CTR;
- average position;
- query count;
- landing-page clicks and impressions;
- non-brand visibility if branded keywords are configured;
- new query-to-page mappings;
- commercial-page RFQ starts;
- confirmed RFQ pages;
- qualified inquiries from CRM if available.

Cluster reporting:

- DFM and engineering review;
- custom parts;
- manufacturing and material selection;
- CNC;
- prototyping;
- robotics;
- UAV;
- shapes/forged/finishing.

## Day 56 evaluation

- Compare each cluster with the Day 0 baseline and Day 28 period.
- Check whether new guides acquire queries distinct from commercial pages.
- Check commercial pages for increased impressions without corresponding clicks.
- Review the shapes and factory/custom query overlap.
- Review robotics and UAV query-to-page ownership.
- Review material-selection query quality.
- Compare DFM page queries with custom-parts and prototyping queries.
- Review RFQ starts and confirmed pages without claiming qualified lead growth.
- Record any Google update or site change that overlaps the measurement window.

## Recommended interpretation

| Observation | Interpretation | Next action |
| --- | --- | --- |
| Impressions rise, position stable, CTR falls | Snippet or SERP-feature issue | Rewrite title/description and compare |
| Guide gets clicks but commercial page does not | Weak handoff | Strengthen contextual path |
| Guide and service both rank for same query | Intent overlap | Differentiate or consolidate |
| Commercial page rises but RFQ starts do not | Message/trust/conversion issue | Review page and form |
| New URL remains not indexed after reasonable recrawl | Technical or crawl issue | Inspect before changing content |
| Analytics events missing | Tracking/consent/implementation issue | Run QA cases |

## Reporting units

- Search Console CTR is a percentage, not a fraction.
- Position lower is better.
- GA4 engagement and bounce rates are fractions.
- Lead quality remains a CRM/business metric, not a GA4 event.
- AI assistant referrals are separately measured only where a distinct referrer
  exists; Google AI surfaces do not.
