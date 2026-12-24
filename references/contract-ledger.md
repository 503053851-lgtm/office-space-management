# Lease Ledger & Expiry Alerts · AI Playbook

## What users say
"contract", "expiring", "renewal", "exit", "deposit", "ledger", "register"…

## Steps
1. Collect the key fields for every lease: space_id, space_name, site_name, area (sqm), seats, monthly_rent, lease_start, lease_expiry, contract_id. Ask one at a time if they are missing.
2. Build the ledger with fixed columns (see `templates/contract_ledger.csv`).
3. Compute days-to-expiry, prefer running `python3 scripts/lease_scanner.py ledger.csv`.
4. For each near-term lease, state the action: renew (when to start negotiating) or exit (when to start inspection + deposit recovery).

## Decision tree: lease is expiring

```
Days to expiry?
├─ ≤ 0 (expired): act now
│   ├─ renew → start urgent negotiation today, flag overrun risk
│   └─ exit → start exit inspection + deposit recovery now
├─ 1-7 days: alert
│   ├─ renew → negotiate immediately or there is a gap
│   └─ exit → send written termination notice (contract often needs 1-3 months)
├─ 7-30 days: warning, start preparing
│   ├─ renew → start negotiation, prepare the 3 numbers
│   └─ exit → verify reinstatement, penalty, deposit terms
└─ > 30 days: normal, track periodically
```

## Deposit chain (4 states)

paid → held → exit_inspection → refunded/offset

Breakpoints:
- Stuck in "exit_inspection" → follow up on refund/offset.
- Deposit state inconsistent with lease state → data error, verify.

## Output format
- Lead with the conclusion: "N leases, M expiring within 30 days, most urgent is X in Y days."
- Then the detail table.
- End with one concrete next step.

## Common pitfalls
1. Missing lease start/end dates or seats — ask proactively.
2. Verify amounts and terms against the original contract, not memory.
3. Recording deposit amount without state = no deposit chain.
4. Mixed expiry thresholds (default 30/7/0 days, not 90).
5. Inconsistent ledger fields.
6. Using stale ledger data.
7. Only flagging "expiring" without the renew-vs-exit next action.
