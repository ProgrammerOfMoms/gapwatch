# Gapwatch
Find long silences in a sensor log. Gapwatch reads one row at a time, so a month of high-frequency readings fits the same memory budget as a day.

### Try it · Python 3.11+
```console
$ python gapwatch.py sample.csv --seconds 60
2026-01-01T10:01:00+00:00 -> 2026-01-01T10:05:00+00:00  240s
```

Use one sensor per file. Supply a UTF-8 CSV with a **timestamp** column in ascending order, using ISO 8601 with a time zone. Other columns are ignored.

The threshold defaults to 60 seconds. Exactly 60 seconds passes. Output shows the full interval in UTC, including the expected sampling period. No output means no gaps above the threshold.

Run tests with `python -m unittest`.
