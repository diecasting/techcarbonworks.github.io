# GSC Evidence and Cannibalization Prevention

## GSC integration gap

GSC Wizard content-group, opportunity, CTR and cannibalization tools remain
unavailable with `INVALID_ARGUMENT`. Direct Google Search Console Search
Analytics remains readable and was used for the Phase 2B evidence below.

The historical aggregate baseline remains:

| Metric | Previous 28 days | Current 28 days |
| --- | ---: | ---: |
| Clicks | 70 | 47 |
| Impressions | 6,824 | 6,282 |
| CTR | 1.026% | 0.748% |
| Average position | 17.16 | 21.52 |

Dates: 2026-10-01 to 2026-10-28 and 2026-10-29 to 2026-11-26, PT.

## Phase 2B query evidence

Direct Search Console phrase aggregates over the same windows:

| Phrase cluster | Previous impressions / position | Current impressions / position | Current clicks |
| --- | --- | --- | ---: |
| carbon fiber parts | 107 / 44.95 | 82 / 49.24 | 0 |
| carbon fiber CNC | 18 / 42.67 | 6 / 55.17 | 0 |
| carbon fiber prototyping | 303 / 29.75 | 227 / 28.35 | 0 |
| robot | 8 / 6.63 | 5 / 35.40 | 0 |
| drone | 12 / 38.75 | 6 / 8.33 | 0 |
| carbon fiber material | 7 / 16.43 | 7 / 38.14 | 0 |
| carbon fiber design | 0 / 0 | 2 / 28.50 | 0 |

These are phrase-contains aggregates over visible queries. They are small
samples and do not measure total demand. The direct rows justify content
coverage and differentiation, not a forecast.

## Page-level context

The current page rows provide broader context:

- CNC page: 113 impressions, 1 click, position 26.29.
- Prototyping page: 218 impressions, 0 clicks, position 27.85.
- Robotics page: 99 impressions, 0 clicks, position 12.59.
- UAV page: 173 impressions, 3 clicks, position 26.59.
- Custom-parts page: 309 impressions, 4 clicks, position 26.70.
- Forged guide: 1,734 impressions, 2 clicks, position 13.97.

Pages can receive impressions from many phrases that are not represented by a
single query row. The implementation therefore strengthens page-level intent
and linking rather than creating exact-match variants.

## Existing cannibalization evidence

| Query | Competing pages | Named impressions | Phase 2B boundary |
| --- | --- | ---: | --- |
| carbon fiber shapes | Forged guide 277; shapes hub 110 | 387 | Keep forged as material guide and shapes as commercial hub |
| carbon fiber factory custom | Custom parts, shapes, finishing, motorsport, manufacturing | 197 | Custom parts remains the main manufacturer page |
| carbon fiber prototyping | Prototyping hub, shapes, forged and process articles | 234 | Prototyping hub remains commercial owner |
| carbon fiber finish | Finishes guide and finishing service | 152 | Guide owns education; service owns quote intent |

## New intent boundaries

### DFM versus custom manufacturing

`/carbon-fiber-design-for-manufacturability/` owns pre-tooling engineering
review. `/custom-carbon-fiber-parts-manufacturer/` owns manufacturing the part.
The DFM page links to the manufacturing page rather than targeting broad
“manufacturer” terms.

### Robot design versus robot-arm service

`/blog/carbon-fiber-robot-arm-design/` owns information-seeking design
questions. `/carbon-fiber-robotic-arm-components/` owns component sourcing and
RFQ intent. Both link to each other.

### Drone-frame design versus UAV component service

`/blog/carbon-fiber-drone-frame-design/` owns architecture and engineering
selection. `/carbon-fiber-uav-frames-and-structures/` owns component
manufacturing and RFQ intent.

### Material selection versus individual material guides

The new material guide owns “how to choose.” The prepreg and forged guides own
their specific process/material explanations. Links point to the appropriate
guide instead of duplicating it.

## No unsupported cannibalization claims

The Phase 2B changes have not been deployed or recrawled. No claim is made that
Google has changed its preferred URL or stabilized query ownership.
