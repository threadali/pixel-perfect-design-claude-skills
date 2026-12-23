---
name: mobile-ui-design
description: Design the screens of a phone or tablet app for iOS, Android, React Native, Flutter or an installable web app, covering touch targets and text sizes per platform, tab bars and sheets, safe areas, gestures with visible alternatives, keyboards and sign in, permission and notification prompts, offline states and onboarding. Use when asked to design a mobile app, app screens, an iOS or Android UI, a tab bar, a bottom sheet, a permission prompt, mobile onboarding, a mobile first screen, or to make a web app feel native on a phone.
metadata:
  version: 1.0.0
---

# Mobile UI design

A phone app is held in one hand, used in short bursts and judged against the best apps on the same phone. Each platform has its own sizes and habits. This skill applies them so the app feels like it belongs.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

## Before you start (restate in four lines)
1. The platforms. iOS, Android, both, or a web app meant to feel installed.
2. The three things people open the app to do.
3. What needs an account, a permission or a connection, and what can work without.
4. Phones only, or tablets and foldables as well.

## The method
1. **Take the platform numbers** from the table below. Do not carry one platform's sizes to the other.
2. **Choose navigation.** A bottom bar with three to five destinations for most apps. Tabs navigate, toolbars act.
3. **Place actions for the thumb.** Main actions low on the screen. Destructive and rare actions away from it.
4. **Respect the edges.** Nothing tappable under the home indicator, the gesture bar or the camera cut out.
5. **Design input.** The right keyboard per field, autofill for names, addresses, passwords and one time codes, passkeys before passwords.
6. **Plan every prompt.** Ask for a permission at the moment its feature is used, with a specific reason.
7. **Design offline and slow states.** Show the last data, mark it as offline, queue safe actions.
8. **Check at the largest system text size** and on the smallest phone you support.

## Platform numbers
| | iOS and iPadOS | Android |
|---|---|---|
| Touch target | 44 by 44pt | 48 by 48dp, 8dp apart |
| Body text | 17pt | 14 to 16sp |
| Text scaling | Supports the system text size up to the accessibility sizes | Supports font scale up to 200 percent |
| Navigation | Tab bar at the bottom, sidebar on iPad | Navigation bar when narrow, a rail when wide |
| Back | Edge swipe and a back button | The system back gesture |
| Edges | Stay inside the safe areas | Draw edge to edge and handle the insets |

Decide layouts by the size of the window, not by the kind of device. At tablet widths show a list and its detail side by side instead of stretching the phone layout.

## Rules that matter
- Every swipe, long press or drag has a visible button or menu that does the same thing.
- Show a pressed state at once. Skeletons for waits of one to ten seconds.
- A sheet is for one simple task. Long or complex flows get a full screen. One sheet at a time.
- Never trap the back action. A deep link opens the exact screen with a sensible way back.
- Fields have visible labels. A placeholder vanishes the moment someone types.
- Never block paste or autofill on password and card fields.
- After a permission is refused, keep working with less. No full screen blocker and no nagging.
- Ask for notifications after a relevant action, such as placing an order, not on first launch.
- Onboarding is short and can be skipped. Let people try the app before asking for an account, a rating or a purchase.
- A destructive action never gets the primary button style.
- Money screens repeat the recipient, amount and timing on a review screen before sending.
- Haptics are rare and always paired with something visible.
- For a web app on a phone, use 16px text in fields, `dvh` units, safe area insets and no disabled zoom.

## Output format
1. The restatement and the three main tasks.
2. The navigation map and the screens for each task, per platform where they differ.
3. Each permission and notification prompt with its timing and wording.
4. Offline, loading and error states.
5. What was not checked. Real devices, the largest text size, tablets.

## Related skills
`ui-states`, `ui-motion`, `responsive-layout`, `app-ui-design`, `accessibility-audit`, `ux-audit`.

## Limits
Say that platform guidance changes each year and should be checked against the current Apple and Android guidelines, that nothing was run on a device unless stated, and that store review rules were not checked.
