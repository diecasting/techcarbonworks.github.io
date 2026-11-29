# Verification, Risks and Phase 2B

## Build and audit evidence

Final local build:

```powershell
..\.tools\hugo\hugo.exe --environment production --gc --minify --enableGitInfo=false --cleanDestinationDir
```

Result: PASS.

| Check | Evidence | Status |
| --- | --- | --- |
| Hugo production build | 59 English pages and 19 pages per translated language | COMPLETE AND VERIFIED |
| Multilingual SEO check | 99 non-redirect pages, 0 issues, 498 hreflang tags | COMPLETE AND VERIFIED |
| Schema check | 133 HTML files, 0 issues | COMPLETE AND VERIFIED |
| Growth audit | 99 unique routes, 452 JSON-LD blocks, 0 errors, 0 warnings | COMPLETE AND VERIFIED |
| New Service entities | 53 Service entities, including both new URLs | COMPLETE AND VERIFIED |
| New FAQ entities | 51 FAQPage entities; new FAQs match visible content | COMPLETE AND VERIFIED |
| Broken internal links | Growth audit reports 0 | COMPLETE AND VERIFIED |
| Sitemap | Valid XML and new URLs included; noindex pages excluded | COMPLETE AND VERIFIED |
| Mobile overflow | 319px and 1280px browser viewports had no page-level horizontal overflow | COMPLETE AND VERIFIED |
| Translation metadata | Growth audit reports 0 metadata warnings | COMPLETE AND VERIFIED |

## Browser verification

Local Hugo rendering was checked in the in-app browser:

- homepage title rendered as
  `Custom Carbon Fiber Parts Manufacturer | TechCarbonWorks`;
- homepage contained links to both new commercial pages and the RFQ form;
- robotic page rendered one H1, self-canonical, Service, BreadcrumbList,
  FAQPage, Organization and WebSite schema, a working RFQ, and no broken
  images;
- UAV page rendered the same required entities and RFQ, with its hero image
  loading at 1920px intrinsic width;
- shapes page rendered the new selection table, visible anchors for tubes,
  plates and profiles, and links to both application guides;
- forged guide rendered the new title and explicit shapes-guide handoff;
- mobile viewport at 319px produced a 304px document width with no page-level
  horizontal overflow;
- desktop viewport at 1280px produced a 1265px document width with no
  horizontal overflow.

## GSC Wizard limitation

Every GSC Wizard analysis call attempted in Phase 2A returned
`INVALID_ARGUMENT`, including:

- report generation;
- change-point detection;
- page decay;
- query shapes;
- opportunity and CTR infrastructure.

Both `https://techcarbonworks.com/` and `sc-domain:techcarbonworks.com` were
tried. Direct Search Console Search Analytics remained available and was used
instead.

## Verification gaps

1. Changes are committed to a branch but not deployed.
2. Google has not recrawled the changed titles, descriptions, new URLs or
   internal links.
3. GSC Wizard opportunity, CTR benchmark, cannibalization entropy and CrUX tools
   were unavailable.
4. GA4 is not connected, so RFQ starts, completions, qualified leads and AI
   assistant referrals cannot be measured.
5. No CRM qualification or closed-business data was supplied.
6. No company certificate scope, equipment register or approved case study was
   added.
7. No external backlink, membership or outreach result exists.
8. A deployed PageSpeed/Lighthouse score was not captured.

## Remaining risks

### Commercial claim risk

Existing pages still contain capability, certification, tolerance and customer-
program statements that require company documentation. Phase 2A avoided adding
new hard numbers or certifications, but did not clear the existing evidence
debt.

### Cannibalization risk

The new internal link from the forged guide to the shapes hub should clarify
intent, but the forged guide currently has stronger ranking signals for
“carbon fiber shapes.” Google may retain it as the preferred result. Do not
redirect or remove it; observe query mix and CTR first.

### Query-context risk

Some observed queries are AI-generated supplier prompts or unrelated machine
queries. They are not treated as human commercial demand.

### Translation risk

Metadata is now localized and concise for the flagged pages, but full body
content on some translated service pages may still be English or use
translation patterns that require native review.

### Conversion risk

More internal links to RFQ can increase form exposure, but no evidence yet shows
more complete or qualified inquiries. Lead quality must be measured in the CRM.

## Performance hypotheses

These are testable hypotheses, not results:

1. The homepage’s explicit manufacturer title should improve CTR at its existing
   impression base.
2. Robotics and UAV child pages should capture more specific component intent
   and route qualified readers to RFQ.
3. A precise shapes title plus the selection table should improve CTR and help
   the commercial hub compete with the forged guide.
4. Blog RFQ links should increase form starts from existing informational
   traffic.
5. Metadata recovery should improve local-language snippet clarity, with the
   greatest expected effect in France, Spain and Germany.
6. Robotics should be the first cluster to produce measurable commercial
   movement because the existing page already ranks near the bottom of page one.
7. Aerospace may require evidence work before content optimization can produce
   defensible commercial improvement.

## Measurement plan

After deployment:

- Day 0: submit changed sitemap/URLs through normal Search Console procedures as authorized.
- Day 7-14: verify indexing and live title/description rendering.
- Day 28: compare identical query/page pairs against the baseline.
- Day 56: evaluate new-page query acquisition and RFQ starts.
- Track CTR at a stable position rather than assuming title changes caused all movement.
- Use CRM source-page and qualification fields to evaluate inquiry quality.

## Phase 2B priorities

1. Deploy and verify indexing of Phase 1 + Phase 2A in dependency order.
2. Reconnect GA4 and instrument RFQ start, submit, confirmation and qualified
   inquiry events.
3. Build a company evidence hub for certificates, equipment and representative
   quality processes.
4. Add a named engineering author/reviewer with approved credentials.
5. Refresh aerospace around evidence and qualification boundaries.
6. Create dedicated motorsport intent sections for aero, bodywork, impact zones
   and quick-turn work.
7. Expand shapes only if post-deployment data shows distinct tube, plate or
   profile demand that the hub cannot satisfy.
8. Add one original diagram and one non-confidential method case for link
   acquisition.
9. Native-review translated service bodies and high-value technical guides.
10. Evaluate core Web Vitals and image responsive variants using a working CrUX
    or Lighthouse source.
