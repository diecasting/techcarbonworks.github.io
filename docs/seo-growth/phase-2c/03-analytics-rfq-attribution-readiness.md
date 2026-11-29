# Analytics and RFQ Attribution Readiness

## Current production state

- A GA4 `gtag.js` configuration is present in the site template.
- No RFQ-specific event implementation is present in production HTML.
- The form posts to a Formspree endpoint configured in the repository.
- The current production form lacks `_language` and `source_page` hidden fields.
- The existing thank-you route is noindex.
- GA4 account access remains unavailable through GSC Wizard.
- CRM qualification and closed-business data are unavailable.

No external analytics configuration or account setting was changed.

## Staged implementation

- Added `assets/js/analytics-events.js`.
- Added an optional partial that loads the event script only when
  `analytics.enable_rfq_events` is true and a GA4 ID exists.
- Set `enable_rfq_events = false` by default.
- The script records no form-field values, file names or message content.
- The release checker fails if the staged script appears in generated HTML while
  the feature flag is disabled.
- JavaScript syntax passed Node's `--check`.

## Event specification

| Event | Trigger | Parameters | Duplicate prevention |
| --- | --- | --- | --- |
| `rfq_start` | First focus inside an RFQ form | page language, source page, landing page, referrer domain, UTM source/medium/campaign, form location | Session key per form index |
| `rfq_submit` | Valid form submit event | same attribution fields plus form location | Session key per form index and broad submit marker |
| `rfq_confirmation` | Thank-you page when a preceding submit marker exists | same attribution fields | Session confirmation marker |

No conversion or lead event is sent at submit. `rfq_confirmation` only proves
that the browser reached a project confirmation page. It does not prove
Formspree delivery or sales qualification.

## Attribution stored in session

The browser stores the current landing path, page language, external referrer
hostname and three UTM values in `sessionStorage`. These values are not sent as
page-view fields until the staged events are activated.

The implementation does not store names, email addresses, phone numbers,
company names, project details, attachment names or file contents.

## Recommended reporting dimensions

- landing page path;
- source page path;
- page language;
- external referrer domain;
- UTM source, medium and campaign;
- form location;
- RFQ started, submitted and confirmation reached;
- later CRM stage, kept outside GA4 PII fields.

## Duplicate and reliability rules

- Start and submit are deduplicated per form in the browser session.
- Confirmation requires the submit marker from the same origin and session.
- A user who submits in two browser sessions may produce two events.
- Browser blockers, storage restrictions or page abandonment can prevent event
  capture.
- Formspree acceptance is not directly visible to the static frontend.
- CRM qualification must join on a separate non-PII inquiry identifier or
  provider record, not on message text.

## Consent and privacy considerations

Activation requires:

1. confirmation of the site's consent and privacy approach;
2. agreement on UTM/referrer retention;
3. confirmation that no personal form values are included;
4. review of applicable consent mode or regional behavior;
5. documented retention and access controls;
6. human approval to activate the flag.

## QA test cases

| Test | Expected |
| --- | --- |
| Flag false | No event script and no `__TCW_ANALYTICS__` in HTML |
| Flag true with GA4 ID | Script loads once after page content |
| First field focus | One `rfq_start` event |
| Repeat focus | No duplicate start event |
| Invalid required submission | Browser blocks submit; no submit event |
| Valid submit attempt | One `rfq_submit` event |
| Redirect to thank-you | One `rfq_confirmation` event |
| Direct thank-you visit | No confirmation event |
| Complete form values | No names, email, phone, company, project text or file names in event payload |
| UTM visit followed by internal navigation | Original session attribution retained |
| Same form reopened in same session | Start/submit not duplicated |

The staged script was syntax-checked. A live event QA was not run because that
would be an external analytics activation and would require an actual form
submission.
