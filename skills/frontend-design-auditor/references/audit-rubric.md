# Audit rubric

Use the following dimensions in context. Check each for actual evidence rather than banning patterns. Treat accessibility and functionality as release gates, not aesthetic preferences.

| Dimension | Questions and common failure patterns |
| --- | --- |
| Intent & hierarchy | Can a visitor tell what this page does, where they are, and what to do next? Are the dominant action and core information obvious? Competing calls to action, oversized decoration, hero taking space away from the main task, or equal treatment of unequal information are suspect. |
| Brand & distinctiveness | Does the layout express this business/product rather than a reusable startup landing page? Check default indigo/violet gradients, blurred glows, glass panels, dark neon, fashionable fonts, identical three-column grids, generic bento layouts, uniform rounding. Do not penalize appropriate brand choices or familiar conventions. |
| Composition | Check rhythm, alignment, meaningful grouping, column proportions, consistent margins, useful whitespace, responsive density, nested boxes, repetitive frames, decorative dividing lines, and inefficient use of screen real estate. Dashboards may need compact tables; editorial and commerce pages may need imagery. |
| Typography | Check coherent roles (heading, body, label, numbers), intentional scale, weights, line height, spacing, line length, text wrapping, long translated strings and real glyph coverage. Inter and system fonts can be excellent when intentional. Avoid tiny or low-contrast labels, excessive all-caps, and meaningless tiny section labels. |
| Color & surfaces | Evaluate palette rationale, semantic state colors, accessible contrast, dark mode if present, border/elevation/radius consistency, focal accents versus decorative gradients. Verify actual foreground/background in each state, including overlays. Do not use color alone for meaning. |
| Content & authenticity | Remove or flag empty slogans, repetitive explanations, arbitrary badges, fake verification/live states, unnecessary decorative numbering, redundant headings, hallucinated reviews/metrics/claims, or exposure of implementation details as UI copy. Do not remove required legal text, labels, instructions or real meaningful status; preserve copy in redesign unless change is authorized. |
| Components & states | Inspect coherent buttons, menus, forms, tables, cards and dialogs; distinguish primary/secondary/destructive controls. Check real hover/focus, loading, disabled, validation, errors, empty states, success, accessible naming, feedback and affordances. Avoid nonfunctional placeholder controls, nested interactive elements, confusing icons, decorative emoji as controls and inconsistent component variants. |
| Responsive usability | Inspect desktop/tablet/mobile and small widths. Check order, text wrapping, viewport overflow, fixed elements covering content, sticky bars, modal scroll, menus, touch targets, data tables, zoom/reflow and content-length extremes. Do not assume screenshots represent interactive behavior. |
| Accessibility | Target WCAG 2.2 AA where applicable. Check semantic headings/landmarks, text alternatives, programmatic labels, reading order, keyboard operation and visible unobscured focus, dialogs, errors and status announcements. Check normal text contrast 4.5:1, large text 3:1, and non-text contrast 3:1 for necessary control/state information, observing the standard's exceptions. Check target-size minimum 24×24 CSS px or qualifying exceptions (prefer bigger comfortable touch targets), reflow at 320 CSS px with allowed exceptions, and reduced motion. Automated checks are partial; do not claim conformance based on one scanner. |
| Motion & performance | Verify that motion conveys actual state, preserves readability and works with reduced-motion preference. Avoid infinite attention-grabbing loops, needless animated gradients, entrance effects delaying interaction, and bouncing controls. Inspect layout shifts, payload/network and font/media loading if measurable; otherwise label as potential risk, not measured performance. |

## Ratings (optional)

Use 0–4 per applicable dimension: 0 = broken, 1 = major weaknesses, 2 = functional but inconsistent/generic, 3 = sound with minor issues, 4 = strong with supporting evidence. Use N/A where irrelevant and unknown when not inspected. Cite examples for each rating. If aggregating, state denominator and coverage; compare like-for-like scope only. A high average does not offset a blocking functional or accessibility defect. Never invent a score or claim design quality is mathematically objective.

## References

- LLM UI Smells (catalog of common heuristics, not mandatory bans): https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb
- WCAG 2.2: https://www.w3.org/TR/WCAG22/
- W3C explanations: https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/
