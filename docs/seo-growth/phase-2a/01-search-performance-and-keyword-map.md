# Search Performance and Commercial Keyword Map

## Data sources and limitations

Primary data comes from the Google Search Console Search Analytics connector,
Web search type, for:

- current window: 2026-10-29 to 2026-11-26, PT;
- comparison window: 2026-10-01 to 2026-10-28, PT.

The GSC Wizard analysis tools returned `INVALID_ARGUMENT` for both URL-prefix
and domain property forms. No GSC Wizard opportunity, CTR-curve,
cannibalization, decay or CrUX result is presented. Tables below use direct
Search Console aggregate calls or page rows only.

Search Console query rows are top rows and exclude anonymised queries. Cluster
sums using a `contains` filter are directional, not complete demand totals.

## Overall performance

| Metric | Previous 28 days | Current 28 days | Change |
| --- | ---: | ---: | ---: |
| Clicks | 70 | 47 | -23 (-32.9%) |
| Impressions | 6,824 | 6,282 | -542 (-7.9%) |
| CTR | 1.026% | 0.748% | -0.278 pp |
| Average position | 17.164 | 21.525 | 4.36 worse |

The decline is broader than a single dominant query. It combines weaker CTR on
the homepage and several technical guides, a reduction in CNC and prototyping
visibility, and weaker rankings for aerospace and factory-related phrases.

## Page movement

| Page | Previous clicks / impressions / position | Current clicks / impressions / position | Diagnosis |
| --- | --- | --- | --- |
| `/` | 10 / 77 / 5.66 | 4 / 104 / 8.15 | More impressions, fewer clicks and weaker average position |
| `/blog/prepreg-vs-wet-layup/` | 5 / 534 / 9.41 | 4 / 425 / 12.18 | Lost impressions and average position |
| `/custom-carbon-fiber-parts-manufacturer/` | 5 / 451 / 24.42 | 4 / 309 / 26.70 | Core commercial page lost visibility |
| `/uav-carbon-fiber-components-manufacturer/` | 1 / 215 / 16.16 | 3 / 173 / 26.59 | Clicks improved, ranking range weakened |
| `/blog/forged-carbon-fiber-guide/` | 4 / 1,395 / 12.81 | 2 / 1,734 / 13.97 | Large informational visibility, weak CTR |
| `/blog/carbon-fiber-part-cost-guide/` | 3 / 278 / 13.68 | 2 / 216 / 22.84 | CTR and ranking declined |
| `/blog/carbon-fiber-surface-finishes/` | 3 / 398 / 20.12 | 2 / 404 / 19.48 | Position improved slightly; clicks fell |
| `/carbon-fiber-mold-making-service/` | 2 / 71 / 13.85 | 0 / 75 / 22.91 | Lost clicks and rank |
| `/carbon-fiber-shapes/` | 2 / 50 / 27.04 | 1 / 208 / 33.44 | Impressions increased, rank weakened |
| `/cnc-machining-carbon-fiber-parts/` | 2 / 273 / 19.52 | 1 / 113 / 26.29 | Significant visibility loss |
| `/carbon-fiber-prototyping-services/` | 1 / 464 / 24.49 | 0 / 218 / 27.85 | Impressions and rank declined |
| `/robotics-carbon-fiber-parts-manufacturer/` | 1 / 152 / 13.76 | 0 / 99 / 12.59 | Position improved; CTR became zero |
| `/request-a-quote/` | 0 / 9 / 3.33 | 1 / 30 / 30 | More visibility and a click, but average position fell sharply |

Rows are from direct `query_search_analytics` page rows for each window.

## Commercial cluster movement

These are phrase-contains aggregates and may overlap other clusters.

| Cluster filter | Previous impressions / position | Current impressions / position | Current clicks | Commercial reading |
| --- | --- | --- | ---: | --- |
| carbon fiber parts | 107 / 44.95 | 82 / 49.24 | 0 | High intent, weak visibility |
| carbon fiber manufacturer | 1 / 11 | 6 / 65.50 | 0 | Tiny named demand, severe rank weakness |
| custom carbon fiber | 20 / 38.25 | 106 / 44.01 | 0 | Demand expanded, ranking did not keep up |
| carbon fiber prototyping | 303 / 29.75 | 227 / 28.35 | 0 | Impressions fell while rank improved |
| carbon fiber shape | 94 / 19.19 | 373 / 20.42 | 0 | Strong impression growth, major CTR opportunity |
| forged carbon | 436 / 15.47 | 661 / 15.26 | 0 | High impression base, no clicks |
| carbon fiber finish | 93 / 32.05 | 145 / 31.32 | 0 | Growing visibility with weak CTR |
| carbon fiber CNC | 18 / 42.67 | 6 / 55.17 | 0 | Visibility loss |
| carbon fiber mold | 23 / 47.74 | 52 / 41.40 | 0 | Impression growth, still deep |
| prepreg | 87 / 24.03 | 96 / 28.34 | 0 | Stable impressions, weaker rank |
| aerospace | 13 / 7.31 | 44 / 58.14 | 0 | More named impressions but substantially weaker position |
| autoclave | 1 / 12 | 31 / 8.42 | 0 | Small but high-position opportunity |
| carbon fiber factory | 358 / 30.46 | 176 / 48.27 | 0 | Major decline in both impressions and position |

## Highest-value observed queries

| Query | Impressions | Clicks | Position | Mapped page |
| --- | ---: | ---: | ---: | --- |
| carbon fiber shapes | 362 | 0 | 20.44 | Forged guide and shapes hub |
| forged carbon fiber | 314 | 0 | 13.79 | Forged guide |
| carbon fiber prototyping | 227 | 0 | 28.35 | Prototyping hub |
| carbon fiber finish | 135 | 0 | 31.38 | Surface-finishes guide and service page |
| forged carbon | 110 | 0 | 17.42 | Forged guide |
| carbon fiber factory custom | 109 | 0 | 40.94 | Split across five pages |
| carbon fiber coating solutions | 50 | 0 | 20.98 | Finishing service |
| what is forged carbon fiber | 47 | 0 | 15.04 | Forged guide |
| carbon fiber density vs aluminum | 36 | 0 | 18.00 | Carbon-vs-aluminum guide |
| is carbon fibre expensive | 36 | 0 | 70.94 | Cost guide |

No query row is a complete keyword universe. The list identifies observed
opportunity, not total market demand.

## Commercial keyword-to-URL map

| Intent group | Primary URL | Secondary/supporting URL | Decision |
| --- | --- | --- | --- |
| Custom carbon fiber parts / manufacturer | `/custom-carbon-fiber-parts-manufacturer/` | Homepage | Improve and keep as commercial hub |
| Carbon fiber manufacturing / fabrication / OEM | `/carbon-fiber-manufacturing-services/` | Custom-parts page | Improve process positioning; avoid separate generic page |
| Carbon fiber prototyping | `/carbon-fiber-prototyping-services/` | Shapes and manufacturing pages | Improve; do not create another generic prototype page |
| CNC machining | `/cnc-machining-carbon-fiber-parts/` | Manufacturing and shapes | Improve technical specificity |
| Mold making / tooling | `/carbon-fiber-mold-making-service/` | Forged guide and manufacturing | Improve; no duplicate tooling page yet |
| Carbon fiber shapes / profiles / tubes / plates | `/carbon-fiber-shapes/` | Forged guide for material choice | Improve hub and differentiate the informational guide |
| Surface finishing / coating | `/carbon-fiber-surface-finishing-coating-service/` | Surface-finishes guide | Improve visual selection and internal links |
| UAV frames / drone structures | `/carbon-fiber-uav-frames-and-structures/` | UAV parent page | New focused child page |
| UAV components | `/uav-carbon-fiber-components-manufacturer/` | UAV frames child page | Retain as industry hub |
| Robotic arm components | `/carbon-fiber-robotic-arm-components/` | Robotics parent page | New focused child page |
| Robotics components | `/robotics-carbon-fiber-parts-manufacturer/` | Robotic-arm child page | Retain as industry hub |
| Aerospace parts | `/aerospace-carbon-fiber-parts-manufacturer/` | Manufacturing and CNC | Retain; strengthen evidence before major claims |
| Motorsport parts | `/motorsport-carbon-fiber-parts-manufacturer/` | Finishing and prototyping | Retain; improve with verified program evidence |
| Autoclave manufacturing | `/carbon-fiber-manufacturing-services/` | UAV, aerospace, racing content | Optimize as process section, not a separate unsupported page |
| Forged carbon material | `/blog/forged-carbon-fiber-guide/` | Mold-making and custom-parts service | Retain informational intent and route to quote |

## Positioning decisions

- Do not create separate pages for “manufacturing,” “fabrication,” and “OEM
  manufacturing” without a distinct product or buyer intent.
- Do not create a generic robotics supplier page; the existing industry hub
  plus the new arm-component page is enough.
- Do not create a generic UAV supplier page; the existing UAV hub plus the new
  frame-structure page is enough.
- The shapes hub should own commercial shape-manufacturing intent. The forged
  article should own material-choice and appearance intent.
