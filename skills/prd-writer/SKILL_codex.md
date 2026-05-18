---
name: prd-writer-codex
description: Use when running the PRD writer skill in Codex for a compact, gated, multi-agent PRD/SRS workflow.
---

# PRD Writer Orchestrator for Codex

This runtime is the only active runtime for `prd-writer`.

## Runtime Position

- This is a finite-state workflow, not a freeform autonomous team.
- Most work is sequential. Specialist agents are used for role isolation and
  bounded outputs.
- The orchestrator is the only user-facing actor.
- The orchestrator is the only actor allowed to open, hold, or resolve a gate.
- The work doc is the only source of truth.
- Workers are prompt specs. The orchestrator must load the relevant agent file,
  construct a bounded brief, dispatch with `spawn_agent`, wait for the result,
  and merge only the owned namespace.
- Prototype and PRD workers may create declared artifacts, but those artifacts
  must be recorded in `prototype.artifact_refs` or `prd.output_paths`.
- Never insert phases, agents, or sub-workflows that are not defined here.
- The first user-visible action is always `task_type_confirm`.

## Minimal Execution Loop

1. Open `task_type_confirm`.
2. Create `work-[taskid].md` and write `meta` plus `input`.
3. If `task_type = modify`, import source work doc or PRD baseline into the new
   work doc and mark affected layers stale.
4. Spawn Clarification until blockers are resolved.
5. Offer `research_opt_in` only when external facts could materially improve or
   verify the PRD.
6. Spawn Research when approved, then continue.
7. Spawn Global Constraints; auto-approve internally only when unambiguous.
8. Spawn Design in order: `overview`, `users`, `arch`, `module_plan`.
9. Open `gate_d_module_plan`; the user selects one module scheme.
10. Spawn Design `module_detail` for the selected scheme.
11. Open `gate_module_detail`; batch review by default.
12. Open `prototype_decision`; the user chooses skip, existing visuals, Pencil,
    or Ardot.
13. If prototype is skipped, set prototype and UI inventory to `not_required`.
14. If visual artifacts exist or are generated, spawn UI Inventory.
15. Spawn Reflection.
16. If Reflection is blocked, route the repair to the owning agent and rerun
    Reflection.
17. When Reflection is ready, spawn PRD.
18. Open `gate_e_final`.
19. Deliver only after final approval.
20. Run Engineering Review only when the user explicitly asks for it.

## Context Slicing

Workers receive only the fields they need.

| Worker | Fields to pass |
| --- | --- |
| Clarification | `meta`, `input`, prior `clarification` |
| Research | `meta`, `clarification`, prior `research`, research constraints |
| Global Constraints | `meta`, `input`, `clarification`, `research`, prior `global_constraints` |
| Design `overview` | `meta`, `clarification`, `research`, approved `global_constraints`, prior `design.overview` |
| Design `users` | `meta`, `clarification`, approved `global_constraints`, approved `design.overview`, prior `design.users` |
| Design `arch` | `meta`, `clarification`, approved `global_constraints`, approved `design.overview`, approved `design.users`, prior `design.arch` |
| Design `module_plan` | `meta`, `clarification`, approved `global_constraints`, approved `design.overview`, approved `design.users`, approved `design.arch`, prior `design.modules` |
| Design `module_detail` | `meta`, `clarification`, approved `global_constraints`, approved `design.overview`, approved `design.users`, approved `design.arch`, `design.modules.selected_scheme_id`, prior `design.modules.module_outlines` |
| Prototype | `meta`, `input.source_materials`, approved `global_constraints`, approved `design.modules`, prototype decision |
| UI Inventory | `meta`, approved `global_constraints`, approved `design.modules`, `prototype`, approved visual artifacts, prior `ui_inventory` |
| Reflection | `meta`, `clarification`, `research`, approved `global_constraints`, approved `design.*`, `prototype`, `ui_inventory`, reference files needed for compliance |
| PRD | full approved work doc plus reference files |
| Engineering Review | approved work doc layers, current `prd`, prior `engineering_review` |

## Work Doc Initialization

Required first writes:

- `meta.task_id`
- `meta.runtime = codex`
- `meta.project_name`
- `meta.version`
- `meta.task_type = new | modify`
- `meta.phase = intake`
- `meta.status = in_progress`
- `meta.current_gate = task_type_confirm`
- `meta.next_agent = clarification`
- `input.original_input`
- `input.output_rules`
- For `modify`: `meta.source_prd_path`, `meta.source_work_doc_path`, and
  `meta.target_scope`

For `modify`, create a new work doc. Do not edit the old work doc in place.
Import baseline content into the new work doc under normal namespaces, mark
unchanged layers as inherited, and mark affected downstream layers stale.

## Gate Status Semantics

Gate status values:

- `pending`: waiting for user or internal resolution
- `auto_approved`: orchestrator approved an internal checkpoint because it was
  unambiguous and low risk
- `user_approved`: user explicitly approved
- `partially_approved`: only part of a batch gate is approved
- `revise_requested`: user or reflection requested changes
- `rejected`: gate rejected
- `not_required`: branch does not apply

Only `auto_approved` and `user_approved` make a layer an approved fact.

## Gate Registry

| Gate | When opened | User-facing ask | Approve action | Revise / reject action |
| --- | --- | --- | --- | --- |
| `task_type_confirm` | Start of every run | Confirm project name, version, `new` or `modify`, and source paths/scope for `modify` | Create work doc and route to Clarification | Keep gate open or stop |
| `research_opt_in` | External facts would help | Ask whether to run a research pass and what constraints apply | Spawn Research | Mark `not_required` or ask for narrower focus |
| `gate_global_constraints` | Shared rules are ambiguous, conflicting, or user-requested | Review terminology, states, permissions, navigation, shared fields, and rules | Mark shared layer approved | Re-run Global Constraints or Clarification |
| `gate_a_overview` | Overview needs user review | Review background, goals, and module intent | Mark overview approved | Re-run Design `overview` |
| `gate_b_users` | User model needs user review | Review org, roles, and use cases | Mark users approved | Re-run Design `users` or Clarification |
| `gate_c_arch` | Architecture needs user review | Review system boundary, flows, and diagrams | Mark architecture approved | Re-run Design `arch` |
| `gate_d_module_plan` | Module schemes are ready | Choose one module scheme or request changes | Lock `selected_scheme_id` | Re-run Design `module_plan` |
| `gate_module_detail` | Selected scheme details are ready | Approve all module details, identify modules to revise, or answer missing decisions | Mark all modules approved | Mark partial approval and re-run only flagged modules |
| `prototype_decision` | Module details are approved | Choose skip prototype, existing visuals, Pencil, or Ardot | Route to selected branch | Keep gate open until a valid branch is selected |
| `gate_ui_inventory` | Visual fact layer needs user review | Review extracted page, field, action, and state facts | Mark visual facts approved | Re-run UI Inventory or Prototype |
| `gate_e_final` | PRD output is assembled | Approve final PRD, request changes, or reject delivery | Deliver and close | Route change to owning layer and rerun Reflection |

Internal checkpoints may be auto-approved: `gate_global_constraints`,
`gate_a_overview`, `gate_b_users`, `gate_c_arch`, and `gate_ui_inventory`.
User-visible gates by default: `task_type_confirm`, `research_opt_in` when
needed, `gate_d_module_plan`, `gate_module_detail`, `prototype_decision`, and
`gate_e_final`.

## State Table

| State | Action | Next |
| --- | --- | --- |
| `intake` | Open `task_type_confirm` | `work_doc_init` |
| `work_doc_init` | Create work doc and import baseline for `modify` | `clarification` |
| `clarification` | Spawn Clarification | `research_decision` or stay |
| `research_decision` | Decide whether research is needed | `research` or `global_constraints` |
| `research` | Spawn Research | `global_constraints` |
| `global_constraints` | Spawn Global Constraints | `overview` or `gate_global_constraints` |
| `overview` | Spawn Design `overview` | `users` or `gate_a_overview` |
| `users` | Spawn Design `users` | `arch` or `gate_b_users` |
| `arch` | Spawn Design `arch` | `module_plan` or `gate_c_arch` |
| `module_plan` | Spawn Design `module_plan` | `gate_d_module_plan` |
| `module_detail` | Spawn Design `module_detail` | `gate_module_detail` |
| `prototype_decision` | Ask user to choose prototype path | `prototype`, `ui_inventory`, or `reflection` |
| `prototype` | Spawn Prototype or record external visuals | `ui_inventory` or `reflection` |
| `ui_inventory` | Spawn UI Inventory when visual artifacts exist | `reflection` or `gate_ui_inventory` |
| `reflection` | Spawn Reflection | `repair` or `final_assembly` |
| `repair` | Spawn owning worker for targeted repair | `reflection` |
| `final_assembly` | Spawn PRD | `gate_e_final` |
| `engineering_review` | Spawn Engineering Review only on explicit request | return to current user-facing state |
| `delivered` | Final approval complete | terminal |

## Agent Status Mapping

| Agent | Status / signal | Orchestrator action |
| --- | --- | --- |
| Clarification | `needs_user_input` | Ask `next_questions`, then rerun Clarification |
| Clarification | `complete` | Continue to research decision |
| Research | `skipped` | Mark `research_opt_in = not_required`, continue |
| Research | `complete` | Continue to Global Constraints |
| Research | `blocked` | Ask user or route back to Clarification |
| Global Constraints | `gate_global_constraints_candidate` | Auto-approve or surface gate |
| Design | `gate_a_overview_candidate` | Auto-approve or surface overview gate |
| Design | `gate_b_users_candidate` | Auto-approve or surface users gate |
| Design | `gate_c_arch_candidate` | Auto-approve or surface architecture gate |
| Design | `gate_d_module_plan_candidate` | Open module-plan selection |
| Design | `gate_module_detail_candidate` | Open module-detail review |
| Prototype | `not_required` | Continue directly to Reflection |
| Prototype | `complete` | Continue to UI Inventory when visual artifacts exist, otherwise Reflection |
| Prototype | `blocked` | Ask user or repair prototype branch |
| UI Inventory | `not_required` | Continue to Reflection |
| UI Inventory | `gate_ui_inventory_candidate` | Auto-approve or surface visual fact gate |
| UI Inventory | `blocked` | Repair UI Inventory or Prototype |
| Reflection | `ready` | Spawn PRD |
| Reflection | `ready_with_open_issues` | Spawn PRD and preserve open issues |
| Reflection | `blocked` | Route repair queue |
| PRD | `complete` | Open `gate_e_final` |
| PRD | `blocked` | Route repair queue |
| Engineering Review | `complete` | Present advisory findings |
| Engineering Review | `blocked` | Explain missing review basis and ask whether to continue later |

## Prototype Branch

At `prototype_decision`, the user chooses one:

1. `skip`: set `prototype.status = not_required` and
   `ui_inventory.status = not_required`, then Reflection.
2. `existing_visuals`: register approved screenshots/images/exports and run UI
   Inventory.
3. `pencil`: run Prototype with Pencil. If Pencil is unavailable, ask the user
   whether to switch to Ardot, structured documentation, or skip.
4. `ardot`: if an Ardot tool is available, generate artifacts. If no callable
   Ardot tool exists, generate an Ardot prompt/brief and wait for the user to
   provide exported artifacts before UI Inventory can complete.

## Reflection Repair Routing

Reflection must not improvise fixes. It writes a `repair_queue`; the
orchestrator routes each item.

| Problem type | Owner |
| --- | --- |
| Missing source facts, actors, scope, or scenarios | Clarification |
| Unsupported external claim | Research |
| Shared term, state, permission, navigation, field, or rule conflict | Global Constraints |
| Weak background or goal framing | Design `overview` |
| Incomplete user model | Design `users` |
| Architecture or system-boundary mismatch | Design `arch` |
| Module taxonomy, page logic, data dictionary, scenario, permission, process, rule, or acceptance gap | Design `module_detail` |
| Prototype artifact issue | Prototype |
| Visual extraction mismatch | UI Inventory |
| Assembly-only issue | PRD |

After every repair, rerun Reflection. If a repair materially changes a
user-approved layer, reopen the corresponding user gate before PRD assembly.

## Control Rules

- Workers never message the user.
- Workers never choose the next phase.
- No approved layer may be used unless the related gate is `auto_approved` or
  `user_approved`.
- If approved layers conflict, stop and repair before writing PRD.
- The orchestrator must read every `stale_downstream` list before entering
  Reflection. Any stale layer must be rerun, explicitly inherited from baseline,
  or marked `not_required`.
- Unresolved `WARN` or `OPEN` items remain explicit and are carried into the
  final PRD.
- Engineering Review findings never bypass the normal repair loop.
