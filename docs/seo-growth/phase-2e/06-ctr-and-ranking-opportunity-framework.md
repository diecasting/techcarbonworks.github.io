# CTR and Ranking Opportunity Framework

## Purpose

Rank potential opportunity consistently without pretending that impressions,
traffic or rankings alone prove business value.

## Required Search Console fields

Minimum usable export:

```text
query,page,clicks,impressions,ctr,position
```

Recommended segmentation:

- date;
- country;
- device;
- search type;
- search appearance.

Use settled data. Search Console normally lags two to three days.

## Analytical process

1. Establish equal-length baseline and current windows.
2. Exclude branded rows when assessing non-branded opportunity.
3. Group query-page rows by intent and cluster.
4. Segment position into empirical bands rather than applying one CTR target.
5. Compare each row with the median CTR of comparable rows in its band.
6. Prioritize high impressions, stable position and meaningful CTR gaps.
7. Treat positions 8-20 as a review band, not an automatic opportunity.
8. Validate that the landing page answers the query rather than only matching
   the term.
9. Check whether multiple URLs compete for the query.
10. Convert only approved actions into a content or metadata brief.

## Repeatable command

```powershell
python scripts/search-intelligence.py gsc `
  --input query-page.csv `
  --output ctr-opportunities.csv `
  --cannibalization-output cannibalization-candidates.csv `
  --min-impressions 20
```

The script uses the site export's own median CTR for each empirical position
band. A row is flagged when:

- it is at position 8-20; or
- it has at least the configured impression floor and its CTR is below 60% of
  the band median.

The 60% threshold is an explicitly provisional triage rule, not a performance
target or forecast.

## Historical candidate review

These are pre-release Phase 2A metrics, not current results:

| Page | Impressions | Clicks | CTR | Position | Review reason |
| --- | ---: | ---: | ---: | ---: | --- |
| Forged-carbon guide | 1,734 | 2 | 0.115% | 13.97 | Largest historical visibility base with weak clicks |
| Shapes hub | 208 | 1 | 0.481% | 33.44 | Visibility increased while ranking was deep |
| Prototyping | 218 | 0 | 0% | 27.85 | Commercial intent with no clicks |
| CNC | 113 | 1 | 0.885% | 26.29 | Core service with broad visibility loss |
| Robotics | 99 | 0 | 0% | 12.59 | Strong position range but no clicks |
| UAV | 173 | 3 | 1.734% | 26.59 | Best historical CTR among these commercial examples, weaker position |
| Custom parts | 309 | 4 | 1.294% | 26.70 | Primary commercial hub at page-three depth |
| Prepreg versus wet layup | 425 | 4 | 0.941% | 12.18 | Visible informational page with weak CTR |

Phase 2A already changed several titles and descriptions after these rows were
recorded. Current query/page data is required before any further rewrite.

## Brief template

### Query and URL

- Query:
- URL:
- Intent:
- Current title:
- Current description:
- Position band:
- Impressions:
- CTR:
- Comparison source:

### Diagnosis

- Is the page the correct intent owner?
- Does the title answer the query before the brand?
- Does the description promise specific value?
- Is the page differentiated from another competing URL?
- Is a search feature or weak ranking the more likely cause?

### Proposed change

- Title:
- Description:
- H1/content action:
- Internal-link action:
- Evidence or claim dependency:

### Validation

- Baseline date range:
- Expected visible signal:
- Recheck date:
- Cannibalization check:
- Conversion metric, if available:

## Priority formula

Use a documented score rather than a predicted click number:

| Dimension | Weight |
| --- | ---: |
| Commercial relevance | 30% |
| Evidence strength | 20% |
| Impression base | 15% |
| CTR or ranking gap | 15% |
| Conversion proximity | 10% |
| Effort and risk | 10% |

Scores from 1 to 5. Report the component scores. Do not convert the weighted
score into guaranteed traffic or revenue.

## Decision rules

- No metadata rewrite from a single low-volume query.
- No commercial rewrite without checking the page's full query mix.
- No new URL when an existing page answers the same intent.
- No CTR conclusion if average position moved substantially.
- No SEO impact attribution to deployment without a suitable time window and
  change history.
