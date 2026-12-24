# Optional tooling

Choose by stack and task. Use installed compatible tools first. Confirm package provenance, current syntax/version, required browser/runtime, and permitted network access before executing downloaded software. Do not automatically install a global tool, package, secondary skill, hook, or change application dependencies. If a tool is unavailable, perform the manual checks and state the limitation; never block the audit solely because an optional tool is unavailable.

## Impeccable — source + rendered-page detector

Official docs: https://impeccable.style/ and https://github.com/pbakaus/impeccable

The following syntax is documented as of December 2026; verify help and version for the installed release. The current detector has 63 deterministic rules, which may change.

```bash
npx impeccable detect --help
npx impeccable detect --json src/
npx impeccable detect --json http://localhost:5173
```

Replace src/ and the URL with actual scoped paths/address. Use an already available local executable or approved pinned package version where possible; npx can fetch and execute external code. Run from project context, without modifying tracked files. URL scans require a compatible installed browser. Scan actual relevant routes with authorization; don't send confidential source or data to third-party services.

JSX/TSX/Vue/Svelte static scans cannot fully evaluate the rendered layout, contrast or state. Scan live local or approved staged URLs when available. Inspect the output, version, errors and exit status; findings are not a tool execution failure. The documented current exit values distinguish clean (0), unable to scan (1), findings (2); verify for the release. Record raw results for comparison when permitted. A zero finding count is not proof of UX quality or accessibility; diagnose false positives and never hide findings merely to achieve zero.

## Hallmark — bundled static checks and optional agent review

The collector runs pinned sloplint on each captured HTML snapshot. Review hallmark.json alongside url.json, source.json and screenshots. Exclude the Hallmark stamp requirement (20) and check overflow advice (34) against actual measurements. Report rule groups once across widths, with differences where present. Do not sum detector counts or treat a style convention as a usability failure. Only claim the separate agent review when actually performed.

Official: https://github.com/nutlope/hallmark
When installed/available and the user's request permits it, use its audit operation as an additional design review. Its documented invocations are /hallmark audit <path> (read-only) and /hallmark redesign <path> (changes existing UI). Don't delegate redesign unless explicitly authorized, and preserve the original copy and wiring. If instructions require explicit naming of Hallmark, honor that; this skill works independently of it.

## Browser and accessibility

Use the available browser automation (or existing Playwright/Cypress setup) for screenshots, keyboard traversal, computed styles and responsive checks. Prefer existing axe-core or Lighthouse integrations if available; validate results manually. Note the test routes, states, environment and limitations (a login wall, absent server, missing browser, reduced permission, or unavailable tool). Never treat screenshots, Lighthouse scores or automated accessibility tests alone as sufficient.

## Design implementation options (never mandatory)

- shadcn/ui: https://ui.shadcn.com/docs/cli — existing shadcn projects can apply a preset. Applying the full preset can reinstall components and overwrite custom changes; consider only the theme or font if appropriate (documented example: `npx shadcn@latest apply <preset> --only theme`). Inspect the preset and diff before accepting; no blind applying, framework migration, or resetting custom component code.
- Fontsource: https://fontsource.org/ — self-host fonts from npm; check actual supported character sets, license, weights and file sizes. Choose fonts for the brand and required Ukrainian/Russian/Norwegian/other language text, not merely to avoid Inter. Prefer minimal weights/subsets, CSS fallback and appropriate font-display.
- NumberFlow: https://number-flow.barvian.me/ — selectively animate changing counters/prices. Preserve final value, locale/units, accessibility and reduced-motion behavior.
- EvilCharts: https://github.com/legions-developer/evilcharts — compatible shadcn/Recharts chart examples when the product actually needs data visualization; prioritize legible scales, labels, units, accurate data, accessible alternatives.
- Lucide Animated: https://lucide-animated.com/ — animated icons only when interaction feedback or state warrants it; keep consistent icon weight and accessible labels. Static existing icons are often preferable.

Verify compatibility and actual component/package licenses before adding assets or libraries. Respect the project's existing technology (including WordPress with no JS build step). Do not add unnecessary dependencies, animation, fonts, or a different design system just because a tool is listed.
