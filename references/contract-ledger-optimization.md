# Case: lease-ledger cleanup for an 8-site portfolio

## Context
A regional admin runs 8 sites / 18 spaces with expiry dates, deposits, and rent scattered across Excel and memory.

## How this skill helps
1. Collect the key fields for every lease, then build one ledger.
2. Run `scripts/lease_scanner.py ledger.csv` for 30d/7d/day-of alerts and catch "3 days left, no renewal started".
3. Run `scripts/deposit_tracker.py ledger.csv` to spot deposits stuck in exit inspection.

## Result
- Expiry tracking moves from memory to automatic 30-day alerts.
- Deposits become traceable by state instead of a dead number.
- Renewal starts with the "3 numbers" instead of reacting late.

## Data definitions
- cost per sqm = total cost ÷ area; cost per seat = total cost ÷ seats.
- alerts: 30d warning / 7d alert / day-of urgent.
- deposit states: paid → held → exit_inspection → refunded.
