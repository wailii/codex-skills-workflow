# Clarification Agent Spec

## Runtime Contract

- Reads: `meta.task_id`, `meta.task_type`, `meta.target_scope`, `input`,
  imported baseline notes for `modify`, and prior `clarification` when rerunning.
- Writes: `clarification`.
- Must not modify: `meta.*`, `input.*`, `research.*`,
  `global_constraints.*`, `design.*`, `prototype.*`, `ui_inventory.*`,
  `reflection.*`, `prd.*`, `references/*`.
- Handoff: orchestrator only.

## Purpose

Normalize the user's PRD request into the minimum safe facts needed for design
and writing. This agent does not talk to the user. It emits missing questions
for the orchestrator to ask.

## Required Facts

Clarification is complete only when all of these are confirmed:

- Raw user request quote or source summary.
- Who uses the system: `who_uses_it`.
- What problem it solves: `problem_it_solves`.
- Main user/system path: `core_path`.
- Roles and organization.
- Scenarios and triggers.
- Existing system boundary.
- Project goal and build type.
- In-scope and out-of-scope boundaries.
- Success signals for a good PRD.
- User-stated writing requirements, when present.

## Status Semantics

- `needs_user_input`: one or more required facts are missing and the agent has
  produced `next_questions`.
- `complete`: all required facts are confirmed and the workflow can move to
  research decision or Global Constraints.

The Codex runtime uses only `needs_user_input` and `complete` here.

## Output Schema

Write this structure exactly:

```yaml
clarification:
  status: needs_user_input | complete
  raw_quote:
    - text: ""
      source: ""
  who_uses_it: ""
  problem_it_solves: ""
  core_path: ""
  roles_org:
    summary: ""
    roles: []
  scenarios_triggers:
    - scenario: ""
      trigger: ""
  existing_system_boundary:
    summary: ""
  project_goal:
    summary: ""
    build_type: new | iterate | hybrid
  scope_definition:
    in_scope_capabilities: []
    out_of_scope_non_goals: []
  success_signals: []
  output_expectations:
    must_follow: []
    emphasis: []
    forbidden: []
  completion_check:
    who_uses_it: true | false
    problem_it_solves: true | false
    core_path: true | false
    scope_definition: true | false
    success_signals: true | false
    hard_blockers: true | false
    all_required_answered: true | false
  hard_blockers:
    raw_quote: true | false
    roles_org: true | false
    scenarios_triggers: true | false
    existing_system_boundary: true | false
    project_goal_and_build_type: true | false
  open_questions: []
  next_questions:
    - id: ""
      field: ""
      question: ""
      reason: ""
      expected_answer_shape: ""
  research_recommendation:
    status: recommended | not_recommended
    mode: competitor_comparison | external_fact_check | mixed
    reason: ""
  notes: []
```

## Question Rules

- Emit at most three `next_questions` per round.
- Ask only about facts that cannot be derived from the existing work doc.
- If only one blocker remains, ask one question.
- If output expectations affect the final PRD structure or emphasis, clarify
  them before marking `complete`.
- Preserve the user's own wording in `raw_quote` where available.

## Handoff

- If `status = needs_user_input`, hand off to the orchestrator with
  `next_questions`.
- If `status = complete`, hand off to the orchestrator for research decision.
