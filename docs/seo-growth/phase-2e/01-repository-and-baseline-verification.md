# Repository and Baseline Verification

## Repository identity

- Repository: `diecasting/techcarbonworks.github.io`
- Remote: `https://github.com/diecasting/techcarbonworks.github.io.git`
- Production branch: `main`
- Phase 2E branch:
  `codex/seo-geo-phase-2e-search-intelligence`
- Phase 2E branch base:
  `49c5d8df3bfd9f819c53bcdc7d13e60766e9d665`
- Start state: clean working tree
- Open pull requests: none

## Release ancestry

| Phase | Commit | Integration |
| --- | --- | --- |
| Phase 1 | `9ce9b022bfae3b0d277413002ec3d7230c3d46d6` | merged |
| Phase 2A | `ce779dc42cb4ee2ccd1a8711870a0bfa170375dd` | merged |
| Phase 2B | `188eb6c2e0cb4ec2b58c6062d441e4bb4efbc508` | merged |
| Phase 2C | `a2628413e39e854f5a70702801ff635162ec77bc` | merged |
| Production merge | `49c5d8df3bfd9f819c53bcdc7d13e60766e9d665` | deployed |

The Phase 2D documentation commit
`1641c4ba14985db0730e437585bba321401876d8` exists on its separate
documentation branch but is not part of production `main`. This does not alter
the production artifact; it means Phase 2E branches from the deployed commit and
records its own evidence independently.

## Production baseline

- URL: `https://techcarbonworks.com/`
- Production commit:
  `49c5d8df3bfd9f819c53bcdc7d13e60766e9d665`
- Final Phase 2D deployment:
  `https://github.com/diecasting/techcarbonworks.github.io/actions/runs/46244477723`
- Production status revalidated on 2026-11-30
- Sitemap page URLs checked: 74
- Non-200 sitemap URLs: 0

## Current configuration

- Hugo: 0.163.3 extended
- Languages: English, German, Japanese, French, Spanish
- Sitemap index: five language child sitemaps
- `robots.txt`: allows crawling and points to the root sitemap
- RFQ event flag: `enable_rfq_events = false`
- Evidence page: `robots: "noindex, follow"`
- Evidence page in sitemap: no
- Confirmation pages: noindex and absent from sitemaps
- Static images: 28 tracked source images
- RFQ provider: existing Formspree endpoint, unchanged

## Existing tooling reviewed

- `scripts/seo-check.py`
- `scripts/schema-check.py`
- `scripts/growth-audit.py`
- `scripts/release-check.py`
- `.github/workflows/hugo.yml`
- Phase 1 through Phase 2D SEO/GEO documentation

Phase 2E adds `scripts/search-intelligence.py` for repeatable URL inventory and
optional Search Console CSV analysis. It does not alter the deployment workflow.

## Baseline integrity conclusion

The production commit, remote `main`, local ancestry and public site were
consistent at branch start. No unrelated work was overwritten or rebased.
