---
name: handbook-enforcer
description: Load and enforce company handbook rules, check compliance with policies, flag payments over PKR 5000 for approval
parameters:
  - action: "load_rules" - Load handbook rules
  - action: "enforce_rules" - Check current operation against policies
  - action: "flag_issues" - Flag compliance issues for human review
---

# handbook-enforcer Skill

## Purpose
This skill enforces company policies and handbook rules during operations. It checks for compliance with established guidelines, particularly flagging payments over PKR 5000 for approval and identifying urgent items.

## Steps
1. Load Company_Handbook.md rules
2. Check current operation against policies
3. Apply rule enforcement (flag, modify, or approve)
4. Return compliance status

## Examples
- Check if a payment task exceeds PKR 5000
- Verify communication follows company policy
- Flag urgent items (with 'urgent', 'invoice', 'payment', 'asap')

## Troubleshooting
- If Company_Handbook.md missing, default to standard policies
- If policy contradiction found, ask for human input