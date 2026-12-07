---
name: jewelry-detail-guard
description: Retouch jewelry product photography with Rewarx Image Retouch while preserving metal color, setting construction, stone count, size references, and logos. Use for catalog cleanup, background neutralization, lighting and shadow refinement, and other non-identity-changing presentation edits. Reject requests that invent gem certification, alter protected product details, or imply reviewed physical results.
---

# Jewelry Detail Guard

## Purpose

Use this skill to improve the presentation of a jewelry product image while preserving the supplied product’s protected details. The source image—not the prompt, product category conventions, or assumptions—defines the truth.

This skill uses the Rewarx MCP tool named `rewarx_image_edit`. Do not substitute another retouching tool when this skill is invoked.

## Protected facts

Treat the following as identity-defining facts that must not change:

- `metalcolor`: the visible metal color and its distribution, including mixed-metal areas.
- `setting`: the setting type, construction, geometry, prong or bezel structure, and visible mount details.
- `stonecount`: the number and visible arrangement of stones.
- `size_reference`: scale references, dimensions, measurements, finger or wrist references, and any printed size information.
- `logos`: visible brand marks, engraved text, hallmarks, labels, and logos.

Do not infer missing values. If the source does not establish a protected fact, preserve what is visible and mark the uncertainty for human review. Never fill in an absent stone, rearrange a setting, normalize a mixed-metal color, replace a hallmark, or “correct” a size reference based on visual expectation.

## Required input

Before editing, collect:

1. The source image as a public HTTPS URL or base64/data URI.
2. The requested retouch goals.
3. Any supplied product facts relevant to metal color, setting, stone count, size reference, or logos.
4. Whether the output should retain the original framing and aspect ratio.
5. A stable generation key derived by the agent from the source, approved instruction and revision; do not require the user to supply this optional tool field.

If the source image is missing, stop and request it. If the request depends on a protected fact that is unreadable, ask for a closer source image or an authoritative product description.

## Retouch allowlist

Permitted changes, provided they do not alter a protected fact, are:

- Remove or simplify a distracting background.
- Even out exposure and white balance while retaining the supplied metal color.
- Reduce glare that obscures form without changing the appearance, count, or arrangement of stones.
- Soften or remove an unintended cast shadow.
- Correct dust, lint, fingerprints, scratches on the display surface, or other non-product artifacts.
- Improve crop consistency without cutting off a logo, stone, setting, or size reference.
- Preserve or adjust camera angle only if the request does not require adding, removing, or rearranging product parts. Prefer `auto` when no angle change is needed.
- Render the result at the selected aspect ratio when that change does not distort the product.

Every allowed edit must be expressible as a presentation change. If the instruction would change product geometry, material appearance, or product text, it is not allowlisted.

## Reject criteria

Reject the edit or request clarification when any of the following applies:

- The instruction changes `metalcolor`, including yellow-to-white, rose-to-yellow, or plated-to-solid-metal conversions.
- The instruction changes `setting`, including the number or form of prongs, the presence of a halo, basket, bezel, channel, pave arrangement, or mount geometry.
- The instruction changes `stonecount` by adding, removing, duplicating, enlarging, or rearranging stones.
- The instruction changes a `size_reference`, including a ring-size mark, measurement label, scale graphic, or finger/wrist reference.
- The instruction replaces, redraws, removes, relocates, or invents a `logo`, hallmark, engraving, or visible product text.
- The request asks the model to infer or state gemological certification, grading, authenticity, carat weight, provenance, laboratory report, or test results not supplied by the user.
- The request asks for “exact,” “certified,” “verified,” “reviewed,” or “physically tested” claims that cannot be supported by the source.
- The requested edit requires a new viewing angle or alternate source that would expose unseen surfaces and therefore risk hallucinating hidden construction.
- The source is too low-resolution to preserve logos or protected details safely.
- The request conflicts with the original product description supplied for reference.

For a preservation-only task, name the protected field and propose a narrower allowed edit. If the user explicitly wants a new design, route it to a separately approved design workflow; do not treat that design as a faithful retouch of the original product.

## Preflight workflow

1. Inspect the source image and inventory every visible protected detail.
2. Write a short preservation ledger in the working notes:
   - `metalcolor`: exact visible description, such as “yellow gold appearance with white-prong accents,” based only on visible pixels.
   - `setting`: exact visible construction, such as “single center stone in a four-prong mount,” only when countable.
   - `stonecount`: exact visible count and arrangement, only when countable.
   - `size_reference`: exact visible text or reference type, or `not visible`.
   - `logos`: exact visible logo/hallmark/text, or `none visible`.
3. Compare the request with the allowlist and reject criteria.
4. If approved, build one concise instruction that names the allowed changes and explicitly forbids protected-detail changes.
5. Select tool parameters from the verified schema:
   - Use `image_url` for a public HTTPS source or `image_base64` for base64/data-URI input.
   - Use `prompt` or `instruction` for the retouch instruction; `prompt` takes precedence.
   - Use `aspect_ratio` only when needed.
   - Use `resolution` only when an output resolution is required.
   - Use `angle` only when a permitted view change is necessary.
   - Do not use `upscale` for ordinary retouching. The special pixel-faithful 4K path requires `upscale=true`, `resolution="4K"`, and no instruction.
   - Set a unique `idempotency_key` for the intended operation. Reuse the same key only when retrying that same operation.
6. Call `rewarx_image_edit` once for the approved edit.
7. Review the returned result against the preservation ledger.
8. If a protected detail changed, do not present the result as approved. For any changed instruction or other changed payload, use a new versioned key. Reuse the prior key only for an identical request after checking the existing job.

## Instruction template

Construct the instruction with this structure:

`Retouch this jewelry product image for presentation only. [ALLOWED CHANGES]. Preserve the exact metal color and distribution; preserve the exact setting type, geometry, prong or bezel structure, and stone arrangement; preserve the visible stone count; preserve every size reference, logo, hallmark, engraving, and product label exactly. Do not add, remove, redesign, duplicate, rearrange, or reinterpret any jewelry component. Do not invent certification, grading, provenance, dimensions, or physical test results. Keep the product geometry, proportions, and framing unchanged unless explicitly approved.`

Replace `[ALLOWED CHANGES]` with one or more concrete allowlisted actions. Avoid vague terms such as “make it perfect,” “enhance realism,” or “improve quality.”

## Example: catalog cleanup

### Input

- Source: `https://example.com/products/ring-front.jpg`
- Goal: remove the gray background and even out the lighting.
- Product facts: yellow-metal appearance, one center stone in a four-prong setting, size marking `6`, visible logo `EXAMPLE`.
- Aspect ratio: `1:1`
- Idempotency key: `jewelry-guard-ring-front-cleanup-v1`

### Preservation ledger

- `metalcolor`: yellow-metal appearance, white prongs visible.
- `setting`: one center stone in a four-prong mount.
- `stonecount`: one visible stone.
- `size_reference`: `6` visible inside the band.
- `logos`: `EXAMPLE` visible.

### Tool arguments

```json
{
  "image_url": "https://example.com/products/ring-front.jpg",
  "prompt": "Retouch this jewelry product image for presentation only. Remove the plain gray background and even out exposure and white balance while retaining the yellow-metal appearance and white prong accents. Reduce glare that obscures form without changing the stone. Preserve the exact metal color and distribution; preserve the exact four-prong setting geometry; preserve the single visible stone; preserve the visible size marking 6; and preserve the EXAMPLE logo exactly. Do not add, remove, redesign, duplicate, or rearrange any jewelry component. Do not infer certification, carat weight, or physical test results. Keep the product proportions and framing unchanged.",
  "aspect_ratio": "1:1",
  "angle": "auto",
  "resolution": "2K",
  "idempotency_key": "jewelry-guard-ring-front-cleanup-v1"
}
```

## Output review checklist

Before handing off a result, answer each question with `pass`, `fail`, or `needs review`:

| Check | Pass condition | Decision when failed |
|---|---|---|
| Metal color | The visible metal colors and mixed-metal distribution match the source ledger | Reject or regenerate without any metal-color change |
| Setting | Setting type, mount geometry, prongs/bezel, and visible construction match the source | Reject or regenerate; do not describe the image as product-accurate |
| Stone count | The number and arrangement of visible stones match the source ledger | Reject or regenerate; do not publish |
| Size reference | Every visible size mark or scale reference is unchanged and legible | Request a clearer source or reject the result |
| Logos | Every visible logo, hallmark, engraving, and product label remains unchanged | Reject or regenerate; do not publish |
| Composition | The jewelry is not cropped, warped, duplicated, or newly positioned against the instruction | Retry with a narrower presentation-only instruction |
| Claims | No certification, grading, authenticity, dimension, or test-result claim was invented | Remove the claim and flag for human review |

If any protected-fact check fails, the workflow result is `rejected`, with the failed field and evidence recorded. If only source quality is insufficient, the result is `needs review`; request a better source. Do not convert a visual edit into evidence of physical review.

## Response format

Return a concise handoff containing:

- `status`: `approved`, `rejected`, or `needs review`.
- `operation`: the retouch summary.
- `preservation_ledger`: the five protected fields and their source-grounded values.
- `parameters`: the image source, instruction, aspect ratio, resolution, angle, and idempotency key used.
- `review`: the checklist results.
- `limitations`: any unreadable detail or unresolved ambiguity.
- `tool_result`: the generated result reference returned by Rewarx, if available.

Never state that an image has been independently reviewed, physically inspected, gemologically certified, or validated against a real product unless the user supplies that evidence outside the image-generation workflow.
