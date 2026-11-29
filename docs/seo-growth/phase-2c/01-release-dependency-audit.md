# Release Dependency Audit

## Verified remote state

| Branch | Commit | Predecessor | Ancestry | PR status | Build | Validation | Release risk | Required action | Rollback |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `main` | `60dbe0b` | production baseline | production | — | current | live | baseline | Keep unchanged until review | production rollback |
| `codex/seo-geo-phase-1-20261129` | `9ce9b02` | `main` | VERIFIED | none | PASS | PASS | Medium: broad template/content changes | Review and merge first | revert merge or Phase 1 commit |
| `codex/seo-geo-phase-2a-commercial-growth` | `ce779dc` | Phase 1 | VERIFIED | none | PASS | PASS | Medium: new pages and translated metadata | Review after Phase 1 | revert Phase 2A commit |
| `codex/seo-geo-phase-2b-content-clusters` | `188eb6c` | Phase 2A | VERIFIED | none | PASS | PASS | Medium: four new content pages | Review after Phase 2A | revert Phase 2B commit |
| `codex/seo-geo-phase-2c-release-readiness` | current candidate | Phase 2B | In progress | none | PASS | PASS | Medium: staged analytics and noindex evidence page | Review after Phase 2B | revert Phase 2C commit |

The remote branch inventory was read from the GitHub API. All three predecessor
candidate commits were present and their local ancestry was verified. No PRs
existed when Phase 2C started. `main` remained unchanged at `60dbe0b`.

## Compatibility assessment

- Phase 2A cleanly extends Phase 1.
- Phase 2B cleanly extends Phase 2A.
- Phase 2C cleanly extends Phase 2B.
- No competing edits to the same branches were detected.
- The local working tree was clean at the start.
- No forced update, reset or rebase was performed.

## Release risk review

### Phase 1

Changes canonical handling, schema, sitemap, multilingual links, RFQ localization
and mobile CSS. These are foundational and must merge before later phases.

### Phase 2A

Adds commercial pages and changes translated metadata. It depends on Phase 1's
solution layout, localized thanks pages, schema graph and sitemap template.

### Phase 2B

Adds four pages and substantial internal links. It depends on Phase 2A's
solution layout and commercial child pages.

### Phase 2C

Adds staged JavaScript that is not loaded while `enable_rfq_events = false`.
Adds a noindex evidence page excluded from sitemaps. Adds release checks and
documentation. No production external-state change is included.

## Integration command sequence for Phase 2D

The reviewer should use PR review/merge controls rather than local rewrite
commands. If local verification is required:

```powershell
git fetch origin
git switch codex/seo-geo-phase-2c-release-readiness
git merge-base --is-ancestor 9ce9b022bfae3b0d277413002ec3d7230c3d46d6 HEAD
git merge-base --is-ancestor ce779dc42cb4ee2ccd1a8711870a0bfa170375dd HEAD
git merge-base --is-ancestor 188eb6c2e0cb4ec2b58c6062d441e4bb4efbc508 HEAD
```

Expected exit status for each ancestry check: `0`.

## Pull requests

No PRs currently exist. Create and merge in this order:

1. Phase 1
2. Phase 2A
3. Phase 2B
4. Phase 2C

Do not squash in a way that changes semantic ancestry until the release owner
has confirmed the deployment workflow and rollback process.
