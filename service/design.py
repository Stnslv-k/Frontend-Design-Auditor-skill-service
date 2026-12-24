"""Collect rendered layout signals and scan a temporary local snapshot."""
import asyncio
import json
import os
import tempfile
import sys
from pathlib import Path

SCRIPT = Path(__file__).with_name("design.js").read_text()
if not Path(__file__).with_name("hallmark_scan.py").exists():
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "skills/frontend-design-auditor/scripts"))
import hallmark_scan


def scan(html):
    import subprocess
    if not html or len(html) > 500000:
        return None
    with tempfile.TemporaryDirectory() as folder:
        Path(folder, "page.html").write_text(html)
        result = subprocess.run(
            ["impeccable", "detect", "--no-config", "--json", "page.html"],
            cwd=folder, env={"PATH": os.environ["PATH"], "HOME": folder},
            capture_output=True, timeout=8,
        )
        if result.returncode not in (0, 2):
            return None
        rules = {}
        for item in json.loads(result.stdout):
            key = item["antipattern"]
            if key not in rules:
                advice = item["description"].split(". ")[0].rstrip(".") + "."
                if key == "ai-color-palette":
                    advice = "Check whether the palette expresses the brand and directs attention to the primary task."
                rules[key] = dict(name=item["name"], advice=advice, count=0)
            rules[key]["count"] += 1
        return rules


async def review(page, overflow):
    result = {"signals": None, "rules": None, "hallmark": None}
    try:
        result["signals"] = await page.evaluate(SCRIPT)
        html = await page.evaluate(hallmark_scan.SNAPSHOT)
        checks = await asyncio.gather(asyncio.to_thread(scan, html),
                                      asyncio.to_thread(hallmark_scan.scan, html, overflow),
                                      return_exceptions=True)
        for name, findings in zip(("rules", "hallmark"), checks):
            if isinstance(findings, dict):
                result[name] = findings
    except Exception:
        # Optional analysis must not discard a successful screenshot.
        pass
    return result
