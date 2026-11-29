---
title: "How to Select Carbon Fiber Materials"
date: 2026-11-29
draft: false
description: "Choose carbon fiber materials by load direction, resin and temperature needs, core, process, finish and validation requirements rather than texture alone."
tags: ["carbon fiber manufacturing", "material selection", "composite design"]
categories: ["Resources"]
layout: "single"
---

Carbon fiber material selection begins with the part's requirements, not with a
fabric name or a preferred weave. Fiber architecture, resin system, core,
manufacturing process, surface finish and validation requirements all interact.
A material that is well matched to one application can be a poor choice for
another.

This guide gives engineering and sourcing teams a practical sequence for the
selection discussion. It does not replace a qualified laminate design or
application-specific testing. For the custom manufacturing route, see
[custom carbon fiber parts](/custom-carbon-fiber-parts-manufacturer/).

## 1. Define the structural job

Start with what the part must do:

- carry tension, compression, bending or torsion;
- provide local stiffness at an interface;
- tolerate impact, abrasion or repeated handling;
- maintain geometry through temperature change;
- support a payload or protect internal equipment;
- meet a cosmetic appearance requirement.

The dominant load direction matters. Continuous fibers oriented along a load
path behave differently from randomly chopped fibers in a forged molding
compound.

## 2. Distinguish continuous and discontinuous fiber

### Continuous woven and unidirectional material

Woven fabric distributes fiber in two directions and can provide balanced
handling and appearance. Unidirectional tape places more fiber along a selected
axis and can support a tailored stiffness or strength requirement.

These materials are common in prepreg molding, hand layup and vacuum-bag
processes. They allow the engineering team to define ply orientation and
sequence. The [prepreg versus wet layup guide](/blog/prepreg-vs-wet-layup/) covers
their process implications.

### Chopped and forged carbon

Forged carbon molding uses chopped fiber or molding compound, producing a more
uniform in-plane pattern and a characteristic marbled appearance. It can suit
complex geometries and parts where multi-directional consistency is more useful
than maximum directional stiffness.

The [forged carbon guide](/blog/forged-carbon-fiber-guide/) explains its benefit
and its strength limitations. It should not be specified for a primary structure
only because its appearance is distinctive.

## 3. Match weave and fiber grade to function

Material decisions should be tied to the drawing and application:

- visible cosmetic surfaces may benefit from an appropriate woven fabric;
- highly directional structures may need unidirectional reinforcement;
- impact or abrasion regions may need a hybrid or different surface strategy;
- thin panels may have handling and flatness constraints;
- complex shapes may require fabric conformability.

TechCarbonWorks' published material set includes common Toray T300, T700 and
T800 prepreg, woven carbon fabric, forged carbon and carbon-kevlar hybrid
options. Final availability and specification must be confirmed for each
project.

## 4. Define the resin and service environment

The resin protects and transfers load between fibers. Selection depends on:

- operating temperature;
- cure route;
- toughness requirements;
- chemical or moisture exposure;
- desired surface and finishing system;
- out-life and production handling;
- qualification requirements.

A standard epoxy may be suitable for a moderate-service industrial part, while a
toughened or higher-temperature system may be considered for a more demanding
application. The exact system must be qualified against the requirement.

## 5. Identify whether a core is useful

Sandwich construction uses composite skins around a core. It can increase
bending stiffness without making the whole section solid, but it introduces
core selection, crushing, moisture and edge-closing considerations.

Possible core choices include foam or honeycomb systems described in existing
manufacturing and UAV content. The suitable density and thickness must be
designed for the load and attachment details; generic core numbers should not
be selected without analysis.

## 6. Select the manufacturing process

The material decision and process decision are linked.

| Process family | Material fit | Geometry / volume context | Source of uncertainty |
| --- | --- | --- | --- |
| Wet layup | Dry woven reinforcement | Rapid, lower-tooling routes | Resin content and surface control |
| Prepreg molding | Woven or unidirectional prepreg | Controlled fiber fraction and repeatability | Tooling and cure requirements |
| Compression molding | Forged compound or suitable sheet molding compound | Repeatable cavities at appropriate volume | Tooling and charge design |
| Machining from laminate stock | Consolidated sheet or plate | Flat and near-net features | Thickness and machining access |
| Molding plus CNC | Prepreg or molded blank | Molded geometry with critical machined features | Interface between tooling and datums |

See [manufacturing process selection](/carbon-fiber-manufacturing-services/) and
[CNC machining of carbon fiber parts](/cnc-machining-carbon-fiber-parts/) for
more detail.

## 7. Plan finish with the material

Finish is not only cosmetic. It may affect UV exposure, moisture uptake,
abrasion and appearance consistency.

- Clear coat can preserve visible carbon.
- Matte and satin systems change gloss without changing the laminate.
- Paint can provide color and protection.
- Wear-resistant coatings may suit handled surfaces.
- Masking and surface preparation must be compatible with the selected laminate.

Do not specify a show-quality finish on a hidden structure without a functional
reason. The [surface finishing service](/carbon-fiber-surface-finishing-coating-service/)
and [finish guide](/blog/carbon-fiber-surface-finishes/) explain the decision.

## 8. Define validation before production

The required validation may include:

- dimensional inspection;
- first-article report;
- mass and center-of-gravity verification;
- coupon or sample testing;
- fit and assembly checks;
- environmental testing;
- non-destructive evaluation;
- customer-specific qualification.

The material choice is not fully verified until the agreed validation is
complete. A data sheet alone does not prove that a particular part was built
consistently.

## Material-selection decision sequence

1. Define function and load direction.
2. Identify continuous, woven, chopped or hybrid architecture.
3. Confirm resin and service environment.
4. Decide whether a core is needed.
5. Select a compatible process and tooling route.
6. Define finish and inspection.
7. Validate the actual part rather than the generic material name.

This sequence reduces the risk of starting with a preferred fabric or process
and forcing the part to fit an unsuitable choice.

## Common selection errors

- Choosing forged carbon for a primary load path because it looks technical.
- Specifying unidirectional material without defining load direction.
- Selecting a high-modulus grade without understanding the failure mode.
- Omitting inserts or joint requirements until after tooling.
- Assuming a cosmetic finish also provides every required protection.
- Comparing material price without tooling, labor and inspection.
- Using an unverified supplier data point as project approval.

## RFQ inputs

Provide:

- part function and drawings;
- load, stiffness or impact requirements;
- operating temperature and environment;
- material preference or constraint;
- surface and appearance requirement;
- prototype and production quantity;
- inspection expectations;
- target timing.

For an early design, use the
[carbon fiber DFM review](/carbon-fiber-design-for-manufacturability/). For a
frozen design, submit the manufacturing request below.

## Related resources

- [Carbon fiber prototyping](/carbon-fiber-prototyping-services/)
- [Carbon fiber manufacturing](/carbon-fiber-manufacturing-services/)
- [Carbon fiber shapes](/carbon-fiber-shapes/)
- [Forged carbon fiber](/blog/forged-carbon-fiber-guide/)
- [Prepreg vs wet layup](/blog/prepreg-vs-wet-layup/)

## Request a material review

Share the part requirements and available drawings so the material and process
route can be reviewed together.

{{< rfq_form >}}
