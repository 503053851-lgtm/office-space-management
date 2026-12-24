# Cost Accounting & Reduction · AI Playbook

## What users say
"cost", "worth it", "expensive", "cost reduction", "per sqm", "per seat", "service charge"…

## Steps
1. Compute per-sqm and per-seat cost first, not just total rent. Prefer `python3 scripts/cost_calculator.py cost.csv`.
   - cost per sqm = total cost ÷ area
   - cost per seat = total cost ÷ seats
2. Total cost must include: rent + property fee + utilities + other (can break down further).
3. "Worth it" judgment: build a comparison table with `python3 scripts/site_comparison.py candidates.csv`, flag the low-total-but-high-per-seat trap.
4. Reduction scoring:
   - metric: per-sqm / per-seat monthly cost reduction.
   - baseline = annual target (set at the start of the year).
   - score = achieved reduction ÷ target × 50, clamped 0-100.
   - do not use peer average as the denominator (causes target drift).

## Decision tree: locate the cost driver

```
Per-seat cost too high?
├─ low area utilization → seats not filled → shrink or densify
├─ rent itself high → check market + comparables → negotiate down
├─ property/utilities abnormal → check bills + contracts → cut items
└─ high vacancy → exit or sublease → release fixed cost
```

## Reduction actions (priority order)
1. Exit vacant / low-utilization space.
2. Renegotiate rent (prepare 3 numbers).
3. Increase density (open plan ~5-8 sqm/seat).
4. Cut property/energy costs.

## Output format
- Lead with the conclusion (e.g., "total is low but per-seat is higher — not worth it").
- Then the table.
- Give reduction levers if useful.

## Common pitfalls
1. Only looking at total rent, not per-sqm/per-seat.
2. Forgetting property fee and utilities in total cost.
3. Mixing per-sqm and per-seat benchmarks.
4. Confusing target vs average as the baseline (use annual target).
5. Inaccurate area/seat figures.
6. Reporting cost without a reduction action.
