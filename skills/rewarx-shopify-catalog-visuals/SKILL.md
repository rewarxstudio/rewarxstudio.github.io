---
name: rewarx-shopify-catalog-visuals
description: Standardize and scale Shopify product catalog visuals—consistent collection grids, white packshots, lifestyle galleries, and e-commerce detail sets—via Rewarx Studio Remote MCP (https://www.rewarx.com/mcp). Use when a merchant or developer wants to upgrade Shopify product images in batches.
license: MIT
compatibility: Works with Claude Code, Codex, Cursor, Antigravity, Gemini CLI, Windsurf, OpenClaw, and any Agent Skills + MCP compatible client.
metadata:
  author: rewarxstudio
  version: "1.0.0"
  mcp_server: "https://www.rewarx.com/mcp"
  registry_id: "io.github.rewarxstudio/rewarx"
  homepage: "https://www.rewarx.com/lang/en/ai-product-photography-for-shopify"
---

# Rewarx Shopify Catalog Visuals Skill

## Prerequisites
- Connect Rewarx Remote MCP (`https://www.rewarx.com/mcp`) and optionally pair with Shopify Admin / Shopify AI Toolkit (`https://www.rewarx.com/tools/shopify-ai-toolkit.html`).

## Objective
Turn inconsistent supplier or smartphone photos across a Shopify catalog into a cohesive, high-converting storefront grid with uniform framing, lighting, and aspect ratios.

## Workflow
1. **Audit Collection Consistency**:
   - Define one locked aspect ratio across collection cards (e.g., `1:1` or `4:5`) and one visual style guide (lighting direction, shadow softness, background palette).
2. **Plan the Per-SKU Image Set**:
   - **Slot 1 (Collection Card / Packshot)**: `rewarx_background_removal` or `rewarx_template_photography` for uniform grid alignment.
   - **Slot 2–3 (Lifestyle / Contextual Use)**: `rewarx_product_photography` in brand-matched environments.
   - **Slot 4+ (Detail & Feature Set)**: `rewarx_ecommerce_detail` or `rewarx_group_shot` for bundles and collections.
3. **Pilot Before Batching**:
   - Estimate credits with `rewarx_estimate_cost`. Run a 3–5 SKU pilot first, verify visual consistency at 100% zoom, then scale across the catalog.
4. **Job Tracking & Delivery**:
   - Poll `rewarx_get_job` / `rewarx_list_jobs`, verify zero label distortion, and export clean WebP/JPG assets with descriptive SEO filenames and alt text ready for Shopify upload.
