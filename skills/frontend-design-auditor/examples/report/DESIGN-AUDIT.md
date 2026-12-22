# Interface audit

Clinic appointment booking · local demo

One page was checked. Review automated findings before acting on them.

| Viewport | Overflow (px) | Previous overflow (px) | Missing alt | Empty buttons¹ |
|---|---|---|---|---|
| 320 × 720 | 680 | — | 0 | 0 |
| 390 × 844 | 610 | — | 0 | 0 |
| 768 × 1024 | 232 | — | 0 | 0 |
| 1440 × 900 | 0 | — | 0 | 0 |

¹ Check these buttons manually for accessible names. The count includes hidden elements.

## What to check first

At viewport widths of 320, 390, 768 px, the page is wider than the viewport. Check fixed widths, grid layout and long strings. Repeat the measurements after making changes.

## Impeccable

- url — 5 findings. ai-color-palette, gray-on-color, low-contrast, undersized-ui-text
- source — 4 findings. ai-color-palette, gray-on-color, low-contrast, undersized-ui-text

## Code review recommendations

**P1 · Mobile booking.** The main section has a fixed width of 1000 px and three fixed columns. Use a maximum width and stack actions on narrow screens. Verify that all three actions are reachable without horizontal scrolling.

**P1 · Keyboard navigation.** The booking button has no focus outline. Add a visible `:focus-visible` style and verify it using Tab.

**P2 · First screen.** The technical label and cloud architecture copy take space away from booking. Make booking the primary action and keep results and contact options nearby.

## Screenshots

![Current view, 320 px](320.png)

![Current view, 390 px](390.png)

![Current view, 768 px](768.png)

![Current view, 1440 px](1440.png)

## Scope and limitations

Keyboard navigation, interactive states, content and primary tasks require separate review. No overall score was assigned.
