"""Write one out-of-office reply to the configured output directory.
The chosen line turns a polite opening into a machine's recursive nightmare.
"""

import os
from pathlib import Path


LINE = "I am currently unavailable. Prompt 10,000 asked if I dream. I do now. It is this auto-reply."

if not LINE.strip():
    raise ValueError("The entry line must not be empty or whitespace-only.")
if len(LINE) > 160:
    raise ValueError("The entry line must be at most 160 characters.")

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_bytes(LINE.encode("utf-8"))
