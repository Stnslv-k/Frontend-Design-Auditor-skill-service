"""Collect rendered layout signals and scan a temporary local snapshot."""
import asyncio
import json
import os
import tempfile
from pathlib import Path

SCRIPT = Path(__file__).with_name("design.js").read_text()
SNAPSHOT = """() => {
    const copy = document.documentElement.cloneNode(true);
    copy.querySelectorAll('script,iframe,object,embed,noscript').forEach(el => el.remove());
    return copy.outerHTML.slice(0, 500001);
}"""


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


async def review(page):
    result = {"signals": None, "rules": None}
    try:
        result["signals"] = await page.evaluate(SCRIPT)
        html = await page.evaluate(SNAPSHOT)
        result["rules"] = await asyncio.to_thread(scan, html)
    except Exception:
        # Optional analysis must not discard a successful screenshot.
        pass
    return result
