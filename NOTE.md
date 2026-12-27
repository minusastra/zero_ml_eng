# Netflix viewing events: cleaning note

Prepared and run with Claude in the Claude chat app (not Claude Code).

Key prompt:

> Rows flagged as unknown title stay in the full cleaned file but are excluded from train and holdout.

Checks: 5,000 = 4,461 train (17 Aug to 9 Nov 2026) + 359 holdout (10 to 16 Nov) + 180 unknown-title rows (TT-0347, TT-0412, TT-0588).

Rejected: deleting rows, remapping unknown IDs, and filling missing watch_seconds with 0. The 60-second and 6-hour flags are judgment calls, chosen after viewing the full export, including the holdout week.
