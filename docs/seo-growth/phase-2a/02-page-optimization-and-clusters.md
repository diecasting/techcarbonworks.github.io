# Page Optimization and Commercial Content Clusters

## Implemented page plan

| Page | Query evidence | Change | Status |
| --- | --- | --- | --- |
| Homepage | 104 impressions, 4 clicks, position 8.15; title was only the brand | Title now includes Custom Carbon Fiber Parts Manufacturer | COMPLETE AND VERIFIED |
| Custom parts | 309 impressions, 4 clicks | Added OEM to title; retained concise description | COMPLETE AND VERIFIED |
| Manufacturing services | Autoclave queries at position 8.42; 123 page impressions | Added autoclave intent to title | COMPLETE AND VERIFIED |
| Prototyping | 227 prototype-cluster impressions; page clicks fell to 0 | Retargeted title to prototyping and rapid tooling | COMPLETE AND VERIFIED |
| CNC machining | Page impressions fell from 273 to 113 | Changed title to explicit carbon fiber CNC machining service | COMPLETE AND VERIFIED |
| Mold making | Page clicks fell to 0 | Changed title to mold making and tooling services | COMPLETE AND VERIFIED |
| Shapes | 373 cluster impressions; commercial hub at position 29 for the main query | New shape-selection table, anchor paths and cluster links | COMPLETE AND VERIFIED |
| Surface finishing | 145 finish-cluster impressions | Clarified finishing and coating service title | COMPLETE AND VERIFIED |
| Robotics | 99 impressions at position 12.59 but 0 clicks | New commercial title, description and arm-component cluster link | COMPLETE AND VERIFIED |
| UAV | 173 impressions and 3 clicks | New frame-structure intent in title and child-page link | COMPLETE AND VERIFIED |
| Forged guide | 1,734 impressions but 2 clicks | Retargeted title to strength, uses and process; linked shapes and RFQ | COMPLETE AND VERIFIED |
| Cost guide | 216 impressions and falling position | Added component-specific RFQ links; removed stale WordPress reference | COMPLETE AND VERIFIED |
| Prepreg guide | 425 impressions and falling rank | Added prototype and RFQ conversion path | COMPLETE AND VERIFIED |

## New robotics page

URL: `/carbon-fiber-robotic-arm-components/`

- Search intent: engineer or sourcing team evaluating a carbon robot link.
- Primary intent: carbon fiber robotic arm components.
- Secondary group: robot links, carbon robot arm, wrist and end-effector
  frames, carbon gantry beam.
- Audience: robot OEMs, automation integrators and research teams.
- Commercial objective: obtain a CAD-led RFQ or component review.
- Technical content: load-path thinking, component families, metal inserts,
  datum and inspection planning, material and process selection, prototype
  path and RFQ checklist.
- Internal links: robotics hub, CNC, mold making, prototyping, shapes and RFQ.
- CTA: request quote within the page and final RFQ form.
- Verification: every process statement is supported by existing robotics,
  CNC, mold-making or prototyping content. No new tolerance, capacity,
  certification or customer claim is introduced.

## New UAV page

URL: `/carbon-fiber-uav-frames-and-structures/`

- Search intent: engineer sourcing a carbon UAV frame, arm or structural part.
- Primary intent: carbon fiber UAV frames and structures.
- Secondary group: carbon drone frame, UAV structural components, carbon UAV
  arms and booms.
- Audience: drone integrators and airframe engineering teams.
- Commercial objective: obtain an airframe brief, drawing package or RFQ.
- Technical content: plates, arms, booms, motor mounts, payload interfaces,
  landing structures, stiffness, radio-frequency layout and prototype-to-fleet
  planning.
- Internal links: UAV hub, shapes, mold making, CNC, prototyping and RFQ.
- CTA: request quote within the page and final RFQ form.
- Verification: statements are limited to capabilities already published in
  the existing UAV and manufacturing content. Claims that require aircraft-
  specific validation remain conditional.

## RFQ conversion improvements

- Commercial child pages include detailed file and engineering checklists.
- Blog conversion endpoints now use the RFQ page instead of only an email.
- The RFQ keeps Phase 1 localization, language and source-page attribution.
- The parent page and child page link in both directions.
- No conversion result is claimed because GA4/CRM access is unavailable and
  the pages are not deployed.

## Content architecture

```text
Robotics industry hub
  -> Robotic arm component brief
     -> CNC machining
     -> Mold making
     -> Prototyping
     -> RFQ

UAV industry hub
  -> UAV frame and structure brief
     -> Shapes
     -> Mold making
     -> CNC machining
     -> Prototyping
     -> RFQ

Shapes hub
  -> Tubes / plates / profiles
  -> UAV frame guide
  -> Robotic arm guide

Forged and prepreg guides
  -> Relevant commercial service
  -> RFQ
```
