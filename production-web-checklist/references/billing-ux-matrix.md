# Conditional Billing UX Review Matrix (`#36`)

Optional user-flow verification matrix extending `SKILL.md` Steps 4 and 9 and [mobile-native.md](mobile-native.md). Apply **only** to products that actually include billing, subscriptions, or invoicing. Do not add payment flows to non-billing apps, invent pricing, manufacture urgency, or claim legal or tax compliance.

## Billing Case Matrix

| Flow / State | Expected UX & Copy | Required Evidence (Keyboard, Narrow Width, Error State) |
| :--- | :--- | :--- |
| **Upcoming charge** | Display exact amount, currency, billing date, and time zone assumptions when relevant. | Screenshot/DOM note at desktop and ~390px width; confirm zero clipped numerals; verify failed-fetch error copy does not show `$0.00` as if free. |
| **Expiring or failed payment method** | Name the affected payment method (masked last 4 only, never raw PAN/CVV) and provide a clear recovery action. | Keyboard Tab/Enter reaches update control with visible focus indicator; declined/network error preserves form state without exposing secrets. |
| **Invoice history & download** | Lead with human-readable date, amount, status, and accessible download link name rather than only internal invoice IDs. | Confirm each row's download action has a unique accessible label (for example, date + amount); narrow viewport scrolls table internally or stacks cleanly without page overflow. |
| **Plan change & proration confirmation** | Explain actual proration calculation, effective date, currency, and next renewal amount before confirmation; clearly label assumptions if preview is estimated. | Confirm focus enters/returns properly for any confirmation dialog; Escape/Cancel aborts without mutating the plan; API failure surfaces actionable retry guidance. |
| **Cancellation** | Keep cancellation discoverable and keyboard-accessible without dark-pattern loops; state exact effective end date, data retention/access consequences, and final confirmation button wording. | Verify keyboard-only path from billing settings to confirmation; test error state on cancellation failure so UI never reports "Canceled" optimistically before server confirmation. |

## Verification Vocabulary

Record each applicable row as `pass`, `fail`, `blocked`, or `unrun` with the exact test environment (sandbox/test mode vs unverified live billing). Never charge real cards during checklist verification without explicit owner authorization.

## Attribution and Limits

Informed by the Ledgerly billing-page design review ([source reel](https://www.instagram.com/reel/DfCRoE7hGsv/); credit remains with the linked creator). Fictional product demonstration and creator heuristics only, not independent user research or legal compliance guidance. No third-party tool or UX Engine package is installed or recommended.
