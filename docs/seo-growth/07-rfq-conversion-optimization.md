# RFQ Conversion Optimization

## Baseline

In the current 28-day window:

- `/request-a-quote/`: 30 impressions, 1 click, 3.33% CTR, average position
  15.37.
- The Spanish quote page produced 1 click from 8 impressions.
- The Japanese quote page produced no clicks from 10 impressions.
- Actual form submissions and qualification outcomes are unavailable because
  GA4 is not connected and no CRM export was supplied.

## Friction and attribution findings

- The form posted to a single English confirmation URL from every language.
- Company was optional despite the B2B qualification objective.
- The source page was not submitted with the inquiry.
- Quantity accepted invalid values.
- Inputs lacked autocomplete semantics.
- Success pages inherited the default article layout and displayed a zero date.
- Only English had a dedicated confirmation page.

## Changes implemented

- Localized the Formspree `_next` URL for each language.
- Added the form language to the submission payload.
- Added the originating page path to the submission payload.
- Made company required.
- Added autocomplete fields for name, organization, email and phone.
- Added minimum/step/inputmode controls to quantity.
- Added localized German, Spanish, French and Japanese confirmation pages.
- Removed the zero-date artifact from generic single pages.

## Measurement to add

Do not infer conversion improvement from these code changes. Instrument:

1. RFQ page view.
2. First form interaction.
3. Attachment email handoff, outside the form.
4. Submit click.
5. Successful confirmation-page view.
6. Sales-qualified inquiry event.
7. Quote issued.

Use a shared inquiry ID or UTM/source-page field to connect the site event to
the CRM record.

## Next experiment queue

| Test | Hypothesis | Primary KPI |
| --- | --- | --- |
| Add project-stage selector | Sales can route prototype versus production faster | Qualified-inquiry rate |
| Add process/industry selector | The seller gets intent context without extra typing | Qualification completeness |
| Test “Talk to an engineer” secondary CTA | Some buyers are not ready for a formal RFQ | RFQ-start rate |
| Add sample RFQ checklist near the form | Complete submissions reduce follow-up cycles | Completion and quote turnaround |
| Add NDA/confidentiality option | Sensitive aerospace and robotics buyers may hesitate to email CAD | Follow-up attachment rate where measurable |

External form submissions were not performed during this audit.
