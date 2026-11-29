# RFQ Verification

## Result

The RFQ implementation is verified at code, production-render and browser
interaction-contract levels. External Formspree delivery is **not verified**
because no live test inquiry was authorized.

## Form inventory

One `form.rfq-form` exists on each of these routes:

- `/`
- `/request-a-quote/`
- `/carbon-fiber-design-for-manufacturability/`
- `/blog/carbon-fiber-robot-arm-design/`
- `/blog/carbon-fiber-drone-frame-design/`
- `/blog/carbon-fiber-material-selection-guide/`

All forms use:

- method: `POST`;
- encoding: `multipart/form-data`;
- action: the existing `https://formspree.io/f/mqerjlky` endpoint;
- the existing `_gotcha` honeypot.

## Fields

Verified fields:

- `_subject`;
- `_next`;
- `_language`;
- `source_page`;
- `name`, required;
- `company`, required;
- `email`, type `email`, required;
- `phone`;
- `material`;
- `quantity`;
- `project_details`, required;
- `attachment`;
- honeypot `_gotcha`.

The attachment control accepts `.pdf`, `.step`, `.stp`, `.iges` and `.dxf`.

## Localized destinations

The English form targets `/thank-you/`.

German, Japanese, French and Spanish forms use their localized quote pages and
generate language-specific confirmation destinations through `relLangURL`.
All five confirmation pages return 200 and are `noindex`.

## Validation and accessibility

Browser DOM checks confirmed:

- required attributes on name, company, email and project details;
- native email input type;
- labelled fields in the rendered form templates;
- form and controls remain within the viewport at 319px, 390px and 1280px;
- no validation test transmitted data.

## Confirmation route behavior

The five confirmation routes are:

- `/thank-you/`
- `/de/thank-you/`
- `/es/thank-you/`
- `/fr/thank-you/`
- `/ja/thank-you/`

All are absent from sitemaps and carry a `noindex` robots directive.

## Not verified

- Formspree acceptance;
- Formspree email delivery;
- spam scoring;
- backend file retention;
- lead qualification;
- acknowledgement delivery.

Do not describe a rendered or locally validated form as a delivered inquiry.

## Approved delivery test procedure

Before a future delivery test, the sales owner must provide:

1. an approved internal test recipient;
2. a non-confidential test file;
3. a time window for the test;
4. a person responsible for deleting the test lead;
5. confirmation that the test will not trigger customer follow-up.

Record the submission timestamp, confirmation URL, Formspree response,
recipient receipt and cleanup.
