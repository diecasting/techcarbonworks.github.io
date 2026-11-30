# TechCarbonWorks Website

Multilingual Hugo website for TechCarbonWorks, focused on custom carbon fiber
parts manufacturing, engineering resources and commercial RFQs.

## Local build

Hugo Extended 0.163.3 or later is required.

```powershell
hugo --environment production --gc --minify --cleanDestinationDir
```

In environments where Git ownership cannot be read by the Hugo process, add
`--enableGitInfo=false` for local validation only.

## Validation

```powershell
python scripts/schema-check.py public
python scripts/seo-check.py public
python scripts/growth-audit.py public --json public/growth-audit.json
```

The GitHub Actions workflow runs these checks before deployment.

## SEO/GEO operations

The baseline audit, content map, growth strategy, RFQ plan, implementation
backlog and Phase 2 roadmap are in
[`docs/seo-growth/`](docs/seo-growth/README.md).

Phase 2A commercial search execution, cannibalization, competitor, backlink and
verification evidence is indexed in
[`docs/seo-growth/phase-2a/`](docs/seo-growth/phase-2a/README.md).

Phase 2B content-cluster, engineering-guide and cannibalization boundaries are
documented in
[`docs/seo-growth/phase-2b/`](docs/seo-growth/phase-2b/README.md).

Phase 2C release readiness, measurement infrastructure, evidence register and
release runbook are in
[`docs/seo-growth/phase-2c/`](docs/seo-growth/phase-2c/README.md).

Phase 2E search intelligence, URL inventory and growth opportunity backlog are
in [`docs/seo-growth/phase-2e/`](docs/seo-growth/phase-2e/README.md).
