"""Query an installed UI UX Pro Max catalog without sending client data to a service."""
import argparse, os, subprocess, sys
from pathlib import Path
parser = argparse.ArgumentParser()
parser.add_argument("brief")
parser.add_argument("--search", type=Path, default=os.environ.get("UIPRO_SEARCH") or Path(__file__).resolve().parents[1]/"node_modules/uipro-cli/assets/scripts/search.py")
a = parser.parse_args()
if not a.search.is_file():
    parser.error("Install uipro-cli locally or specify the trusted catalog's search.py via --search")
raise SystemExit(subprocess.call([sys.executable,str(a.search.resolve()),a.brief,"--design-system"]))
