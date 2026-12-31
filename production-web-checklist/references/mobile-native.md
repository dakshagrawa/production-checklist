# Mobile Responsiveness, Lifecycle Resilience, Network Chaos, and Core Flows

Extends `SKILL.md` Steps 4, 9, and 10 beyond 320px overflow and 44x44px touch targets. Aligns with the planned `PWC-MOBILE-v2` review checklist.

## Modern Responsive CSS and Native Primitives

- Prevent table overflow using card stacks or intentional horizontal scroll containers.
- Keep currency and numeric badges on one line (`white-space: nowrap` and `tabular-nums`).
- Keep input `font-size` at least 16px to prevent iOS Safari auto-zoom.
- Respect `env(safe-area-inset-*)` on fixed headers, footers, and sticky bottom bars.
- Prefer `grid-template-columns: repeat(auto-fit, minmax(...))`, `clamp()` fluid type, `aspect-ratio`, `flex-wrap`, and container queries over brittle breakpoint sprawl.
- Prefer native `<dialog>`, popover, and platform controls over hand-rolled JS overlays when browser support matches targets.

## Interruption and Mobile Lifecycle Survival

- Preserve form, checkout, and upload state across app switching, copying 2FA codes, screen lock, Face ID fallback, alarms/Control Center, and Low Power Mode.
- Guard mutating actions against duplicate taps and double-clicks (button disable states plus server-side idempotency keys).
- Replace raw stack traces or API error payloads with concise, actionable user messages.
- Verify the on-screen keyboard never obscures the active input or primary submit button.

## Network Chaos and Graceful Degradation

- Test Wi-Fi to cellular handoffs, slow 3G throttling, 30-second responses/timeouts, blocked third-party APIs, provider outages, and duplicate requests.
- Verify graceful retry, explicit timeout messaging, and offline/error UX instead of infinite spinners or silent drops.

## Core Product Flows

- **Checkout:** persistent order summary and total, early card-brand detection, errors on blur, digital wallets first, single-column layout.
- **Billing:** surface next charge first, warn clearly on expiring cards, order invoices chronologically.
- **Onboarding:** allow exploration before mandatory signup where feasible, minimize setup questions, request OS permissions contextually at the point of use.
- **Mobile-native apps (Expo/iOS/Android):** follow platform navigation conventions and system iconography (such as SF Symbols on iOS).

## Verification Matrix

- [ ] Fixed bottom bars respect `env(safe-area-inset-bottom)` on notched devices.
- [ ] All text inputs render at >=16px and stay visible above the virtual keyboard.
- [ ] Rapid double-tap on submit triggers at most one mutation.
- [ ] Slow/failed network requests time out cleanly with a clear retry action.
- [ ] State survives app backgrounding and return during a multi-step flow.
