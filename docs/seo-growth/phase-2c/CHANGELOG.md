# Phase 2C Change Log

## Release readiness

- Created the Phase 2C evidence package.
- Documented dependency, production, release and rollback readiness.
- Added cumulative release automation.

## Measurement

- Added an inactive-by-default RFQ event configuration.
- Added isolated RFQ event JavaScript with:
  - start, submit and confirmation events;
  - session-level duplicate prevention;
  - non-PII attribution fields;
  - localized confirmation recognition.
- Added a conditional analytics partial that loads only when explicitly enabled.
- Added a release check preventing accidental analytics activation.

## Evidence

- Added noindex `/quality-documentation/`.
- Added `evidence-register.csv` with 12 evidence entries and explicit statuses.
- Added buyer document checklists and supplier qualification questions.
- Added release criteria for future indexing.

## Automation

- Added `scripts/release-check.py`.
- Added the cumulative release check to GitHub Actions.
- Verified release check, growth audit, schema check and build.

## UX

- Reduced article-H1 size on narrow mobile screens to prevent awkward word
  breaks in the evidence page.

## Documentation updates

- Updated repository and SEO index documentation.
- Documented production-to-candidate differences, event QA, release runbook,
  post-release measurement and backlink/GEO readiness.
