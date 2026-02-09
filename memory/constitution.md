<!-- SYNC IMPACT REPORT
Version change: N/A -> 1.0.0
Modified principles: N/A (new constitution)
Added sections: All sections (new constitution)
Removed sections: N/A
Templates requiring updates: N/A (new constitution)
Follow-up TODOs: None
-->
# Todo App Constitution

## Core Principles

### I. Code Generation via Claude Code
All code must be generated via Claude Code using specifications; Manual coding is prohibited; Generated code must be clean, modular, and follow Python best practices.

### II. Terminal-Based Application
Application must run in terminal (console) environment; No GUI interfaces allowed; User interactions through command-line interface; Text-based input/output protocols.

### III. Specification-Driven Development
Every feature must begin with a detailed specification; Specifications precede implementation; Clear acceptance criteria required before coding begins; Changes to functionality must be reflected in specs first.

### IV. In-Memory Data Storage
Data stored in memory only; No database dependencies; No persistent storage outside of application memory; Phase 1 constraint: in-memory operations only.

### V. Python 3.13+ Compliance
Code must be compatible with Python 3.13+; Leverage modern Python features appropriately; Follow Python best practices and PEP guidelines; Maintain backward compatibility within Python 3.13+ versions.

### VI. Test-First Approach (NON-NEGOTIABLE)
TDD mandatory: Tests written → User approved → Tests fail → Then implement; Red-Green-Refactor cycle strictly enforced; Unit tests required for all functions; Integration tests for feature workflows.

## Scope
Phase 1: In-memory Todo Console Application with core CRUD operations for task management.

## Features
- Add task: Allow users to add new tasks with descriptions
- View tasks: Display all tasks with status indicators
- Update task: Modify existing task details
- Delete task: Remove tasks from the list
- Mark task complete/incomplete: Toggle task completion status

## Constraints
- No database dependencies
- No web interface
- Data stored in memory only
- Python 3.13+
- Terminal-based interface only

## Development Method
Spec → Plan → Claude Code → Test → Iterate

## Governance
Constitution supersedes all other practices; Amendments require documentation and team approval; All PRs/reviews must verify compliance; Use development workflow documentation for runtime guidance.

**Version**: 1.0.0 | **Ratified**: 2026-02-03 | **Last Amended**: 2026-02-03