# Todo In-Memory Python Console App Constitution

## Core Principles

### I. Agentic Code Generation
All production code MUST be generated through Claude Code. No manually written code is permitted. This ensures consistent quality, traceability, and alignment with the agentic development workflow. Every implementation action originates from an AI-assisted prompt, enabling reproducible iteration and continuous improvement.

### II. Spec-Driven Development
Every feature, bug fix, or refactoring MUST begin with an updated specification file. The spec serves as the authoritative source of truth before any implementation begins. Changes to requirements necessitate spec updates before code generation proceeds. This guarantees clarity, traceability, and alignment across all development activities.

### III. Clean Code Principles
All Python code MUST follow clean code practices: meaningful naming, single responsibility functions, minimal complexity, and comprehensive documentation. Code should be self-documenting where possible with inline comments explaining non-obvious logic. The project maintains a simple structure without premature abstraction or over-engineering.

### IV. In-Memory Storage
All task data MUST be stored exclusively in memory using Python data structures. No external databases, file persistence, or third-party storage solutions are permitted. This constraint simplifies the architecture and focuses the exercise on agentic development workflow rather than data management complexity.

### V. CLI-First Interface
The application MUST expose all functionality through a command-line interface. Text-based input and output ensure debuggability and simplicity. Interactive prompts guide users through operations, with clear feedback for success and error states.

### VI. Structured Iteration
Development MUST follow a reproducible, structured workflow: spec → plan → tasks → implementation. Each phase produces documented artifacts that enable parallel work, independent testing, and incremental delivery. The focus is on clarity, testability, and maintaining high specification standards throughout the project lifecycle.

## Development Workflow

All changes MUST follow this sequence:
1. Update feature specification in `specs/<feature>/spec.md`
2. Create implementation plan in `specs/<feature>/plan.md`
3. Generate task list in `specs/<feature>/tasks.md`
4. Execute tasks using Claude Code with red-green-refactor cycle
5. Verify completion against acceptance criteria

## Project Structure

```
specs/<feature>/
├── spec.md           # Feature requirements and user stories
├── plan.md           # Architecture and implementation approach
└── tasks.md          # Actionable implementation tasks

src/
├── models/           # Data models (Task entity)
├── services/         # Business logic (TodoService)
└── cli/              # Command-line interface

tests/
├── unit/             # Unit tests for models and services
└── integration/      # End-to-end CLI tests
```

## Governance

The Constitution supersedes all other development practices within this project. Amendments require:
1. Documentation of proposed changes
2. Review and approval
3. Version increment according to semantic versioning rules
4. Update to LAST_AMENDED_DATE

Compliance verification is required for all changes:
- All PRs/reviews MUST verify constitution compliance
- Complexity MUST be justified with clear rationale
- Refer to CLAUDE.md for runtime development guidance

**Version**: 1.0.0 | **Ratified**: 2025-12-29 | **Last Amended**: 2025-12-29
