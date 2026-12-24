# Asset Audit · AI Playbook

## What users say
"asset", "fixed asset", "stocktake", "book vs actual", "issue", "transfer", "disposal", "equipment"…

## Steps
1. Build a fixed-asset ledger: asset_id, name, category, qty, location, user, purchase price, purchase date, status.
2. Full lifecycle: purchase → issue → transfer → audit → disposal, each step logged.
3. Reconcile, prefer `python3 scripts/asset_audit.py assets.csv`: book vs actual, flag surplus/shortage.
4. Trace discrepancies: unlogged issue? transfer not updated? disposal not written off?

## Decision tree: audit discrepancy

```
Book vs actual?
├─ match → normal, done
├─ surplus (actual > book) → missing registration (new purchase/transfer)
├─ shortage (actual < book) → unlogged issue / loss / disposal without write-off
└─ large gap → review ledger process, not just fix numbers
```

## Output format
- Lead: "N items, X match, Y surplus, Z shortage."
- Then the discrepancy list (asset, book, actual, diff, reason).
- Give one corrective action.

## Common pitfalls
1. Ledger has totals but no location/user.
2. Issue/transfer/disposal not logged.
3. Recording the diff without root cause.
4. Coarse granularity for fast-moving R&D equipment.
5. Disposal not written off → inflated book.
6. No fixed audit cycle.
