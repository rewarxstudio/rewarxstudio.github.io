---
name: rewarx-product-photography
description: Generate consistent 4K e-commerce product photography—hero shots, studio packshots, and contextual lifestyle scenes—via the Rewarx Studio Remote MCP server (https://www.rewarx.com/mcp). Use when a user asks to create product photos, upgrade raw SKU shots, or build multi-angle storefront visuals for Shopify, Amazon, or DTC brands.
license: MIT
compatibility: Works with Claude Code, Codex, Cursor, Antigravity, Gemini CLI, Windsurf, OpenClaw, and any Agent Skills + MCP compatible client.
metadata:
  author: rewarxstudio
  version: "1.0.0"
  mcp_server: "https://www.rewarx.com/mcp"
  registry_id: "io.github.rewarxstudio/rewarx"
  homepage: "https://www.rewarx.com/lang/en/rewarx-agent-skills"
---

# Rewarx 4K Product Photography Skill

## Prerequisites
- Connect the official Rewarx Remote MCP server (`https://www.rewarx.com/mcp`, Streamable HTTP, OAuth 2.1) or use the Rewarx Merchant API.
- Setup guide: https://www.rewarx.com/lang/en/rewarx-mcp

## Core Rules
1. **Planning vs. Billable Calls**: Never invoke billable generation tools on planning-only requests. Before generating, check cost with `rewarx_estimate_cost` (and `rewarx_get_account` when requested) unless the user has already approved the exact batch configuration.
2. **Product Fidelity First**: Preserve exact product geometry, logo spelling, label typography, proportions, and colorway from the source reference image. Never invent claims, badges, or altered packaging text.
3. **Channel Separation**: Separate strict marketplace main-image packshots from lifestyle or editorial gallery images.

## Workflow
1. **Intake Reference & Channel Spec**:
   - Collect source product image URL(s) or base64 data.
   - Confirm target channel (Shopify, Amazon, Etsy, DTC ad) and desired aspect ratio (`1:1`, `3:4`, `4:5`, `16:9`, `9:16`) and resolution (`1K`, `2K`, `4K`).
2. **Select the Right Rewarx MCP Tool**:
   - `rewarx_product_photography` — Core 4K studio scenes, controlled lighting, contact shadows, and contextual lifestyle environments.
   - `rewarx_template_photography` — Repeatable catalog scenes matching a locked brand template across multiple SKUs.
   - `rewarx_product_visual_x` — Multi-shot campaign visual exploration when testing creative concepts.
   - `rewarx_image_edit` — Targeted post-generation refinements without regenerating from scratch.
3. **Cost Check & Approval**:
   - Call `rewarx_estimate_cost` with the exact image count and resolution. Present the estimate clearly and wait for confirmation if not pre-approved.
4. **Generate & Track**:
   - Execute the tool call and track asynchronous jobs via `rewarx_get_job` or `rewarx_list_jobs`.
5. **100% Zoom QA Checklist**:
   - Verify brand logo, packaging text, proportions, and realistic contact shadows against the original source photo before delivering to the storefront.
