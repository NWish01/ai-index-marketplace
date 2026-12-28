# Workflow Recipe Format

Recipes are reusable production defaults, not fixed model IDs or hidden spending permissions. Resolve current model names and capabilities through MCP on every run. A recipe must never authorize paid generation by itself.

## Recipe record

```yaml
recipe_id: "dialogue-scene-standard"
version: 1
purpose: "Coverage plan for a dialogue scene with stable spatial continuity"
inputs:
  required: [script_or_breakdown, project, target_canvas, video_model]
  optional: [approved_character_assets, approved_location_asset, aspect_ratio]
stages:
  - id: breakdown
    output: [scene_ids, shot_ids, duration_estimates, dialogue_attribution]
    review: required
  - id: visual_bible
    output: [character_anchors, location_anchors, axis_and_blocking]
    review: required_if_ambiguous
  - id: assets
    output: [canonical_asset_versions, project_variable_ids]
    review: required
  - id: shots
    output: [shot_prompts, bound_reference_ids, batch_quotes]
    review: required_before_paid_video
  - id: delivery
    output: [task_ids, result_versions, canvas_nodes, links, actual_costs]
    review: required
model_capabilities_required:
  image: []
  video: [references-if-specified, requested-resolution, requested-duration]
retry_policy:
  initial_generation_count: 1
  maximum_count_source: user_instruction_or_project_contract
  automatic_retry: false
failure_policy:
  uncertain_submit: reconcile_original_idempotency_key
  quote_or_plan_changed: stop_and_reconfirm
  failed_task: record_and_pause
```

## Starter recipe families

- `script-to-assets`: prioritize reusable characters, locations and props; publish approved canonical versions as project variables.
- `dialogue-scene-standard`: establish a master shot, lock axis and blocking, plan paired coverage, review continuity before video.
- `action-scene-continuity`: define start/end state, path, contact point, result and any intentional axis crossing per shot.
- `commercial-product`: lock product identity, logo/text rules, campaign style and required aspect/channel variants before batch generation.

These are recipe outlines, not prescriptive shot counts. The script and user-approved project baseline determine actual cuts and durations. Avoid building a community marketplace until these recipes can be prepared, quoted, executed, resumed and reviewed reliably as local plugin assets.
