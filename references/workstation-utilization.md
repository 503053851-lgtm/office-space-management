# Case: 60% utilization, lots of vacancy

## Context
A company has 18 spaces, 500 seats, 300 occupied - 60% utilization, paying rent on empty seats.

## How this skill helps
1. Run `scripts/workstation_utilization.py` to see per-space occupancy, vacancy, and cost per seat.
2. Target spaces with vacancy > 30% first.
3. Decision tree: high vacancy → shrink/share/exit; shortage → densify (5-8 sqm/seat) then expand.

## Result
- Exited 2 spaces over 40% vacancy, saving hundreds of thousands a year.
- Moved fixed desks to partial sharing, fitting 15% more people in the same area.

## Key
- Look at per-space utilization, not just total seats.
- High vacancy is "rent paid for nothing" - easier to fix than high rent.
