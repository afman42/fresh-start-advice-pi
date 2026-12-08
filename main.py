import os
from pathlib import Path

ENTRY_TEXT = "Begin kindly and concretely: make tea, open a window, and keep one tiny promise before noon—proof beats pressure."

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")
