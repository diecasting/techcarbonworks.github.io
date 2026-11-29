# Keyword Map and Opportunity Scoring

## Commercial keyword-to-page map

| Primary intent | Primary keyword | Target URL | Secondary concepts | Page type | Internal relationships |
| --- | --- | --- | --- | --- | --- |
| Part production | custom carbon fiber parts manufacturer | `/custom-carbon-fiber-parts-manufacturer/` | OEM carbon fiber components, build to print | Commercial hub | DFM, CNC, prototype, material guide |
| DFM | carbon fiber design for manufacturability | `/carbon-fiber-design-for-manufacturability/` | composite DFM, CAD review, moldability | Commercial engineering service | Custom parts, prototype, CNC, robot guide, drone guide |
| Process selection | carbon fiber manufacturing services | `/carbon-fiber-manufacturing-services/` | prepreg, autoclave, layup, mold making | Commercial hub | Material guide, CNC, mold, forged |
| CNC | carbon fiber CNC machining | `/cnc-machining-carbon-fiber-parts/` | machined composite parts, trimming, drilling | Commercial hub | DFM, shapes, prototype, robotics, UAV |
| Prototyping | carbon fiber prototyping | `/carbon-fiber-prototyping-services/` | prototype parts, rapid tooling, iteration | Commercial hub | DFM, material guide, mold, CNC |
| Robotics service | carbon fiber robotic arm components | `/carbon-fiber-robotic-arm-components/` | robot links, wrist frames, end effectors | Commercial application | Robotics hub, robot design guide, DFM |
| Robot engineering | carbon fiber robot arm design | `/blog/carbon-fiber-robot-arm-design/` | mass, stiffness, joints, inertia | Engineering guide | Robotics commercial pages, CNC, material guide |
| UAV service | carbon fiber UAV frames and structures | `/carbon-fiber-uav-frames-and-structures/` | drone frame, UAV structure | Commercial application | UAV hub, drone guide, DFM |
| Drone engineering | carbon fiber drone frame design | `/blog/carbon-fiber-drone-frame-design/` | drone structure, tube, plate, RF layout | Engineering guide | UAV commercial pages, shapes, material guide |
| Materials | how to select carbon fiber materials | `/blog/carbon-fiber-material-selection-guide/` | laminate, fiber architecture, resin, core | Technical guide | DFM, manufacturing, forged, prepreg, shapes, finishing |
| Shapes | carbon fiber shapes | `/carbon-fiber-shapes/` | tubes, plates, profiles | Commercial hub | Material guide, robot guide, drone guide |
| Forged material | forged carbon fiber | `/blog/forged-carbon-fiber-guide/` | chopped tow, compression molding | Technical guide | Material guide, mold making, custom parts |
| Finishing | carbon fiber finishing | `/carbon-fiber-surface-finishing-coating-service/` | clear coat, matte, painted | Commercial service | Finish guide, material guide |

## Scoring method

Scores are subjective planning scores from 1 to 5. They are not traffic,
conversion or revenue forecasts.

Weighted score:

- commercial relevance: 30%
- evidence or strategic support: 25%
- content gap: 20%
- implementation feasibility: 15%
- claim and cannibalization risk: 10%

| Opportunity | Commercial | Evidence | Gap | Feasibility | Low risk | Weighted score | Decision |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| DFM commercial page | 5 | 4 | 4 | 4 | 4 | 4.30 | Implement |
| Robot-arm design guide | 4 | 4 | 4 | 5 | 5 | 4.25 | Implement |
| Drone-frame design guide | 4 | 4 | 4 | 5 | 5 | 4.25 | Implement |
| Material-selection guide | 4 | 3 | 5 | 5 | 5 | 4.25 | Implement |
| Improve CNC hub links | 5 | 4 | 2 | 5 | 5 | 4.10 | Implement |
| Improve prototyping links | 5 | 4 | 2 | 5 | 5 | 4.10 | Implement |
| Separate CNC plate page | 4 | 3 | 2 | 4 | 3 | 3.30 | Defer |
| Separate tube or profile page | 4 | 4 | 1 | 4 | 2 | 3.20 | Defer due overlap |
| Separate forged commercial duplicate | 3 | 4 | 1 | 4 | 2 | 2.90 | Reject |

## Why the four new pages were selected

### DFM

The existing custom-parts, prototyping, CNC and industry pages repeatedly
mention design review, but none owns the buyer intent for a structured review.
A commercial service page is justified and has clear RFQ value.

### Robot-arm design

The Phase 2A commercial page explains component families and RFQ inputs. A
separate engineering guide can own mass, stiffness, joint, datum and validation
questions without competing for the service page's commercial query.

### Drone-frame design

The UAV commercial page explains component families, while the frame guide can
own architecture, tubes versus plates, RFQ, vibration and antenna decisions.

### Material selection

The site has strong separate pages on prepreg versus wet layup, forged carbon,
aluminum and shapes, but no single requirement-led selection method. A guide
connects those pages and supports DFM.

## Pages intentionally not created

- No broad “carbon fiber components” competitor to the custom-parts hub.
- No duplicate “carbon fiber manufacturer” page.
- No duplicate CNC machining page.
- No generic prototyping page.
- No thin page for every plate, panel, tube or bracket variant.
- No page for unsupported autoclave equipment sales.

New pages should be reconsidered only after the currently published URLs have
post-deployment query and page evidence.
