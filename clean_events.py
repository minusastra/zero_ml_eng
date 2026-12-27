"""Usage: python clean_events.py EXPORT.csv CATALOG.csv  (writes to current folder)"""
import sys
import pandas as pd

read = lambda p: pd.read_csv(p, dtype=str, keep_default_na=False)
d, cat = read(sys.argv[1]), read(sys.argv[2])
rows = []

def check(name, actual, expected=None):
    if expected is not None and actual != expected:
        sys.exit(f"STOP: {name}: expected {expected}, got {actual}")
    rows.append(f"| {name} | {'-' if expected is None else expected} | {actual} |")

check("input rows", len(d), 5000)
watch = pd.to_numeric(d.watch_seconds.str.strip(), errors="raise")
date = pd.to_datetime(d.event_datetime, format="%Y-%m-%d")
check("rows outside 2026-08-17 to 2026-11-16", int((~date.between("2026-08-17", "2026-11-16")).sum()), 0)

d["flag_unknown_title"] = ~d.title_id.isin(cat.title_id)
d["flag_missing_watch"] = watch.isna()
d["flag_long_watch"] = watch > 21600
d["flag_short_completed"] = (d.completed == "True") & (watch < 60)
for col, exp in [("device_type", 135), ("country", 49)]:
    blank = d[col].str.strip() == ""
    d[f"flag_blank_{col}"] = blank
    d.loc[blank, col] = "unknown"
    check(f"blank {col}", int(blank.sum()), exp)
d["split"] = (date >= "2026-11-10").map({True: "holdout", False: "train"})

check("unknown title_id", int(d.flag_unknown_title.sum()), 180)
check("empty watch_seconds", int(d.flag_missing_watch.sum()), 74)
check("watch_seconds over 21600", int(d.flag_long_watch.sum()))
check("completed under 60 seconds", int(d.flag_short_completed.sum()), 9)

known = d[~d.flag_unknown_title]
parts = {"train": known[known.split == "train"], "holdout": known[known.split == "holdout"],
         "excluded_unknown_titles": d[d.flag_unknown_title]}
for name, exp in [("train", 4461), ("holdout", 359), ("excluded_unknown_titles", 180)]:
    check(f"{name} rows", len(parts[name]), exp)
check("train + holdout + excluded", sum(map(len, parts.values())), 5000)

d.to_csv("events_cleaned.csv", index=False)
for name, part in parts.items():
    part.to_csv(f"{name}.csv", index=False)
    if len(part):
        rows.append(f"| {name} date range | - | {part.event_datetime.min()} to {part.event_datetime.max()} |")

with open("cleaning_report.md", "w") as f:
    f.write("# Cleaning report\n\n| Check | Expected | Actual |\n|---|---|---|\n" + "\n".join(rows) + """

## Assumptions
- A blank expected value means no count was set in advance.
- The 60-second and 6-hour thresholds are judgment calls, not official rules.
- The full export, including the holdout week, was inspected before these thresholds were chosen.
- watch_seconds stays blank where missing; exclude those rows from watch-time totals and averages.
""")
