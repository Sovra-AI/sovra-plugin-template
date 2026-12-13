"""Refresh or verify declared local workspace asset hashes; standard library only."""
import argparse
import hashlib
import json
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--check", action="store_true", help="Fail instead of writing stale hashes")
args = parser.parse_args()
root = Path(__file__).resolve().parents[1]
manifest = root / "sovra-workspace.json"
value = json.loads(manifest.read_text())
changed = []
for name, expected in value["assets"].items():
    path = (root / name).resolve()
    if not path.is_relative_to(root) or not path.is_file():
        raise SystemExit(f"Asset must be a local file: {name}")
    actual = hashlib.sha256(path.read_bytes()).hexdigest()
    if actual != expected:
        changed.append(name)
        value["assets"][name] = actual
if changed and args.check:
    raise SystemExit("Stale hashes: " + ", ".join(changed) + ". Run python3 tools/update-workspace.py")
if changed:
    manifest.write_text(json.dumps(value, indent=2) + "\n")
print("Workspace asset hashes verified" if not changed else "Updated: " + ", ".join(changed))
