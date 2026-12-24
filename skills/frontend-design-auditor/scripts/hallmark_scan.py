"""Read-only Hallmark adapter shared by the collector and Docker service."""
import json
import os
from pathlib import Path
import subprocess
import tempfile

ENGINE = Path(__file__).resolve().parent / "hallmark"
SNAPSHOT = """() => {
    const copy = document.documentElement.cloneNode(true);
    copy.querySelectorAll('script,iframe,object,embed,noscript').forEach(el => el.remove());
    return copy.outerHTML.slice(0, 500001);
}"""


def scan(html, overflow=None):
    if not html or len(html) > 500000:
        return None
    try:
        with tempfile.TemporaryDirectory() as folder:
            page = Path(folder).resolve() / "page.html"
            page.write_text(html, encoding="utf8")
            # Stop project discovery at the isolated snapshot directory.
            (page.parent / "package.json").write_text("{}")
            proc = subprocess.run(
                ["node", "--permission", f"--allow-fs-read={ENGINE}",
                 f"--allow-fs-read={page.parent}", "--max-old-space-size=192",
                 str(ENGINE / "sloplint.mjs"), "--json", "page.html"],
                cwd=page.parent, env={"PATH": os.environ["PATH"]},
                capture_output=True, timeout=8,
            )
            if proc.returncode not in (0, 1) or not proc.stdout:
                return None
            data = json.loads(proc.stdout)
            if data["summary"]["files"] != 1:
                return None
            groups = {}
            for item in data["findings"]:
                gate = item["gate"]
                if gate == "20" or item["grade"] not in ("FAIL", "REFLEX", "WARN"):
                    continue
                group = groups.setdefault(gate, dict(count=0, fix=item["fix"][:240],
                                                     evidence=item["evidence"][:120]))
                group["count"] += 1
            if "34" in groups:
                groups["34"]["fix"] = (
                    "No measured overflow here. Do not add clipping solely to satisfy this rule."
                    if overflow == 0 else "Inspect wide elements and fix their sizing before considering clipping."
                )
            return groups
    except (OSError, subprocess.TimeoutExpired, KeyError, ValueError, TypeError):
        return None
