# Dashboard / AI Playbook

## What users say
"overview", "dashboard", "KPI", "overall status", "health", "trend", "one glance"…

## Steps
1. Aggregate global KPIs, prefer `python3 scripts/dashboard_kpi.py ledger.csv`:
   - spaces, total area, total seats
   - total monthly rent, per-sqm, per-seat
   - leases expiring, open work orders, inspection hazards, exits in progress
   - cost trend
2. Health judgment: normal / warning / danger.
3. Give "top 3 things to handle" + one-line conclusion.

## KPI health thresholds (tunable)

| Metric | Healthy | Warning | Danger |
|---|---|---|---|
| leases expiring within 30 days | <10% | 10-30% | >30% |
| open work orders | <20% | 20-40% | >40% |
| critical inspection hazards | 0 | 1-2 | ≥3 |
| vacancy rate | <10% | 10-25% | >25% |

## Single-office adaptation

With one office, simplify to "single-office health":
- Key numbers: area, seats, rent, per-sqm, per-seat, days to expiry, deposit status.
- Judgment: per-seat vs area reference, lease near expiry, deposit stuck.
- Output: "per-seat X/month, Z% above reference, N days to expiry, deposit held." Then top 1-2 actions.

## Output format
- Lead with a one-line conclusion + top 3 to handle.
- Then the KPI board (metric, value, health).
- Give a risk note.

## Common pitfalls
1. Dumping numbers without health judgment.
2. No thresholds.
3. Current value only, no trend.
4. Disconnected data (space/cost/work-order/inspection computed separately).
5. Stale dashboard data.
