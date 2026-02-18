---
name: vault-manager
description: Manage files and folders in the vault, read, write, move, organize files according to directory structure
parameters:
  - action: "read" - Read files from vault
  - action: "write" - Write new files to vault
  - action: "move" - Move files between directories
  - action: "organize" - Organize files according to structure
---

# vault-manager Skill

## Purpose
This skill manages file operations within the vault system. It handles reading, writing, moving, and organizing files according to the established directory structure.

## Steps
1. Identify source and destination for file operations
2. Perform the requested operation (read/write/move)
3. Validate operation success
4. Return operation results with metadata

## Examples
- Move processed files from /Needs_Action to /In_Progress
- Read task files for processing
- Create new plan files in /Plans
- Archive completed tasks to /Done

## Troubleshooting
- If file permissions issue, report to logs
- If duplicate file name, add timestamp suffix
- If directory missing, create before operation