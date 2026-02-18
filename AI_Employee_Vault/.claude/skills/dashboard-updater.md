---
name: dashboard-updater
description: Update Dashboard.md with task summaries, status tables, CEO Briefing bottlenecks, pending tasks, recent actions
parameters:
  - action: "update_summary" - Add pending tasks summary
  - action: "add_action_table" - Add recent actions
  - action: "show_bottlenecks" - Highlight current bottlenecks
  - action: "status_callouts" - Add status callouts
---

# dashboard-updater Skill

## Purpose
This skill updates the main Dashboard.md file with current status information including pending tasks summary, recent actions table, bottlenecks, and status callouts for CEO briefings.

## Steps
1. Read current Dashboard.md content
2. Extract latest task and action information
3. Update pending tasks section
4. Add new actions to recent actions table
5. Identify and highlight bottlenecks
6. Add status callouts as needed
7. Save updated dashboard

## Examples
- Update dashboard with newly processed tasks count
- Add status callout for urgent payment requiring approval
- Show bottleneck statistics in CEO Briefing section

## Troubleshooting
- If dashboard is locked by other process, try again later
- If update conflicts occur, merge manually and report
- If dashboard format changes unexpectedly, reset to template