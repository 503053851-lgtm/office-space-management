# Case: annual asset audit with book-vs-actual mismatch

## Context
Desks: book 50, actual 48 (shortage 2). Projectors: book 5, actual 6 (surplus 1).

## How this skill helps
1. Run `scripts/asset_audit.py assets.csv` to flag surplus/shortage.
2. Trace root cause: shortage → unlogged issue / loss / disposal; surplus → unlogged purchase/transfer.
3. Fix the ledger: log issue, transfer, disposal.

## Result
- Shortage 2: one unlogged issue, one disposal not written off — both fixed.
- Surplus 1: new purchase not recorded — logged.

## Key
- Recording the diff is not enough; trace root cause.
- Log every lifecycle step (purchase → issue → transfer → audit → disposal).
