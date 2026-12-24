# Metrics & Data Definitions (single source of truth)

> This is the data layer. Every judgment must map to these metrics and produce concrete numbers + a clear conclusion.

## I. Unified metrics (always compute these 4)

1. cost per sqm (per month)
2. cost per seat (per month)
3. days to lease expiry
4. year-over-year cost reduction (%)

## II. Formulas (fixed, do not invent)

- total cost = rent + property fee + utilities + other
- cost per sqm = total cost / area (sqm)
- cost per seat = total cost / seats
- YoY reduction = (prior year cost - current cost) / prior year cost x 100%
- reduction score = achieved reduction / annual target x 50 (clamp 0-100)

### Worked example

300 sqm, 80 seats, rent 45000 + property 6000 + utilities 8000 + other 2000:
- total cost = 61000
- per sqm = 61000 / 300 = 203.33
- per seat = 61000 / 80 = 762.50
- prior year 64000 → YoY = (64000-61000)/64000 = 4.69%

## III. Reference ranges (marked as reference, not hard rules)

| Metric | Reference range |
|---|---|
| office area per person | 8-15 sqm/person |
| open-plan density | 5-8 sqm/seat |
| common/meeting share | ~25%-35% |
| annual rent escalation | typically 3%-8% |
| rent-free period | 1-3 months |
| deposit | 2-3 months rent (4 states: paid/held/exit_inspection/refunded) |
| renewal start | research 6 months out, formally start 3 months out |
| written exit notice | 1-3 months (per contract) |
| expiry alerts | 30d warning / 7d alert / day-of urgent |

## IV. Output must be data-driven (hard rule)

- No "probably", "maybe", "should", "roughly".
- "Worth it" must give: per-seat X vs reference Y, ±Z%.
- "Renew or not" must give: days left, current per-seat, projected post-renewal cost, vs reference.
- Conclusion first, numbers, then one concrete next step.

## V. Edge cases

- area/seats = 0: cannot compute per-sqm/per-seat; ask for real numbers first, never divide by zero.
- prior year = 0: no YoY baseline, mark "no baseline".
- negative reduction (cost up): score = 0, never negative.

## VI. Data integrity

- Numbers come from user-provided real data, or reference ranges clearly marked "reference".
- Contract amounts, terms, dates come from originals, not memory.
