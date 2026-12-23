# Interface audit

Clinic appointment booking · local demo

## Design verdict

Assuming the main task is booking a visit, the page gives the most space to the least useful information. Hide the clinic name and “Elevate your wellness journey” could introduce a gym, a meditation app or a supplement store. “Book appointment” is the first concrete promise a patient can act on.

**Keep** the direct labels for booking, results and contact. Patients returning for results need a clear shortcut.

**Change** the order of emphasis. The centered gradient hero, “SYSTEM READY” label and three equal panels make the page look like a software launch. The gradient can stay if it belongs to the clinic. The stronger intervention is to move booking into the opening section and give results and contact a smaller, consistent place nearby.

| Direction | When to choose it | First screen |
| --- | --- | --- |
| Booking first | Patients already know the clinic | A clear appointment heading, one prominent booking button and two secondary links |
| Doctor first | Patients need help choosing a clinician | A doctor or specialty selector leading into booking, if supported by the existing workflow |

Start with **booking first**. It uses the existing actions without introducing a new flow. At 390 and 1440 px, check whether a visitor can identify how to book and where to find results before scrolling. Confirm the keyboard reaches all three actions in a logical order.

## Responsive evidence

The following measurements cover the single demo page. The design verdict above is a contextual review, separate from the automated collector output.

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
