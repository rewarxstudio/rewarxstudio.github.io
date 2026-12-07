# Rewarx MCP workflow library

Start with [Rewarx MCP, Skill and Agent workflows](https://www.rewarx.com/lang/en/rewarx-mcp?utm_source=github&utm_medium=referral&utm_campaign=rewarx_mcp_workflows_20261207). Remote MCP endpoint: `https://www.rewarx.com/mcp`.

## Actual MCP execution example

- [Background-removal demonstration: original, arguments and actual output](mcp-cutout-demonstration) — one real job with a CC0 input and a candid review of changed details.

## Downloadable workflow templates

- [Download the workflow starter kit](../downloads/rewarx-mcp-workflow-starter-kit.zip) — five saveable Skill folders and an agent production brief. These are reusable instructions; connect your MCP client before using them.
- [Ad poster copy-review Skill](../skills/rewarx-ad-poster-copy-review/SKILL.md)
- [Print-on-demand mockup Skill](../skills/print-on-demand-mockup-brief/SKILL.md)
- [Agent production brief](../workflows/rewarx-agent-production-brief.md)

For a compatible Codex installation, place an extracted skill folder in your configured skills directory (normally `~/.codex/skills/`), preserving any existing customized folder. Other clients have their own skill-loading conventions. The files do not install a server, authorize an account or generate images by themselves.

- [multilingual listing image copy](../skills/multilingual-listing-image-copy/SKILL.md)
- [jewelry detail guard](../skills/jewelry-detail-guard/SKILL.md)
- [agency client asset manifest](../skills/agency-client-asset-manifest/SKILL.md)

## Published guides

### [A Reusable Rewarx Skill for Ad Poster Copy Review](https://www.rewarx.com/blogs/rewarx-mcp-skill-ad-poster-copy-review)

A portable SKILL.md workflow for reviewing approved poster copy and producing Rewarx ad posters while preserving exact on-image text. It defines source intake, verbatim comparison, fail and human-review states, tool selection, cost approval, idempotent retries, and output checks around the real rewarx_ad_poster tool.

### [A Rewarx MCP Agent Workflow for Approved Campaign Handoffs](https://www.rewarx.com/blogs/rewarx-mcp-agent-approved-campaign-handoff)

Build a practical Rewarx MCP production queue that turns an approved campaign brief into a governed asset handoff. The workflow uses the ad poster tool to create poster candidates, preserves exact on-image copy, records job IDs and output references, checks job status before retrying, and requires human review before files move to a client or campaign delivery folder.

### [A Rewarx Skill for Agency Client Asset Manifests](https://www.rewarx.com/blogs/rewarx-mcp-skill-client-asset-manifest)

A reusable SKILL.md template for agencies that need a precise, auditable manifest of client, brand, SKU, source-asset, usage, approval, and restricted-data details before creating a Rewarx group-shot asset. It includes operating rules, a complete skill file, a fictional example manifest, a workflow, and checks for the group_shot tool.

### [A Rewarx Skill for Multilingual Listing Image Copy](https://www.rewarx.com/blogs/rewarx-mcp-skill-multilingual-listing-copy)

A reusable SKILL.md workflow for producing approved-locale e-commerce listing image copy with Rewarx ecommerce_detail. It defines source-of-truth controls, approved terminology, translated specification handling, approval gates, image ordering, OCR-based human review, and retry-safe job checks. It supports localized listing image sets without claiming automatic translation accuracy or marketplace compliance.

### [Apply Artwork to Products with Rewarx MCP Mockups](https://www.rewarx.com/blogs/rewarx-mcp-artwork-on-product-mockups)

Use Rewarx MCP’s mockup tool to place supplied artwork onto physical product images, including tote bags and mugs. The workflow requires both source assets, clear placement instructions, controlled angle and resolution settings, and human approval of the resulting mapped artwork before production use.

### [Build Localized Listing Image Sets with Rewarx MCP](https://www.rewarx.com/blogs/rewarx-mcp-localized-listing-image-sets)

Use Rewarx MCP ecommerce_detail to turn product images into localized listing image sets with eight production steps, market-aware themes, optional metadata, controlled copy, and explicit human approval before publishing.

### [Build a Rewarx Skill for Print-on-Demand Mockup Briefs](https://www.rewarx.com/blogs/rewarx-mcp-skill-print-on-demand-mockup)

Create a reusable SKILL.md that turns print-on-demand artwork, product specifications, print-area constraints, and requested views into precise Rewarx mockup briefs. The skill defines a strict artwork/product input contract, separates pattern and product-template inputs, documents the real rewarx_mockup parameters, and adds geometry QA for placement, scale, wrapping, and angle completeness. It includes a complete saveable template, a worked example manifest, decision tables, and launch checks without claiming an official package release or a tested client integration.

### [Build a Rewarx Skill to Preserve Jewelry Product Details](https://www.rewarx.com/blogs/rewarx-mcp-skill-jewelry-detail-guard)

Create a reusable SKILL.md that uses Rewarx Image Retouch to improve jewelry product images without changing protected product facts such as metal color, setting style, stone count, size references, or logos. The skill defines a conservative editing brief, an explicit retouch allowlist, reject criteria for unauthorized alterations, a preflight checklist, and a structured review workflow.

### [Connect Rewarx MCP to Cline for Product Visuals](https://www.rewarx.com/blogs/rewarx-mcp-cline-product-visual-tools)

Connect Rewarx to Cline through the Remote Servers tab or the Cline MCP CLI, discover the mockup tool, and create an apparel product mockup from supplied artwork or a product template photo.

### [Create Product Ad Posters with Rewarx MCP and Approved Copy](https://www.rewarx.com/blogs/rewarx-mcp-ad-poster-approved-copy)

Build production-ready product advertising posters through Rewarx MCP while keeping approved headline, subline, and call-to-action text exact. The workflow separates copy validation from image generation, uses the ad_poster tool schema correctly, checks campaign inputs, and ends with a handoff checklist for the selected assets.

### [Create Product Bundle Group Shots with Rewarx MCP](https://www.rewarx.com/blogs/rewarx-mcp-bundle-group-shot-composition)

Use the Rewarx MCP group_shot tool to compose one commercial image from up to eight supplied product images. A reliable bundle shot requires a complete input manifest, explicit object selections, a named hero subject, controlled composition instructions, and a visual QA gate that rejects missing products, incorrect counts, altered scale, invented parts, or unsupported assembly claims.

### [Design a Multi-SKU Rewarx MCP Catalog Queue](https://www.rewarx.com/blogs/rewarx-mcp-agent-multi-sku-catalog-queue)

A practical agent design for processing multiple SKUs with Rewarx product_photography while preserving one manifest entry and one job ID per SKU, bounding batches, recovering from failed or unknown outcomes, and pausing at approval checkpoints before catalog delivery.

### [Design a Rewarx Agent for Product Image Production](https://www.rewarx.com/blogs/rewarx-agent-product-image-production)

A practical blueprint for agent builders designing a product-image workflow on the Rewarx MCP server. The proposed agent coordinates briefs, cost estimates, generation tools, asynchronous job checks, human review, retries, and publishing gates without implying an independently shipped Rewarx Agent.

### [Direct Model Product Photography with Rewarx MCP](https://www.rewarx.com/blogs/rewarx-mcp-model-photography-shot-brief)

Create a precise model product photography shot brief for Rewarx MCP, mapping a product image, optional model or style reference, pose, framing, environment, lighting, and preservation requirements to the rewarx_model_photography tool. The guide includes an approved shot card, a complete parameter example, a review checklist, and a preservation-focused workflow for campaigns where the product must remain recognizable.

### [How Agencies Can Use Rewarx MCP for Client Image Production](https://www.rewarx.com/blogs/rewarx-mcp-agency-client-image-production)

A practical agency workflow for using Rewarx MCP to plan, estimate, generate, review, and hand off client-ready image production while preserving product truth, brand context, usage rights, and human approval. Connect an MCP-capable client to the Rewarx endpoint once, then run structured prompts for product photography, garment workflows, listing images, mockups, ads, and revisions.

### [How to Match a Product Campaign Style with Rewarx MCP Lookalike](https://www.rewarx.com/blogs/rewarx-mcp-reference-style-product-campaign)

Use Rewarx MCP Lookalike to preserve a product’s identity while transferring the lighting, composition, and atmosphere of a visual reference. The workflow combines a clearly selected product image, a style reference, a focused creative brief, source-control checks, and explicit human approval before delivery.

### [How to Produce a Furniture Brand Group Scene with Rewarx MCP](https://www.rewarx.com/blogs/rewarx-mcp-furniture-brand-scene-production)

Use Rewarx MCP group_shot to combine individual furniture product references into one cohesive room-scene render, while keeping true product dimensions in a separate specification. The workflow covers source preparation, selection and hero designation, scale and material instructions, room composition, generation with group_shot, quality review, and controlled regeneration.

### [How to Use Rewarx MCP for Amazon Listing Image Production](https://www.rewarx.com/blogs/rewarx-mcp-amazon-listing-image-workflow)

A practical agent workflow for using Rewarx MCP to prepare Amazon listing images while preserving real product identity. The process covers account and cost checks, white-background photography, supporting visuals, human review, marketplace checks, and controlled resubmission without claiming guaranteed compliance or automatic publishing.

### [Place Products in Reference Scenes with Rewarx MCP Templates](https://www.rewarx.com/blogs/rewarx-mcp-template-scene-product-placement)

Use Rewarx MCP template_photography to place a supplied product image into a supplied reference scene while preserving the product and matching the scene’s lighting, perspective, props, and composition. The workflow separates template photography from lookalike styling and physical mockup artwork, then maps each source asset to the correct tool input.

### [Remove Product Backgrounds with Rewarx MCP](https://www.rewarx.com/blogs/rewarx-mcp-transparent-product-cutouts)

Use Rewarx MCP background_removal to turn a public product image into either a transparent PNG cutout or a clean solid-colour background, with practical guidance for edge quality, shadows, platform presets, and verification.

### [Retouch Product Photos with Rewarx MCP: Precise Instructions](https://www.rewarx.com/blogs/rewarx-mcp-product-photo-retouch-instructions)

Use Rewarx MCP image_edit to retouch an existing product photo with a targeted, SKU-safe instruction. This guide provides a precise allowlist and blocklist, a reusable workflow, a complete JSON-style example call, review criteria, and four FAQs. It also explains how to preserve product truth and avoid concealing genuine used-item damage.

### [Rewarx MCP Agent Design: Deterministic SKU Variant Identity](https://www.rewarx.com/blogs/rewarx-mcp-agent-sku-variant-identity)

A practical agent design that keeps SKU variants, approved product references, and generated outputs in separate, auditable identities before using Rewarx model photography.

### [Rewarx MCP Ghost Mannequin Workflow for Garment Catalogs](https://www.rewarx.com/blogs/rewarx-mcp-ghost-mannequin-garment-catalog)

A practical workflow for using the Rewarx MCP ghost_mannequin tool to turn garment photographs on a model, mannequin, or hanger into invisible-mannequin catalog images while preserving construction details and controlling angle, background, aspect ratio, resolution, and retry behavior.

### [Rewarx MCP Jewelry Seller Image Production Workflow](https://www.rewarx.com/blogs/rewarx-mcp-jewelry-seller-image-production)

A jewelry-specific production workflow for using Rewarx MCP product photography to create accurate listing and campaign images while controlling scale, prongs, engraving, metal color, reflections, and source-product fidelity.

### [Rewarx MCP Print-on-Demand Store Visuals Workflow](https://www.rewarx.com/blogs/rewarx-mcp-print-on-demand-store-visuals)

Design a practical Rewarx MCP workflow for print-on-demand merchants: map sourced artwork onto an exact product blank, approve a faithful mockup, check print-area and repeat implications, then prepare an advertising poster without treating generated artwork as proof of production accuracy.

### [Rewarx MCP Product Photography Workflow for AI Assistants](https://www.rewarx.com/blogs/rewarx-mcp-product-photography-guide)

A practical guide to using Rewarx MCP for product photography through an AI assistant. Learn how to connect the MCP endpoint, select the appropriate photography tool, check account and estimated cost, submit a controlled job, review its status, and approve outputs before use.

### [Rewarx MCP Shopify Product Image Workflow](https://www.rewarx.com/blogs/rewarx-mcp-shopify-product-image-workflow)

A practical, human-reviewed workflow for using Rewarx MCP to plan and prepare Shopify product imagery from structured SKU inputs. Merchants can move from product briefs and cost estimates to hero, detail, background, lifestyle, mockup, and batch review outputs before human upload approval.

### [Rewarx MCP Workflow for Product Ad Creative and Posters](https://www.rewarx.com/blogs/rewarx-mcp-ad-creative-workflow)

A practical guide for growth teams using Rewarx MCP to turn approved product information and campaign briefs into reviewable ad creative and poster variations. The workflow covers account and cost checks, brief confirmation, generation, job inspection, human review, and publishing approval without inventing performance results or assuming autonomous store publishing.

### [Rewarx MCP Workflows for Cursor and Compatible ChatGPT Connections](https://www.rewarx.com/blogs/rewarx-mcp-cursor-chatgpt-image-workflows)

Use Rewarx MCP in Cursor or a compatible MCP host to plan, estimate, generate, review, and publish commerce images through explicit approvals. This guide covers the remote endpoint, connection concepts, prompt structure, supported image workflows, job checks, and common mistakes without assuming a universal installation button or identical ChatGPT and MCP behavior.

### [Rewarx MCP Workflows for Fashion Model Photos, Virtual Try-On, and Ghost Mannequin Images](https://www.rewarx.com/blogs/rewarx-mcp-fashion-model-try-on-workflow)

A practical guide for fashion teams using Rewarx MCP to choose the right workflow for model photography, AI try-on, and ghost mannequin images while preserving garment details, controlling quantities and spend, and requiring human review before publishing.

### [Rewarx MCP and Google Antigravity Product Visual Workflows](https://www.rewarx.com/blogs/rewarx-mcp-google-antigravity-product-visuals)

A practical guide to connecting the Rewarx MCP server to Google Antigravity and planning product visual jobs through natural-language prompts. It covers illustrative remote Streamable HTTP configuration, authentication, tool selection, cost review, garment and listing-image use cases, and human approval.

### [Rewarx MCP and n8n: A Safe Catalog Image Workflow Design](https://www.rewarx.com/blogs/rewarx-mcp-n8n-catalog-image-workflow-design)

A practical design for connecting n8n to Rewarx MCP for localized catalog image sets, with transport checks, explicit approval gates, idempotent retries, and a complete ecommerce_detail tool manifest.

### [Rewarx MCP for Beauty Brand Product Visuals](https://www.rewarx.com/blogs/rewarx-mcp-beauty-brand-visual-production)

A practical workflow for using Rewarx MCP's ad_poster tool to create beauty brand visuals for cosmetics and perfume, from approved claims and product-image preparation through poster generation, copy handoff, and quality checks.

### [Rewarx MCP in VS Code and GitHub Copilot: A Product-Image Workflow](https://www.rewarx.com/blogs/rewarx-mcp-vscode-copilot-product-image-tools)

A practical guide to connecting the Rewarx MCP server to VS Code or a portable GitHub Copilot harness, then estimating and running a product-photography job with explicit inputs, idempotency, and job verification.

### [Upscale Product Images with Rewarx MCP Without Inventing Detail](https://www.rewarx.com/blogs/rewarx-mcp-product-image-upscale-review)

Use Rewarx MCP image_edit to enlarge an existing product image to 4K, then review the output for edge, logo, label, texture, and text integrity. Enlarging pixels increases output dimensions, but it does not prove that the system recovered or created real product detail that was absent from the source.

### [Use Rewarx MCP in Claude Code for Product Photography](https://www.rewarx.com/blogs/rewarx-mcp-claude-code-product-photography)

A practical workflow for connecting Rewarx MCP to Claude Code, checking account and estimated cost, then generating and reviewing product photography through explicit prompts and job-status checks.

### [Use Rewarx MCP with Gemini CLI for Product Image Tasks](https://www.rewarx.com/blogs/rewarx-mcp-gemini-cli-product-image-tools)

Configure Gemini CLI to connect to the Rewarx MCP server over Streamable HTTP with OAuth, confirm account access with a read-only check, and run a practical product-photography workflow using the source product image, explicit visual controls, an idempotency key, and job status checks.

### [Use Rewarx Product Visual X with a Brand Style Reference](https://www.rewarx.com/blogs/rewarx-mcp-brand-style-product-visual-x)

Create premium product visuals with Rewarx Product Visual X by combining a source product image, an optional Brand Style reference, extra angles, and a precise art-direction prompt. This guide shows the complete MCP workflow, client setup, parameter design, identity checks, and approval criteria.

