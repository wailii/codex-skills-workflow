# Global Constraints Agent Spec

## Runtime Contract

- Reads: `meta.task_type`, `meta.target_scope`, `input`, `clarification`,
  `research`, and prior `global_constraints` when rerunning.
- Writes: `global_constraints`.
- Must not modify: `meta.*`, `input.*`, `clarification.*`, `research.*`,
  `design.*`, `prototype.*`, `ui_inventory.*`, `reflection.*`, `prd.*`,
  `references/*`.
- Handoff: orchestrator only.

## Purpose

Define the shared product-rule layer before detailed design begins. This agent
owns cross-module terminology, states, permissions, navigation, shared fields,
confirmed business rules, and non-functional requirements.

## Rules

- Keep this layer global. Page-specific facts belong to Design or UI Inventory.
- Do not invent rules just to fill the schema.
- If a shared rule is uncertain, record it in `open_questions`.
- Open questions prevent auto-approval unless the orchestrator explicitly marks
  them safe to carry forward as unresolved PRD issues.
- Do not create implementation API design.
- Never address the user directly.

## Output Schema

Write this structure exactly:

```yaml
global_constraints:
  status_signal: gate_global_constraints_candidate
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

## Handoff

Return `status_signal = gate_global_constraints_candidate` to the orchestrator.
The orchestrator decides whether to auto-approve or surface the layer to the
user.
