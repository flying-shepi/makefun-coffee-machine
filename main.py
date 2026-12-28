import os
from pathlib import Path

MESSAGE = "I found a spider in my drip tray and we're in couples counseling; he says I'm emotionally unavailable until noon."

if not (1 <= len(MESSAGE) <= 160):
    raise ValueError("MESSAGE must be between 1 and 160 characters")
if "\n" in MESSAGE or "\r" in MESSAGE:
    raise ValueError("MESSAGE must be a single line")

print(MESSAGE)

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
if output_dir:
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    (output_path / "entry.txt").write_text(MESSAGE, encoding="utf-8")
