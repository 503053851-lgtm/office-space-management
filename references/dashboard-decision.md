# Case: one dashboard for what to handle next

## Context
A manager wants a quick view of 8 sites: expiring leases, stuck deposits, backlogged work orders, unclosed hazards.

## How this skill helps
1. Run `scripts/dashboard_kpi.py ledger.csv` to aggregate global KPIs.
2. Output "top 3 to handle" by urgency:
   - N leases expiring within 30 days
   - M deposits in exit inspection
   - K critical hazards unclosed
3. The manager assigns work directly from the list.

## Result
- From "flipping through tables" to "one KPI + three to-dos"; decision time drops from half a day to 10 minutes.

## Key
- The dashboard's value is "health + to-do list", not "pile of numbers".
- Every metric needs healthy/warning/danger thresholds.
