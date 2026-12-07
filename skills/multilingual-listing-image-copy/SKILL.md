---
name: multilingual-listing-image-copy
description: Produce controlled multilingual e-commerce listing image sets with Rewarx rewarx_ecommerce_detail, using approved locale copy glossaries, human-approved translated specifications, explicit step ordering, OCR review, and idempotent retry handling.
---

# Multilingual Listing Image Copy

## Purpose

Create localized e-commerce production image sets from one approved product source. Preserve product identity, approved terminology, translated specifications, and image order across every locale.

This skill is for Rewarx `rewarx_ecommerce_detail`. It is not an automatic translation-accuracy system, an HTML page builder, a zoom-crop generator, or a guarantee of marketplace compliance.

## Required inputs

Collect before any render:

1. A product image or images supplied by the user.
2. An approved master listing specification.
3. One file per target locale.
4. An approved terminology glossary for each locale.
5. A human reviewer and approval record.
6. The target country and commercial platform for each locale.

Never infer an unknown dimension, package quantity, material percentage, certification, warranty, benefit, warning, or regulatory statement. Omit optional missing facts. Hold only an image that depends on an unresolved required fact; never invent the fact.

## Requested output scope

The current user-approved subset controls generation. Example eight-step arrays and file manifests below are documentation examples, never authorization to generate eight outputs. Build `requestedSteps` from the user’s actual request, filter every render and approval manifest to those steps, and verify the planned output count stays within the approved cap. For a request for steps 1 and 5, plan only those two steps.

Omit optional unknown specifications, such as dimensions when they are not needed for the requested images. Only unresolved facts required by a requested step block that step; they do not block unrelated approved outputs.

## Source-of-truth hierarchy

Use this order when inputs conflict:

1. Human-approved locale specification.
2. Human-approved locale glossary.
3. Approved master specification.
4. Product imagery for observable details only.

Never let AI extraction override an approved locale specification. Never treat text visible in a product photo as sufficient proof of a technical specification.

## Locale package template

Store one directory per locale. Use UTF-8 text files with this structure:

```text
locales/es/
  listing.json
  glossary.csv
  approvals.md

locales/fr/
  listing.json
  glossary.csv
  approvals.md
```

Example `listing.json`:

```json
{
  "locale": "es",
  "language": "Spanish",
  "country": "Spain",
  "platform": "Amazon",
  "product": {
    "name": "Botella térmica de acero inoxidable",
    "category": "Botella reutilizable",
    "sku": "BT-500-ES",
    "materials": [
      "Acero inoxidable"
    ],
    "package_contents": [
      "1 botella",
      "1 tapa"
    ],
    "capacity": "500 ml"
  },
  "copy": {
    "main_hero": "Mantén tu bebida a la temperatura adecuada durante tus trayectos.",
    "quality_detail": "Construcción de acero inoxidable con acabado mate.",
    "technical_profile": "Capacidad: 500 ml. Material: acero inoxidable.",
    "lifestyle_benefit": "Una botella reutilizable para acompañarte cada día.",
    "package_contents": "Incluye 1 botella y 1 tapa.",
    "material_texture": "Superficie mate de acero inoxidable.",
    "brand_statement": "Diseñada para un uso diario y reutilizable.",
    "audience_relevance": "Para quienes buscan una alternativa reutilizable de uso cotidiano.",
    "additional_requirements": "Preserve the bottle shape, cap geometry, product color, material appearance, and the relative placement of every product shown. Use only the approved Spanish copy and specifications. Do not introduce claims, certifications, numbers, warnings, benefits, or package contents."
  },
  "approved_terms": {
    "stainless steel": "acero inoxidable",
    "bottle": "botella",
    "reusable": "reutilizable",
    "leak-resistant lid": "tapa resistente a las fugas"
  }
}
```

The glossary must define approved terms, prohibited variants, and exceptions:

```csv
source_term,approved_translation,prohibited_variants,notes
stainless steel,acero inoxidable,acero inox,Use the full term on first use when space permits.
bottle,botella,vaso,Do not use “vaso” for the product.
reusable,reutilizable,reciclable,Do not claim recyclability unless separately approved.
leak-resistant lid,tapa resistente a las fugas,tapa a prueba de fugas,Do not upgrade resistance into an absolute guarantee.
```

Record approvals in `approvals.md`:

```markdown
# Spain / Spanish / Amazon

- Specification source: approver@example.com
- Specification status: approved
- Glossary status: approved
- Translation reviewer: reviewer@example.com
- Translation approval date: 2025-02-14
- Claims allowed: no unsupported sustainability or performance claims
- Review notes: Keep “resistente a las fugas”; do not use “a prueba de fugas”.
```

## Workflow

### 1. Validate the source package

- Confirm every locale has a unique `locale`, `language`, `country`, and platform value.
- Check that the locale package contains a specification, glossary, and approval record.
- Check that the approval status is explicit.
- Confirm the product image belongs to the specified product.
- Reject unresolved placeholders such as `TBD`, `[translation needed]`, or missing facts required by the requested step. Omit optional unknown technical fields.
- Compare all locales for accidental copied values that differ only because a translation was missed.

Do not render a locale that lacks specification approval or glossary approval.

### 2. Freeze the render plan

For each locale, create a render record before calling the tool:

```json
{
  "render_key": "es-amazon-2025-02-14-v1",
  "locale": "es",
  "language": "Spanish",
  "country": "Spain",
  "platform": "Amazon",
  "source_images": [
    "https://example.com/product-front.jpg"
  ],
  "steps": [
    1,
    2,
    3,
    4,
    5,
    6,
    7,
    8
  ],
  "aspect_ratio": "1:1",
  "resolution": "1K",
  "copy_by_step": {
    "1": "Mantén tu bebida a la temperatura adecuada durante tus trayectos.",
    "2": "Construcción de acero inoxidable con acabado mate.",
    "3": "Capacidad: 500 ml. Material: acero inoxidable.",
    "4": "Una botella reutilizable para acompañarte cada día.",
    "5": "Incluye 1 botella y 1 tapa.",
    "6": "Superficie mate de acero inoxidable.",
    "7": "Diseñada para un uso diario y reutilizable.",
    "8": "Para quienes buscan una alternativa reutilizable de uso cotidiano."
  },
  "additional_requirements": "Preserve the bottle shape, cap geometry, product color, material appearance, and the relative placement of every product shown. Use only the approved Spanish copy and specifications. Do not introduce claims, certifications, numbers, warnings, benefits, or package contents."
}
```

Use the same source images and the same explicit step list across locales unless the marketplace specification genuinely requires a different image order. Record any deliberate order change in the render record.

### 3. Build explicit metadata

Pass approved locale data in `metadata`. When `metadata.identity.name` is present, the tool skips metadata extraction from the image. Use this deliberately so visible packaging does not replace approved identity data.

A practical metadata object is:

```json
{
  "identity": {
    "name": "Botella térmica de acero inoxidable",
    "category": "Botella reutilizable",
    "sku": "BT-500-ES",
    "materials": [
      "Acero inoxidable"
    ]
  },
  "marketing": {
    "usps": [
      "Capacidad de 500 ml",
      "Construcción de acero inoxidable",
      "Diseño reutilizable"
    ],
    "painPoints": "Busca un recipiente diario de uso sencillo.",
    "targetAudience": "Personas que buscan una botella reutilizable",
    "tone": "Claro y práctico"
  },
  "technical": {
    "capacity": "500 ml",
    "packageContents": [
      "1 botella",
      "1 tapa"
    ]
  },
  "destination": {
    "country": "Spain",
    "platform": "Amazon"
  }
}
```

Do not add a translation or claim merely because it sounds natural. If a value is absent from the approved locale package, omit it or request approval.

### Map approved copy to real tool arguments

Keep `copy_by_step` in the local locale manifest. A custom `metadata.copy` field is not a confirmed render-copy control. For a different approved copy string on each image, submit only the requested steps individually with `step` and `copywriting_hook`; omit `steps` in those calls. The hook is a production instruction, not a guaranteed verbatim text renderer. Include the approved glossary in `additional_requirements` and verify every rendered text with OCR plus human review.

```javascript
for (const step of requestedSteps) {
  const args = {
    image_url: listing.source_images[0],
    metadata: approvedLocaleMetadata,
    language: listing.language,
    country: listing.country,
    platform: listing.platform,
    step,
    copywriting_hook: listing.copy_by_step[String(step)],
    additional_requirements: approvedGlossaryText,
    idempotency_key: `${listing.product_id}:${listing.locale}:step-${step}:${approvedVersion}`
  };
  // Planning pseudocode: invoke only after the user-approved scope and budget allow it.
  plannedRequests.push({ tool: "rewarx_ecommerce_detail", arguments: args });
}
```

### 4. Call `rewarx_ecommerce_detail`

Use the tool parameters that match the render record:

- `image_url` or `images`: the approved product assets.
- `metadata`: the approved locale metadata, including `identity.name`.
- `language`: the language name or ISO 639-1 code.
- `country`: the target destination country.
- `platform`: the commercial platform.
- `steps`: `[1,2,3,4,5,6,7,8]` for the full set.
- `aspect_ratio`: the approved ratio. If platform and ratio are both supplied, the explicit ratio takes precedence.
- `resolution`: the approved output resolution.
- `additional_requirements`: locale-specific constraints and prohibitions.
- `idempotency_key`: a stable key derived from locale, platform, source version, step set, and render version.

Example idempotency key:

```text
es-amazon-bt500-master-v3-steps12345678
```

Do not change the key after an unknown result. First check job status, then decide whether to resume or create a new version.

### 5. Preserve image order

Maintain a manifest mapping tool step numbers to filenames and intended roles:

```json
[
  {
    "position": 1,
    "step": 1,
    "role": "MAIN HERO",
    "filename": "01-main-hero.jpg"
  },
  {
    "position": 2,
    "step": 2,
    "role": "QUALITY DETAIL",
    "filename": "02-quality-detail.jpg"
  },
  {
    "position": 3,
    "step": 3,
    "role": "TECHNICAL PROFILE",
    "filename": "03-technical-profile.jpg"
  },
  {
    "position": 4,
    "step": 4,
    "role": "LIFESTYLE BENEFIT",
    "filename": "04-lifestyle-benefit.jpg"
  },
  {
    "position": 5,
    "step": 5,
    "role": "PACKAGE CONTENTS",
    "filename": "05-package-contents.jpg"
  },
  {
    "position": 6,
    "step": 6,
    "role": "MATERIAL TEXTURE",
    "filename": "06-material-texture.jpg"
  },
  {
    "position": 7,
    "step": 7,
    "role": "BRAND STATEMENT",
    "filename": "07-brand-statement.jpg"
  },
  {
    "position": 8,
    "step": 8,
    "role": "AUDIENCE RELEVANCE",
    "filename": "08-audience-relevance.jpg"
  }
]
```

Verify that positions are contiguous, filenames match roles, and no rendered file is swapped, duplicated, or omitted. A changed visual theme does not change the semantic role of a step.

### 6. Run OCR and human review

Extract visible text from every rendered image with OCR. Compare it against the approved copy for that exact step and locale.

Classify each issue:

- `MISMATCH`: wording differs from approved copy.
- `UNAPPROVED_TERM`: OCR contains a prohibited glossary variant.
- `SPEC_MISMATCH`: a number, material, quantity, or measurement differs.
- `INVENTED_CLAIM`: OCR contains a claim absent from the approved package.
- `LEGIBILITY`: text is clipped, obscured, too small, or malformed.
- `ASSET_INTEGRITY`: product shape, color, logo, count, or package contents changed unexpectedly.

Do not accept a set solely because OCR is readable. A human reviewer must compare the OCR text, source specification, glossary, and visible image.

Review record template:

```json
{
  "render_key": "es-amazon-2025-02-14-v1",
  "position": 3,
  "filename": "03-technical-profile.jpg",
  "approved_text": "Capacidad: 500 ml. Material: acero inoxidable.",
  "ocr_text": "Capacidad: 500 ml. Material: acero inoxidable.",
  "status": "approved",
  "issues": [],
  "reviewer": "reviewer@example.com",
  "reviewed_at": "2025-02-14T16:30:00Z"
}
```

A `rejected` review must name the issue and the affected image. Do not publish until every image in the user-requested subset has human approval.

### 7. Handle retries safely

- Use `idempotency_key` for every render attempt.
- If a call returns an unknown result, check job status before resubmitting.
- If the job exists, preserve its returned outputs and idempotency key.
- If the job failed, inspect the failure before creating a new versioned key.
- Never reuse a key after changing approved copy, source images, metadata, steps, theme, or other render inputs.
- Keep the previous approved output until the replacement passes the same OCR and human-review gates.

### 8. Deliver the approved package

Deliver:

1. Ordered image files.
2. The image manifest.
3. The OCR comparison report.
4. The human approval record.
5. The locale specification and glossary versions used.
6. The tool job identifiers and idempotency keys.

Label illustrations as illustrations. Do not describe them as test results, conversion evidence, or proof of marketplace acceptance.

## Completion criteria

The task is complete only when:

- Every locale has approved specifications and glossary.
- All requested steps are present in the intended order.
- OCR has been compared with approved copy for every image.
- A human has reviewed and approved every image.
- No unapproved specification, terminology, or claim remains.
- The manifest and delivery identify the source and render versions.
