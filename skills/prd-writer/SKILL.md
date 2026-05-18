---
name: prd-writer
description: >
  Use when the user wants to create or update a PRD/SRS through the Codex
  multi-agent PRD workflow with compact user decisions, shared work state, and
  optional prototype generation.
---

# PRD Writer

This skill is a Codex-only FSM workflow for writing or updating a PRD. It uses
one user-facing orchestrator and specialist agents that communicate only through
the shared `work-[taskid].md` document.

## Runtime Entry

Before any work, load and follow:

- [SKILL_codex.md](/Users/wali/.codex/skills/prd-writer/SKILL_codex.md)

The first user-visible action is always `task_type_confirm`. Do not start with
brainstorming, requirement interviews, file gathering, or prototype discussion
before that gate.

## System Shape

- The orchestrator is the only user-facing controller.
- The orchestrator opens, records, and resolves all user decisions.
- Agents do not talk to the user.
- Agents write only their owned namespace in the work doc. Artifact-producing
  agents may also create declared prototype or PRD output artifacts, but every
  artifact must be recorded in their owned namespace.
- Agent `candidate` signals mean "draft ready for orchestration"; they do not
  mean approved.
- A fact is approved only when the orchestrator records the related gate as
  `auto_approved` or `user_approved`.
- Default user flow stays compact. Internal quality layers are auto-approved
  only when unambiguous; otherwise they are surfaced to the user.

## File Map

- Codex runtime:
  [SKILL_codex.md](/Users/wali/.codex/skills/prd-writer/SKILL_codex.md)
- Work doc template:
  [templates/work-doc.md](/Users/wali/.codex/skills/prd-writer/templates/work-doc.md)
- Clarification agent:
  [agents/clarification.md](/Users/wali/.codex/skills/prd-writer/agents/clarification.md)
- Research agent:
  [agents/research.md](/Users/wali/.codex/skills/prd-writer/agents/research.md)
- Global constraints agent:
  [agents/global-constraints.md](/Users/wali/.codex/skills/prd-writer/agents/global-constraints.md)
- Design agent:
  [agents/design.md](/Users/wali/.codex/skills/prd-writer/agents/design.md)
- Prototype agent:
  [agents/prototype.md](/Users/wali/.codex/skills/prd-writer/agents/prototype.md)
- UI inventory agent:
  [agents/ui-inventory.md](/Users/wali/.codex/skills/prd-writer/agents/ui-inventory.md)
- Reflection agent:
  [agents/reflection.md](/Users/wali/.codex/skills/prd-writer/agents/reflection.md)
- PRD agent:
  [agents/prd.md](/Users/wali/.codex/skills/prd-writer/agents/prd.md)
- Engineering review agent:
  [agents/engineering-review.md](/Users/wali/.codex/skills/prd-writer/agents/engineering-review.md)

## Core Contracts

- `new` and `modify` are first-class task types.
- `modify` always creates a new work doc. The orchestrator imports the old work
  doc or PRD as baseline content and marks affected layers as stale in the new
  work doc.
- `task_type_confirm` collects project name, version, task type, and for
  `modify`, the source PRD path, source work doc path, and target scope.
- Clarification uses these canonical fields:
  `who_uses_it`, `problem_it_solves`, and `core_path`.
- Clarification is complete only when user, problem, core path, scope, success
  signals, and all hard blockers are confirmed.
- `global_constraints` is the shared fact layer for terminology, states,
  permissions, navigation, shared fields, and confirmed business rules.
- Design runs in five Codex modes: `overview`, `users`, `arch`, `module_plan`,
  and `module_detail`.
- Module plan selection is always a user decision. The system must not
  auto-select a module scheme.
- Module detail must be PRD-ready, not outline-only.
- After module detail approval, the user chooses a prototype path:
  skip prototype, use existing visuals, generate with Pencil, or generate with
  Ardot.
- `ui_inventory` runs only when visual artifacts exist. If prototype and visual
  grounding are skipped, `ui_inventory.status = not_required`.
- Research supports competitor comparison, external fact checking, or mixed
  research. Evidence must be written with source fields.
- Reflection is the release check before PRD generation. It may read the PRD
  reference files needed to check writing compliance.
- Reflection routes every blocking issue back to the owning layer through the
  orchestrator.
- The PRD agent assembles the final document only from approved facts and
  preserved open issues.
- Engineering review is opt-in only and advisory until the user asks to address
  findings.

## Fact Priority

When approved layers conflict, do not write the PRD. Repair higher-priority stale
layers first.

1. Approved `global_constraints`
2. Approved `design.*`
3. Approved `ui_inventory` when visual grounding is in scope
4. Explicit research evidence
5. Inference, only when recorded as an assumption or open issue

## Keep Unchanged

Do not edit these reference files as part of normal workflow execution:

- [references/doc_structure.md](/Users/wali/.codex/skills/prd-writer/references/doc_structure.md)
- [references/feature_guidelines.md](/Users/wali/.codex/skills/prd-writer/references/feature_guidelines.md)
