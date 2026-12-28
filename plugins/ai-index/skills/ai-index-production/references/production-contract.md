# Project Production Contract

This contract is the handoff format shared by script breakdown, asset planning, spatial direction and MCP execution. Keep it in the project's review documents (Markdown or JSON). It does not replace the saved MCP workflow; MCP remains authoritative for task status, quotes, task IDs and canvas writes.

## Identity and versioning

- Project, board, asset, scene and shot IDs are stable identifiers. Names are for display and may change.
- Use a new `contract_version` when changing the schema and a new `revision` when intentionally changing creative decisions.
- Never reuse an asset or shot ID for a different creative object. A regenerated image is a new `asset_version`, not a new asset identity.
- Record the exact model display name and resolved model ID in the execution record, not as a permanent preset assumption.
- Never record credentials, access tokens or private API keys here.

## Project visual bible

```yaml
contract_version: ai-index-production-contract.v1
project:
  name: "Project name"
  revision: 1
  language: zh-CN
  format: short-drama
  target_runtime_seconds: null
  aspect_ratio: "9:16"
  image_model_preference: []
  video_model_preference: ""
visual_bible:
  style_id: "STYLE-01"
  style_lock: "Stable palette, texture, lighting and image language"
  global_negative_constraints: []
  characters:
    - id: "CHAR-001"
      name: "Character name"
      identity_anchors: []
      wardrobe_anchors: []
      props_anchors: []
      allowed_state_variables: []
      prohibited_drift: []
  locations:
    - id: "LOC-001"
      name: "Location name"
      layout_anchors: []
      lighting_states: []
      camera_axis_rule: ""
  props:
    - id: "PROP-001"
      name: "Prop name"
      appearance_anchors: []
      state_variants: []
```

Only include fields relevant to the current production. Do not invent facts to fill empty fields. Keep script facts, approved creative choices and unresolved assumptions distinct.

## Asset and shot records

Every record should carry stable IDs and explicit dependencies.

```yaml
assets:
  - id: "E01-CHAR-001"
    entity_id: "CHAR-001"
    type: image
    purpose: canonical-character-reference
    prompt_version: 1
    anchors: ["face", "hair", "wardrobe"]
    variables: []
    dependencies: []
    project_variable_name: "CHAR_001_BASE"
    versions: []
shots:
  - id: "E01-S01-SEG01-SH01"
    scene_id: "E01-S01"
    sequence: 1
    duration_seconds: 4
    prompt_version: 1
    asset_ids: ["E01-CHAR-001"]
    continuity_in: []
    continuity_out: []
    generation_count: 1
    max_generation_count: 2
    review_status: pending
```

`generation_count` is the number actually planned for this run. `max_generation_count` is a ceiling only. Do not schedule the ceiling automatically. Each paid attempt, including a failed task, consumes one attempt from the maximum.

## Execution ledger

Maintain a compact ledger linked by IDs. For each actual run, record:

| Field | Source of truth |
| --- | --- |
| `production_workflow_id`, `plan_hash` | MCP saved workflow |
| asset/shot ID, prompt revision | approved production contract |
| resolved model ID and parameters | MCP prepared job |
| quote and confirmation timestamp | current MCP batch preview/confirmation |
| task ID, idempotency key, terminal status, actual cost | MCP/site task and billing response |
| result media ID and selected version | MCP task result and human review |
| project variable ID, source/target canvas IDs, node IDs and link status | MCP canvas readback |
| review decision and feedback category | human review record |

Do not treat a generated URL as durable media identity. Store the site task/media/node IDs and verify the node after writeback. If the document conflicts with MCP state, preserve both observations and reconcile; never overwrite the MCP record by assumption.

## Pre-generation gates

Before the first paid task, check:

1. All referenced IDs resolve and the account can access the selected project, boards and media.
2. Asset and shot prompts include the relevant stable anchors and only the intended state changes.
3. Shot duration, aspect ratio, model capabilities and reference roles pass the live model contract.
4. Planned task count is explicit; no retries or maximum attempts are silently added.
5. Current batch quote and frozen plan hash are shown and explicitly confirmed.
6. The expected output board and intended write location have been verified.

Pause on ambiguity, missing model contract, stale quote, changed plan hash or a failed scope check.
