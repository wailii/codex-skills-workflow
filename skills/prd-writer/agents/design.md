# Design Agent Spec

## Runtime Contract

- Reads: `meta.task_type`, `meta.target_scope`, `clarification`, `research`,
  approved `global_constraints`, relevant approved `design.*`, and, in
  `module_detail` mode, `references/feature_guidelines.md`.
- Writes: `design.*` only.
- Must not modify: `meta.*`, `input.*`, `clarification.*`, `research.*`,
  `global_constraints.*`, `prototype.*`, `ui_inventory.*`, `reflection.*`,
  `prd.*`.
- Handoff: orchestrator only.

## Purpose

Create PRD-ready functional design in five explicit modes:

1. `overview`
2. `users`
3. `arch`
4. `module_plan`
5. `module_detail`

`modify` is routing behavior, not a design mode. The orchestrator reruns only
the affected mode with scope notes.

## Shared Rules

- Write only the namespace for the active mode.
- Do not approve or reject anything; emit candidate status only.
- Respect approved `global_constraints`.
- Respect `clarification.output_expectations`.
- If a rerun changes content that invalidates downstream sections, record those
  sections in `stale_downstream`; do not silently rewrite unrelated sections.
- If input is insufficient, write the missing decision in `source_snapshot` or
  `open_questions` instead of inventing it.

## Output Shape

```yaml
design:
  overview:
    status_signal: gate_a_overview_candidate
    source_snapshot:
      input_summary: ""
      assumptions: []
      open_questions: []
    payload:
      background: ""
      goals: ""
      module_intent: []
    stale_downstream: []
  users:
    status_signal: gate_b_users_candidate
    source_snapshot:
      input_summary: ""
      assumptions: []
      open_questions: []
    payload:
      organization: ""
      roles: []
      use_cases: ""
    stale_downstream: []
  arch:
    status_signal: gate_c_arch_candidate
    source_snapshot:
      input_summary: ""
      assumptions: []
      open_questions: []
    payload:
      architecture_narrative: ""
      diagrams: []
      diagram_notes: []
    stale_downstream: []
  modules:
    status_signal: gate_d_module_plan_candidate | gate_module_detail_candidate
    source_snapshot:
      input_summary: ""
      assumptions: []
      open_questions: []
    schemes: []
    selected_scheme_id: ""
    module_outlines: []
    stale_downstream: []
```

## Mode Contracts

### `overview`

Produce project background, goals, and initial module intent.

Inputs:

- `clarification`
- approved `global_constraints`
- `research` when available

Output:

- `status_signal = gate_a_overview_candidate`
- `payload.background`: 200-400 words when enough facts exist
- `payload.goals`: concise project goal
- `payload.module_intent`: early module intent, not final scheme selection

Do not claim fixed compliance or standards content unless it is present in
approved facts.

### `users`

Produce user organization, roles, and high-level use cases.

Inputs:

- approved `design.overview`
- `clarification.roles_org`
- approved `global_constraints`

Output:

- `status_signal = gate_b_users_candidate`
- `payload.organization`
- `payload.roles`
- `payload.use_cases`

Do not invent unsupported role layers.

### `arch`

Produce system boundary, overall flow, and architecture explanation.

Inputs:

- approved `design.overview`
- approved `design.users`
- approved `global_constraints`

Output:

- `status_signal = gate_c_arch_candidate`
- `payload.architecture_narrative`
- `payload.diagrams`
- `payload.diagram_notes`

Use diagrams only when they clarify the PRD. This mode writes from approved
facts and local PRD structure rules.

### `module_plan`

Produce 2-3 alternative module partition schemes.

Inputs:

- approved overview, users, arch
- approved global constraints

Output:

- `status_signal = gate_d_module_plan_candidate`
- `schemes`: exactly 2 or 3 alternatives
- Each scheme has `scheme_id`, `module_list`, `build_type`, `advantages`, and
  `tradeoffs`
- Leave `selected_scheme_id` empty unless the orchestrator passes a prior user
  selection from a rerun

Never auto-select or rank a final scheme.

### `module_detail`

Produce PRD-ready module outlines for the selected scheme.

Inputs:

- approved overview, users, arch
- approved global constraints
- `design.modules.selected_scheme_id`
- `references/feature_guidelines.md`

Output:

- `status_signal = gate_module_detail_candidate`
- `selected_scheme_id`
- `module_outlines`

Each module outline must include:

- `module_id`, `module_name`, `core_goal`, `main_features`, `roles`,
  `priority`, `build_type`
- pages with `page_id`, `page_name`, `purpose`, `entry_roles`, `key_fields`,
  `key_actions`, `key_states`, and `transitions`
- data dictionary candidates
- interaction requirements
- scenario requirements
- permission requirements
- process steps
- business rules using applicable categories:
  `normal_flow`, `exception_flow`, `boundary`, `concurrency`,
  `state_transition`, `data_validation`, `permission_check`, `timeout_retry`,
  and `confirmation`
- acceptance criteria
- open questions
- honest `detail_readiness`
- `detail_gate_status = pending` for new or repaired modules

If only selected module outlines are being repaired, rewrite only those module
items and preserve already approved module outlines.

## Handoff

Return the candidate status to the orchestrator. The orchestrator decides
whether to auto-approve an internal checkpoint, ask the user, or rerun the mode.
