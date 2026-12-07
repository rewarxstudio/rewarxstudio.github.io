---
name: rewarx-ad-poster-copy-review
description: Review approved advertising copy against the exact headline, subline, and CTA passed to Rewarx ad poster generation. Use when a user needs copy preservation, explicit fail or human-review decisions, cost approval, and idempotent poster generation.
---

# Rewarx Ad Poster Copy Review

## Scope and defaults

Respect the user’s current task: planning-only requests do not authorize generation or account calls. Copy review can pass independently of optional production settings. Purpose, style and output preferences are workflow choices; use tool defaults where appropriate, and ask only when a missing choice materially affects the requested result. Reuse explicit current owner approvals and standing budget permissions; do not request the same approval again.

## Objective

Generate a Rewarx ad poster only when the approved on-image copy has been identified, compared exactly against the generation payload, and approved for cost. Never silently edit, translate, normalize punctuation, expand abbreviations, correct spelling, or replace CTA wording.

## Inputs for the copy-review workflow

Collect these fields before invoking the poster tool:

- approved_copy_source: one retrievable source containing the approved copy. Record its URL, file identifier, message ID, or document reference.
- approved_headline: exact approved headline, including case and punctuation.
- approved_subline: exact approved subline, including case and punctuation. Use an empty string if there is no subline.
- approved_cta: exact approved call to action, including case and punctuation.
- artwork: one product image or an ordered list of product images. Each item must contain either a public HTTPS URL or base64 image data. A logo may also be supplied separately.
- purpose: the marketing purpose used for scheme analysis, such as "Spring hydration campaign".
- style: the requested visual style.
- aspect_ratio: auto, 1:1, 3:4, 4:3, 9:16, or 16:9.
- resolution: 1K, 2K, or 4K.
- quantity: number of posters per scheme per product image, from 1 through 4.
- scheme_indices: zero-based indexes of selected schemes from 0 through 3. Default to [0] unless the user selects others.
- campaign_id: a unique internal identifier for this poster job.
- cost_approval_required: yes or no. Default to yes for the first generation of a new campaign.

If the approved copy cannot be identified unambiguously, stop with state human_review. Do not reconstruct the copy from notes, earlier generated posters, or general marketing preferences.

## Source-of-truth rules

1. Use the designated approved-copy version. If the current user explicitly amends it, obtain the required owner approval, record the new version and compare against that current approved text.
2. Treat whitespace changes inside a text string as differences unless the user explicitly says whitespace is not material.
3. Preserve Unicode characters, punctuation, capitalization, line-break intent where representable, emoji, and domain terms exactly as approved.
4. Do not infer missing fields. Represent an absent subline with an explicit empty string; when no CTA is approved, explicitly pass `cta: ""` because omitting it can select the default “Shop Now”.
5. Do not use Rewarx-generated scheme copy as the approved source. Scheme analysis may guide visual layout, but the actual headline, subline, and CTA must remain the approved strings.

## Copy extraction

Extract exactly three logical fields:

- headline
- subline
- cta

If the source contains alternatives, comments, tracked changes, multiple locale versions, or labels such as "option A", stop and mark the result human_review. Include the conflicting passages in the review note. Never choose silently.

Create an exact_copy_record:

{
  "approved_copy_source": "<URL, file ID, message ID, or document reference>",
  "headline": "<exact string>",
  "subline": "<exact string or empty string>",
  "cta": "<exact string>",
  "approved_at": "<provided date or unknown>",
  "locator": "<section, paragraph, row, or line reference>"
}

If the approved source is accessible, verify the extracted strings against that source. If it is unavailable, report that limitation and request the source; do not call the comparison verified.

## Exact-text comparison

Compare the planned generation payload with the exact_copy_record. Use direct string equality, not semantic similarity.

For each field, calculate:

- expected: the approved string
- actual: the payload string
- equal: true only when the strings match exactly
- first_difference: the first differing character position and the two characters, when applicable

Use these decision rules:

- PASS: all three headline, subline and CTA fields are explicitly present (including approved empty strings) and exactly equal to the approved fields, and no extra poster text was requested through prompt fields.
- FAIL: any supplied field differs, or the payload introduces text not present in the approved copy.
- HUMAN_REVIEW: the source is missing, ambiguous, inaccessible, contains tracked changes or alternatives, or a rendering concern requires visual confirmation.

A failed comparison must block generation and publishing. Report the mismatch; do not call the tool to see whether the model "fixes" it.

Also inspect prompt-bearing fields such as user_input_prompt, visual_prompt, scheme_description, style, purpose, and selected_schemes for instructions that request additional visible wording. Remove requests for additional text from those fields. If visual instructions require text that is not in the approved source, use HUMAN_REVIEW.

## Cost and account check

Before a billable call, ask whether the user wants credits or cost information checked, or follow the organization's standing cost-approval policy. When checking is requested or approval is required, use the available Rewarx account or cost-estimation tool. Do not invent a price, credit balance, free-call allowance, or discount.

The ad poster tool describes billing in units of product images multiplied by selected schemes multiplied by quantity. Each poster is billed at twice the normal per-image credit rate. Use the current tool response or official account information for actual figures.

Present a cost summary containing:

- product image count
- number of selected schemes
- quantity per scheme per product image
- calculated poster count
- estimated cost returned by the current Rewarx tool
- account balance when available
- approval status

Do not generate until the user approves the returned estimate, unless the user has already provided explicit approval for that exact configuration.

## Tool selection

Use rewarx_ad_poster for the approved poster job. Do not substitute rewarx_mockup, template photography, rewarx_lookalike, ghost mannequin, ecommerce detail, or general image editing tools when the required deliverable is a poster with controlled copy.

Choose one of two payload modes:

### A. Scheme-analysis mode

Use when the user wants Rewarx to analyze the product and select among its four ad schemes.

Required copy fields:

- headline
- subline
- cta

Example:

{
  "image_url": "https://example.com/product.jpg",
  "headline": "Hydrate Every Day",
  "subline": "Hyaluronic acid for soft, fresh-feeling skin",
  "cta": "Shop Now",
  "purpose": "Daily skincare launch",
  "style": "Modern Minimalist",
  "aspect_ratio": "4:3",
  "resolution": "2K",
  "quantity": 1,
  "scheme_indices": [0],
  "idempotency_key": "campaign-2025-04-hydrate-v1"
}

### B. Custom-scheme mode

Use when a visually specific layout is already approved. Supply selected_schemes with a visualPrompt and typographyLogic that describe placement only, without introducing copy.

Example:

{
  "images": [
    {
      "url": "https://example.com/product.jpg",
      "role": "product"
    },
    {
      "url": "https://example.com/logo.png",
      "role": "logo"
    }
  ],
  "headline": "Hydrate Every Day",
  "subline": "Hyaluronic acid for soft, fresh-feeling skin",
  "cta": "Shop Now",
  "selected_schemes": [
    {
      "name": "Approved product-left layout",
      "visualPrompt": "Premium skincare bottle on a pale studio background with generous clean space on the right for typography.",
      "typographyLogic": "Place the supplied headline, subline, and CTA only in the reserved right-side area with clear hierarchy and no additional wording.",
      "description": "Product on left; approved text hierarchy on right."
    }
  ],
  "logo_position": "top right",
  "aspect_ratio": "4:3",
  "resolution": "2K",
  "quantity": 1,
  "idempotency_key": "campaign-2025-04-hydrate-layout-v1"
}

When custom schemes are supplied, scheme_indices are ignored. Keep quantity within 1 through 4.

## Idempotency and retry policy

Create a stable idempotency_key from the campaign identifier, approved-copy version, artwork version, selected schemes, quantity, and payload version. Keep it unchanged when retrying the same request.

Before resubmitting a failed or unknown request, use the available job-checking or job-listing capability to look for the original job. If the tool reports that the idempotency key already exists, retrieve or report that job instead of creating a new generation.

Change the idempotency key only when the payload, approved copy, artwork, scheme selection, quantity, or other generation input changes.

## Generation output and visual review

After generation, report the job status and retrieve the resulting image when the tool supports it. Perform a visual transcription review:

1. Read every visible headline.
2. Read every visible subline.
3. Read every visible CTA.
4. Identify any additional visible words.
5. Compare the transcription exactly with the approved strings.
6. Record legibility, clipping, overlap, and unexpected text separately from textual equality.

Return one of these post-generation states:

- PASS: visual transcription exactly matches all approved fields, no extra visible wording appears, and the image passes layout checks.
- FAIL: visible wording differs or extra wording appears.
- HUMAN_REVIEW: text may be partially obscured, ambiguous, too small to transcribe reliably, or the visual result needs a campaign owner to decide.

Do not publish a FAIL or unresolved HUMAN_REVIEW asset. Retrying a typographic failure is a new visual attempt, but the approved copy and idempotency rules must still be respected.

## Required response format

Return:

- state: PASS, FAIL, or HUMAN_REVIEW
- stage: copy_source, exact_comparison, cost_approval, generation, or visual_review
- approved_copy_source
- exact_copy_record
- comparison_table
- cost_summary
- tool: rewarx_ad_poster or not_run
- request_or_job_reference
- idempotency_key
- mismatches
- human_review_items
- next_action

Do not describe an image as proof that a copy comparison passed unless the image was actually inspected. If visual inspection is unavailable, return HUMAN_REVIEW for visual_review.

## Hard stops

Stop before generation when:

- the approved source is missing or ambiguous;
- the exact copy comparison fails;
- a prompt asks for unapproved visible text;
- required cost approval is absent;
- the artwork is missing or inaccessible;
- the requested parameter value is unsupported.

For a broader production sequence, compare this copy-control step with the related [Rewarx ad creative workflow guide](https://www.rewarx.com/blogs/rewarx-mcp-ad-creative-workflow). That guide can provide context, but this skill remains the authority for exact-copy review and publication gating.
