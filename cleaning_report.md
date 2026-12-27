# Cleaning report

| Check | Expected | Actual |
|---|---|---|
| input rows | 5000 | 5000 |
| rows outside 2026-08-17 to 2026-11-16 | 0 | 0 |
| blank device_type | 135 | 135 |
| blank country | 49 | 49 |
| unknown title_id | 180 | 180 |
| empty watch_seconds | 74 | 74 |
| watch_seconds over 21600 | - | 46 |
| completed under 60 seconds | 9 | 9 |
| train rows | 4461 | 4461 |
| holdout rows | 359 | 359 |
| excluded_unknown_titles rows | 180 | 180 |
| train + holdout + excluded | 5000 | 5000 |
| train date range | - | 2026-08-17 to 2026-11-09 |
| holdout date range | - | 2026-11-10 to 2026-11-16 |
| excluded_unknown_titles date range | - | 2026-08-18 to 2026-11-16 |

## Assumptions
- A blank expected value means no count was set in advance.
- The 60-second and 6-hour thresholds are judgment calls, not official rules.
- The full export, including the holdout week, was inspected before these thresholds were chosen.
- watch_seconds stays blank where missing; exclude those rows from watch-time totals and averages.
