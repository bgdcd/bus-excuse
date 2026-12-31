from pathlib import Path

ENTRY = """Sorry I sailed right past while you were waving — my brakes and my timetable held a meeting and decided you weren't on the agenda, so tomorrow the window seat is yours."""

OUT = Path("/output/entry.txt")
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(ENTRY, encoding="utf-8")
