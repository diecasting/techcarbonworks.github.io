# Release Verification Automation

## Existing automation

The GitHub Actions Hugo workflow already runs:

- Hugo production build;
- JSON-LD/schema check;
- multilingual SEO check;
- growth audit;
- hreflang/canonical summaries;
- sitemap presence checks.

Phase 2C does not duplicate those checks.

## Added cumulative release check

`scripts/release-check.py` adds release-specific checks:

- required commercial routes exist;
- required commercial URLs are in sitemaps;
- required pages are indexable;
- six representative RFQ routes each contain one form;
- Formspree action is recognized;
- multipart encoding is present;
- required attribution and contact fields exist;
- name, company, email and project details remain required;
- localized `_next` confirmation URLs are correct;
- no file-upload input or attachment field remains;
- every RFQ form includes the localized email-attachments notice;
- every generated RFQ form is discovered and checked;
- confirmation pages exist and remain noindex;
- confirmation pages are excluded from sitemaps;
- the evidence page remains noindex and excluded from sitemaps;
- taxonomy URLs do not re-enter sitemaps;
- RFQ analytics remain inactive by default;
- staged analytics is not emitted while disabled;
- tracked files are checked for common credential/private-key patterns.

## Command

```powershell
python scripts/release-check.py public --json public/release-check.json
```

Expected summary:

- 79 sitemap URLs;
- 13 required routes;
- 6 RFQ routes;
- 67 generated RFQ forms;
- 5 confirmation routes;
- 0 errors;
- 0 warnings;
- `STATUS: PASS`.

## CI

The workflow runs the release checker after the growth audit and before artifact
upload. A failure stops the build job and therefore prevents deployment from the
existing GitHub Pages workflow.

## Scope

The script verifies the generated static candidate and repository text. It
does not replace:

- GitHub PR review;
- browser-based visual inspection;
- live Formspree delivery testing;
- external analytics QA;
- Search Console recrawl evidence;
- legal, privacy or management approval.
