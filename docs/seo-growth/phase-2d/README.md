# Phase 2D - Controlled Release and Growth Operations

## Status

**COMPLETE WITH VERIFICATION GAPS**

The four authorized phases were reviewed, merged and deployed in order.
Production was verified independently after every deployment. RFQ event
instrumentation remains disabled and the evidence hub remains `noindex`.

## Production release

- Production commit: `49c5d8df3bfd9f819c53bcdc7d13e60766e9d665`
- Final deployment completed: 2026-11-29 at 16:50:43 Asia/Shanghai
- Deployment run:
  `https://github.com/diecasting/techcarbonworks.github.io/actions/runs/46244477723`
- Previous production baseline:
  `60dbe0b101a17fb79d399f6eaad5673ae2a04a7f`

## Integrated pull requests

| Phase | PR | Candidate commit | Merge commit | Result |
| --- | ---: | --- | --- | --- |
| Phase 1 | #1 | `9ce9b022bfae3b0d277413002ec3d7230c3d46d6` | `3d512c9ac76eda6b9af19cfa57fabe7b7725c6e1` | CI passed, deployed, verified |
| Phase 2A | #2 | `ce779dc42cb4ee2ccd1a8711870a0bfa170375dd` | `a86abaa72fcd897f1fa2fdaa4a9fd67150111cd4` | CI passed, deployed, verified |
| Phase 2B | #3 | `188eb6c2e0cb4ec2b58c6062d441e4bb4efbc508` | `4a345995f74e9e196e6470605efe8b3dc8e3cd87` | CI passed, deployed, verified |
| Phase 2C | #4 | `a2628413e39e854f5a70702801ff635162ec77bc` | `49c5d8df3bfd9f819c53bcdc7d13e60766e9d665` | CI passed, deployed, verified |

## Phase 2D deliverables

- `01-release-execution-log.md`
- `02-production-verification.md`
- `03-rfq-verification.md`
- `04-analytics-activation-gates.md`
- `05-search-indexing-status.md`
- `06-day0-baseline.md`
- `07-day7-monitoring-plan.md`
- `08-day28-day56-growth-plan.md`
- `09-backlink-geo-growth-transition.md`
- `10-rollback-and-incident-report.md`
- `11-final-verification-report.md`

## Production controls

- `enable_rfq_events = false`
- No `rfq_start`, `rfq_submit` or `rfq_confirmation` event script is emitted.
- `/quality-documentation/` is `noindex, follow`.
- The evidence page is excluded from all sitemaps.
- No evidence status was upgraded.
- No live RFQ was submitted.
- No GA4, CRM, Search Console permission or external account was changed.

## Important limitations

- The connected Search Console account does not contain a TechCarbonWorks
  property, so search baseline and indexing metrics are unavailable.
- GA4 access is not connected in GSC Wizard.
- CRM qualification and closed-business data are unavailable.
- Formspree delivery was not tested because no test inquiry or external
  submission was authorized.
- AI assistant referrals and citations are not directly observable.
- Existing company claims still require owner-level evidence.

No organic growth, indexing success, backlink acquisition or AI citation is
claimed merely because the release deployed.
