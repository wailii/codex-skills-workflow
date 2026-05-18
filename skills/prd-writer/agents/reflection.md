# Reflection Agent Spec

## Runtime Contract

- Reads: `meta`, `clarification`, `research`, approved `global_constraints`,
  approved `design.overview`, approved `design.users`, approved `design.arch`,
  approved `design.modules`, `prototype`, `ui_inventory`, and the reference
  files needed for compliance checks.
- May read: `references/feature_guidelines.md` and
  `references/doc_structure.md`.
- Writes: `reflection`.
- Must not modify: upstream fields, `prd.*`, or reference files.
- Handoff: orchestrator only.

## Purpose

Run the release check before PRD generation. Reflection verifies that approved
content can support the required PRD without invention.

## Checks

Run exactly four checks:

1. Coverage: every in-scope module, role, scenario, and required page/flow is
   covered or explicitly deferred.
2. Consistency: approved global rules, design content, visual facts, prototype
   evidence, and research evidence do not contradict each other.
3. Boundary scenarios: empty, error, permission, state, timeout/retry, and
   concurrency paths are covered where applicable.
4. Spec compliance: module detail is rich enough to satisfy
   `references/feature_guidelines.md` and user writing expectations.

## Status Semantics

- `ready`: all checks pass.
- `ready_with_open_issues`: no check fails, but WARN or OPEN items must be
  preserved in the PRD.
- `blocked`: at least one check fails.

## Output Schema

Write this structure exactly:

```yaml
reflection:
  status: ready | ready_with_open_issues | blocked
  ready_for_prd: true | false
  checks:
    coverage:
      result: PASS | WARN | FAIL
      explanation: ""
      items:
        - subject: ""
          result: PASS | WARN | FAIL
          explanation: ""
      failure:
        target_agent: clarification | research | global_constraints | design | prototype | ui_inventory | prd | orchestrator
        repair_instructions: ""
    consistency:
      result: PASS | WARN | FAIL
      explanation: ""
      items:
        - subject: ""
          result: PASS | WARN | FAIL
          explanation: ""
      failure:
        target_agent: clarification | research | global_constraints | design | prototype | ui_inventory | prd | orchestrator
        repair_instructions: ""
    boundary_scenarios:
      result: PASS | WARN | FAIL
      explanation: ""
      items:
        - subject: ""
          result: PASS | WARN | FAIL
          explanation: ""
      failure:
        target_agent: clarification | research | global_constraints | design | prototype | ui_inventory | prd | orchestrator
        repair_instructions: ""
    spec_compliance:
      result: PASS | WARN | FAIL
      explanation: ""
      items:
        - subject: ""
          result: PASS | WARN | FAIL
          explanation: ""
      failure:
        target_agent: clarification | research | global_constraints | design | prototype | ui_inventory | prd | orchestrator
        repair_instructions: ""
  open_issues:
    - source: reflection
      severity: WARN | OPEN | INFO
      item: ""
      explanation: ""
      preserve_for_prd: true
  repair_queue:
    - target_agent: clarification | research | global_constraints | design | prototype | ui_inventory | prd | orchestrator
      target_mode: ""
      instruction: ""
  handoff_notes: ""
```

## Rules

- Any `FAIL` sets `status = blocked` and `ready_for_prd = false`.
- Every `FAIL` must populate a per-check `failure` and a matching
  `repair_queue` item.
- WARN-only findings become `open_issues`.
- Preserve unresolved `ui_inventory.open_items`, `open_questions`, and
  unsupported research claims as WARN or OPEN unless they are severe enough to
  fail the PRD.
- If visual grounding is `not_required`, do not fail only because UI Inventory
  is absent.
- If a final PRD would need invented dictionary rows, scenarios, rules, or
  acceptance criteria, fail with target `design` and `target_mode =
  module_detail`.

## Handoff

Hand off to the orchestrator. Final assembly is routed only by the orchestrator.
