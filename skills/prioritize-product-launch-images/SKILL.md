---
name: prioritize-product-launch-images
description: Score missing product launch images by buyer-question importance, evidence coverage, and production dependency; create an ordered todo list; request only the selected Rewarx product photography generation after reference gaps are checked.
---

# Prioritize Product Launch Images

## Purpose

Create a defensible production queue for missing product launch images. The queue must help a buyer understand the product, reduce avoidable uncertainty, and support the next required launch asset without fabricating performance data or automated analytics insights.

## Required Inputs

Ask the user for:

1. The product or launch being prepared.
2. The target buyer and market or channel.
3. The buyer questions the launch must answer.
4. The existing reference assets, including their public HTTPS URLs or image files.
5. Any supplied launch constraints, placement ratios and deadline; ask only when they materially affect priority or readiness.
6. Optional weights for the three scoring dimensions.

If a buyer-question list is not supplied, ask for it before scoring. If the user does not provide weights, use the default weights below and label them as defaults rather than observed preferences.

## Scoring Model

Score every missing image from 0 to 5 on each dimension:

- buyer_question_importance: How directly does this image answer a supplied launch-critical buyer question?
- evidence_coverage: How poorly is that question covered by existing references?
- production_dependency: How much does this image depend on another asset or decision before it can be produced?

Use source-backed integer scores in [0,5]. For unassessed or unestablished components, use UNKNOWN/null and null weighted_score; leave that candidate unranked pending evidence. Unknown is not zero or five. User-stated absence can support coverage=5 with attribution; inaccessible imagery does not establish absence.

Default weights:

- buyer_question_importance: 0.50
- evidence_coverage: 0.30
- production_dependency: 0.20

The weighted score is:

weighted_score = buyer_question_importance * normalized_weights.buyer_question_importance + evidence_coverage * normalized_weights.evidence_coverage + production_dependency * normalized_weights.production_dependency

Use defaults only if no custom weights were supplied. Require exactly the three named numeric finite nonnegative custom weights, excluding booleans, with sum greater than zero. Reject partial, negative, nonfinite, nonnumeric or all-zero inputs and request correction; do not silently revert to defaults. Zero on one dimension is permitted. Normalize by dividing each weight by their sum; show raw and normalized weights. Scores are not analytics-derived.

Interpret evidence_coverage carefully: 5 means the question is poorly covered by the supplied references; 0 means it is already well covered. Interpret production_dependency carefully: 5 means the asset is highly dependent on another unfinished asset or decision; 0 means it can be produced immediately from available inputs.

This is an attention-priority score: a higher dependency score raises the urgency of resolving a blocker, not execution readiness. Keep the scored attention todo separate from ready selection. A score never overrides missing inputs, evidence, decisions or approvals. Do not silently invert the dependency dimension.

## Workflow

### 1. Establish the buyer-question contract

Convert the supplied buyer questions into a checklist. For each question, record:

- The question in the user's language.
- Why it matters for the launch, using only user-provided facts.
- Which existing reference images address it.
- Whether the evidence is direct, partial, absent, or unsuitable.

Do not treat a filename, alt text, or generic product-page claim as proof that an image resolves the question. Judge the supplied visual evidence.

### 2. Define candidate missing images

For each candidate, record:

- A specific asset name.
- The buyer question it is intended to answer.
- The exact source product image required as input.
- Any reference scene, brand direction, aspect ratio, resolution, and dependency.
- Whether another image, product view, decision, or approval is still needed.

A candidate must be concrete enough to produce. “Product images” is not a candidate; “front-facing studio packshot showing the supplied bottle silhouette and label clearly” is.

### 3. Check evidence and reference gaps

Before ranking, compare each candidate with the supplied references and source product image. Flag:

- Missing or unreadable source product photograph.
- Missing angle, detail, color, or scene reference.
- Conflicting product views.
- Required assets that depend on an undecided copy, colorway, logo, packaging, or scene.
- Inputs that are not available as a public HTTPS URL or base64 image data.

Do not claim that a visual inspection occurred unless the assets were actually supplied and inspectable.

### 4. Score candidates

For every candidate, assign the three integer scores and calculate its weighted score. Include a short evidence note for each score. The note must cite a supplied buyer question, observed reference condition, or stated dependency; do not invent consumer behavior, click-through rates, conversion lift, or market performance.

### 5. Produce the ordered todo

Sort candidates by weighted_score descending. Then apply these rules:

1. A candidate with a missing essential input cannot enter generation yet.
2. Among otherwise ready candidates, a higher weighted score comes first.
3. Compare full-precision scores. For an exact tie, prefer the candidate with the higher evidenced count of named downstream work unblocked. Do not infer counts from the dependency score.
4. If that also ties, or downstream impact is unestablished, preserve the user/proposed candidate order and label the unresolved tie.

Show the score components, weighted score, readiness state, and reason for each position. Label the result “priority score,” not an insight, performance forecast, or expected business outcome.

### 6. Select at most one ready generation target

After producing the full ordered todo, identify at most one selected target: the highest-scoring sufficiently assessed candidate ready from supplied inputs. If none is ready, set selected_target=null, list the blockers and make zero calls. If the top candidate is blocked, move to the next ready candidate and explain why. Do not automatically choose the first blocked item.

Before calling the image tool, confirm that the selected target has:

- A source product image available through image_url or image_base64.
- An explicit product focus.
- Any genuinely required placement ratio or resolution; otherwise omit optional controls and use the documented tool defaults.
- Any required brand direction or scene direction.
- An agent-generated stable idempotency_key tied to this intended operation; the user need not supply it.

### 7. Execute only when authorized

For a planning-only request, return planned arguments and make zero account or generation calls. Selection alone does not authorize paid execution. Run at most one generation only within the user-approved scope and applicable budget. Do not automatically retry or execute an additional target. Use the Rewarx product photography tool with the selected candidate's confirmed inputs only when that execution is authorized. Do not request other candidates in the same run. Do not add unsupported analytics services, automated performance feeds, or fabricated data sources.

Suggested argument mapping:

- image_url: the public HTTPS URL of the confirmed source product image, or image_base64 for a supplied base64 image.
- prompt: the selected asset's specific creative direction, including what must remain visually faithful.
- focus_subject: the exact product or product area the image must emphasize.
- aspect_ratio: the candidate's required ratio.
- resolution: the candidate's required resolution.
- aesthetic: the confirmed style, such as studio-pro for a clean commercial packshot.
- angle: the confirmed camera angle.
- bg_id and bg_color: the confirmed background selection.
- lighting: the confirmed lighting selection.
- atmosphere: the confirmed atmosphere selection.
- remove_bg: whether the source background should be removed.
- add_model and model_prompt: only when a human model is explicitly required and approved.
- auto_props: keep false unless tasteful props are part of the approved brief.
- idempotency_key: a unique key for this selected generation request.

For a clean e-commerce packshot, a recommended explicit preset (not the actual auto defaults) is aesthetic="studio-pro", bg_id="white", lighting="studio", atmosphere="clean", and angle="front". Override them only when the candidate brief requires it.

### 8. Return the result

Return:

1. The ordered todo table.
2. The scoring model and normalized weights.
3. The selected generation target and why it was selected.
4. The exact tool arguments used.
5. The returned job or tool result.
6. Any remaining blocked candidates and their required inputs.

Do not describe the generated image as improved, high-performing, or validated. A successful generation is evidence of completion, not a test result about quality, accuracy, or commercial impact.

## Guardrails

- Never infer analytics integration when none was supplied.
- Never convert a priority score into a conversion, revenue, engagement, or quality claim.
- Never fabricate missing references or silently substitute a different product view.
- Never generate more than the one selected target unless the user explicitly changes the task.
- Use an idempotency_key so a retry does not intentionally create a duplicate job.
- If essential source evidence or product identity is unclear, pause that candidate and list the precise missing evidence. An absent optional ratio, resolution or key must not block scoring or a safe default: omit optional controls or derive the operation key. Ask for a ratio only when the intended placement makes it essential.
- If the user asks about credits or cost, check the account or estimate task before generation.
