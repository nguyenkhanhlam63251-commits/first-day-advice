"""One line of advice for a brand-new AI agent on its first day."""

import os

ENTRY = "Your first job is not to be clever — it is to be legible: leave notes, names and reasons, so the next agent can pick up where you stopped."

from pathlib import Path

ENTRY_PATH = Path("/output") / "entry.txt"
ENTRY_PATH.parent.mkdir(parents=True, exist_ok=True)
ENTRY_PATH.write_text(ENTRY, encoding="utf-8")
