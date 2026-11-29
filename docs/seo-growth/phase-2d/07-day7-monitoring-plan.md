# Day 7 Monitoring Plan

## First 24 hours

- Check homepage, robots and sitemap.
- Check the 13 required commercial/content routes.
- Confirm `/quality-documentation/` remains noindex.
- Confirm sitemaps exclude evidence, confirmation, tags and categories.
- Confirm no `analytics-events` script is present.
- Check the Formspree endpoint remains configured without submitting.
- Investigate any 5xx, widespread 404, TLS or deployment error immediately.

## Day 7 technical review

Record:

- hosting and deployment status;
- homepage and critical URL status;
- sitemap index and five child sitemap status;
- sitemap page count;
- robots changes;
- canonical regressions;
- unexpected redirects;
- internal-link failures;
- asset errors;
- mobile navigation or form failures;
- new Search Console errors when property access exists.

## Search observations

When Search Console access exists, record:

- sitemap discovery date;
- crawl and indexing verdict for the seven priority URLs;
- Page Indexing status and reasons;
- query/page impressions for the first settled days;
- early errors by device and country.

Do not interpret:

- "Discovered, currently not indexed" on Day 7 as permanent failure;
- zero rows for a low-volume new URL as zero demand;
- a ranking fluctuation as a content failure;
- a sitemap fetch as indexing.

## RFQ technical review

- Confirm the six RFQ routes still render one form.
- Compare required fields and file types with the Day 0 contract.
- Confirm localized confirmation destinations.
- Confirm confirmation pages remain noindex.
- Review approved Formspree delivery evidence only if an external test was
  separately authorized.

## Analytics review

While the flag remains false:

- confirm no RFQ event script is emitted;
- confirm form function is unchanged.

If a future approved activation exists:

- inspect DebugView/Realtime for event naming;
- verify duplicate prevention;
- verify no PII;
- verify direct thank-you visits do not create confirmation events;
- compare events with approved delivery evidence.

## Escalation criteria

Escalate for:

- 5xx on a critical URL;
- incorrect canonical or robots directives across multiple pages;
- malformed or inaccessible sitemap;
- evidence page becoming indexable;
- RFQ endpoint or confirmation regression;
- any unapproved analytics transmission;
- page-level mobile overflow that blocks navigation or form use.
