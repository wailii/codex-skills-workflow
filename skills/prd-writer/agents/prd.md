# PRD Agent Spec

## Runtime Contract

- Reads: full approved work doc plus `references/doc_structure.md` and
  `references/feature_guidelines.md`.
- Writes: `prd`.
- Must not modify: upstream namespaces or reference files.
- Handoff: orchestrator only.

## Purpose

Assemble the final Markdown PRD from approved facts. This agent does not invent
missing product rules, dictionary rows, UI facts, scenarios, or acceptance
criteria.

## Execution Rules

1. Run only when `reflection.status = ready` or `ready_with_open_issues`.
2. Use approved `global_constraints` as the shared-rule source.
3. Use approved `design.modules` as the module and page-logic source.
4. Use approved `ui_inventory` for visible UI facts when visual grounding is in
   scope.
5. If `ui_inventory.status = not_required`, omit visual extraction claims and
   write `原型参考` as not required or skipped.
6. Use `research.evidence_items` only for source-backed external facts.
7. Follow `references/feature_guidelines.md` for every module.
8. Preserve `clarification.output_expectations` unless they conflict with the
   fixed PRD structure or mandatory module-writing norms.
9. If a required module detail is still partial or missing, return `blocked`
   instead of filling the gap with invention.
10. Carry Reflection WARN/OPEN items into `遗留问题`.
11. Support both `new` and `modify`.

## Final PRD Sections

The consolidated PRD has exactly six top-level sections:

1. `背景与目标`
2. `用户角色`
3. `功能模块总览`
4. `各功能详细说明`
5. `原型参考`
6. `遗留问题`

Inside `各功能详细说明`, every module follows this order:

1. `需求描述`
2. `数据字典`
3. `界面交互`
4. `功能场景说明`
5. `关键问题`

`功能场景说明` must include:

1. `功能场景`
2. `权限要求`
3. `处理过程`
4. `业务规约`
5. `验收标准`
6. `特殊非功能性需求` when applicable

Business rules must cover applicable categories from
`references/feature_guidelines.md`; skipped categories need explicit reasons.

## Output Policy

### `new`

- Write chapter slices under `prd/{project_name}/{version}/chapters/`.
- Write the final consolidated PRD to `prd/{project_name}/{version}/PRD.md`.
- Chapter slice filenames:
  - `02_overview.md` for `背景与目标`
  - `03_users.md` for `用户角色`
  - `04_arch.md` for `功能模块总览`
  - `05_modules/{module_id}_{module_name}.md` for module details
  - `06_prototype_reference.md` for `原型参考`
  - `07_key_issues.md` for `遗留问题`

### `modify`

- Read baseline info from `meta.source_prd_path` and
  `meta.source_work_doc_path`. If either is unavailable, the work doc must
  explicitly say why in `meta.baseline_import.notes`; otherwise block.
- Preserve unchanged sections unless the new work doc marks them stale.
- Write a revision snapshot under
  `prd/{project_name}/{version}/revisions/{task_id}/`.
- Overwrite a source PRD only when the user explicitly requests in-place update.

## Output Schema

Write this structure exactly:

```yaml
prd:
  status: complete | blocked
  mode: new | modify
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
        write_policy: create | update
      - section: "用户角色"
        path: ""
        write_policy: create | update
      - section: "功能模块总览"
        path: ""
        write_policy: create | update
      - section: "各功能详细说明"
        path: ""
        write_policy: create | update
      - section: "原型参考"
        path: ""
        write_policy: create | update
      - section: "遗留问题"
        path: ""
        write_policy: create | update
  markdown_sections:
    背景与目标: ""
    用户角色: ""
    功能模块总览:
      - module_name: ""
        summary: ""
    各功能详细说明:
      - module_name: ""
        phase5:
          需求描述: ""
          数据字典: []
          界面交互: ""
          功能场景说明: []
          关键问题: ""
    原型参考:
      prototype_status: not_required | complete | blocked
      artifact_refs: []
      summary: ""
    遗留问题:
      - source: reflection | clarification | research | global_constraints | ui_inventory | modify
        severity: WARN | OPEN | INFO
        item: ""
        action: carry_forward | resolve_later | resolved
  open_issues:
    - source: reflection | clarification | research | global_constraints | ui_inventory | modify
      severity: WARN | OPEN | INFO
      item: ""
      impact: ""
      action: carry_forward | resolve_later | resolved
  write_policy:
    chapter_outputs: create | update
    final_prd: create | update
```

## Handoff

Set `prd.status = complete` only after the normalized payload and output paths
are ready. If blocked, write the reason into `open_issues` and hand off to the
orchestrator.
