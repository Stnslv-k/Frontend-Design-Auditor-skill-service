# Open Audit · 0.1.0

Local, open-source frontend review for a public page you control. No registration, API key, account or external AI service required. The interface and reports use English by default. This is an early preview.

## Quick start

Install Docker with Compose v2. From the repository root (one level above this file) run

```sh
docker compose up --build
```

Open [localhost:8787](http://localhost:8787), paste a complete public HTTPS URL, and select **Run audit**. The first build downloads Chromium, npm and Python dependencies. Use the final canonical URL. Stop with Ctrl+C. Run `docker compose down` to remove the service.

## Results

- Chromium captures the first viewport at 390, 1440, 768 and 320 CSS pixels. These simulate widths, not physical devices.
- Each view reports overflow, headings, small text candidates, missing alt attributes, card class counts and selected axe-core rules. Inspect the screenshots for errors, login walls, incomplete rendering or cookie notices.
- Download text-only Markdown or a standalone HTML file with embedded screenshots. The print view supports Save as PDF in compatible browsers.
- No audit database or user tracking. The current result lives in the tab until replaced or closed. Export files locally before leaving. Network requests are necessary to visit the target. Reports may contain private information.

## Optional AI

From the repository root copy .env.example to .env and configure AI_URL (complete /v1/chat/completions endpoint), AI_MODEL (vision model) and AI_KEY if required. Restart Compose. The checkbox is off by default. Enabling it sends available first-view screenshots at 390 and 1440 px plus a limited set of observations to that provider. Its charges and retention rules apply. Use HTTPS for remote providers. Never commit .env. For local inference the endpoint must be reachable from the container. Container localhost refers to the container itself.

## Boundaries

Designed for one person and trusted, authorized pages only. Keep the loopback binding. Do not expose to a network or run arbitrary untrusted URLs. The service requests Chromium process sandboxing and does not retry with it disabled. The application checks IPv4 destinations and restricts browser requests but does not provide an independent network firewall. For stricter containment use an isolated VM and an outbound firewall. Do not mount credentials or the Docker socket.

One URL per run, one job at a time. Only public IPv4 HTTP/HTTPS GET requests on standard ports are supported. Request filtering, suppressed cookies, blocked third-party resources, redirects, bot protection and delayed JS may affect fidelity. No checkout submission, automatic crawl, authenticated testing, PHP inspection, Lighthouse, Impeccable or automatic code edits. Results are partial and cannot establish WCAG conformance. The optional AI review is qualitative.

## Development

For development outside Docker, change into service/. The Python entry point is app:app. The UI is a single HTML file. Docker copies axe.min.js and its license from the pinned npm dependency into vendor/. To test outside Docker, install requirements.txt, install Playwright Chromium, run npm ci, create vendor/ and copy node_modules/axe-core/axe.min.js into it. Then run `python test_local.py`. TEST_BROWSER can point at a compatible Chromium executable. The test uses an in-memory response fixture with a real browser and checks local destination rejection. Docker and live AI provider integration still need independent validation.

## License

MIT for original files. Dependencies retain their licenses. [axe-core 4.10.3](https://github.com/dequelabs/axe-core/tree/v4.10.3) is included unchanged in the built image under MPL 2.0. Its license is available at /app/vendor/LICENSE in the image. See package-lock.json and requirements.txt for dependencies.
