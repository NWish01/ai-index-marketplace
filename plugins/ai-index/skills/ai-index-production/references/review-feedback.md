# Production Review Feedback

Use this structure when a person reviews generated assets or shots. The purpose is to turn vague reactions into a scoped revision without silently changing unrelated creative decisions.

## Feedback record

```yaml
review_id: "REV-E01-S01-SEG01-SH01-01"
target_id: "E01-S01-SEG01-SH01"
target_version: 1
decision: revise
categories:
  - character_identity
severity: major
observations:
  - "The face differs from the approved character reference."
keep:
  - "Camera angle and scene blocking"
change:
  - "Restore the approved face and hair anchors."
evidence:
  task_id: ""
  result_index: 0
  timecode: null
requested_revision_scope: one-shot
approval: pending
```

Allowed `decision`: `approve`, `revise`, `reject`, `hold`. Categories:

- `character_identity`
- `wardrobe_or_prop_state`
- `location_or_layout`
- `axis_or_screen_direction`
- `blocking_or_action`
- `camera_or_framing`
- `style_or_lighting`
- `timing_or_pacing`
- `model_execution_or_artifact`
- `technical_parameter`
- `other`

## Revision rules

- Preserve the approved version and record each new result as another version.
- Default to one revision task for the named asset or shot. Do not expand to neighboring shots unless the reviewer asks.
- Modify only the requested categories; preserve all `keep` items and stable visual-bible anchors.
- Distinguish a creative change from a failed/invalid model output. For uncertain task submission, reconcile the original idempotency key; never create a replacement task just because the response timed out.
- Revalidate references and model capability, then quote the exact revision before submission.
- A revision is not approved until a human reviews the new result. Do not automatically chain revisions.
- If the desired change contradicts a locked anchor, surface the conflict and request a project-bible decision before generation.

## Review summary

For each review batch, report approved, revise, rejected and held counts; list affected IDs and versions; state whether the feedback changes shared anchors or only one shot; and identify which revisions still need a fresh quote and explicit execution approval.
