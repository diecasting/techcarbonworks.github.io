# Search Opportunity Research

## Evidence standard

This phase uses three evidence classes:

- **A - first-party historical:** pre-release Search Console rows preserved in
  Phase 2A, with explicit dates.
- **B - public observable:** live production pages and public search-result
  snippets inspected on 2026-11-30.
- **C - desk hypothesis:** a logical content or architecture opportunity that
  still requires query-level validation.

No search volume, CPC, traffic forecast or ranking is invented. Public search
results are not a complete SERP snapshot.

## Historical first-party baseline

The Phase 2A direct Search Console data covered:

- comparison: 2026-10-01 to 2026-10-28, PT;
- current: 2026-10-29 to 2026-11-26, PT;
- search type: web.

These figures predate the Phase 1-2C production deployment. They are useful for
finding starting points, not for measuring release impact.

| Page | Clicks | Impressions | CTR | Average position |
| --- | ---: | ---: | ---: | ---: |
| Forged-carbon guide | 2 | 1,734 | 0.115% | 13.97 |
| Shapes hub | 1 | 208 | 0.481% | 33.44 |
| Prototyping | 0 | 218 | 0% | 27.85 |
| CNC | 1 | 113 | 0.885% | 26.29 |
| Robotics | 0 | 99 | 0% | 12.59 |
| UAV | 3 | 173 | 1.734% | 26.59 |
| Custom parts | 4 | 309 | 1.294% | 26.70 |
| Prepreg versus wet layup | 4 | 425 | 0.941% | 12.18 |

Source: Phase 2A direct Search Console page rows, cited in
`docs/seo-growth/phase-2a/01-search-performance-and-keyword-map.md`.

## Opportunity clusters

| Cluster | Evidence | Existing owner | Gap or action | Confidence |
| --- | --- | --- | --- | --- |
| Custom carbon fiber manufacturing | Historical 309 impressions on custom-parts hub; public supplier results emphasize design support, tooling and low-to-high volume | `/custom-carbon-fiber-parts-manufacturer/` and `/carbon-fiber-manufacturing-services/` | Refresh query data; review commercial-to-technical handoff and RFQ proof | A/B |
| Carbon fiber CNC machining | Historical CNC page visibility weakened; public results emphasize heat, delamination, tooling and clean edges | `/cnc-machining-carbon-fiber-parts/` | Consider a technical section or brief on machining defects and drawing inputs after current data arrives | A/B |
| Prototyping and rapid tooling | Historical 218 impressions, zero clicks | `/carbon-fiber-prototyping-services/` | Determine whether the ranking depth is intent mismatch, weak snippet or broad competition | A |
| Carbon fiber shapes, tubes and plates | Historical shapes hub 208 impressions and weak position; public supplier pages emphasize sheet, tube, rod and custom parts | `/carbon-fiber-shapes/` | Improve specification content within the hub before adding URLs | A/B |
| Robotic arm and robot links | Historical robotics page 99 impressions at position 12.59 with zero clicks; public results show specialist custom-composite robotics suppliers | `/robotics-carbon-fiber-parts-manufacturer/`, `/carbon-fiber-robotic-arm-components/`, `/blog/carbon-fiber-robot-arm-design/` | Verify which URL Google prefers and whether the commercial child has acquired component queries | A/B |
| UAV and drone structures | Historical UAV page 173 impressions and 3 clicks; public results emphasize frame loads, manufacturing, materials and integration | UAV hub, UAV structures child, drone-frame guide | Verify query ownership by page and add evidence only where current queries justify it | A/B |
| DFM review | Public SAE materials describe structured design rules for prepreg CFRP | `/carbon-fiber-design-for-manufacturability/` | Make the current framework more answerable with concise rules, exceptions and buyer inputs | B/C |
| Material selection | Public manufacturer and academic sources show material choice depends on load, process, environment and validation | `/blog/carbon-fiber-material-selection-guide/` | Validate query acquisition; link material decisions to DFM and relevant service pages | B |
| Inserts, joints and tolerance | Existing robot, UAV and DFM pages explicitly cover inserts, datums and validation | DFM, robot/UAV guides, CNC | Potential focused brief only if query data shows demand; avoid another broad engineering page now | C |
| Localized engineering content | German, French, Spanish and Japanese commercial pages exist; new DFM and engineering guides are English-only | Localized commercial pages | Use current country/language query data before translating; prioritize top commercial-intent pages | C |

## Public-result observations

Observed on 2026-11-30 through a public web-search tool:

- Custom-manufacturer results included
  [Real Carbon](https://realcarbon.com/),
  [Laminate Engineering](https://laminateengineering.com/about/) and
  [NikoCarbonWorks](https://reverb.com/shop/nikocarbonworks/about).
  Their snippets emphasize custom design, tooling, prototype support and
  low/high volume.
- CNC results included
  [TiRapid](https://tirapid.com/video/the-full-cnc-carbon-fiber-drone-body-manufacturing-reveal-tirapid/)
  and [Goodwinds Composites](https://www.thomasnet.com/company/goodwinds-composites-30601129/profile).
  Their visible topics included heat control, delamination risk, tight
  tolerances and dedicated composite machining.
- Robotic-component results included
  [CompositeX](https://compositex.com/others/) and a
  [Connova Group supplier profile](https://www.moldmakingtechnology.com/suppliers/connova-group).
  Visible positioning emphasized custom engineering, in-house prototyping and
  low-mass robotics.
- Shapes results included [Duflo](https://duflo.com/about-us/),
  [DragonPlate](https://dragonplate.com/company) and
  [Rock West Composites](https://www.compositesworld.com/suppliers/rock-west-composites).
  The query space mixes stock shapes with custom fabrication.
- DFM research included SAE technical material:
  [11 Rules of Design for Manufacturing CFRP Components](https://legacy.sae.org/publications/technical-papers/content/2016-01-2124/).

## Content decisions

### Improve before adding pages

- CNC machining.
- Prototyping.
- Carbon fiber shapes.
- Robotics and UAV cluster separation.
- Forged-carbon commercial handoff.

### Validate before writing

- Carbon fiber insert integration.
- Carbon fiber tube end fittings.
- Carbon fiber machining defects and delamination.
- Localized DFM or robotics/UAV guides.

### Do not create

- Another generic manufacturer page.
- Another generic CNC or prototyping page.
- Thin variants for every tube, plate, bracket or profile.
- Pages targeting unobserved keyword-volume assumptions.

## Success measures

Use current Search Console data to compare:

- impressions by query/page;
- CTR at a stable position;
- landing-page query ownership;
- percentage of priority URLs receiving impressions;
- RFQ starts and confirmed submissions if measurement is later approved.

Inquiry quality must be joined through CRM or provider data, not inferred from
page traffic.
