# Case: Q3 budget execution ahead of time progress

## Context
Annual budget 4.25M; by month 8 (66.7% time) spent 3.0M = 70.6% execution - overrun risk.

## How this skill helps
1. Run `scripts/budget_execution.py budget.csv --month 8` to compare execution vs time.
2. Locate the overrun: rent (essential) vs fit-out (one-off) vs energy (cuttable).
3. Decision tree: rent → renegotiate/exit; utilities → save; fit-out → defer/phase.

## Result
- Located the cause (one fit-out underestimated), re-phased to bring execution back in range.

## Key
- Look at execution-vs-time, not just total spend.
- Locate essential vs cuttable first, don't cut across the board.
