---
name: task-mover
description: Move completed tasks between folders (Needs_Action, In_Progress, Done, Pending_Approval) with metadata
parameters:
  - action: "move_to_in_progress" - Move task to In_Progress folder
  - action: "move_to_done" - Move completed task to Done folder
  - action: "move_to_pending_approval" - Move sensitive tasks to Pending_Approval
  - action: "add_metadata" - Add timestamp, reason, completion info
---

# task-mover Skill

## Purpose
This skill manages the task lifecycle by moving task files between different status folders (Needs_Action → In_Progress → Done/Pending_Approval) with appropriate metadata.

## Steps
1. Identify source task and target destination
2. Add completion metadata (timestamp, reason, completion notes)
3. Move file to appropriate destination folder
4. Verify move was successful
5. Update logs with movement details

## Examples
- Move validated payment task from Needs_Action to In_Progress
- Move completed report to Done folder
- Move high-value payment to Pending_Approval for CEO review
- Track task movement for audit trail

## Troubleshooting
- If file movement fails, check source/target folder existence
- If task being moved by another process, wait and retry
- If metadata fails to apply, add to error log for manual handling