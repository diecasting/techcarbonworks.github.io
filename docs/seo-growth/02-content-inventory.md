# Page and Content Inventory

## Inventory summary

Before Phase 1 there were 69 Markdown files. Phase 1 adds four localized
thank-you pages, bringing the source inventory to 73 files:

- English: 21
- German: 13
- Spanish: 13
- French: 13
- Japanese: 13

The build currently generates 57 HTML pages per language before excluding
redirect aliases from the human-page count. The local audit checks 97
non-redirect rendered pages.

## Commercial and service pages

| Content cluster | Language variants | English body words | Live route |
| --- | ---: | ---: | --- |
| Homepage / custom manufacturer hub | 5 | 3,741 | `/` |
| Carbon fiber manufacturing services | 5 | 2,650 | `/carbon-fiber-manufacturing-services/` |
| Custom carbon fiber parts | 5 | 2,542 | `/custom-carbon-fiber-parts-manufacturer/` |
| CNC machining | 5 | 2,744 | `/cnc-machining-carbon-fiber-parts/` |
| Prototyping | 5 | 3,037 | `/carbon-fiber-prototyping-services/` |
| Mold making | 5 | 3,095 | `/carbon-fiber-mold-making-service/` |
| Carbon fiber shapes | 5 | 1,567 | `/carbon-fiber-shapes/` |
| Surface finishing and coating | 1 | 1,122 | `/carbon-fiber-surface-finishing-coating-service/` |
| UAV components | 5 | 1,468 | `/uav-carbon-fiber-components-manufacturer/` |
| Aerospace parts | 5 | 1,489 | `/aerospace-carbon-fiber-parts-manufacturer/` |
| Motorsport parts | 5 | 1,454 | `/motorsport-carbon-fiber-parts-manufacturer/` |
| Robotics parts | 5 | 1,417 | `/robotics-carbon-fiber-parts-manufacturer/` |
| Request a quote | 5 | 1,215 | `/request-a-quote/` |
| Thank you | 5 | 93 | `/thank-you/` |

Word counts are approximate body-text token counts and exclude front matter.

## Editorial resources

The six English technical guides each contain roughly 1,700–1,840 body words:

- `/blog/carbon-fiber-part-cost-guide/`
- `/blog/carbon-fiber-surface-finishes/`
- `/blog/carbon-fiber-vs-aluminum-parts/`
- `/blog/forged-carbon-fiber-guide/`
- `/blog/how-carbon-fiber-parts-are-made/`
- `/blog/prepreg-vs-wet-layup/`

The blog hub is English-only. This is a deliberate current architecture, but
it limits the resource layer's usefulness to German, Spanish, French and
Japanese buyers.

## Coverage strengths

- Broad commercial service coverage from prototyping through production.
- Dedicated industry pages for UAV, aerospace, motorsport and robotics.
- Technical process content covering prepreg, wet layup, forged carbon,
  finishing, cost and aluminum substitution.
- Five-language service and RFQ coverage.
- Visible FAQ sections and matching FAQ structured data.

## Coverage gaps

- No dedicated industrial-equipment page despite the homepage naming that
  industry.
- No verifiable certificate, facility, equipment or case-study pages with
  document identifiers or original proof.
- No author or engineering reviewer profile.
- Surface finishing is the only service page without translated siblings.
- Several translated service files retain English titles and descriptions,
  weakening local-language search presentation.
- No public glossary, material-selection hub or project-brief template that
  could earn references and answer AI-search questions.
- No customer-approved case studies with measurable design, process and
  outcome evidence.

## Content-quality risks

- Many strong operational claims are stated with confidence but have no
  in-repository source document, certificate number, lab report or dated
  evidence.
- “Representative” case content is appropriately labelled representative, but
  should not be reused as a real customer proof point.
- Some translations are longer than search-snippet guidance; 42 local metadata
  warnings remain, mostly in translated descriptions and long translated
  titles.
