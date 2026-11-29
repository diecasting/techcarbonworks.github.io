# Release Execution Log

## Pre-release state

Verified before the first production write:

- repository: `diecasting/techcarbonworks.github.io`;
- production branch: `main`;
- production baseline:
  `60dbe0b101a17fb79d399f6eaad5673ae2a04a7f`;
- local working tree: clean;
- required phase branches and commits: present;
- existing pull requests: none;
- repository rulesets API: no rulesets returned;
- deployment workflow: `.github/workflows/hugo.yml`;
- deployment target: GitHub Pages environment `github-pages`;
- latest baseline deployment run: successful.

Classic branch-protection details were not exposed through the connected GitHub
App. Merge operations still used GitHub's normal merge endpoint, so repository
protections and required checks remained authoritative.

## Integration sequence

| Step | PR | Head | Base | PR CI | Merge commit | Deployment | Production result |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| Phase 1 | #1 | `9ce9b02` | `60dbe0b` | PASS | `3d512c9` | run `46243092482`, PASS | Core routes, localized confirmations and RFQ attribution present |
| Phase 2A | #2 | `ce779dc` | `3d512c9` | PASS | `a86abaa` | run `46244186645`, PASS | Robotics/UAV commercial children and DFM layout prerequisites present |
| Phase 2B | #3 | `188eb6c` | `a86abaa` | PASS | `4a34599` | run `46244341911`, PASS | DFM guide and three engineering guides present |
| Phase 2C | #4 | `a262841` | `4a34599` | PASS | `49c5d8d` | run `46244477723`, PASS | Evidence page `noindex`; RFQ event extension absent |

The repository used merge commits, preserving each authorized candidate commit
in `main` history and leaving a precise rollback path.

## Deployment links

- Phase 1:
  `https://github.com/diecasting/techcarbonworks.github.io/actions/runs/46243092482`
- Phase 2A:
  `https://github.com/diecasting/techcarbonworks.github.io/actions/runs/46244186645`
- Phase 2B:
  `https://github.com/diecasting/techcarbonworks.github.io/actions/runs/46244341911`
- Phase 2C:
  `https://github.com/diecasting/techcarbonworks.github.io/actions/runs/46244477723`

## Pull requests

- https://github.com/diecasting/techcarbonworks.github.io/pull/1
- https://github.com/diecasting/techcarbonworks.github.io/pull/2
- https://github.com/diecasting/techcarbonworks.github.io/pull/3
- https://github.com/diecasting/techcarbonworks.github.io/pull/4

All four PRs are closed and merged. No open PR remains.

## Production verification after each deployment

### Phase 1

- Homepage, robots, sitemap, quote and five confirmation routes loaded.
- Quote form exposed `_language` and `source_page`.
- Confirmation pages were `noindex`.
- Planned Phase 2A/2B routes still returned the 404 page.

### Phase 2A

- Homepage returned to the commercial title.
- Robotics and UAV child pages loaded with self-canonicals.
- Planned Phase 2B routes still returned the 404 page.

### Phase 2B

- DFM and all three engineering guides loaded.
- Each page had one H1, indexable robots, canonical metadata and contextual
  links to the relevant commercial page.

### Phase 2C

- `/quality-documentation/` loaded with `noindex, follow`.
- The evidence page was absent from all child sitemaps.
- The RFQ event script was absent.
- The complete 74-URL sitemap inventory returned HTTP 200.

## Corrections and incidents

No production rollback, emergency correction or release-blocking defect
occurred. One browser audit returned a blank measurement for
`/robotics-carbon-fiber-parts-manufacturer/`; an immediate recheck returned the
correct title, canonical, robots directive, JSON-LD and H1. This is recorded as
a browser-test timing anomaly, not a production failure.
