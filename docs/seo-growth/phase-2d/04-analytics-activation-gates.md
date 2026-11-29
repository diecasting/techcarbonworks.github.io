# Analytics Activation Gates

## Production state

- Existing GA4 page-view configuration remains present.
- `analytics.enable_rfq_events` is `false`.
- `assets/js/analytics-events.js` exists in the deployed artifact but is not
  referenced by production HTML while disabled.
- No `rfq_start`, `rfq_submit` or `rfq_confirmation` event was transmitted.
- No customer information was collected or sent by the staged RFQ event code.

## Implemented event contract

| Event | Trigger | Allowed parameters |
| --- | --- | --- |
| `rfq_start` | First focus within an RFQ form | page language, source page, landing page, external referrer domain, UTM values, form location |
| `rfq_submit` | Browser submit event after native form validation | same non-PII fields |
| `rfq_confirmation` | Localized thank-you page when a submit marker exists in the same session | same non-PII fields |

The implementation does not read or transmit names, email addresses, phone
numbers, company names, project text, attachment names or file contents.

## Verification completed

- JavaScript syntax: PASS.
- Disabled flag: PASS.
- Disabled-state script absence across all 74 production sitemap pages: PASS.
- Session-level duplicate prevention: code review PASS.
- Confirmation requires a preceding submit marker: code review PASS.
- Localized confirmation path regex: code review PASS.
- UTM/referrer fields are length-bounded and contain no form values: code review
  PASS.

## Activation prerequisites

1. Privacy and consent review covering GA4, attribution storage and retention.
2. Written approval to activate the feature flag.
3. Preview-environment QA with non-customer test data.
4. Confirm `rfq_start`, `rfq_submit` and `rfq_confirmation` appear once per
   expected session flow.
5. Confirm direct thank-you visits emit no confirmation event.
6. Confirm form operation is unchanged.
7. Confirm no PII or attachment metadata appears in GA4 DebugView/Realtime.
8. Define a non-PII inquiry identifier for later CRM joining.
9. Define qualified inquiry, opportunity and won-business stages outside GA4.
10. Activate production only through a reviewed repository change.

## Future measurement design

- GA4 measures on-site intent and confirmation-page reach.
- Formspree or an approved form provider supplies delivery records.
- CRM supplies sales qualification and business outcome.
- Search Console supplies search queries, impressions, clicks and landing pages.
- Hosting and AI-referrer logs may supplement assistant referrals where a
  distinct referrer is actually observable.

No one system should be treated as a complete lead-attribution source.
