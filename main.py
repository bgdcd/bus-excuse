from pathlib import Path

ENTRY = """Sorry I sailed right past while you were waving — my brakes and my timetable held a meeting and decided you weren't on the agenda, so tomorrow the window seat is yours."""

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(ENTRY, encoding="utf-8")
