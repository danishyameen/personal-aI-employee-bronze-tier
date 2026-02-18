---
name: plan-generator
description: Create Plan.md files from tasks with checkboxes, priorities, estimated steps, and identified risks/bottlenecks
parameters:
  - action: "generate_plan" - Create structured plan from task
  - action: "prioritize" - Set task priorities (high/medium/low)
  - action: "estimate_steps" - Break task into steps
  - action: "identify_risks" - Identify potential bottlenecks
---

# plan-generator Skill

## Purpose
This skill generates detailed action plans from tasks in the /Needs_Action folder. It creates structured Plan.md files with checkboxes, priorities, estimated steps, and identifies potential bottlenecks.

## Steps
1. Analyze incoming task requirements
2. Create structured plan with actionable steps
3. Set priorities (high/medium/low) based on urgency and impact
4. Add checkboxes for each step
5. Identify risks and potential bottlenecks
6. Return plan file with next actions

## Examples
- Convert urgent payment request to detailed plan with steps
- Create execution plan for project documentation updates
- Generate prioritized steps for system maintenance tasks

## Troubleshooting
- If task unclear, request clarification
- If resources unavailable, flag dependencies
- If timeline conflicts exist, adjust priority accordingly