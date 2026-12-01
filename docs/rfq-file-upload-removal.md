# RFQ File Upload Removal

## Purpose

The Formspree plan used by TechCarbonWorks does not support the configured file
attachment field. The field was optional in the browser, but its presence could
mislead customers into expecting CAD or drawing delivery through the form.

The quote forms now request the RFQ first and direct customers to email
technical files separately.

## Language scope

The repository defines five production locales:

- English
- German
- Japanese
- French
- Spanish

The shared RFQ templates generate all language versions. The release checker
also covers six representative English RFQ routes across the homepage, quote
page, DFM page and three engineering guides.

## Implementation

- Removed the file input from `layouts/shortcodes/rfq_form.html`.
- Removed the file input from `layouts/partials/sections/rfq.html`.
- Removed the unused `attachmentLabel` translations.
- Added localized before/after strings rendered around the configured RFQ email
  address.
- Added a visible `.rfq-attachment-note` block to every RFQ form.
- Updated request-a-quote guidance in all five languages.
- Corrected robot-arm and UAV pages that previously implied direct file upload.
- Updated `scripts/release-check.py` to reject file inputs and require the
  email-attachments notice on every discovered RFQ form.

## Preserved behavior

- Formspree endpoint:
  `https://formspree.io/f/mqerjlky`
- POST method and multipart encoding.
- `_subject`, `_next`, `_language` and `source_page`.
- Required name, company, email and project details.
- Email input type and native validation.
- Quantity constraints, autocomplete and honeypot.
- Localized confirmation destinations.
- GA4 base configuration and disabled RFQ event extension.

## Customer guidance

The form now explains that customers should:

1. submit the RFQ first;
2. email drawings, CAD files and technical documents separately;
3. include their company name and project details in that email.

## Validation constraints

The host application-control policy blocks the local Hugo executable. The
existing approved GitHub Actions workflow was therefore used for generated-site
verification.

## GitHub Actions verification

- Candidate commit:
  `1c8accc20bf21c4bcbe8c093a35111e775a47b74`
- Workflow: `Hugo Build & Deploy`
- Run: `46606297223`
- URL:
  `https://github.com/diecasting/techcarbonworks.github.io/actions/runs/46606297223`
- Result: **SUCCESS**
- Deployment job: skipped as expected for an unmerged pull request

The production build succeeded for all five configured languages:

| Language | Generated RFQ-bearing pages |
| --- | ---: |
| English | 19 |
| German | 12 |
| Japanese | 12 |
| French | 12 |
| Spanish | 12 |
| **Total** | **67** |

The cumulative release checker inspected all 67 generated RFQ forms and
reported:

- 79 sitemap URLs;
- 13 required routes;
- 6 representative RFQ routes;
- 67 generated RFQ forms;
- 5 confirmation routes;
- 0 errors;
- 0 warnings;
- `STATUS: PASS`.

That pass means every generated RFQ form contained the attachment instruction
marker and none contained a file input or `attachment` field. It also means the
six representative forms retained the configured Formspree endpoint, POST and
multipart contract, required fields, source/language fields and localized
confirmation URLs.

The other GitHub Actions audit results were:

- schema: 144 files, 0 issues;
- multilingual SEO: 107 files, 0 issues, 514 hreflang tags;
- growth audit: 107 routes, 485 JSON-LD blocks, 0 warnings;
- canonical check: 144 canonical tags found.

The workflow's shell-based hreflang summary reported 182 matching lines and no
quoted `x-default` match. The dedicated SEO checker reported 514 hreflang tags
and 0 issues, so the shell summary is a counting/quotation limitation rather
than an RFQ regression. The expected English-versus-translation page-count
warning remains.

## Responsive browser verification

The successful pull-request workflow exposes no downloadable Pages artifact or
preview URL. A local browser preview was therefore assembled from the existing
generated request-a-quote pages, the candidate form markup, the five locale
strings and the candidate `.form-note` CSS. This preview did not invoke the
blocked Hugo executable or alter the repository output.

Tested in the authorized ChatGPT in-app browser at:

- 390 x 844 px;
- 1280 x 800 px.

Tested URLs:

- `http://127.0.0.1:8766/request-a-quote/`
- `http://127.0.0.1:8766/de/request-a-quote/`
- `http://127.0.0.1:8766/es/request-a-quote/`
- `http://127.0.0.1:8766/fr/request-a-quote/`
- `http://127.0.0.1:8766/ja/request-a-quote/`

Results:

| Language | Mobile note height | Desktop note height | Overflow or clipping |
| --- | ---: | ---: | --- |
| English | 213 px | 107 px | None |
| German | 292 px | 134 px | None |
| Spanish | 266 px | 107 px | None |
| French | 266 px | 134 px | None |
| Japanese | 266 px | 107 px | None |

At both viewports:

- the form remained inside the viewport;
- the notice remained inside the form;
- the contact email remained inside the notice;
- the notice had no internal horizontal overflow;
- document width stayed below viewport width;
- the submit button remained visible with 28 px separation from the notice;
- no file input or attachment field was present;
- the localized notice text rendered with the exact expected email address.

English and German mobile screenshots and an English desktop screenshot were
visually inspected. The remaining languages were verified through rendered DOM
measurements and localized text extraction.

The preview is not a substitute for the CI build. It is a source-accurate visual
harness used only to cover the missing responsive evidence; CI remains the
authority for the complete generated site.

No live RFQ or email was submitted.
