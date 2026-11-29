# Prioritized Implementation Backlog

## Priority key

- P0: correctness, indexing or lead-loss risk.
- P1: high expected commercial or technical impact.
- P2: useful optimization after the foundation is stable.

## Completed in Phase 1

| ID | Priority | Work | Evidence |
| --- | --- | --- | --- |
| TCW-001 | P0 | Remove invalid Product structured data from service pages | Google flagged missing offer/review fields; local schema audit now passes |
| TCW-002 | P0 | Replace 43 broken legacy blog links | Growth audit found one missing internal route before fix; zero after fix |
| TCW-003 | P0 | Repair false-positive schema validation | Schema checker now reads 350 JSON-LD blocks |
| TCW-004 | P0 | Add legacy blog and prepreg article aliases | Hugo aliases generated for confirmed old URLs |
| TCW-005 | P1 | Localize RFQ confirmation and attribution | German, Spanish, French and Japanese thank-you pages generated |
| TCW-006 | P1 | Exclude thin taxonomy and confirmation pages from indexing/sitemap | `noindex` and custom sitemap validated |
| TCW-007 | P1 | Add responsive-image layout metadata | Intrinsic dimensions emitted on content images |
| TCW-008 | P1 | Complete metadata and entity schema | Organization on every page; WebPage for supporting pages |
| TCW-009 | P1 | Localize internal Markdown links | German output now points to German service pages while English-only blog stays English |
| TCW-010 | P1 | Expand repeatable audit | `scripts/growth-audit.py` added to CI |

## Phase 2 immediate priorities

| ID | Priority | Work | Owner input needed | Success evidence |
| --- | --- | --- | --- | --- |
| TCW-101 | P0 | Connect GA4 and define RFQ events | Analytics/account access | RFQ start, submit, confirmation and qualified event data |
| TCW-102 | P0 | Verify certification, equipment and tolerance claims | Company documents | Certificate IDs/scope, equipment evidence, approved claims |
| TCW-103 | P0 | Remove or redirect stale legacy sitemaps in Search Console | GSC UI access | `sitemap.xml` only, no stale 404 sitemap |
| TCW-104 | P1 | Build robotics intent page and refresh parent | Engineering review | 28/56-day page performance and RFQ starts |
| TCW-105 | P1 | Build UAV boom/arm/plate sub-intent pages | Engineering review | New pages indexed, query mapping and RFQ starts |
| TCW-106 | P1 | Rebuild carbon-fiber-shapes section by product shape | Product capability confirmation | Improved shape-query CTR and conversion path |
| TCW-107 | P1 | Refresh surface-finishing page with visual selector | Photography/finish specs | Engagement and quote CTA data |
| TCW-108 | P1 | Create evidence and methodology hub | Legal/quality approval | Indexed proof pages and external citations |
| TCW-109 | P1 | Shorten and localize translated metadata | Native review | Growth-audit metadata warnings fall below threshold |
| TCW-110 | P2 | Add approved author/reviewer profile | Named expert approval | Visible E-E-A-T and article attribution |

## Content backlog

1. UAV booms, arms and landing gear.
2. Robotics links, gantries and end-effector frames.
3. Carbon fiber tube selection guide.
4. Carbon fiber plate and sheet machining guide.
5. Autoclave bodywork versus decorative wet layup.
6. Which carbon fiber finish resists UV and wear.
7. CNC tolerance and inspection planning.
8. Tooling route by annual volume.
9. Metal-to-composite conversion checklist.
10. QMS, traceability and first-article evidence.

## Technical backlog

1. Add form analytics and server-side lead-status integration.
2. Add image responsive variants once the image pipeline is approved.
3. Add deployed link checking and schema validation to a scheduled workflow.
4. Add Core Web Vitals monitoring or CrUX reporting.
5. Review old WordPress URL inventory and redirect map.
6. Validate translated content parity and title uniqueness.
7. Add a synthetic check for form endpoint availability without submitting data.
