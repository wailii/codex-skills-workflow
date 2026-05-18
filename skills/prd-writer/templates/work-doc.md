# Shared Work Document Template

`work-[taskid].md` is the only shared state for the Codex PRD workflow. The
orchestrator owns control fields and gate decisions. Specialist agents write
only their owned namespace. Artifact-producing agents may also create declared
prototype or PRD files, but every artifact must be recorded in the owned
namespace.

## Canonical Namespaces

Top-level namespaces:

- `meta`
- `input`
- `clarification`
- `research`
- `global_constraints`
- `design`
- `prototype`
- `ui_inventory`
- `reflection`
- `engineering_review`
- `prd`

## Approval Semantics

Gate status values:

- `pending`
- `auto_approved`
- `user_approved`
- `partially_approved`
- `revise_requested`
- `rejected`
- `not_required`

Only `auto_approved` and `user_approved` make a layer an approved fact.
Candidate signals such as `gate_a_overview_candidate` only mean the worker has
finished a draft.

Approved fact priority:

1. `global_constraints`
2. `design.*`
3. `ui_inventory` when visual grounding is in scope
4. `research.evidence_items`
5. recorded assumptions or open issues

## 1. Meta

Write access: Orchestrator only.

```yaml
meta:
  task_id: "work-[taskid]"
  runtime: "codex"
  project_name: ""
  version: "v1.0"
  task_type: "new" # new | modify
  phase: "intake" # intake | work_doc_init | clarification | research_decision | research | global_constraints | overview | users | arch | module_plan | module_detail | prototype_decision | prototype | ui_inventory | reflection | repair | final_assembly | engineering_review | delivered
  status: "in_progress" # in_progress | waiting_user | waiting_agent | blocked | ready_for_output | done
  current_owner: "orchestrator"
  next_agent: "clarification"
  current_gate: "task_type_confirm"
  target_scope: ""
  source_work_doc_path: "" # required for modify unless explicitly unavailable
  source_prd_path: "" # required for modify unless explicitly unavailable
  baseline_import:
    status: "not_required" # not_required | pending | complete | blocked
    imported_sections: []
    stale_layers: []
    notes: []
  prototype_decision:
    status: "pending" # pending | skip | existing_visuals | pencil | ardot
    decision_note: ""
    selected_tool: ""
    artifact_expectation: ""
  prd_output_path: ""
  last_updated_by: "orchestrator"
  last_updated_at: ""
  notes: []
  gate_registry:
    task_type_confirm:
      status: "pending"
      decision_note: ""
      evidence_ref: ""
    research_opt_in:
      status: "pending"
      decision_note: ""
      evidence_ref: ""
    gate_global_constraints:
      status: "pending"
      decision_note: ""
      evidence_ref: ""
    gate_a_overview:
      status: "pending"
      decision_note: ""
      evidence_ref: ""
    gate_b_users:
      status: "pending"
      decision_note: ""
      evidence_ref: ""
    gate_c_arch:
      status: "pending"
      decision_note: ""
      evidence_ref: ""
    gate_d_module_plan:
      status: "pending"
      decision_note: ""
      evidence_ref: ""
    gate_module_detail:
      status: "pending" # pending | user_approved | partially_approved | revise_requested | rejected
      decision_note: ""
      approved_module_ids: []
      revise_module_ids: []
      evidence_ref: ""
    prototype_decision:
      status: "pending"
      decision_note: ""
      evidence_ref: ""
    gate_ui_inventory:
      status: "pending"
      decision_note: ""
      evidence_ref: ""
    gate_e_final:
      status: "pending"
      decision_note: ""
      evidence_ref: ""
```

Meta notes:

- `task_type_confirm` must collect project name, version, task type, and for
  `modify`, source paths plus target scope.
- `modify` creates a new work doc. Imported old content is baseline, not the old
  document being edited in place.
- `gate_module_detail.status = partially_approved` means some module outlines
  are approved and only `revise_module_ids` need repair.

## 2. Input

Write access: Orchestrator only.

```yaml
input:
  request_summary: ""
  original_input: ""
  source_channel: ""
  output_rules:
    - ""
  modify_delta_summary: ""
  target_project: ""
  in_scope: []
  out_of_scope: []
  source_materials:
    - kind: "" # image | screenshot | pencil_export | ardot_export | structure_export | annotation | markdown | prd | work_doc
      path: ""
      ref: ""
      approval_status: "pending" # pending | approved | rejected
      note: ""
  known_constraints: []
  open_assumptions: []
```

`input.output_rules` records raw user-stated writing requirements. Clarification
normalizes them into `clarification.output_expectations`; if they conflict, the
orchestrator treats the clarification layer as the normalized version and keeps
the raw item traceable here.

## 3. Clarification

Write access: Clarification agent only.

```yaml
clarification:
  status: "needs_user_input" # needs_user_input | complete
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
    build_type: "new" # new | iterate | hybrid
  scope_definition:
    in_scope_capabilities: []
    out_of_scope_non_goals: []
  success_signals: []
  output_expectations:
    must_follow: []
    emphasis: []
    forbidden: []
  completion_check:
    who_uses_it: false
    problem_it_solves: false
    core_path: false
    scope_definition: false
    success_signals: false
    hard_blockers: false
    all_required_answered: false
  hard_blockers:
    raw_quote: false
    roles_org: false
    scenarios_triggers: false
    existing_system_boundary: false
    project_goal_and_build_type: false
  open_questions: []
  next_questions:
    - id: ""
      field: ""
      question: ""
      reason: ""
      expected_answer_shape: ""
  research_recommendation:
    status: "recommended" # recommended | not_recommended
    mode: "external_fact_check" # competitor_comparison | external_fact_check | mixed
    reason: ""
  notes: []
```

Clarification is complete only when every `completion_check.*` value is true.
`next_questions` may contain at most three items per round.

## 4. Research

Write access: Research agent only.

```yaml
research:
  status: "skipped" # skipped | complete | blocked
  mode: "external_fact_check" # competitor_comparison | external_fact_check | mixed
  skipped_reason: ""
  evidence_items:
    - topic: ""
      claim: ""
      source_title: ""
      source_url: ""
      source_date: ""
      relevance: ""
      confidence: "medium" # high | medium | low
      notes: ""
  comparisons:
    - competitor: ""
      why_comparable: ""
      key_difference: ""
      learning: ""
      evidence_refs: []
  unsupported_claims:
    - claim: ""
      reason: ""
      suggested_action: ""
  learnings: []
  open_questions: []
```

Research rules:

- `competitor_comparison` requires exactly 2 or 3 comparison items.
- External facts, policy checks, terminology checks, integration facts, or
  source-backed claims go into `evidence_items`.
- Reruns must receive prior `research` and update it deliberately.

## 5. Global Constraints

Write access: Global Constraints agent only.

```yaml
global_constraints:
  status_signal: "gate_global_constraints_candidate"
  source_snapshot:
    input_summary: ""
    assumptions: []
    open_questions: []
  terminology:
    - term: ""
      definition: ""
      aliases: []
  shared_states:
    - object: ""
      states: []
      transitions: []
      notes: []
  permission_matrix:
    - role: ""
      scope: ""
      allowed: []
      restricted: []
  shared_fields:
    - field_name: ""
      applies_to: []
      field_type: ""
      required_rule: ""
      default_rule: ""
      allowed_values: []
      notes: []
  navigation_rules:
    - from: ""
      to: ""
      trigger: ""
      condition: ""
  business_rules:
    - rule_id: ""
      category: ""
      statement: ""
  non_functional_requirements:
    - category: ""
      requirement: ""
  open_questions: []
  stale_downstream: []
```

Open questions in this layer block auto-approval unless they are explicitly
safe to carry into `遗留问题`.

## 6. Functional Design

Write access: Design agent only.

```yaml
design:
  overview:
    status_signal: "gate_a_overview_candidate"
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
    status_signal: "gate_b_users_candidate"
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
    status_signal: "gate_c_arch_candidate"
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
    status_signal: "gate_d_module_plan_candidate" # gate_d_module_plan_candidate | gate_module_detail_candidate
    source_snapshot:
      input_summary: ""
      assumptions: []
      open_questions: []
    schemes:
      - scheme_id: ""
        module_list: []
        build_type: ""
        advantages: []
        tradeoffs: []
    selected_scheme_id: ""
    module_outlines:
      - module_id: ""
        module_name: ""
        core_goal: ""
        main_features: []
        roles: []
        priority: "P1" # P1 | P2 | P3
        build_type: ""
        pages:
          - page_id: ""
            page_name: ""
            purpose: ""
            entry_roles: []
            key_fields: []
            key_actions: []
            key_states: []
            transitions: []
        data_dictionary_candidates:
          - name: ""
            type: ""
            required_rule: ""
            default_rule: ""
            allowed_values: []
            validation_rules: []
            source: "" # ui | business | system
        interaction_requirements:
          layout: ""
          list_table_rules: []
          form_rules: []
          action_rules: []
          dialog_rules: []
          state_display_rules: []
          empty_state: ""
        scenario_requirements:
          - scenario: ""
            actor: ""
            goal: ""
        permission_requirements:
          - role: ""
            allowed: []
            restricted: []
        process_steps:
          - step: 1
            actor_action: ""
            system_response: ""
        business_rules:
          - category: "" # normal_flow | exception_flow | boundary | concurrency | state_transition | data_validation | permission_check | timeout_retry | confirmation
            rule: ""
        acceptance_criteria:
          - id: ""
            condition: ""
            expected_result: ""
        open_questions: []
        detail_readiness:
          data_dictionary: "missing" # ready | partial | missing
          interaction: "missing"
          scenarios: "missing"
          business_rules: "missing"
          acceptance: "missing"
        detail_gate_status: "pending" # pending | approved | rejected
    stale_downstream: []
```

Design rules:

- Valid modes are `overview`, `users`, `arch`, `module_plan`, and
  `module_detail`.
- `module_plan` emits `gate_d_module_plan_candidate`.
- `module_detail` emits `gate_module_detail_candidate`.
- `module_detail` runs only after the user selects `selected_scheme_id`.
- Module detail must be rich enough for PRD writing without last-minute
  invention.
- The orchestrator consumes every `stale_downstream` list before Reflection.
  Stale layers must be rerun, explicitly inherited from baseline, or marked
  `not_required`.

## 7. Prototype

Write access: Prototype agent only.

```yaml
prototype:
  status: "not_required" # not_required | complete | blocked
  selected_path: "skip" # skip | existing_visuals | pencil | ardot | structured_doc
  prompt_pack:
    status: "not_required" # ready | not_required
    prompts:
      - target: ""
        prompt: ""
    notes: []
  mode_reason: ""
  artifact_refs:
    - kind: "" # pencil_board | pencil_export | ardot_export | screenshot | structure_export | annotation | markdown | image
      ref: ""
      path: ""
      approval_status: "pending" # pending | approved | rejected
      note: ""
  source_modules:
    - module_id: ""
      module_name: ""
      coverage: "full" # full | partial | not_covered
      page_refs: []
  pages:
    - page_id: ""
      page_name: ""
      layout: ""
      core_components:
        - name: ""
          type: ""
          purpose: ""
      interaction_logic:
        - trigger: ""
          action: ""
          result: ""
      state_changes:
        - from: ""
          event: ""
          to: ""
          note: ""
  open_questions: []
  handoff_notes: ""
```

Prototype rules:

- If the user skips prototype, write `status = not_required`.
- Existing screenshots/images are registered, not regenerated.
- Pencil and Ardot prompts must be derived from approved module page logic.
- If Ardot is selected but no callable Ardot tool exists, produce an Ardot brief
  and wait for user-provided exports before UI Inventory can complete.

## 8. UI Inventory

Write access: UI Inventory agent only.

```yaml
ui_inventory:
  status: "not_required" # not_required | gate_ui_inventory_candidate | blocked
  source_artifacts:
    - ref: ""
      kind: "" # screenshot | image | pencil_export | pencil_board | ardot_export | structure_export | annotation | markdown
      page_hint: ""
  pages:
    - page_id: ""
      page_name: ""
      artifact_ref: ""
      fields:
        - name: ""
          control_type: ""
          evidence: ""
          required: "unknown" # known_yes | known_no | unknown
          default_value: ""
          allowed_values: []
          rules: []
          dependencies: []
          confidence: "medium" # high | medium | low
      actions:
        - name: ""
          trigger: ""
          availability: ""
          result: ""
          evidence: ""
      states:
        - name: ""
          display: ""
          available_actions: []
          evidence: ""
      open_items: []
  conflicts:
    - subject: ""
      conflict_with: "" # global_constraints | design.modules | prototype
      explanation: ""
  open_questions: []
  handoff_notes: ""
```

If no visual artifacts are in scope, the orchestrator sets
`ui_inventory.status = not_required`.

## 9. Reflection

Write access: Reflection agent only.

```yaml
reflection:
  status: "ready" # ready | ready_with_open_issues | blocked
  ready_for_prd: true
  checks:
    coverage:
      result: "PASS" # PASS | WARN | FAIL
      explanation: ""
      items: []
      failure:
        target_agent: ""
        repair_instructions: ""
    consistency:
      result: "PASS"
      explanation: ""
      items: []
      failure:
        target_agent: ""
        repair_instructions: ""
    boundary_scenarios:
      result: "PASS"
      explanation: ""
      items: []
      failure:
        target_agent: ""
        repair_instructions: ""
    spec_compliance:
      result: "PASS"
      explanation: ""
      items: []
      failure:
        target_agent: ""
        repair_instructions: ""
  open_issues:
    - source: "reflection"
      severity: "WARN" # WARN | OPEN | INFO
      item: ""
      explanation: ""
      preserve_for_prd: true
  repair_queue:
    - target_agent: "" # clarification | research | global_constraints | design | prototype | ui_inventory | prd | orchestrator
      target_mode: ""
      instruction: ""
  handoff_notes: ""
```

Reflection runs coverage, consistency, boundary-scenario, and writing-spec checks.
Any `FAIL` blocks PRD generation. `WARN` and `OPEN` items are carried into the
PRD.

## 10. Engineering Review

Write access: Engineering Review agent only.

```yaml
engineering_review:
  status: "complete" # complete | blocked
  blocked_reason: ""
  review_basis:
    prd_available: true
    ui_inventory_available: true
    visual_grounding_in_scope: true
  findings:
    - severity: "P1" # P1 | P2 | P3
      category: "" # definition | trigger_timing | state_machine | enum_range | permission | ownership | stale_content | boundary_case | testability | compatibility | observability
      question: ""
      why_it_blocks: ""
      expected_decision: ""
      target_layer: "" # global_constraints | design.overview | design.users | design.arch | design.modules | prototype | ui_inventory | prd
      evidence_refs: []
  summary:
    total_findings: 0
    blocking_findings: 0
    focus_areas: []
  open_questions: []
```

Findings are advisory until the user asks to address them.

## 11. PRD Output

Write access: PRD agent only for `prd`; orchestrator may mirror
`meta.prd_output_path`.

```yaml
prd:
  status: "complete" # complete | blocked
  mode: "new" # new | modify
  source:
    task_id: ""
    project_name: ""
    version: ""
    source_work_doc_path: ""
    source_prd_path: ""
  output_paths:
    chapter_dir: ""
    final_prd_path: ""
    revision_snapshot_path: ""
    chapter_files:
      - section: "背景与目标"
        path: ""
        write_policy: "create" # create | update
      - section: "用户角色"
        path: ""
        write_policy: "create"
      - section: "功能模块总览"
        path: ""
        write_policy: "create"
      - section: "各功能详细说明"
        path: ""
        write_policy: "create"
      - section: "原型参考"
        path: ""
        write_policy: "create"
      - section: "遗留问题"
        path: ""
        write_policy: "create"
  markdown_sections:
    背景与目标: ""
    用户角色: ""
    功能模块总览: []
    各功能详细说明: []
    原型参考:
      prototype_status: "not_required"
      artifact_refs: []
      summary: ""
    遗留问题: []
  open_issues: []
  write_policy:
    chapter_outputs: "create" # create | update
    final_prd: "create" # create | update
```

Final PRD top-level sections are exactly:

- `背景与目标`
- `用户角色`
- `功能模块总览`
- `各功能详细说明`
- `原型参考`
- `遗留问题`
