# Growth Intelligence Tooling

## Added tool

`scripts/search-intelligence.py`

The tool has no third-party dependencies.

### URL inventory

```powershell
python scripts/search-intelligence.py inventory `
  --public-dir public `
  --output docs/seo-growth/phase-2e/04-priority-url-inventory.csv
```

The command:

- skips meta-refresh alias pages;
- derives canonical production URLs from the built HTML tree;
- reads robots directives and canonicals;
- maps sitemap membership;
- classifies page type, language, commercial relevance and priority;
- counts inbound internal links;
- explicitly marks Search Console state as unknown when no property is
  available;
- writes a stable 14-column CSV.

Current run:

- 107 pages;
- P0: 2;
- P1: 14;
- P2: 48;
- P3: 10;
- EXCLUDED: 33;
- sitemap-included URLs: 74;
- orphan candidates among sitemap URLs: 0.

### Search Console CSV analysis

```powershell
python scripts/search-intelligence.py gsc `
  --input query-page.csv `
  --output ctr-opportunities.csv `
  --cannibalization-output cannibalization-candidates.csv `
  --min-impressions 20
```

Required CSV columns:

```text
query,page,clicks,impressions,ctr,position
```

The tool:

- accepts CTR as a fraction or percentage string;
- builds empirical CTR medians by position band;
- flags rows at positions 8-20;
- flags meaningful CTR underperformance at the configured impression floor;
- groups repeated query-page rows into cannibalization candidates;
- fails if required columns or numeric values are invalid.

The output is a triage aid, not a forecast.

### Self-test

```powershell
python scripts/search-intelligence.py --self-test
```

The self-test validates:

- query overlap detection;
- opportunity generation;
- percentage parsing;
- URL normalization;
- safe CSV creation in a temporary directory.

## Existing tools

The new tool complements:

- `scripts/seo-check.py` for multilingual metadata and canonical checks;
- `scripts/schema-check.py` for JSON-LD validation;
- `scripts/growth-audit.py` for broad page/content/link checks;
- `scripts/release-check.py` for commercial release safety.

It does not duplicate their checks or modify the deployment workflow.

## Limitations

- Inventory labels are deterministic heuristics and require human review.
- Internal-link counts include repeated global navigation and footer links.
- The tool cannot determine Google indexing without Search Console inspection.
- The GSC analysis requires a real query-page export and does not create one.
- Position-band medians require enough comparable rows; sparse bands are left
  unbenchmarked.
