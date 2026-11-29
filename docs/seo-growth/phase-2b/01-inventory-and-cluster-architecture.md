# Content Inventory and Cluster Architecture

## Source inventory

Phase 2B leaves 79 Markdown source files:

- English: 27
- German: 13
- Spanish: 13
- French: 13
- Japanese: 13

The generated site includes 106 non-redirect routes after adding four content
pages and their taxonomy routes.

## Existing commercial hubs

| Cluster | Primary page | Supporting pages |
| --- | --- | --- |
| Custom parts manufacturing | `/custom-carbon-fiber-parts-manufacturer/` | Homepage, DFM, prototyping, CNC, mold making |
| Manufacturing process selection | `/carbon-fiber-manufacturing-services/` | Material guide, mold making, CNC, forged carbon |
| CNC machining | `/cnc-machining-carbon-fiber-parts/` | Shapes, DFM, prototype, industry pages |
| Prototyping | `/carbon-fiber-prototyping-services/` | DFM, mold making, material guide |
| Robotics | `/robotics-carbon-fiber-parts-manufacturer/` | Robotic-arm commercial page, robot-arm design guide |
| UAV | `/uav-carbon-fiber-components-manufacturer/` | UAV frame commercial page, drone frame design guide |
| Shapes | `/carbon-fiber-shapes/` | Material guide, robotics, UAV, CNC, mold making |
| Finishing | `/carbon-fiber-surface-finishing-coating-service/` | Surface-finish guide, material guide |
| Engineering review | `/carbon-fiber-design-for-manufacturability/` | Custom parts, prototyping, CNC, robotics, UAV |

## Content gap decisions

| Candidate | Existing coverage | Decision |
| --- | --- | --- |
| Custom carbon fiber component manufacturing | Custom-parts and manufacturing hubs | Improve hubs; do not add generic page |
| CNC machined carbon fiber parts | Existing 2,700+ word CNC hub | Improve links and DFM path; no duplicate page |
| Carbon fiber plate/panel machining | Covered inside CNC and shapes | Retain inside hubs; revisit only if post-launch query data supports a distinct page |
| Prototype development | Existing 3,000+ word prototyping page | Link to DFM and material guide; no duplicate prototype page |
| Robot structural design | Industry hub and commercial arm page | Add informational design guide |
| Drone frame design | UAV hub and commercial frame page | Add informational frame guide |
| Material selection | Split across prepreg, forged, shapes and custom pages | Add one comparison and selection hub |
| Carbon fiber tubes/profiles | Existing shapes hub with anchored sections | Do not add another page without post-launch evidence |
| Forged carbon | Existing comprehensive guide | Retain and link to material-selection guide |
| Finishing | Existing guide and service page | Retain differentiated roles |

## Cluster architecture

```text
Custom Carbon Fiber Parts (commercial)
  -> Carbon Fiber DFM (commercial engineering service)
     -> Material Selection Guide
     -> Prototyping
     -> CNC Machining
     -> Mold Making
     -> RFQ

Robotics Industry Hub
  -> Robotic Arm Components (commercial)
  -> Robot Arm Design Guide (informational)

UAV Industry Hub
  -> UAV Frames and Structures (commercial)
  -> Drone Frame Design Guide (informational)

Materials and Selection
  -> Material Selection Guide
     -> Prepreg vs Wet Layup
     -> Forged Carbon Guide
     -> Shapes Hub
     -> Manufacturing and Finishing

Shapes
  -> Tubes / Plates / Profiles
  -> Robotics and UAV
  -> Material Selection
  -> CNC and Mold Making
```

## Intent boundaries

- Commercial pages request and scope manufacturing work.
- Engineering guides explain how a buyer should evaluate decisions.
- Technical blog pages connect their topic to one relevant commercial route.
- Material and forged guides explain selection rather than claim manufacturing
  capability.
- DFM owns pre-tooling review; prototyping owns physical validation.
- The CNC page owns machining service; guides link to it rather than duplicating
  the service request.

## Outdated or weak content addressed

- Removed remaining references to a “main WordPress site.”
- Removed unsupported claims about blog case studies.
- Replaced one large annual quoting-volume claim with a qualitative description
  of the quotation review.
- Added relevant internal paths where pages previously ended without a clear
  next engineering or RFQ step.
