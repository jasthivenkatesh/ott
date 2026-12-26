import csv
import random
from datetime import date, timedelta
from pathlib import Path

rng = random.Random(42)
devices = ("Mobile", "Smart TV", "Web")
formats = ("Live", "Replay")
rows = []

for day in range(30):
    event_date = date(2026, 11, 1) + timedelta(days=day)
    for device in devices:
        for stream_type in formats:
            if device == "Smart TV" and stream_type == "Live":
                # Inject a known incident on the last day only.
                failures = 15 if day == 29 else 3
                outcomes = (["failed_before_first_frame"] * failures
                            + ["unknown"] * 2
                            + ["first_frame"] * (53 - failures))
            else:
                outcomes = rng.choices(
                    ["first_frame", "failed_before_first_frame", "unknown"],
                    weights=[94, 4, 2], k=55,
                )
            rng.shuffle(outcomes)
            for outcome in outcomes:
                rows.append({
                    "attempt_id": f"A{len(rows) + 1:05d}",
                    "event_date": event_date.isoformat(),
                    "device": device,
                    "stream_type": stream_type,
                    "startup_outcome": outcome,
                })

# Simulate duplicate event delivery, not additional attempts.
raw_rows = rows + rng.sample(rows, 100)
rng.shuffle(raw_rows)
path = Path(__file__).with_name("ott_play_attempts.csv")
with path.open("w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=list(rows[0]))
    writer.writeheader()
    writer.writerows(raw_rows)

print(f"Created {path.name}: {len(raw_rows):,} rows, {len(rows):,} unique attempts")