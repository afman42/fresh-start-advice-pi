import os
from pathlib import Path

ENTRY_TEXT = "Begin kindly and concretely: make tea, open a window, and keep one tiny promise before noon—proof beats pressure."


def write_entry(output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
write_entry(output_dir)
