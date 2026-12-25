"""Read-only daily workflow health check. Run python check_log.py."""
from datetime import datetime, timedelta
from pathlib import Path
from email.utils import parsedate_to_datetime

dates = set()
for number, line in enumerate(Path(__file__).with_name("daily-log.txt").read_text().splitlines(), 1):
    if line.strip():
        try:
            dates.add(parsedate_to_datetime(line.removeprefix("Last updated on ")).date())
        except ValueError:
            raise SystemExit(f"Unexpected timestamp on line {number}")
if not dates:
    raise SystemExit("No updates recorded.")
days = (max(dates) - min(dates)).days + 1
print(f"Recorded {len(dates)} distinct days from {min(dates)} to {max(dates)}.")
for offset in range(days):
    day = min(dates) + timedelta(days=offset)
    if day not in dates:
        print("Missing", day)
