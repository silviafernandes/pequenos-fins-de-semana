from pathlib import Path
import hashlib
import json
import sys

root = Path(__file__).resolve().parents[1]
manifest = json.loads((root / "handoff/MANIFEST.json").read_text(encoding="utf-8"))
errors = []
for record in manifest["sourceFiles"]:
    path = root / record["path"]
    try:
        data = path.read_bytes()
    except OSError as error:
        errors.append(f"{record['path']}: {error}")
        continue
    header = b"blob " + str(len(data)).encode("ascii") + b"\0"
    digest = hashlib.sha1(header + data).hexdigest()
    if digest != record["gitBlobSha"] or len(data) != record["sizeBytes"]:
        errors.append(f"{record['path']}: differs from pinned source snapshot")
if errors:
    print("\n".join(errors), file=sys.stderr)
    raise SystemExit(1)
print(f"Verified {len(manifest['sourceFiles'])} source files against {manifest['sourceRevision']}.")
