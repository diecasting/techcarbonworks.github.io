# Phase 2A Implementation Changelog

## Commercial pages and metadata

- Homepage title changed from brand-only to
  `Custom Carbon Fiber Parts Manufacturer | TechCarbonWorks`.
- Custom-parts title adds OEM intent.
- Manufacturing services title adds autoclave intent.
- Prototyping, mold making, CNC, finishing, robotics, UAV, shapes and forged
  guide titles were rewritten for observed commercial intent.
- English robotics and UAV descriptions were rewritten to name concrete
  component families and RFQ review.
- All 42 Phase 1 translated metadata warnings were resolved through targeted
  edits; the current local audit reports zero warnings.
- Native metadata added for German, Spanish, French and Japanese mold-making,
  prototyping and CNC pages that previously used English metadata.

## New commercial pages

- Added `/carbon-fiber-robotic-arm-components/`.
- Added `/carbon-fiber-uav-frames-and-structures/`.
- Added a reusable solution-page layout with commercial hero, breadcrumb,
  technical article and RFQ block.
- Added both URLs to the English header and footer industry menus.
- Registered both URLs as Service entities with visible FAQ schema.

## Content and internal linking

- Robotics hub links to the robotic-arm component guide near the top and CTA.
- UAV hub links to the UAV frame-and-structure guide near the top and CTA.
- Shapes hub adds a shape-selection table with anchored links, UAV guide,
  robotic-arm guide and prototyping path.
- Forged guide links to the shapes hub and direct RFQ.
- Cost guide links to both new component guides and direct RFQ.
- Prepreg guide now routes readers to prototyping and RFQ instead of email only.
- Removed the stale reference to a “main WordPress site.”
- New pages connect to relevant CNC, mold-making, prototyping, shapes and RFQ
  pages.

## UX and conversion

- New commercial pages provide explicit RFQ checklists and confidentiality/file
  caveats.
- Blog conversion points now expose a form route.
- New pages use the existing localized, source-attributed RFQ component.
- No external form, endpoint, credential or account configuration changed.

## Technical presentation

- Added responsive solution-page styling.
- Mobile tables continue to scroll inside the content column.
- Breadcrumbs are visible on new commercial pages.
- Internal link renderer preserves translated routes and English-only blog
  paths.

## Preserved

- No existing image was deleted.
- No production branch, DNS, hosting, CDN, secret or account setting changed.
- Phase 1 assets, branch and commit remain intact.
