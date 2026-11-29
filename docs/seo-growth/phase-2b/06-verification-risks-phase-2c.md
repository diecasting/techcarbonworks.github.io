# Verification, Risks and Phase 2C

## Build and audit evidence

Final local command:

```powershell
..\.tools\hugo\hugo.exe --environment production --gc --minify --enableGitInfo=false --cleanDestinationDir
```

Result: PASS.

| Check | Result | Status |
| --- | --- | --- |
| Hugo build | 69 English pages and 19 pages per translated language | PASS |
| SEO check | 106 non-redirect pages, 0 issues, 512 hreflang tags | PASS |
| Expected language warning | English-only blog still creates a language-count disparity | VERIFICATION GAP |
| Schema check | 143 files, 0 issues | PASS |
| Growth audit | 106 routes, 481 JSON-LD blocks, 0 errors and 0 warnings | PASS |
| Service schemas | 54, including the new DFM service | PASS |
| Article schemas | 9, including three new guides | PASS |
| FAQ schemas | 52, including visible DFM FAQs | PASS |
| Internal links | Growth audit found no broken internal links | PASS |
| Sitemap | XML valid; new URLs included; noindex taxonomy pages excluded | PASS |
| Images | 28 files and 3,588,246 bytes preserved | PASS |
| Python syntax | Existing audit scripts compile | PASS |
| Secrets scan | No credential or private-key patterns found | PASS |

## Browser verification

The final browser check passed:

- DFM page rendered one H1, one RFQ form, Service, FAQ, breadcrumb,
  Organization and WebSite entities, and no broken images;
- robot-arm, drone-frame and material guides each rendered one Article entity,
  breadcrumb and RFQ form, with no broken images;
- all four pages rendered correctly at a 319px viewport with a 304px document
  width and no page-level horizontal overflow;
- the DFM page at 1280px rendered at a 1265px document width with no horizontal
  overflow;
- breadcrumbs and the two primary DFM calls to action were visible on desktop;
- local canonical URLs resolve to each page; production canonical URLs were
  separately validated in generated HTML and the growth audit;
- no form was submitted.

## Remaining verification gaps

- The Branch is not deployed.
- The new URLs are not indexed yet.
- GSC Wizard analysis remains unavailable.
- GA4 and CRM conversion data remain unavailable.
- No AI citation or assistant-referral attribution is available.
- Full translated bodies still require native review where existing fallback
  content remains.
- Some existing company-capability claims still require business evidence.

## Risks

### Content overlap

The robot, drone and material guides intentionally overlap some commercial
pages because they answer different intent. Titles, headings and internal links
must remain differentiated after deployment.

### Unverified capability interpretation

The new pages focus on design decisions and reference existing process evidence.
Future edits must not add equipment, tolerance, certification or customer claims
without project evidence.

### Blog language imbalance

The three new guides are English-only. This increases the already expected
English/translated page disparity.

### Conversion uncertainty

Forms are present but no completion or qualified-inquiry data exists.

## Phase 2C recommendations

1. Review and merge Phase 1, Phase 2A and Phase 2B in dependency order.
2. Deploy and verify indexing and rendering of all new URLs.
3. Connect GA4 and CRM RFQ attribution.
4. Build the verified evidence hub and named engineering reviewer profile.
5. Monitor DFM, robot-design, drone-design and material-selection queries for
   the first 28 and 56 days.
6. Reassess whether separate CNC plate or shape pages are justified using
   deployed query/page evidence.
7. Native-review translated service pages and select one technical guide for
   translation based on market demand.
8. Publish original engineering diagrams or a non-confidential method case for
   authoritative link acquisition.
9. Validate company-specific quality and capability claims.
10. Review Core Web Vitals when CrUX or Lighthouse access is available.

## Rollback

Before deployment, stop using the Phase 2B branch. After the Phase 2B commit is
available:

```powershell
git switch codex/seo-geo-phase-2b-content-clusters
git revert --no-edit <phase-2b-commit>
```

Do not reset or force-push the shared dependency branches. Do not merge into
`main` or deploy from this execution.
