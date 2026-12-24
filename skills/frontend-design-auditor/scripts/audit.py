"""Local collector for authorized, trusted previews. Never expose as a public API."""
import argparse, json, shutil, subprocess, os, re
from pathlib import Path
from urllib.parse import urlsplit
from playwright.sync_api import sync_playwright
import hallmark_scan

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("url")
parser.add_argument("--source", type=Path)
parser.add_argument("--out", type=Path, required=True)
parser.add_argument("--before", type=Path)
parser.add_argument("--render", action="store_true", help="Render an existing report again")
args = parser.parse_args()
out = args.out
url = urlsplit(args.url)
if url.scheme not in ("http", "https") or not url.hostname or url.username or url.password:
    parser.error("Use a trusted HTTP(S) preview without credentials")

def render():
    if not shutil.which("pandoc"):
        print("HTML skipped: install Pandoc")
        return
    css = """body{font:17px/1.6 system-ui;color:#18314a;max-width:960px;margin:auto;padding:4vw;overflow-wrap:anywhere}
h1,h2{line-height:1.2}h2{margin-top:2em;border-bottom:2px solid #087968}
table{width:100%;border-collapse:collapse}td,th{padding:8px;border-bottom:1px solid #ddd;text-align:left}
img{max-width:100%;max-height:75vh}a{color:#006b60}pre{white-space:pre-wrap}"""
    body = subprocess.check_output(["pandoc","-f","gfm-raw_html","-t","html5","DESIGN-AUDIT.md"],cwd=out,text=True)
    (out/"index.html").write_text('<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta http-equiv="Content-Security-Policy" content="default-src &#39;none&#39;; img-src &#39;self&#39; data:; style-src &#39;unsafe-inline&#39;"><title>Interface audit</title><style>'+css+'</style><body>'+body+'</body></html>',encoding="utf8")

if args.render:
    render()
    raise SystemExit
out.mkdir(parents=True, exist_ok=False)
baseline = json.loads((args.before/"metrics.json").read_text()) if args.before else None
hallmark = {}
if baseline and baseline["url"] != args.url:
    parser.error("Compare the same URL")
metrics = {"url":args.url, "screens":{}, "detector":{}}
lines = ["# Interface audit", "", "Site — "+re.sub("[^a-zA-Z0-9.:-]", "",url.hostname), "", "One page was checked. Review automated findings before acting on them.", "",
         "| Viewport | Overflow (px) | Previous overflow (px) | Missing alt | Empty buttons¹ |", "|---|---|---|---|---|"]
try:
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=os.getenv("AUDIT_BROWSER") or None,
                                    chromium_sandbox=os.getenv("AUDIT_TRUSTED_NO_SANDBOX") != "1")
        for width,height in [(320,720),(390,844),(768,1024),(1440,900)]:
            page = browser.new_page(viewport=dict(width=width,height=height),reduced_motion="reduce")
            try:
                response = page.goto(args.url,wait_until="load",timeout=25000)
                if not response or not response.ok:
                    raise RuntimeError("HTTP error")
                page.wait_for_timeout(500)
                row = page.evaluate("""() => ({
                  overflow: Math.max(0, document.documentElement.scrollWidth-innerWidth),
                  alt: document.querySelectorAll('img:not([alt])').length,
                  empty: [...document.querySelectorAll('button')].filter(b=>!b.innerText.trim()&&!b.getAttribute('aria-label')&&!b.getAttribute('aria-labelledby')).length,
                  h1: document.querySelectorAll('h1').length,
                  elements: ['a[href]','form','input','button'].map(s=>document.querySelectorAll(s).length)
                })""")
                page.screenshot(path=str(out/f"{width}.png"),full_page=True,animations="disabled",timeout=12000)
                try:
                    hallmark[str(width)] = hallmark_scan.scan(page.evaluate(hallmark_scan.SNAPSHOT), row["overflow"])
                except Exception:
                    hallmark[str(width)] = None
                old = baseline["screens"].get(str(width),{}).get("overflow","—") if baseline else "—"
                lines.append(f"| {width} × {height} | {row['overflow']} | {old} | {row['alt']} | {row['empty']} |")
            except Exception as error:
                row = {"error":type(error).__name__}
                lines.append(f"| {width} | Page load or capture failed | — | — | — |")
            finally:
                page.close()
            metrics["screens"][str(width)] = row
        browser.close()
except Exception as exc:
    lines.append("\nBrowser unavailable. Check your Chromium installation and environment settings.")
    metrics["browser_error"] = type(exc).__name__
lines += ["","¹ Check these buttons manually for accessible names. The count includes hidden elements.", "", "## What to check first",""]
bad = [w for w,r in metrics["screens"].items() if r.get("overflow")]
if bad:
    lines.append("At viewport widths of "+", ".join(bad)+" px, the page is wider than the viewport. Check fixed widths, grid layout and long strings. Repeat the measurements after making changes.")
else:
    lines.append("No horizontal overflow detected at the measured viewport sizes." if any("overflow" in r for r in metrics["screens"].values()) else "No measurements succeeded.")
lines += ["","## Impeccable",""]
for name,target in [("url",args.url),("source",str(args.source.resolve()) if args.source else None)]:
    if not target:
        continue
    try:
        proc = subprocess.run(["impeccable","detect","--json",target],capture_output=True,text=True,timeout=65)
        if proc.returncode not in (0,2):
            raise RuntimeError("scan failed")
        records = json.loads(proc.stdout)
        if not isinstance(records,list):
            raise ValueError("unknown format")
        (out/f"{name}.json").write_text(proc.stdout)
        status = str(len(records))
        rules = sorted({re.sub('[^a-zA-Z0-9_-]','',str(item.get("antipattern","unknown"))) for item in records})
        lines.append(f"- {name} — findings ({status}). "+", ".join(rules))
    except (OSError, RuntimeError, ValueError, subprocess.TimeoutExpired) as error:
        status = type(error).__name__
        lines.append(f"- {name} — check failed ({status}).")
    metrics["detector"][name] = status
lines += ["","## Hallmark · sloplint",""]
views = {}
for width, findings in hallmark.items():
    if findings is None:
        continue
    for gate, item in findings.items():
        key = (gate, item["evidence"], item["fix"])
        views.setdefault(key, []).append(f"{width} px × {item['count']}")
coverage = sum(v is not None for v in hallmark.values())
metrics["detector"]["hallmark_views"] = coverage
(out/"hallmark.json").write_text(json.dumps(hallmark, ensure_ascii=False, indent=2))
lines.append(f"Static snapshots scanned: {coverage} of 4. Examples can overlap with Impeccable. Review each suggestion in context.")
if not coverage:
    lines.append("Hallmark unavailable. Check Node.js and snapshot size.")
elif not views:
    lines.append("No reviewable Hallmark findings on scanned snapshots.")
for (gate, evidence, fix), widths in views.items():
    sample = " ".join(evidence.split()).replace("`", "'")
    lines.extend(["", f"- Gate {gate} ({', '.join(widths)}) — `{sample}`. {fix}"])
lines += ["","## Screenshots",""]
for width,row in metrics["screens"].items():
    if "error" not in row:
        if args.before and (args.before/f"{width}.png").exists():
            shutil.copyfile(args.before/f"{width}.png",out/f"before-{width}.png")
            lines.append(f"![Before, {width} px](before-{width}.png)\n")
        lines.append(f"![Current view, {width} px]({width}.png)\n")
lines += ["## Scope and limitations","","Keyboard navigation, interactive states, content and primary tasks require separate review. No overall score was assigned."]
(out/"metrics.json").write_text(json.dumps(metrics,ensure_ascii=False,indent=2))
(out/"DESIGN-AUDIT.md").write_text("\n".join(lines),encoding="utf8")
render()
print(out)
if not any("overflow" in r for r in metrics["screens"].values()):
    raise SystemExit(2)
