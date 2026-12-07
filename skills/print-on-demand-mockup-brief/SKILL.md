---
name: print-on-demand-mockup-brief
description: Turn print-on-demand artwork and product requirements into precise Rewarx mockup briefs with a strict input contract, print-area geometry controls, multi-angle generation, and post-generation QA.
---

# Print-on-Demand Mockup Brief

## Scope and defaults

Separate a visual mockup plan from production-ready print approval. A planning-only request authorizes no generation or account calls. Pixel dimensions, physical print geometry and output preferences are useful for production QA but are not mandatory tool arguments. Missing nonessential details should not block an ordinary visual plan. Use tool defaults when appropriate and label unknown geometry rather than inventing it. Respect existing user approvals and budget caps. Angle examples are workflow recommendations, not an API enum; check the current schema before rejecting another supported string.

## Objective

Create a controlled Rewarx mockup request that applies supplied artwork to a specified physical product. Produce enough views to review artwork placement, print-area compliance, scale, wrapping, and product consistency.

Use the Rewarx `rewarx_mockup` tool. Do not infer missing artwork, product dimensions, print boundaries, or production tolerances.

## Input manifest

Require the artwork source and a physical-product reference or text description. Collect the following production details when they are available or necessary for the requested task:

1. `artwork`
   - `image_url`: public HTTPS URL to the design pattern, or `image_base64`: base64 data URI/raw base64.
   - `pixel_width`, `pixel_height`: source dimensions.
   - `orientation`: portrait, landscape, or square.
   - `background`: transparent, solid, or photographic.
   - `artwork_notes`: motifs, text, and details that must remain recognizable.

2. `product`
   - `item_name`: exact physical product, such as “white ceramic mug”.
   - `product_color`
   - `material`
   - `dimensions`, if known.
   - `front_image_url`, when image mode is required: a public HTTPS URL to a clear base product photo.

3. `print_area`
   - `width`: physical width or a clearly labeled provisional reference.
   - `height`: physical height or a clearly labeled provisional reference.
   - `anchor`: for example, centered on the chest.
   - `orientation`: portrait or landscape.
   - `safe_margin`: design elements that must stay inside the printable area.
   - `wrap_rule`: how the artwork should meet edges, seams, folds, or curved surfaces.

4. `views`
   - List every required angle.
   - Use one of: `auto`, `front`, `three-quarter`, `side`, `back`, `top`, `low`, `detail`, `bottom`.
   - Select up to nine angles.

5. `output`
   - `aspect_ratio`
   - `resolution`: `1K`, `2K`, or `4K`.
   - `background`: enhanced/preserved or transparent output.

Do not generate when artwork is missing, the image-mode product template is missing, the print-area contract is contradictory, or an angle is unsupported. Text mode still requires artwork; it replaces only the physical-product reference with text.

## Distinguish the two image roles

In image mode:

- `image_url` or `image_base64` is the **design pattern**.
- `template_image_url` or `template_image_base64` is the **base product template photo**.

Never send the product photograph as the artwork or the artwork as the product template. The pattern is mapped onto the product shown in the template.

## Choose the mode

Use `mockup_mode: "image"` when a base product template is supplied. Use `mockup_mode: "text"` when the request is based only on a product description.

Image mode is usually preferable for a print-on-demand brief because it gives the tool a specific product surface to map onto. Text mode remains appropriate when the product has no supplied template and the brief can be expressed through `text_item` and `text_placement`.

## Normalize the artwork

Before submission:

1. Confirm that the file is the actual pattern rather than a mockup or lifestyle photograph.
2. Record the source aspect ratio and orientation.
3. Identify whether the background is transparent.
4. Flag photographic artwork, small text, and edge-to-edge designs for special review.
5. Do not silently crop the pattern. If cropping is necessary, obtain approval and update the manifest.

## Write the print-area brief

Use physical dimensions when available. Express placement as a combination of surface, anchor, alignment, orientation, scale, and edge treatment.

Example:

“Apply the pattern centered on the front print panel of a white heavyweight cotton T-shirt. Keep all text at least 15 mm from the panel edges. Preserve the artwork’s aspect ratio. The bottom edge should sit approximately 20 mm above the chest seam. Do not extend onto the sleeves or collar.”

Avoid vague instructions such as “make it look good,” “fill the shirt,” or “as large as possible.” If dimensions are unavailable, describe the intended percentage of the visible front panel, label it as an artistic target, and request geometry review rather than claiming production approval.

## Generate one angle per selected view

Call the Rewarx mockup tool with:

- `mockup_mode`
- `angles`: the ordered list of required views; it overrides a single `angle`
- `aspect_ratio`
- `resolution`
- `auto_bg`
- Artwork in `image_url` or `image_base64` in BOTH modes
- Image mode: product photo in `template_image_url` or `template_image_base64`, plus required `image_placement`
- Text mode: `text_item` and `text_placement` describe the physical product and placement
- `idempotency_key`: a stable key derived from the brief and angle set

Use `auto_bg: false` when a transparent output PNG is required. With `auto_bg: true`, the result uses an enhanced or preserved background.

Do not describe image generation as free or quote a cost without checking the authenticated account or estimating the task. The supplied schema states per-image credits of 1K=1, 2K=2, and 4K=3, but account or task-specific confirmation remains necessary for credit decisions.

## Record and monitor jobs

Save the manifest, tool arguments, returned job reference, and output references. Before resubmitting an unknown or interrupted operation, use the Rewarx job-status tools (`rewarx_get_job` and/or `rewarx_list_jobs`) to determine whether it already completed. Reuse the same idempotency key for a genuine retry of the same request. Change the idempotency key only when the requested output has intentionally changed.

## Geometry QA

Review every returned angle against the manifest.

### Placement checks

- The artwork appears on the correct surface.
- The anchor matches the requested chest, front, back, side, sleeve, label, or panel location.
- The centerline or stated alignment is accurate.
- The artwork does not cover seams, collars, cuffs, pockets, handles, or trim unless requested.

### Scale and ratio checks

- The artwork has the intended physical or proportional width and height.
- The source aspect ratio is preserved unless wrap distortion is explicitly allowed.
- No important text or motif is clipped, stretched, or unexpectedly compressed.
- The design looks consistent across front, back, side, and detail views.

### Edge and wrap checks

- The safe margin remains visible.
- Top, bottom, left, and right edges terminate at the intended boundaries.
- Curved products wrap naturally without pushing the pattern beyond the visible surface.
- Seams and folds distort the artwork only in physically plausible ways.

### View completeness

- Every requested angle exists.
- Each angle shows the relevant surface clearly.
- Detail views do not imply a larger print area than the main view.
- Product color, material cues, and geometry remain consistent across outputs.

Classify each issue as `blocking`, `adjustable`, or `acceptable variation`. Blocking issues include the wrong surface, missing artwork, clipped essential content, incorrect product, or unusable output. Adjustable issues include moderate scale mismatch, ambiguous alignment, or awkward but recoverable edge treatment. Acceptable variation includes lighting, texture, and physically plausible perspective distortion.

## Retry policy

1. Do not resubmit an unknown result; check the job first.
2. If placement is wrong, revise `image_placement`, `text_placement`, or the product template and create an intentional revision.
3. If the design is distorted, clarify the print-area boundary and wrap rule.
4. If a required angle is missing, generate only the missing view with a new angle-specific idempotency key.
5. Do not repeatedly regenerate identical arguments.

## Final handoff

Return:

- The normalized brief.
- The mode and reason for choosing it.
- The exact selected angles and output settings.
- The job references and output links.
- A QA table listing every angle and its status.
- Any unresolved assumptions about dimensions, safe margins, or wrap behavior.

State clearly that a visual mockup is not proof of printability. Production approval still requires the seller’s actual print template, production tolerances, and any required preflight check.

## Mockup manifest template

```yaml
brief_id: pod-YYYYMMDD-product-angle-v01
mode: image
artwork:
  image_url: https://example.com/assets/design.png
  pixel_width: null
  pixel_height: null
  orientation: portrait
  background: transparent
  artwork_notes: "Keep the central wordmark unchanged"
product:
  item_name: "white heavyweight cotton T-shirt"
  product_color: white
  material: cotton
  dimensions: "width x height in mm"
  front_image_url: https://example.com/assets/front.png
print_area:
  width_mm: 300
  height_mm: 380
  anchor: "centered on the front chest panel"
  orientation: portrait
  safe_margin_mm: 15
  wrap_rule: "No extension onto collar, sleeves, or side seams"
views:
  - front
  - three-quarter
  - back
output:
  aspect_ratio: "4:5"
  resolution: "2K"
  background: enhanced
quality_checks:
  - "Correct front and back surfaces"
  - "Artwork centered within the stated panel"
  - "Aspect ratio preserved"
  - "No clipping of essential text"
idempotency_key: pod-product-angle-v01
```
