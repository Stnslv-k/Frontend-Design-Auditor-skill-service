# Frontend Design Auditor

[![Service checks](https://github.com/Stnslv-k/Frontend-Design-Auditor-skill-service/actions/workflows/check.yml/badge.svg)](https://github.com/Stnslv-k/Frontend-Design-Auditor-skill-service/actions/workflows/check.yml)
[![License MIT](https://img.shields.io/badge/license-MIT-176052)](LICENSE)

Check how a page fits four screen sizes, find accessibility issues and share a report with screenshots. Run the local web app with Docker or use the standalone skill to trace findings back to your code.

**[Download ZIP](https://github.com/Stnslv-k/Frontend-Design-Auditor-skill-service/archive/refs/heads/main.zip)** · [Sample audit](skills/frontend-design-auditor/examples/report/DESIGN-AUDIT.md) · [Agent skill](skills/frontend-design-auditor/README.md) · [Validation](docs/VALIDATION.md)

![Open Audit showing a completed four-screen check and report export options](docs/open-audit.png)

## Run your first audit

You need Docker with Compose v2. No account, API key or AI provider is required.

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

## What the report shows

Chromium opens one URL at **320, 390, 768 and 1440 CSS pixels**. Each capture shows the initial viewport. These are simulated screen sizes. The report includes horizontal overflow, H1 counts, missing image alt attributes, small text candidates and selected axe-core accessibility checks.

For example, the [clinic booking fixture](skills/frontend-design-auditor/examples/fixture/index.html) uses a fixed 1000 px layout. The [sample skill report](skills/frontend-design-auditor/examples/report/DESIGN-AUDIT.md) shows why testing desktop alone misses the problem.

| Viewport width | 320 px | 390 px | 768 px | 1440 px |
| --- | ---: | ---: | ---: | ---: |
| Horizontal overflow | 680 px | 610 px | 232 px | 0 px |

After making the layout responsive, repeat the audit. Check that all three actions are reachable without scrolling sideways. Test keyboard navigation separately. Automated checks alone cannot establish accessibility conformance.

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
Trace mobile overflow to the responsible component and CSS rule.
List the affected widths and an acceptance test for each fix.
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
