# Verification and Testing Evidence

## Environment

- Date: 2026-11-29
- Branch: `codex/seo-geo-phase-1-20261129`
- Base branch: `main`
- Base commit: `60dbe0b101a17fb79d399f6eaad5673ae2a04a7f`
- Hugo: 0.163.3 Extended
- Verification host: Windows, Codex sandbox

## Build command

```powershell
..\.tools\hugo\hugo.exe --environment production --gc --minify --enableGitInfo=false --cleanDestinationDir
```

`--enableGitInfo=false` is required only in the local sandbox because the
workspace owner identity differs from the sandbox Git identity. CI runs the
production configuration with Git metadata enabled.

Result: success. Each language generated 19 content pages, with 57 English
HTML pages including taxonomy pages and zero paginator overflow pages.

## SEO check

```powershell
python scripts/seo-check.py public
```

Result:

- 97 non-redirect HTML files checked.
- 0 files with issues.
- 0 total issues.
- 494 hreflang tags.
- Status: PASS.

The report's language-count warning is expected because the blog is English
only and other content groups have one fewer source page than English.

## Schema check

```powershell
python scripts/schema-check.py public
```

Result:

- 131 HTML files checked, including redirect aliases.
- 0 JSON/duplicate-type issues.
- Detected entities:
  - Organization: 97
  - WebSite: 97
  - BreadcrumbList: 92
  - FAQPage: 49
  - Service: 51
  - WebPage: 35
  - ManufacturingBusiness: 5
  - Place: 5
  - ItemList: 5
  - Article: 6

## Growth audit

```powershell
python scripts/growth-audit.py public --json public/growth-audit.json
```

Result:

- 131 HTML files.
- 34 redirect aliases skipped.
- 97 unique non-redirect routes checked.
- 442 JSON-LD blocks parsed.
- 0 errors.
- 42 warnings, all metadata-length warnings on translated pages.
- Status: PASS.

The new audit catches:

- missing title/description/OG tags;
- title and description length guidance;
- canonical mismatches;
- missing hreflang/x-default;
- H1 count;
- missing local assets and image alt/dimensions;
- broken same-site links;
- duplicate metadata within a language;
- orphan content routes;
- invalid JSON-LD and invalid Product usage;
- noindex pages listed in sitemaps.

## Local behavior checks

- German and English RFQ forms contain localized `_next` URLs.
- German RFQ payload contains `source_page=/de/request-a-quote/`.
- Five thank-you routes exist: `/`, `/de/`, `/es/`, `/fr/`, `/ja/`.
- Thank-you pages render no zero-date artifact.
- Product schema is absent from service pages.
- Service pages resolve Organization and Service entities.
- Internal Markdown links on translated service pages point to translated
  service routes where translations exist.
- English-only blog links remain on `/blog/`.
- Tag, category and thank-you URLs are excluded from the generated sitemap.
- Local browser rendering at a 319px viewport showed no page-level horizontal
  overflow after the responsive table, heading and navigation fixes.
- A technical article table measured 264px client width with 319px internal
  scroll width, confirming that wide content scrolls inside its column.

## GSC pre-deployment evidence

URL Inspection sampled 11 key URLs. All returned:

- verdict `PASS`;
- coverage `Submitted and indexed`;
- indexing state `INDEXING_ALLOWED`;
- fetch state `SUCCESSFUL`;
- matching user and Google canonical.

Two sampled pages returned rich-result failures for Product snippets:

- `/carbon-fiber-manufacturing-services/`;
- `/custom-carbon-fiber-parts-manufacturer/`.

The invalid Product entities are removed locally. Rich-result status cannot be
revalidated until deployment and recrawl.

## Live HTTP checks

- `/robots.txt`: HTTP 200.
- `/sitemap.xml`: HTTP 200.
- `/en/sitemap.xml`: HTTP 200.
- `/carbon-fiber-prototyping-services` without a slash: HTTP 301 to the slash URL.
- `/carbon-fiber-manufacturing-blog/`: HTTP 404 before deployment.
- `/how-to-choose-carbon-fiber-prepreg-for-your-project/`: HTTP 404 before deployment.
- `/sitemap_index.xml`: HTTP 404.
- `/page-sitemap.xml`: HTTP 404.

## Limitations

- PageSpeed Insights returned HTTP 429, so no Lighthouse score is reported.
- The GSC Wizard `list_sitemaps` call returned `INVALID_ARGUMENT`.
- No GA4 or CRM data is connected.
- Local branch changes are not production verification until deployed.
