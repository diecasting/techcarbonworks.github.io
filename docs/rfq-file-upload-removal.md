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

## Remaining verification gap

The pull-request workflow skips its Pages artifact upload, and the run exposes
no downloadable artifact or preview URL. Responsive browser screenshots at
390px and desktop width therefore could not be captured against the CI output
without changing CI or bypassing host policy.

Static inspection confirms the note is inserted inside the existing form
container, uses the unchanged responsive form layout, has conservative padding,
and permits the email link to wrap with `overflow-wrap: anywhere`. This is not a
substitute for a browser screenshot.

No live RFQ or email was submitted.
