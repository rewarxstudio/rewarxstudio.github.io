---
name: agency-client-asset-manifest
description: Build and validate a source-of-truth asset manifest for agency client and brand work before sending images to Rewarx rewarx_group_shot. Use when an agency must map clients, brands, SKUs, source files, permitted uses, approvals, and restricted client data to a group composite.
---

# Agency Client Asset Manifest

## Scope and readiness

An explicitly approved cross-brand campaign may combine multiple identified brands; keep their identities and asset rights separate rather than forbidding the requested combination. `usage_rights_state: unknown` is unresolved and never execution-ready. A planning manifest may contain UNKNOWN fields, but a tool call requires the relevant sources, rights and requested approvals to be resolved.

## Purpose

Create a complete, reviewable manifest that identifies the client, brand, SKU, source assets, permitted use, approval state, and restricted data for one requested composite. The manifest is the controlling brief for the Rewarx rewarx_group_shot tool. Do not treat implied possession of a file as permission to use it.

## Required operating rules

1. Create one manifest per client campaign or explicit deliverable. Do not mix unrelated clients, brands, or SKUs in one manifest.
2. Preserve the exact client legal or trading name, brand name, SKU, and campaign identifiers supplied by the user. Mark unknown values as `UNKNOWN`; never invent them.
3. Distinguish identity from media. Record the SKU separately from the file or URL that depicts it.
4. Link every proposed source image to exactly one manifest asset entry. Record whether the file is supplied artwork, a reference scene, a prop, a person, an animal, or another source role.
5. Record the actual input source: public HTTPS URL or base64. Do not claim that a local, private, expired, or inaccessible URL is usable by Rewarx.
6. Record permitted channels, markets, campaign scope, and expiry for each asset. Use `restricted` when the user has not supplied enough permission information.
7. Keep approval states separate from usage states. A creative approval does not replace a usage-rights check.
8. Never place restricted client data into an image-generation prompt. Keep private customer records, credentials and unrelated campaign information out of creative inputs. Approved public brand names, campaign copy, advertised prices and business contact details may be included when the user explicitly wants them in the output.
9. Do not include client-confidential reference imagery in a manifest shared outside the authorized team.
10. Do not generate with rewarx_group_shot until the manifest identifies the hero subject and all source assets have usable inputs and non-restricted usage states.
11. Use a stable idempotency_key for an authorized execution retry. The key must not contain personal, confidential, or client-sensitive information.
12. Never infer that files, references, or configurations have been tested. Mark validation as performed, not performed, or externally confirmed.

## Manifest workflow

### Step 1: Define scope

Collect:
- Client organization
- Brand or sub-brand
- Campaign and deliverable
- Intended channels and markets
- Required aspect ratio and output count
- Deadlines and approver

If any of these are missing, create the manifest with `UNKNOWN` and list the question under `open_questions`.

### Step 2: Register identities

Create one `client_brand_sku` block for each distinct commercial item. Include:

- `client_id`
- `client_name`
- `brand_id`
- `brand_name`
- `sku`
- `product_description`
- `variant_notes`

Do not merge two SKUs into one entry even if their artwork appears in the same source image.

### Step 3: Register source assets

For every image, create an `assets` entry with:
- `asset_id`
- `source_asset_type`
- `source_role`
- `input_source`
- `public_https_url` or `base64_present`
- `depicts_sku`
- `selected_items`
- `usage_rights_state`
- `approval_state`
- `restricted_data_state`
- `notes`

Use `asset_id` values in the same order as the images array sent to rewarx_group_shot. If selections are supplied, exactly one selection must have `isMainSubject: true`.

### Step 4: Record permissions and approvals

Use these controlled states:

- `usage_rights_state`: `permitted`, `restricted`, or `unknown`
- `approval_state`: `not_requested`, `pending`, `approved`, or `rejected`
- `restricted_data_state`: `none_declared`, `review_required`, or `cleared_for_prompt`

Record any channel, market, date, or attribution limitation in `usage_constraints`. Do not downgrade an explicit restriction without evidence.

### Step 5: Validate readiness

The manifest is `ready_for_execution` only when:
- The client and brand are identified.
- Every required SKU has at least one source asset.
- Every referenced source is a public HTTPS URL or contains base64.
- Exactly one intended hero subject is identified.
- Every included asset is `permitted`.
- Every included asset is `approved`.
- No included asset is `review_required` for restricted data.
- The requested output specification is present.
- Unknowns are recorded rather than guessed.

### Step 6: Prepare the rewarx_group_shot call

Map the manifest to the real tool schema:
- `images`: 1–8 entries containing `url` or `base64`.
- `selections`: optional array with `imageId`, `selectedItems`, and exactly one `isMainSubject: true` when supplied.
- `aspect_ratio`: `auto`, `1:1`, `3:4`, `4:3`, `9:16`, or `16:9`.
- `resolution`: `1K`, `2K`, or `4K`.
- `composition_prompt`: concise scene and layout direction.
- `extra_requirements`: additional user-specific scene requirements.
- `idempotency_key`: stable, non-sensitive retry key.

Keep image order aligned with manifest asset IDs. The prompt must not expand usage rights, invent product details, or expose restricted client information.

### Step 7: Record execution evidence

After an authorized call, record:

- Tool name
- Manifest version
- Idempotency key
- Whether the call was accepted
- Job identifier returned by the tool, if any
- Output references returned by the tool, if any
- Timestamp

Do not label a manifest as a test result or present the fictional example as an actual generated image.

## Validation checklist

- [ ] Client, brand, SKU, and campaign are not conflated.
- [ ] Every source is a real input or explicitly marked missing.
- [ ] Image order matches manifest order.
- [ ] One and only one hero is identified.
- [ ] Usage rights and creative approval are both recorded.
- [ ] Restrictions are preserved.
- [ ] Restricted data is excluded from prompts.
- [ ] Aspect ratio, resolution, and output count are explicit.
- [ ] Open questions have owners.
- [ ] Idempotency key is non-sensitive and stable.
- [ ] Execution evidence contains only returned job and output data.

## Output format

Return three sections:
1. `MANIFEST` as valid JSON.
2. `VALIDATION` as a table with check, status, evidence, and action.
3. `EXECUTION_READINESS` stating `READY`, `NOT_READY`, or `NOT_AUTHORIZED`, followed by concise blockers.

## Safety boundary

Do not generate or claim approval for work that lacks rights, approval, safe inputs, or a resolved identity. Ask for the missing manifest field rather than filling it from a filename, folder name, logo appearance, or prior campaign.
