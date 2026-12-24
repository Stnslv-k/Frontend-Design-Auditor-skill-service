# Release checks

From the repository root with Docker Desktop running, verify the selected context is local. Never print secret-bearing resolved Compose configuration.

```sh
docker context show
docker version
docker compose version
docker compose config --quiet
docker compose build --pull
docker compose up -d
docker compose ps
curl --fail --retry 15 --retry-all-errors --retry-delay 2 http://127.0.0.1:8787/config
docker compose exec -T audit python test_local.py
```

The last test launches real Chromium on mocked HTML with external network requests replaced. It does not validate live retrieval or browser UI. Verify the following separately before publishing.

- Run the exact documented cold start in a clean temporary copy without .env. Verify the UI responds on localhost and the AI checkbox stays hidden. Confirm binding is local only.
- Audit https://example.com or another approved public test site. Check all four screenshots visually. Inspect failures, relative assets, redirects, and partial captures. Verify status messages, retry, keyboard focus and mobile layout. Test blocked local and private destinations using mocked network tests. Confirm no sensitive details in errors.
- Download Markdown and standalone HTML. Open HTML offline, verify all screenshots and escaped content. Inspect print preview. Exercise a mocked AI success and timeout. Confirm no provider call without consent. Never send real customer content to test.
- In skills/frontend-design-auditor, follow README.md against examples/fixture. Run collector and comparison, inspect actual screenshots, Markdown, HTML and detector output. Ensure a read-only agent audit leaves fixture unchanged. Check all relative docs links.
- Verify tracked files, dependencies, licensing and actual limitations. Record dates, host architecture, commands and outcomes below. Run docker compose down for this project only after testing.

## Evidence

### Hallmark and Impeccable

2026-12-24 · macOS arm64, Chrome, Node 24.19.0 and Docker Desktop linux/arm64. The Docker fixture passed with both scanners. The browser harness verified mobile layout, offline HTML images, Markdown, a live example.com check, and exports from a simulated clinic URL using the captured fixture results.

The standalone collector ran twice on the same local URL using a disposable copy of the clinic fixture. The second pass changed the headline, label, icons, type, colors and grid. No production files were edited by the audit.

| Check | Original | Edited copy |
| --- | ---: | ---: |
| Impeccable URL findings | 5 | 0 |
| Impeccable source findings | 4 | 0 |
| Hallmark active rule IDs per snapshot, excluding stamp | 10 | 7 |
| Overflow at 390 px | 610 px | 0 px |

Hallmark gates 19, 30a and 64 cleared. Gate 54 still identified “Clinic appointments” above “Book a clinic appointment”. Remove the redundant label unless it adds useful information. Gate 34 still fired, but none of the four edited views overflowed. Do not hide content to silence it. The edited page still has generic supporting copy and disabled focus outlines. These counts are not a combined quality score.

### Design review · 2026-12-23

- Repeated the Compose checks above on Docker Desktop (Engine 28.0.4, Linux arm64, Compose 2.34.0) in a clean source copy without `.env`. Used `docker compose up --build` after the pull build. Verified loopback binding, hidden AI option, mocked consent and timeout, relative CSS, private destination rejection, redirects and template patterns at all four widths.
- Chrome exercised a rejected URL, retry, example.com, a simulated partial capture and escaped AI output. Impeccable scanned all four HTML snapshots. Inspected Markdown, offline HTML screenshots and the first printed PDF page. Stopped the test project with `docker compose down`.
- The standalone collector and comparison reproduced all four screenshots byte for byte. Impeccable reported five URL findings and four source findings. The fixture stayed unchanged. The sample report includes additional editorial judgment.
- Live provider calls, Hallmark and other architectures were not tested in this pass. Validation runs locally. No GitHub Actions workflow is included.

### Earlier checks

2026-12-22 · macOS arm64 · Python 3.12 · Playwright 1.62.0 · installed Google Chrome

- Docker Desktop 4.40.0, desktop-linux, Engine 28.0.4 linux/arm64, Compose 2.34.0. After disk space was freed, `docker compose build --pull` and `docker compose up -d` succeeded. A clean source copy without `.env` passed `docker compose up --build` using the local build cache. Confirmed loopback binding on port 8787 and AI disabled. In-container `python test_local.py` passed with Chromium sandbox requested. Repeated the browser checks below against the container, inspected four screenshots and the PDF, and ran `docker compose down`. Remote CI and other architectures remain unverified.
- Native `TEST_BROWSER="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" python test_local.py` passed with local axe-core assets. Covered relative CSS, overflow, axe, private addresses, redirect refusal, mocked AI consent, success and timeout. No live AI provider tested.
- A temporary Playwright harness ran Uvicorn on loopback with the same Chrome override. Checked mobile layout at 320 px, keyboard focus, hidden AI option, invalid address and retry, live https://example.com/ at four widths, Markdown and offline HTML downloads, embedded image dimensions and A4 PDF rendering. Inspected all four images and first PDF page. Simulated partial capture and script-like AI text in the UI.
- Ran both README collector commands against the fixture on port 18765 with Chrome, Impeccable and Pandoc. Reviewed scanner JSON, HTML, Markdown and images. Identical PNGs on repeat, unchanged fixture checksum. Overflow measured 680, 610, 232 and 0 px in ascending viewport order. Design catalog lookup succeeded. Relative Markdown links resolved.
