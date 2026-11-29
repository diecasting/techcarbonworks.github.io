# Phase 2D Controlled Release Runbook

## Authorization gates

Do not begin until the release owner approves:

1. Phase 1, 2A, 2B and 2C PR order.
2. Production merge authority.
3. RFQ analytics activation decision.
4. Evidence-register publication scope.
5. Rollback owner and monitoring window.

## Pre-release checks

1. Verify the release branch and remote commit.
2. Verify ancestry in order.
3. Confirm working tree clean.
4. Run the full local suite:

```powershell
hugo --environment production --gc --minify --cleanDestinationDir
python scripts/schema-check.py public
python scripts/seo-check.py public
python scripts/growth-audit.py public
python scripts/release-check.py public
node --check assets/js/analytics-events.js
git diff --check <base>...HEAD
```

5. Review GitHub Actions build output.
6. Check for unexpected file, image, configuration or permission changes.
7. Confirm `enable_rfq_events = false` unless analytics activation is explicitly
   approved.
8. Confirm the evidence page remains noindex.
9. Confirm no secret is present in tracked files.
10. Record the candidate commit and artifact checksum if available.

## PR review and merge

1. Create Phase 1 PR.
2. Review and merge Phase 1.
3. Wait for the post-merge GitHub Actions build and deployment to complete.
4. Create Phase 2A PR from its branch; confirm it now has the expected base.
5. Review and merge Phase 2A.
6. Verify deployment and spot-check its new routes.
7. Create Phase 2B PR.
8. Review and merge Phase 2B.
9. Verify its three guides and one DFM page.
10. Create Phase 2C PR.
11. Review and merge Phase 2C.
12. Verify noindex evidence page and inactive analytics state.

If the repository uses squash merges, confirm that ancestry checks are redefined
against merged commits rather than assuming original branch commits remain in
history.

## Deployment verification

Record:

- deployment timestamp and GitHub Actions run URL;
- merged commit SHA;
- production sitemap timestamp;
- HTTP status for critical URLs;
- canonical URL;
- title and meta description;
- robots directive;
- H1 count;
- JSON-LD types;
- RFQ form field list;
- confirmation destination;
- static asset status.

Critical URLs:

- `/`
- `/custom-carbon-fiber-parts-manufacturer/`
- `/carbon-fiber-manufacturing-services/`
- `/cnc-machining-carbon-fiber-parts/`
- `/carbon-fiber-prototyping-services/`
- `/carbon-fiber-design-for-manufacturability/`
- `/robotics-carbon-fiber-parts-manufacturer/`
- `/carbon-fiber-robotic-arm-components/`
- `/uav-carbon-fiber-components-manufacturer/`
- `/carbon-fiber-uav-frames-and-structures/`
- `/request-a-quote/`
- `/quality-documentation/` — noindex
- five localized thank-you pages — noindex

## SEO and indexing verification

1. Confirm root sitemap returns 200.
2. Confirm language sitemap URLs return 200.
3. Confirm new indexable URLs appear exactly once.
4. Confirm no tag, category, confirmation or evidence-noindex page is in the
   sitemap.
5. Check canonical host and path.
6. Use Search Console URL Inspection on representative new URLs.
7. Submit or resubmit sitemap only after release-owner approval.
8. Do not interpret a new transient status as an indexing failure before Google
   has recrawled.

## RFQ verification

- Open each relevant RFQ route on desktop and mobile.
- Confirm one form is visible.
- Confirm required fields and file types.
- Confirm localized hidden `_next`.
- Confirm `_language` and `source_page`.
- Do not submit a real or test inquiry without explicit external-action approval.
- If a submission is later authorized, use an approved internal test recipient
  and a non-confidential file.

## Analytics QA

If activation is approved:

1. Set the flag on a non-production preview first.
2. Verify tag loading and consent behavior.
3. Run the QA cases in `03-analytics-rfq-attribution-readiness.md`.
4. Confirm no personal form value appears in any event.
5. Confirm direct thank-you visits do not create confirmation events.
6. Confirm duplicate sessions do not emit repeated start/submit events.
7. Activate production only after approval.

If activation is not approved, leave the flag false and verify no event script is
loaded.

## Mobile and desktop QA

- Test homepage, commercial pages, guides, shapes table and RFQ.
- Confirm no page-level horizontal overflow.
- Confirm CTA and form fields remain reachable.
- Confirm images reserve layout space.
- Confirm localized long headings wrap without clipping.

## Rollback triggers

Roll back or disable the affected release if:

- production returns 5xx for critical routes;
- canonical or robots output is wrong across multiple pages;
- sitemap is malformed;
- RFQ form posts to the wrong endpoint or confirmation;
- analytics begins transmitting unapproved data;
- evidence noindex changes unexpectedly;
- new URLs create severe redirect or internal-link failures;
- mobile navigation/form is unusable.

## Rollback procedure

1. Use GitHub Pages or repository rollback controls to restore the previous
   known-good commit.
2. If only analytics is affected, set `enable_rfq_events = false` and redeploy.
3. If only the evidence page is affected, preserve `noindex` or disable the page.
4. Do not use destructive history rewriting.
5. Record the incident, commit, timestamp and verification evidence.
6. Re-run the release checker after rollback.

## Post-release monitoring

- Day 0: inventory, status, canonical, RFQ and analytics baseline.
- First 24 hours: uptime, 404/5xx, forms, mobile and analytics errors.
- Day 7: indexing/crawl and technical stability.
- Day 28: search and conversion comparison.
- Day 56: cluster and cannibalization evaluation.

## Ownership

| Area | Required owner |
| --- | --- |
| Merge/deployment | Repository release owner |
| Search Console | Site owner |
| Form endpoint | Sales/operations owner |
| Analytics activation | Analytics/privacy owner |
| Evidence register | Quality/management owner |
| Content facts | Relevant business process owner |
