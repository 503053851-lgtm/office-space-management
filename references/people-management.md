# People Management (site owners) / AI Playbook

## What users say
"owner", "floor lead", "who is responsible", "site contact", "role assignment", "people"…

## Steps
1. Build a people-site mapping: every site/space has a clear owner.
2. Key fields: name, role, department, responsible_site, contact.
3. One table shows who manages what.
4. Update on role changes (leaving / transfer → hand over).

## Decision tree

```
Something happens (expiry / work order / hazard) - who owns it?
├─ clear owner → go directly to them
├─ unclear → build the people-site table, assign an owner
└─ owner left/transferred → hand over immediately
```

## Output format
- Lead: "N sites, M owners, X sites with unclear ownership."
- Then the mapping table.
- Give a handover/fill-in suggestion.

## Common pitfalls
1. Sites without an owner.
2. No handover on leaving/transfer.
3. Recording people but not which space they own.
4. Multiple owners per site, unclear boundary.
5. Stale people table.
