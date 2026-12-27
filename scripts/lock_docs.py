"""Resolve the build and optional browser pins for the current Python platform."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory


def resolve(*packages):
    with TemporaryDirectory() as directory:
        report = Path(directory) / "report.json"
        subprocess.run([sys.executable, "-m", "pip", "install", "--dry-run",
                        "--ignore-installed", "--report", str(report), *packages],
                       check=True)
        metadata = (row["metadata"] for row in json.loads(report.read_text())["install"])
        return {m["name"]: m["version"] for m in metadata}


def write(file, pins):
    Path(file).write_text("".join(f"{k}=={pins[k]}\n" for k in sorted(pins, key=str.lower)))


build = resolve("zensical==0.1.8", "beautifulsoup4==4.15.0")
write("requirements-docs.txt", build)
browser = resolve("-r", "requirements-docs.txt", "playwright==1.66.1")
write("requirements-docs-browser.txt", {k: v for k, v in browser.items() if k not in build})
