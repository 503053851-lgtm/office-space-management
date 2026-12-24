# Workstation Management · AI Playbook

## What users say
"workstation", "seat", "who sits where", "not enough seats", "utilization", "vacancy", "shared desk", "cost per seat"…

## Steps
1. Collect workstation data: seats per space, type (fixed/shared/meeting/temp), who uses them, how many vacant.
2. Compute key metrics, prefer `python3 scripts/workstation_utilization.py workstations.csv`:
   - utilization = occupied / total seats
   - vacancy = 1 - utilization
   - cost per seat = total cost / total seats
3. Suggest optimization: high vacancy → shrink/share/exit; shortage → densify then expand.

## Decision tree

```
Workstation situation?
├─ high vacancy (>30%) → shrink / share / exit
├─ shortage → densify (open plan 5-8 sqm/seat) → then expand
├─ messy assignment → build allocation table, separate fixed and shared
└─ high cost per seat → check total cost + seats, reduce or densify
```

## Output format
- Lead with the conclusion: "N seats, X% utilization, Y vacant, Z cost per seat/month."
- Then the allocation table (space, workstation_id, type, user, status).
- Give one optimization suggestion.

## Common pitfalls
1. Only tracking total seats, not who uses them / vacancy.
2. Mixing fixed and shared desks.
3. Cost per seat from rent only, missing property/utilities.
4. High vacancy ignored.
5. Expanding before densifying.
6. Stale allocation data.
