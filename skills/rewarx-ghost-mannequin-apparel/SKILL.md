---
name: rewarx-ghost-mannequin-apparel
description: Create 3D invisible/ghost mannequin apparel photography from mannequin or flat-lay garment photos via Rewarx Studio Remote MCP (https://www.rewarx.com/mcp). Use for fashion brands, Shopify clothing stores, and apparel catalogs needing clean necklines and consistent garment drape.
license: MIT
compatibility: Works with Claude Code, Codex, Cursor, Antigravity, Gemini CLI, Windsurf, OpenClaw, and any Agent Skills + MCP compatible client.
metadata:
  author: rewarxstudio
  version: "1.0.0"
  mcp_server: "https://www.rewarx.com/mcp"
  registry_id: "io.github.rewarxstudio/rewarx"
  homepage: "https://www.rewarx.com/lang/en/ai-ghost-mannequin-apparel-photography"
---

# Rewarx Ghost Mannequin Apparel Skill

## Prerequisites
- Official Rewarx Remote MCP endpoint: `https://www.rewarx.com/mcp`
- Guide: https://www.rewarx.com/lang/en/ai-ghost-mannequin-apparel-photography

## Core Rules
1. **Preserve True Garment Details**: Maintain exact fabric texture, weave, buttons, zippers, embroidery, stitching, and silhouette.
2. **Clean Neckline & Interior**: Reconstruct the inner neckline/collar cleanly without artifacts or floating mannequin fragments.
3. **Secondhand Marketplace Guardrail**: Do not use AI-altered images on peer-to-peer secondhand marketplaces (such as Vinted) whose policies require unaltered photos of the exact physical item's condition. Reserve ghost mannequin workflows for owned DTC stores, brand catalogs, and compliant retail channels.

## Workflow
1. **Prepare Inputs**: Collect clean front (and optional interior neck/back) photos of the garment on a mannequin or form.
2. **Cost Check**: Run `rewarx_estimate_cost` before billable generation unless pre-approved.
3. **Generate Ghost Mannequin**: Invoke `rewarx_ghost_mannequin` with the garment reference image and target output spec.
4. **Optional On-Model Pairing**: Pair the resulting ghost-mannequin SKU shot with `rewarx_ai_try_on` or `rewarx_model_photography` for complete apparel product galleries.
5. **Apparel QA**: Inspect collar seam, sleeve symmetry, pattern continuity, and color accuracy against the physical garment.
