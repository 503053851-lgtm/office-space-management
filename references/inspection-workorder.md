# Inspection & Work-Order Closure · AI Playbook

## What users say
"inspection", "safety check", "hazard", "rectification", "work order", "maintenance request", "fire safety"…

## Steps
1. Generate an inspection checklist: fire exits/equipment, electrical, facilities, housekeeping, safety signage.
2. Three result levels: normal / issue / critical.
3. Issues or critical items become work orders. Four statuses: pending / in_progress / done / cancelled.
4. Every hazard follows: result → work order → rectification → closure. Prefer `python3 scripts/inspection_report.py inspection.csv`.

## Decision tree

```
Inspection result?
├─ normal → record, done
├─ issue → create work order (pending) → owner + due date → rectify → re-inspect and close
└─ critical → create high-priority work order → same day → rectify → re-inspect and close
```

## Core principles
- The value is not "inspected", it is "everything found was closed".
- "result" (normal/issue/critical) and "work-order status" (pending/in_progress/done) are two layers — do not mix them.
- Open items must be chased, not just recorded.

## Output format
- Lead with the conclusion: "N issues, X critical, Y closed, Z open; most urgent is …"
- Then the list.
- Give a follow-up script for open items.

## Common pitfalls
1. Checklist items too vague.
2. Recording "there is a problem" without owner and due date.
3. Treating result and work-order status as the same field.
4. Not prioritizing critical over normal.
5. No re-inspection/closure after rectification.
6. Not chasing open items.
