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

The host application-control policy blocks the local Hugo executable. No
generated-output or browser verification was performed against the modified
templates. Source-level and existing generated-artifact audits are documented in
the final branch report.
