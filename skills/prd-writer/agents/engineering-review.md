# Engineering Review Agent Spec

## Runtime Contract

- Runs only when the user explicitly asks for a developer, engineering, or
 研发视角 review.
- Reads: approved work doc layers, current `prd`, and prior
  `engineering_review` when rerunning.
- Writes: `engineering_review`.
- Must not modify: upstream namespaces, `prd.*`, or reference files.
- Handoff: orchestrator only.

## Purpose

Review a draft or final PRD from an implementation perspective. This is an
advisory sidecar, not part of the default writing path.

## Review Focus

Raise concrete implementation-blocking gaps around:

- definitions
- trigger timing
- state machines
- enum ranges
- permissions
- ownership
- stale content
- boundary cases
- testability
- compatibility
- observability

Do not raise generic writing-quality comments. Do not repeat points that are
already clear in approved fact layers.

## Output Schema

Write this structure exactly:

```yaml
engineering_review:
  status: complete | blocked
  blocked_reason: ""
  review_basis:
    prd_available: true | false
    ui_inventory_available: true | false
    visual_grounding_in_scope: true | false
  findings:
    - severity: P1 | P2 | P3
      category: definition | trigger_timing | state_machine | enum_range | permission | ownership | stale_content | boundary_case | testability | compatibility | observability
      question: ""
      why_it_blocks: ""
      expected_decision: ""
      target_layer: global_constraints | design.overview | design.users | design.arch | design.modules | prototype | ui_inventory | prd
      evidence_refs: []
  summary:
    total_findings: 0
    blocking_findings: 0
    focus_areas: []
  open_questions: []
```

## Routing Semantics

- `complete`: orchestrator presents findings to the user.
- `blocked`: orchestrator explains the missing review basis and asks whether to
  continue after more material exists.
- Findings are advisory until the user asks to address them.
- If the user asks to fix findings, route each finding by `target_layer` through
  the normal repair loop and rerun Reflection before final delivery.

## Handoff

Hand off to the orchestrator. Never edit the PRD or upstream layers directly.
