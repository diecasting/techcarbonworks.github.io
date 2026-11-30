# Cannibalization and Content Architecture

## Current evidence state

Historical Search Console query-page rows show actual pre-release overlap.
Current Search Console rows and post-release rankings are unavailable. The new
robotics, UAV, DFM and engineering pages therefore have no evidence yet that
Google considers them competing.

## Historical observed overlap

| Query | Competing pages | Named impressions | Current architecture decision |
| --- | --- | ---: | --- |
| carbon fiber shapes | Forged guide; shapes hub | 387 | Forged guide owns material choice; shapes hub owns commercial shape manufacturing |
| carbon fiber factory custom | Custom parts, shapes, finishing, motorsport, manufacturing | 197 | Custom-parts page remains primary manufacturer target |
| carbon fiber prototyping | Prototyping, shapes, forged and process content | 234 | Prototyping page remains the commercial owner |
| carbon fiber finish | Finishes guide; finishing service | 152 | Guide owns education; service page owns service intent |
| carbon fiber aerospace supplier phrases | Aerospace and UAV pages | Low per query | Aerospace remains industry-service owner; UAV stays application-specific |

Source: Phase 2A direct Search Console rows documented in
`docs/seo-growth/phase-2a/03-cannibalization-ctr-geo.md`.

## New architecture review

### Robotics

| URL | Intended role | Overlap risk |
| --- | --- | --- |
| `/robotics-carbon-fiber-parts-manufacturer/` | Robotics category and custom supplier intent | May overlap with the arm child on broad robotics queries |
| `/carbon-fiber-robotic-arm-components/` | Robot arm, link, wrist and end-effector sourcing | Must own focused component intent |
| `/blog/carbon-fiber-robot-arm-design/` | Design education and engineering evaluation | Should not compete for supplier/RFQ intent |

Status: **POTENTIAL OVERLAP - UNVERIFIED**. Verify query-to-page ownership after
indexing.

### UAV

| URL | Intended role | Overlap risk |
| --- | --- | --- |
| `/uav-carbon-fiber-components-manufacturer/` | UAV category and custom supplier intent | May overlap with frame/structure child |
| `/carbon-fiber-uav-frames-and-structures/` | Frame, arm, boom, plate and structural sourcing | Must own focused structure intent |
| `/blog/carbon-fiber-drone-frame-design/` | Architecture, material and validation education | Should not compete for manufacturing/RFQ intent |

Status: **POTENTIAL OVERLAP - UNVERIFIED**.

### Manufacturing hubs

| URL | Intended role | Boundary |
| --- | --- | --- |
| `/` | Brand and broad manufacturer discovery | Primary commercial entry, not a duplicate service page |
| `/custom-carbon-fiber-parts-manufacturer/` | Build-to-print OEM parts | Owns custom-parts and supplier intent |
| `/carbon-fiber-manufacturing-services/` | Process/capability overview | Owns manufacturing and autoclave process intent |
| `/cnc-machining-carbon-fiber-parts/` | Machining service | Owns trimming, drilling and machining intent |
| `/carbon-fiber-prototyping-services/` | Prototype and rapid-tooling service | Owns prototype intent |

These pages have related language but distinct buyer intent. No consolidation
is justified without evidence.

## Resolution backlog

| Priority | Trigger | Proposed resolution | Production change? |
| --- | --- | --- | --- |
| P1 | Same query returns both robotics parent and child | Strengthen parent-to-child anchor and differentiate parent copy | Future approval required |
| P1 | Robot guide competes for supplier terms | Soften service terminology; keep design questions in the guide | Future approval required |
| P1 | UAV parent and structure child overlap | Clarify category-versus-structure ownership in copy and anchors | Future approval required |
| P1 | Drone guide competes for manufacturing intent | Link earlier to UAV structures and avoid duplicating RFQ language | Future approval required |
| P2 | Shapes forged-guide competition persists | Keep material choice on forged guide and manufacturing/forms on shapes | No deletion proposed |
| P2 | Prototype query ownership remains fragmented | Strengthen prototype-to-DFM/material guides and exact commercial anchors | Future approval required |
| P3 | DFM and robot/drone guides overlap on design rules | Reference DFM review page from topic-specific rule sections | Future approval required |

## Constraints

- No consolidation or redirect was executed.
- No canonical was changed.
- No public content was edited.
- Similar wording alone is not called cannibalization.
- A query-page pair must show repeated shared visibility before a winner is
  selected.
