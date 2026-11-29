# Cannibalization, CTR and GEO

## Data qualification

The GSC Wizard cannibalization and CTR-curve tools returned
`INVALID_ARGUMENT`. The findings below use direct Search Console query/page
rows. They identify observed overlap, but entropy, benchmark CTR and estimated
extra clicks are not available.

## Major cannibalized queries

| Query | Competing pages | Total named impressions | Decision |
| --- | --- | ---: | --- |
| carbon fiber shapes | Forged guide: 277 at position 17.80; shapes hub: 110 at position 29.13 | 387 across rows | Shapes hub is the commercial winner; forged guide retains material-choice intent |
| carbon fiber factory custom | Custom parts: 67; shapes: 44; surface finishing: 32; motorsport: 33; manufacturing: 21 | 197 | Custom-parts page is the canonical commercial target |
| carbon fiber prototyping | Prototyping hub: 145; shapes: 16; French prototyping: 73 | 234 across English/French rows | Parent prototyping page wins English intent; French page serves France |
| carbon fiber finish | Surface-finishes guide: 115; finishing service: 37 | 152 | Guide owns education; service page owns service intent |
| carbon fiber aerospace supplier/wholesale phrases | Aerospace and UAV pages split impressions | Low per query | Aerospace page remains primary; improve intent language |

## Actions implemented

- The shapes hub now owns a precise title and a selection table rather than
  relying on a 19-character title.
- The forged guide links to `carbon fiber shapes and profiles` with a clear
  commercial-intent handoff.
- The shapes hub links to the new UAV and robotic-arm commercial pages.
- The custom-parts page remains the primary manufacturer target in the title
  map.
- Robotics and UAV parent pages now route detailed component intent to one
  focused child page each.

## CTR opportunities

No CTR result is claimed before deployment. The implementation targets observed
snippet opportunities:

| Query/theme | Baseline evidence | Snippet/content response |
| --- | --- | --- |
| carbon fiber shapes | 362 impressions, 0 clicks, position 20.44 | Exact commercial wording in shapes title and explicit shape-selection table |
| forged carbon fiber | 314 impressions, 0 clicks, position 13.79 | Title now names strength, uses and process; stronger RFQ path |
| carbon fiber prototyping | 227 impressions, 0 clicks, position 28.35 | Title now names rapid tooling |
| carbon fiber finish | 135 impressions, 0 clicks, position 31.38 | Service title now explicitly says finishing and coating |
| carbon fiber factory custom | 109 impressions, 0 clicks, position 40.94 | Custom parts hub retains manufacturer/OEM intent; detailed child pages reduce broad phrasing |
| robotics page | 99 impressions, 0 clicks, position 12.59 | Commercial robot-arm and component intent moved into title |

## Translated metadata recovery

Phase 1 found 42 title/description length warnings. Character length was not
treated as an SEO objective by itself. The pages were reviewed for intent,
language and clarity.

Implemented:

- shortened overlong German, Spanish and French descriptions on homepage,
  aerospace, manufacturing, custom parts, shapes, motorsport, robotics, UAV and
  RFQ pages;
- shortened long Spanish and French titles;
- replaced English fallback titles and descriptions for German, Spanish,
  French and Japanese mold-making, prototyping and CNC pages;
- preserved the same service intent and avoided new capability claims.

Current local growth audit: 0 metadata warnings.

## GEO improvements

### Search Console evidence

Queries beginning with common conversational patterns (`how`, `what`, `which`,
`who`, `where`, `why`, `can`, `is`, `are`, `do` or `does`) produced:

| Metric | Previous 28 days | Current 28 days |
| --- | ---: | ---: |
| Impressions | 275 | 196 |
| Clicks | 0 | 0 |
| Average position | 20.09 | 32.67 |

Conversational query visibility weakened, but the pages still served queries
about process choice, robotics suppliers, aerospace structures, UAV machining,
prototype suppliers and forged-material strength. These are useful retrieval
signals, not proof of citation by an AI assistant.

A synthetic prompt-like query appeared at position 1 with one impression. It is
machine-shaped evidence and was excluded from keyword opportunity work.

### Content and entity improvements

- Two new pages give direct, structured answers for robot-arm and UAV-frame
  intent rather than relying on broad industry prose.
- The pages expose decision tables, process limitations, input requirements and
  clear commercial next steps.
- Service entities were added for both new URLs.
- FAQ schema matches visible FAQ content.
- WebSite, Organization, WebPage/Service and Breadcrumb entities remain
  validated.
- Internal linking now connects educational, industry and component pages.

### GEO verification gaps

- GA4 remains unconnected, so ChatGPT and other assistant referrals cannot be
  measured.
- Google AI Overview and AI Mode clicks cannot be separated in Search Console.
- No external AI-citation monitoring platform is connected.
- No evidence page, author profile or approved certificate scope was added.
- No claim of improved AI citations is made.
