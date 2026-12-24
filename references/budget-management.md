# Budget Management / AI Playbook

## What users say
"budget", "annual budget", "execution", "overrun", "expense", "overspent", "control cost"…

## Steps
1. Build an annual budget by site/space (rent + property + utilities + operations + fit-out).
2. Track execution: actual vs budget, prefer `python3 scripts/budget_execution.py budget.csv`.
3. Overrun alert: execution > time progress → flag risk, locate the item.
4. Recommend: what to cut, what is essential.

## Decision tree: overrun

```
Execution vs time progress?
├─ execution < time → normal, headroom
├─ execution ≈ time → normal
├─ execution > time (overrun risk) → locate
│   ├─ rent/property (essential) → renegotiate / exit
│   ├─ utilities → save / cut
│   └─ fit-out/one-off → defer / phase
└─ severe overrun → review budget assumptions
```

## Output format
- Lead: "budget N, executed X%, time progress Y%, over/under by Z."
- Then the execution table.
- Give a risk note or adjustment.

## Common pitfalls
1. Total-only budget, no per-site split.
2. Looking at spend without execution-vs-time.
3. Only reviewing budget when overrun.
4. Mixing one-off and recurring costs.
5. Budgeting without historical actuals.
6. Cutting small visible items, not the big rent.
