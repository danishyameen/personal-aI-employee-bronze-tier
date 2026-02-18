---
name: watcher-integrator
description: Detect new incoming files in Needs_Action, validate them, and trigger the agent reasoning chain
parameters:
  - action: "detect_new_files" - Find newly created files in Needs_Action
  - action: "validate_file" - Check file format and content validity
  - action: "trigger_chain" - Start processing chain (handbook → vault → plan → dashboard)
  - action: "loop_teaser" - Add iteration message if multi-step
---

# watcher-integrator Skill

## Purpose
This skill detects and processes new incoming files from the Watcher system in the /Needs_Action folder, validating them and triggering the appropriate agent reasoning chain.

## Steps
1. Scan /Needs_Action folder for new files
2. Validate file content and format
3. Prioritize urgent tasks (containing 'urgent', 'invoice', 'payment', 'asap')
4. Trigger appropriate processing chain
5. Add iteration teaser if multi-step task
6. Return status of processing initiation

## Examples
- Detect a new urgent payment request file and prioritize processing
- Validate incoming task format before processing begins
- Trigger handbook-enforcer then vault-manager chain
- Add iteration message if complex multi-step task

## Troubleshooting
- If file format invalid, move to error log
- If too many files to process, batch them appropriately
- If processing chain stuck, trigger manual review