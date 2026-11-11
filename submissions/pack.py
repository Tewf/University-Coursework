"""Build one milestone's Moodle archive from manifest.toml, or say why it cannot be built.

Usage, from any folder:

    python submissions/pack.py M2          # -> dist/AMACHAT_HAMLIL_M2.zip
    python submissions/pack.py M3 --check  # only the checks, no archive

It refuses, naming each problem:
- a file the manifest lists that does not exist (with the issue that tracks it, if any);
- a forbidden path: anything under data/, a .env file, a Parquet file;
- a file that contains the TMDB key from .env, or any api_key=<32 hex characters>;
- a notebook whose code cells did not run once, in order, without error.
"""

import argparse
import json
import re
import sys
import tomllib
import zipfile
from pathlib import Path

PROJECT = Path(__file__).resolve().parent.parent
MANIFEST = PROJECT / "submissions" / "manifest.toml"
DIST = PROJECT / "dist"
KEY_PATTERN = re.compile(r"api_key=[0-9a-f]{32}", re.IGNORECASE)


def read_key(env_file):
    """Return the TMDB key written in env_file, or None if there is none."""
    if not env_file.exists():
        return None
    for line in env_file.read_text().splitlines():
        name, _, value = line.partition("=")
        if name.strip() == "TMDB_API_KEY" and value.strip():
            return value.strip().strip("'\"")
    return None


def forbidden(rel):
    """Return why the relative path rel may never be sent, or None."""
    parts = Path(rel).parts
    if "data" in parts:
        return "the data is never submitted"
    if Path(rel).name == ".env":
        return ".env holds the key"
    if Path(rel).suffix == ".parquet":
        return "Parquet files are never submitted, only their shapes"
    return None


def notebook_problem(path):
    """Return why the notebook at path was not run top to bottom, or None."""
    nb = json.loads(path.read_text())
    code = [c for c in nb["cells"] if c["cell_type"] == "code" and "".join(c["source"]).strip()]
    counts = [c.get("execution_count") for c in code]
    if counts != list(range(1, len(code) + 1)):
        return f"execution counts {counts[:6]}... are not 1 to {len(code)}: run it top to bottom on a fresh kernel"
    if any(o.get("output_type") == "error" for c in code for o in c.get("outputs", [])):
        return "a cell ended in an error"
    return None


def problems(milestone, manifest, project=PROJECT):
    """Return the list of reasons the milestone's archive cannot be built (empty if it can)."""
    entry = manifest[milestone]
    pending = entry.get("pending", {})
    key = read_key(project / ".env")
    found = []
    for rel in entry.get("files", []) + entry.get("extra", []):
        path = project / rel
        if reason := forbidden(rel):
            found.append(f"{rel}: {reason}")
            continue
        if not path.exists():
            found.append(f"{rel}: missing" + (f" ({pending[rel]})" if rel in pending else ""))
            continue
        text = path.read_text(errors="ignore")
        if (key and key in text) or KEY_PATTERN.search(text):
            found.append(f"{rel}: contains an API key")
        if path.suffix == ".ipynb" and (reason := notebook_problem(path)):
            found.append(f"{rel}: {reason}")
    return found


def build(milestone, manifest, project=PROJECT, dist=DIST):
    """Write dist/<archive>_<milestone>.zip with the milestone's files, paths kept; return its path."""
    entry = manifest[milestone]
    dist.mkdir(exist_ok=True)
    out = dist / f"{manifest['archive']}_{milestone}.zip"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for rel in entry.get("files", []) + entry.get("extra", []):
            z.write(project / rel, f"{manifest['archive']}/{rel}")
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("milestone", choices=["M0", "M1", "M2", "M3"])
    parser.add_argument("--check", action="store_true", help="run the checks only")
    args = parser.parse_args()

    manifest = tomllib.loads(MANIFEST.read_text())
    entry = manifest[args.milestone]
    print(f"{args.milestone}, due {entry['due']}, {entry['marked']}: {entry['sent']}")
    if not entry.get("files"):
        print("nothing to upload: this milestone is a form on Moodle")
        return 0
    if entry.get("handed_in"):
        print(f"already handed in: the files as sent are in {entry['handed_in']}")
    for extra in entry.get("lab_adds", []):
        print(f"note: the labs also ask for {extra}" + (f" ({entry['pending'][extra]})" if extra in entry.get("pending", {}) else ""))

    found = problems(args.milestone, manifest)
    for line in found:
        print("REFUSED", line)
    if found:
        return 1
    if args.check:
        print("all checks pass")
        return 0
    print("written", build(args.milestone, manifest).relative_to(PROJECT))
    return 0


if __name__ == "__main__":
    sys.exit(main())
