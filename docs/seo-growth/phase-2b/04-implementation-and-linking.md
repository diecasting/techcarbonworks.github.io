# Content Implementation and Internal Linking

## New commercial page

### Carbon Fiber Design for Manufacturability

URL: `/carbon-fiber-design-for-manufacturability/`

- Uses the Phase 2A solution-page layout.
- Owns pre-tooling CAD, geometry, laminate, tooling, insert, datum and
  inspection review.
- Includes a structured seven-stage review workflow.
- Includes a decision table and visible FAQ matching FAQ schema.
- Links to custom parts, prototyping, CNC, mold making, manufacturing and the
  material-selection guide.
- Includes the localized RFQ form with source-page attribution.
- Registers as a Service schema entity.

No new capacity, equipment, certification, tolerance or customer claim was
introduced.

## New engineering guides

### Robot Arm Design

URL: `/blog/carbon-fiber-robot-arm-design/`

Topics:

- moving mass and inertia;
- stiffness and load paths;
- tube, shell and machined-frame architectures;
- joints, inserts and bearings;
- datum and tolerance strategy;
- damping and prototype validation;
- production planning and RFQ inputs.

Primary commercial link: robot-arm components. Supporting links: robotics hub,
DFM, CNC, prototyping, mold making and material selection.

### Drone Frame Design

URL: `/blog/carbon-fiber-drone-frame-design/`

Topics:

- frame architecture;
- motor, payload and landing load paths;
- tube, plate and molded forms;
- stiffness and vibration questions;
- radio and antenna layout;
- interfaces and inspection;
- prototype and production planning.

Primary commercial link: UAV frames and structures. Supporting links: UAV hub,
DFM, shapes, CNC, prototyping, mold making and material selection.

### Carbon Fiber Material Selection

URL: `/blog/carbon-fiber-material-selection-guide/`

Topics:

- defining the structural job;
- continuous versus chopped fiber;
- weave, core and resin selection;
- process compatibility;
- finishing and validation;
- a qualitative decision sequence;
- common selection errors and RFQ inputs.

Links to custom parts, DFM, manufacturing, CNC, finishing, prepreg, forged
carbon and shapes.

## Existing page improvements

| Existing page | Added relationship |
| --- | --- |
| Homepage | Engineering capability links to DFM service |
| Custom carbon fiber parts | DFM section links to the dedicated review service |
| Prototyping | DFM section links to the dedicated review service |
| CNC machining | DFM link before tooling and datum decisions |
| Manufacturing services | Material-selection guide in material section |
| Shapes | Material-selection guide in layup/material section |
| Robotics hub | Robot-arm design guide near introduction and CTA |
| Robotic-arm commercial page | Linked from the new design guide |
| UAV hub | Drone-frame design guide near introduction and CTA |
| UAV-frame commercial page | Linked from the new design guide |
| Forged guide | Material-selection handoff near the top |

## Link graph

```text
Homepage
  -> DFM commercial page
     -> Material guide
     -> Prototyping
     -> CNC
     -> Mold making
     -> RFQ

Custom parts
  -> DFM
  -> CNC / prototype / material guide

Robotics hub
  -> Robot-arm commercial page
  -> Robot-arm design guide
     -> DFM / CNC / prototype / material guide / RFQ

UAV hub
  -> UAV-frame commercial page
  -> Drone-frame design guide
     -> DFM / shapes / CNC / prototype / material guide / RFQ

Forged guide
  -> Shapes
  -> Material guide
  -> Mold making / custom parts
```

## Conversion paths

- New blog guides include the shortcode RFQ form at the end.
- The DFM commercial page uses the solution layout and includes the standard
  attributed RFQ.
- Each guide has a contextual commercial link before the form.
- No external provider, endpoint, analytics or CRM configuration changed.
- No form was submitted during testing.
