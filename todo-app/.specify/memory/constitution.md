<!-- Sync Impact Report:
Version change: None (initial creation/amendment for version 1.0.0)
Modified principles: None (initial creation)
Added sections: Project Scope, Development Ecosystem
Removed sections: None
Templates requiring updates:
  - .specify/templates/plan-template.md: ⚠ pending
  - .specify/templates/spec-template.md: ⚠ pending
  - .specify/templates/tasks-template.md: ⚠ pending
  - .specify/templates/commands/sp.constitution.md: ⚠ pending
Follow-up TODOs: None
-->
# cli-todo-app Constitution

## Core Principles

### 1. Spec-Driven Development
All features must originate from structured specifications.

### 2. Clean Code
Readable structure, modular design, meaningful naming.

### 3. Minimalism
Only essential logic, no premature optimization.

### 4. Testability
Functions should be test-friendly with pure logic where possible.

### 5. Transparency
Commit all specs to specs/history for traceability.

## Project Scope
A command-line Todo application built using Spec-Kit Plus, Claude Code,
and UV with Python 3.13+. The system supports adding, viewing, updating,
deleting, and marking tasks complete/incomplete. Tasks are stored in memory.

**Directories:**
- Source: src
- Specs: specs
- History: specs/history

## Development Ecosystem
The project utilizes the following key tools:
- spec-kit-plus: For Spec-Driven Development workflows.
- claude-code: AI assistant for software engineering tasks.
- uv: Python package installer and resolver.

## Governance
This Constitution supersedes all other practices and guidelines within the project. Amendments to this document require thorough documentation, review, and approval by relevant stakeholders, along with a clear migration plan if necessary. All pull requests and code reviews must verify compliance with these principles. Complexity must always be justified against the principles of minimalism and clean code.

**Version**: 1.0.0 | **Ratified**: 2025-12-07 | **Last Amended**: 2025-12-07
