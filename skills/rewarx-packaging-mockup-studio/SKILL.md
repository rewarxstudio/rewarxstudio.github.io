---
name: rewarx-packaging-mockup-studio
description: Create photorealistic e-commerce packaging mockups—cosmetics bottles, boxes, pouches, and print-on-demand merchandise—via Rewarx Studio Remote MCP (https://www.rewarx.com/mcp). Use when a user needs studio-lit mockups or visual variations before physical sample shoots.
license: MIT
compatibility: Works with Claude Code, Codex, Cursor, Antigravity, Gemini CLI, Windsurf, OpenClaw, and any Agent Skills + MCP compatible client.
metadata:
  author: rewarxstudio
  version: "1.0.0"
  mcp_server: "https://www.rewarx.com/mcp"
  registry_id: "io.github.rewarxstudio/rewarx"
  homepage: "https://www.rewarx.com/lang/en/ai-mockup-generator-ecommerce-packaging"
---

# Rewarx Packaging & POD Mockup Studio Skill

## Prerequisites
- Official Rewarx Remote MCP endpoint: `https://www.rewarx.com/mcp`
- Guide: https://www.rewarx.com/lang/en/ai-mockup-generator-ecommerce-packaging

## Objective
Render print-ready labels, packaging artwork, or print-on-demand designs onto realistic 3D surfaces with accurate perspective wrapping, material reflections, and studio lighting.

## Workflow
1. **Collect Artwork & Surface Brief**:
   - Obtain clean artwork/logo URL or base64 image plus target substrate (glass bottle, dropper, matte box, kraft pouch, apparel tee, tote, mug).
2. **Select the Right Tool**:
   - `rewarx_mockup` — Apply artwork onto realistic packaging or merchandise surfaces with controlled lighting.
   - `rewarx_lookalike` — Generate cohesive style-matched variations across a product line.
   - `rewarx_ad_poster` — Combine approved mockup visuals with exact, copy-reviewed promotional headlines.
3. **Cost Estimation**:
   - Run `rewarx_estimate_cost` and confirm budget before batch execution.
4. **Typography & Surface QA**:
   - Inspect at 100% zoom for label legibility, perspective curvature, zero warped spelling, and physically accurate reflections before launching on Shopify, Etsy, or ad campaigns.
