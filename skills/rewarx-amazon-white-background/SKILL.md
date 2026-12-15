---
name: rewarx-amazon-white-background
description: Create marketplace-compliant pure white background (#FFFFFF) main product images for Amazon, Bol.com, Coupang, Walmart, and Mercado Livre using Rewarx Studio Remote MCP (https://www.rewarx.com/mcp). Use when a user needs clean product cutouts, background removal, or strict main-image compliance checks.
license: MIT
compatibility: Works with Claude Code, Codex, Cursor, Antigravity, Gemini CLI, Windsurf, OpenClaw, and any Agent Skills + MCP compatible client.
metadata:
  author: rewarxstudio
  version: "1.0.0"
  mcp_server: "https://www.rewarx.com/mcp"
  registry_id: "io.github.rewarxstudio/rewarx"
  homepage: "https://www.rewarx.com/lang/en/amazon-white-background-product-photo-ai"
---

# Rewarx Amazon & Marketplace White-Background Skill

## Prerequisites
- Official Rewarx Remote MCP endpoint: `https://www.rewarx.com/mcp`
- Guide: https://www.rewarx.com/lang/en/amazon-white-background-product-photo-ai

## Marketplace Main-Image Compliance Rules
1. **Pure White Background (`#FFFFFF`)**: Main images must have a clean, pure white background with zero props, badges, watermarks, or promotional text overlays.
2. **Frame Fill**: Target ~85% frame fill so thumbnails read crisply on mobile search grids.
3. **Edge Precision**: Preserve fine silhouettes (jewelry chains, hairlines, glass edges, apparel stitching) without haloing or clipped corners.
4. **Never Mix Main & Lifestyle**: Keep main images strictly compliant via `rewarx_background_removal`; route secondary gallery slots to `rewarx_product_photography` or `rewarx_ecommerce_detail`.

## Workflow
1. **Validate Source Image**: Ensure the physical product is sharp, unobstructed, and accurately represents the shipped SKU.
2. **Estimate Cost**: Call `rewarx_estimate_cost` for the batch before running billable calls unless pre-approved.
3. **Run Background Removal**: Call `rewarx_background_removal` to isolate the product cleanly onto pure white (`#FFFFFF`) or transparent PNG for downstream compositing.
4. **Optional Secondary Slots**: If the user also wants slots 2–6 (lifestyle, scale, feature callouts), switch to `rewarx_product_photography` and `rewarx_ecommerce_detail`.
5. **Final Compliance Audit**: Confirm `#FFFFFF` edge pixels, zero stray artifacts, intact packaging text, and correct aspect ratio (`1:1`, minimum 1600px on longest side for Amazon zoom).
