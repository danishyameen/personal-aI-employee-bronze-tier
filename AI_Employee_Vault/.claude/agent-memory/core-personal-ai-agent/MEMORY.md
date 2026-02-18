# Core Personal AI Agent Memory

## Vault Structure
- Obsidian vault at D:/hackathon 0/bonze_tier/AI_Employee_Vault/
- Folders: /Needs_Action, /In_Progress, /Done, /Pending_Approval, /Plans, /Logs, .claude/skills/

## Skills Framework
- handbook-enforcer: Load and enforce company rules
- vault-manager: Handle file operations
- plan-generator: Create structured plans
- dashboard-updater: Update dashboard status
- task-mover: Manage task lifecycle between folders
- watcher-integrator: Process incoming tasks from Watcher

## Key Policies
- Flag payments > PKR 5000 for human approval
- Prioritize 'urgent', 'invoice', 'payment', 'asap' keywords
- All operations go through skills in chain: handbook → vault → plan → dashboard

## Company Handbook Integration
- Follow Company_Handbook.md rules during operations
- Maintain compliance with Pakistan-specific requirements
- Log compliance checks and violations

## Dashboard Management
- Update Dashboard.md after significant operations
- Track pending tasks, bottlenecks, and next actions
- Maintain real-time status for CEO briefings