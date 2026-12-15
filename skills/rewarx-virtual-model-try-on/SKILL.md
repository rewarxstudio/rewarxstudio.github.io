---
name: rewarx-virtual-model-try-on
description: Generate on-model fashion photography and AI virtual try-on lookbooks from flat-lay or ghost-mannequin apparel photos using Rewarx Studio Remote MCP (https://www.rewarx.com/mcp). Use when fashion brands need diverse model galleries across colorways without booking physical studio shoots.
license: MIT
compatibility: Works with Claude Code, Codex, Cursor, Antigravity, Gemini CLI, Windsurf, OpenClaw, and any Agent Skills + MCP compatible client.
metadata:
  author: rewarxstudio
  version: "1.0.0"
  mcp_server: "https://www.rewarx.com/mcp"
  registry_id: "io.github.rewarxstudio/rewarx"
  homepage: "https://www.rewarx.com/lang/en/ai-virtual-try-on-apparel-ecommerce"
---

# Rewarx Virtual Model Try-On & Fashion Lookbook Skill

## Prerequisites
- Official Rewarx Remote MCP endpoint: `https://www.rewarx.com/mcp`
- Guide: https://www.rewarx.com/lang/en/ai-virtual-try-on-apparel-ecommerce

## Objective
Turn garment packshots, flat-lays, or ghost-mannequin photos into cohesive, brand-consistent on-model photography while preserving true garment drape, print placement, and fit proportions.

## Workflow
1. **Define Collection Visual Spec**:
   - Lock lighting tone, background style (studio seamless vs. editorial outdoor), framing (full-body, 3/4, close-up), and model diversity requirements.
2. **Select the Right Tool**:
   - `rewarx_ai_try_on` — Fit a specific garment reference accurately onto a chosen model reference.
   - `rewarx_model_photography` — Generate cohesive on-model studio or editorial fashion photography from garment references.
3. **Estimate & Approve Cost**:
   - Call `rewarx_estimate_cost` before generating multi-SKU colorway batches.
4. **Fit & Fidelity QA**:
   - Verify garment hem length, sleeve cut, logo/print placement, hands/anatomy realism, and accurate fabric color before publishing. Always pair with accurate sizing charts on the PDP.
