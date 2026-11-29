# Rollback and Incident Report

## Release result

No rollback was required. No release incident affected availability, canonicals,
sitemap integrity, RFQ form rendering, analytics state or evidence-page
indexability.

## Verified rollback targets

| Release stage | Commit |
| --- | --- |
| Pre-release production baseline | `60dbe0b101a17fb79d399f6eaad5673ae2a04a7f` |
| Phase 1 deployment | `3d512c9ac76eda6b9af19cfa57fabe7b7725c6e1` |
| Phase 2A deployment | `a86abaa72fcd897f1fa2fdaa4a9fd67150111cd4` |
| Phase 2B deployment | `4a345995f74e9e196e6470605efe8b3dc8e3cd87` |
| Phase 2C / current production | `49c5d8df3bfd9f819c53bcdc7d13e60766e9d665` |

## Preferred rollback

Use a normal reviewed revert commit, not history rewriting:

1. Stop additional release work.
2. Preserve production evidence and the failing URL.
3. For a Phase 2C-only issue, revert `49c5d8d` through a new branch and PR.
4. For a cumulative release issue, revert the four merge commits in reverse
   order:
   `49c5d8d`, `4a34599`, `a86abaa`, `3d512c9`.
5. Merge the reviewed rollback PR.
6. Wait for GitHub Actions and the GitHub Pages deployment.
7. Verify critical URLs, robots, sitemap, evidence noindex and RFQ rendering.
8. Record the incident, cause, affected scope, commit and verification.

Do not force-push `main` and do not reset shared history.

## Narrow controls

- Analytics issue: set `enable_rfq_events = false` and redeploy.
- Evidence indexability issue: restore `robots: "noindex, follow"` or remove
  the route, then verify sitemap exclusion.
- Sitemap issue: revert the responsible template or content change and rerun
  the release checker before deployment.
- RFQ destination issue: restore the verified Formspree/confirmation contract
  and use the approved no-submission validation checks.

## Incident record

### Browser timing anomaly

- URL: `/robotics-carbon-fiber-parts-manufacturer/`
- Observation: one automated full-sitemap pass measured an empty document.
- Immediate recheck: title, canonical, robots, H1 and JSON-LD were correct.
- Production impact: none observed.
- Resolution: treated as test timing noise; no change made.

## Rollback readiness

- GitHub merge commits preserve the prior release states.
- GitHub Pages deployment history is available.
- The release checker can be rerun on any restored candidate.
- No external state was changed as part of the release, which limits rollback
  scope to repository content and deployment.
