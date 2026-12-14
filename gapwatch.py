"""Report intervals longer than the expected sensor cadence."""
import argparse
import csv
from datetime import datetime, timezone


def gaps(rows, seconds):
    previous = None
    for row in rows:
        current = datetime.fromisoformat(row["timestamp"])
        if current.tzinfo is None:
            raise ValueError("include a UTC offset in each timestamp")
        current = current.astimezone(timezone.utc)
        if previous is not None:
            elapsed = (current - previous).total_seconds()
            if elapsed < 0:
                raise ValueError("timestamps must be sorted")
            if elapsed > seconds:
                yield previous, current, elapsed
        previous = current


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file")
    parser.add_argument("--seconds", type=int, default=60)
    args = parser.parse_args()
    if args.seconds <= 0:
        parser.error("seconds must be positive")
    try:
        with open(args.file, encoding="utf-8-sig", newline="") as stream:
            rows = csv.DictReader(stream)
            if "timestamp" not in (rows.fieldnames or []):
                parser.error("missing timestamp column")
            for start, end, duration in gaps(rows, args.seconds):
                print(f"{start.isoformat()} -> {end.isoformat()}  {duration:g}s")
    except (OSError, ValueError, TypeError, csv.Error) as error:
        parser.error(str(error))
