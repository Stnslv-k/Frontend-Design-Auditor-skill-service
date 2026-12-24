# Frontend Design Auditor

[![License MIT](https://img.shields.io/badge/license-MIT-176052)](LICENSE)

Spot generic design patterns and see where they get in the way of a real task. The local app combines Impeccable, Hallmark's sloplint and browser measurements. The agent skill reviews the findings against your product, explains what to keep and proposes changes.

**[Copy the design audit prompt](skills/frontend-design-auditor/references/design-review.md)** to use it with a coding agent without installing the skill.

**[Download ZIP](https://github.com/Stnslv-k/Frontend-Design-Auditor-skill-service/archive/refs/heads/main.zip)** · [Sample audit](skills/frontend-design-auditor/examples/report/DESIGN-AUDIT.md) · [Agent skill](skills/frontend-design-auditor/README.md) · [Validation](docs/VALIDATION.md)

![Design review of the local clinic fixture displayed using a simulated example.org URL](docs/open-audit.png)

*Clinic demo · The headline could describe dozens of businesses. Three equal panels give booking the same weight as secondary links. [See the design verdict and two alternatives](skills/frontend-design-auditor/examples/report/DESIGN-AUDIT.md#design-verdict).*

| Start with | Best for | What you need |
| --- | --- | --- |
| [Web app](#run-your-first-audit) | Capture the page, spot recurring patterns and export evidence | Docker and a trusted public URL |
| [Agent skill](#work-with-a-coding-agent) | Review identity, hierarchy, copy and usability in context | A coding agent and source, screenshots or an authorized preview |
| [Standalone prompt](skills/frontend-design-auditor/references/design-review.md) | Try a read-only design review without installing the skill | An agent with access to your material |

## Run your first audit

You need Docker with BuildKit and Compose 2.17 or later. No account, API key or AI provider is required.

1. Download and unzip the project. Open a terminal in the folder containing `compose.yaml`.
2. Start the service. The first build downloads Chromium and dependencies.

   ```sh
   docker compose up --build
   ```

3. Open **[localhost:8787](http://localhost:8787)**. Paste the final public HTTPS URL of a trusted page you control and select **Run audit**. Try `https://example.com/` for a quick check.
4. Inspect each screenshot before interpreting the findings. Export your report before closing the tab or starting another audit.

| Export | What you get |
| --- | --- |
| **HTML with screenshots** | A single file with embedded images that opens offline |
| **Markdown** | Text findings for an issue or pull request |
| **Print / PDF** | A printable report. Choose **Save as PDF** in your browser |

Press Ctrl+C to stop the service. Run `docker compose down` to remove its container and network. See the [service guide](service/README.md) for configuration and troubleshooting.

## How Hallmark and Impeccable work together

Run **one audit** to get both sets of findings. Docker includes both checkers. Neither requires a model, account or separate installation.

| Report section | What to look for | Example from the clinic demo |
| --- | --- | --- |
| Design review | Patterns that compete with the primary task | Booking, results and support have equal visual weight |
| [Impeccable](https://github.com/pbakaus/impeccable) | Typography, contrast and palette choices | Small gray text is hard to read over the gradient |
| [Hallmark · sloplint](https://github.com/nutlope/hallmark) | Generic copy, decorative elements and inconsistent styling | “Elevate” says little about booking. Emoji introduce every card |
| Browser measurements | Whether a suspected problem affects the rendered page | The layout extends 610 px past a 390 px viewport |

**In the web app**, Chromium opens one URL at 320, 390, 768 and 1440 CSS pixels. At each width the two scanners independently inspect the same temporary HTML snapshot. Scripts and frames are removed, and linked stylesheets are not inlined. Check the screenshots and browser measurements for context. A skipped scan appears as unavailable. The report also includes selected axe-core checks.

**In the [standalone collector](skills/frontend-design-auditor/README.md#run-the-local-collector)**, Impeccable scans the live preview at its own default viewport and optionally scans your source. Hallmark checks the four HTML snapshots. The bundled checker runs automatically. The full Hallmark agent skill is a separate, optional review.

### A clinic booking page, before and after

We edited a copy of the [demo page](skills/frontend-design-auditor/examples/fixture/index.html) to name the task in the headline, remove decorative emoji, improve text contrast and let the cards stack on narrow screens. Then we ran the standalone collector again at the same URL.

| Original demo | Edited test copy |
| --- | --- |
| ![Purple gradient and three cards with emoji under a generic headline](skills/frontend-design-auditor/examples/report/1440.png) | ![Booking headline and three text-only cards on a dark green background](docs/clinic-after.png) |

| Check | Original | Edited copy |
| --- | ---: | ---: |
| Impeccable findings on the live URL | 5 | 0 |
| Impeccable findings in source | 4 | 0 |
| Distinct Hallmark rules per snapshot | 10 | 7 |
| Horizontal overflow at 390 px | 610 px | 0 px |

**What still needs work?** Hallmark caught a label that repeats the new headline. “Clinic appointments” adds little above “Book a clinic appointment.” Its overflow rule also fired, but measurements showed the edited page fit at all four widths. Fix the redundant copy and leave the layout alone.

Count each underlying issue once, even if both tools flag it. Findings cannot establish who made the page or certify accessibility. [Read the design verdict](skills/frontend-design-auditor/examples/report/DESIGN-AUDIT.md) · [Review the test details](docs/VALIDATION.md#hallmark-and-impeccable)

## Work with a coding agent

Copy the complete [frontend-design-auditor directory](skills/frontend-design-auditor) into your agent’s skills folder or point it to [SKILL.md](skills/frontend-design-auditor/SKILL.md). The skill can review source code and screenshots independently of Docker.

| Mode | What the agent does |
| --- | --- |
| `audit` | Reviews evidence, prioritizes issues and proposes acceptance checks. Read-only by default. |
| `polish` | Makes targeted changes while preserving the existing design. |
| `redesign` | Reworks the visual system while preserving content and workflows. |
| `verify` | Compares the same routes and states after changes. Read-only. |

To use both tools, give the agent the exported HTML file and access to your source project. Try this prompt.

```text
$frontend-design-auditor audit
Review report.html alongside the booking page source.
Compare Hallmark and Impeccable findings against the screenshots.
Which choices make the page feel generic or distract from booking?
Group duplicate findings, explain what to keep and give a test for each fix.
Check mobile overflow and keyboard access separately.
Keep application files unchanged.
```

After a fix, capture the same page and give both reports to the agent in `verify` mode. The web app never edits your code. The [optional CLI collector](skills/frontend-design-auditor/README.md#run-the-local-collector) uses its own baseline directory for `--before` comparisons. The skill also includes [WordPress, ACF and WooCommerce guidance](skills/frontend-design-auditor/references/commerce.md).

## Optional AI review

The interface, reports and AI instructions default to English. To enable the AI option, copy [.env.example](.env.example) to `.env`, set an image-capable Chat Completions endpoint and model, and add a key if required. Recreate the container with `docker compose up --build`.

The checkbox starts unchecked. Selecting it sends available 390 px and 1440 px screenshots and selected observations to your configured provider. Its pricing and retention policies apply. See [AI setup](service/README.md#optional-ai).

## Privacy and limitations

- Keep the service on loopback and use trusted pages only. Chromium runs with sandboxing requested. Network filtering is partial.
- Use the final URL. Redirects are blocked, including redirected assets. Private addresses, nonstandard ports and signed-in flows are unsupported. Dynamic content may be incomplete.
- Results stay in the tab until exported or replaced. The app has no audit database or tracking. Report addresses omit query strings and fragments. Check paths and screenshots for sensitive information before sharing.

## Development

This preview was tested on Apple Silicon with Docker Desktop running Linux arm64. See [validation steps and results](docs/VALIDATION.md) for coverage and limitations. To report a bug, include a sanitized example, viewport width, reproduction steps and expected behavior. Keep credentials, private URLs and customer reports out of public issues.

## License

[MIT](LICENSE) for original work. Third-party components retain their own licenses. See [service dependencies](service/README.md#license) and [skill integrations](skills/frontend-design-auditor/references/tooling.md).
