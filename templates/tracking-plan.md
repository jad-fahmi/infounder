# Tracking plan

Used by `/infounder metrics`. Pre-PMF: 10-15 events, each tied to a decision. Name events `object_action` in the past tense. No personal data in properties. Capture revenue events **server-side**.

## North-star and inputs
- **North-star (delivered value, not signups):** <e.g. weekly active teams that completed X>
- **Inputs you can move:** activation rate · frequency · week-4 retention · referral
- **Activation (time-bound):** a user who <does X> within <7> days of signup

## Events
| Event | When it fires | Key properties (no PII) | Decision it informs |
|---|---|---|---|
| `signup_completed` | account created | `source` (UTM), `plan_intent` | acquisition quality by channel |
| `<core_object>_created` | the first real use | `template?`, `ms_since_signup` | **activation** |
| `<activation_event>` | the aha moment | — | the metric everything else serves |
| `invite_sent` | user invites someone | `channel` | referral loop |
| `checkout_started` / `subscription_started` | payment page / success (server-side) | `plan`, `interval` | revenue funnel |
| `subscription_canceled` | cancel confirmed (server-side) | `reason` | churn reasons |

## Weekly dashboard (one page)
Acquisition by source · signup → activation → week-1/week-4 retention · MRR (new, churned) · cost (infra + AI) · support load · the current experiment's number.

## Hygiene
Identify users consistently (anonymous → known) · consent where required · retention limit · no event for something you'll never act on · review events quarterly and delete the dead ones.
