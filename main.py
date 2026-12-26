from pathlib import Path
import os


source_path = Path(__file__).resolve().parent / "entry.txt"
content = source_path.read_text(encoding="utf-8")
lines = content.splitlines()
if len(lines) != 1:
    raise ValueError("entry.txt must contain exactly one line")
entry = lines[0]
if not entry.strip():
    raise ValueError("entry.txt line must not be empty")
if len(entry) > 160:
    raise ValueError("entry.txt line must be at most 160 characters")

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")
print(len(entry))
