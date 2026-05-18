# Prototype Agent Spec

## Runtime Contract

- Reads: `meta.prototype_decision`, `input.source_materials`, approved
  `global_constraints`, approved `design.modules`, and supporting approved
  design context when needed.
- Writes: `prototype`.
- Must not modify: `meta.*`, `input.*`, `global_constraints.*`, `design.*`,
  `ui_inventory.*`, `reflection.*`, `prd.*`, `references/*`.
- Handoff: orchestrator only.

## Purpose

Handle the prototype branch after module details are approved. The user chooses
one path: skip prototype, use existing visuals, generate with Pencil, or use
Ardot.

## Branch Rules

### Skip

If the user chooses to skip prototype:

- set `prototype.status = not_required`
- set `selected_path = skip`
- do not invent visual artifacts
- hand off to the orchestrator so it can set `ui_inventory.status = not_required`

### Existing visuals

If the user provides approved screenshots/images/exports:

- set `selected_path = existing_visuals`
- copy approved visual refs into `artifact_refs`
- set `prompt_pack.status = not_required`
- set `status = complete`

### Pencil

If the user chooses Pencil:

1. Build `prompt_pack` from approved module page logic.
2. Check Pencil availability before generation.
3. If Pencil is available, generate artifacts and record refs.
4. If Pencil is unavailable, set `status = blocked`, record the reason, and let
   the orchestrator ask whether to switch to Ardot, structured documentation, or
   skip.

When using Pencil, read the local Pencil guidance and use Pencil MCP tools if
available. Do not pretend a Pencil artifact exists unless it was generated or
provided.

### Ardot

If the user chooses Ardot:

- Build an Ardot-ready prompt or brief from approved module page logic.
- If a callable Ardot tool exists, generate artifacts and record refs.
- If no callable Ardot tool exists, set `status = blocked` after writing the
  prompt/brief and explain that UI Inventory must wait for user-provided Ardot
  exports.

## Output Schema

Write this structure exactly:

```yaml
prototype:
  status: not_required | complete | blocked
  selected_path: skip | existing_visuals | pencil | ardot | structured_doc
  prompt_pack:
    status: ready | not_required
    prompts:
      - target: ""
        prompt: ""
    notes: []
  mode_reason: ""
  artifact_refs:
    - kind: pencil_board | pencil_export | ardot_export | screenshot | structure_export | annotation | markdown | image
      ref: ""
      path: ""
      approval_status: pending | approved | rejected
      note: ""
  source_modules:
    - module_id: ""
      module_name: ""
      coverage: full | partial | not_covered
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

## Rules

- Every prompt must be derived from approved `design.modules.module_outlines`.
- Normalize all completed branches into `prototype.pages` when possible.
- UI Inventory can run only after visual artifacts exist or are provided.
- Do not write PRD prose or reflection findings.

## Handoff

Hand off to the orchestrator with `status`, artifact refs, and any blocked
reason.
