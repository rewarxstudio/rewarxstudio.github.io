# Rewarx MCP workflow library

Start with [Rewarx MCP, Skill and Agent workflows](https://www.rewarx.com/lang/en/rewarx-mcp?utm_source=github&utm_medium=referral&utm_campaign=rewarx_mcp_workflows_20261207). Remote MCP endpoint: `https://www.rewarx.com/mcp`.

## Offline tools and additional actual demonstrations

- [Download the offline preflight kit](../downloads/rewarx-mcp-preflight-tools.zip) — CSV planning, bounded validation, log projection, routing, image metadata/alpha inspection and link-view adapter.
- [Source and usage notes](../resources/README.md)
- [Six actual MCP workflow tests](../examples/mcp-six-workflows/README.md) — original inputs, arguments, unmodified outputs, actual credits and candid failed checks.

## Actual MCP execution example

- [Background-removal demonstration: original, arguments and actual output](mcp-cutout-demonstration) — one real job with a CC0 input and a candid review of changed details.

## Downloadable workflow templates

- [Download the workflow starter kit](../downloads/rewarx-mcp-workflow-starter-kit.zip) — six saveable Skill folders and an agent production brief. These are reusable instructions; connect your MCP client before using them.
- [Ad poster copy-review Skill](../skills/rewarx-ad-poster-copy-review/SKILL.md)
- [Print-on-demand mockup Skill](../skills/print-on-demand-mockup-brief/SKILL.md)
- [Agent production brief](../workflows/rewarx-agent-production-brief.md)

For a compatible Codex installation, place an extracted skill folder in your configured skills directory (currently project `.agents/skills/` or user `~/.agents/skills/` as documented by Codex), preserving any existing customized folder. Other clients have their own skill-loading conventions. The files do not install a server, authorize an account or generate images by themselves.

- [multilingual listing image copy](../skills/multilingual-listing-image-copy/SKILL.md)
- [jewelry detail guard](../skills/jewelry-detail-guard/SKILL.md)
- [agency client asset manifest](../skills/agency-client-asset-manifest/SKILL.md)

- [Product launch image prioritization Skill](../skills/prioritize-product-launch-images/SKILL.md) — user-weighted attention ranking, dependency blockers and planning-only mode.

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


## Demand-led workflows and seller tasks

### [Create Stationery Product Previews with MCP Mockups](https://www.rewarx.com/blogs/stationery-mcp-print-design-previews)

Use Rewarx mockups to place supplied stationery artwork onto a specified paper product, create several viewing angles, and review the result for legibility, crop, placement, and cutline-related concerns. The output is a visual product preview, not a verified print proof or color-managed manufacturing file.

### [Refresh Product Campaign Images Without Changing the SKU](https://www.rewarx.com/blogs/refresh-product-campaign-without-changing-sku)

Use Rewarx Lookalike to refresh an evergreen campaign by transferring a reference scene's style, lighting, and composition to an unchanged product image. This workflow preserves the product as the campaign's fixed input while separating approved creative changes from immutable SKU attributes, and it adds versioning, diff review, and retry controls for a controlled launch.

### [How to Budget Credits for an Image Generation MCP Workflow](https://www.rewarx.com/blogs/image-generation-mcp-credit-budget)

Build a practical credit-budget worksheet for Rewarx image-generation workflows by defining the selected tool, resolution, requested image count, and an explicit spending cap before generating anything. The worksheet separates estimates from charged actuals, reserves a contingency for unknown outcomes, and routes every generation through the chosen actual tool. It includes a hypothetical arithmetic example, a reusable budget template, and a checklist for approvals and reconciliation.

### [A Skill for Prioritizing Missing Product Launch Images](https://www.rewarx.com/blogs/product-image-mcp-launch-priority-skill)

A reusable SKILL.md workflow for ranking missing product launch images by buyer-question importance, evidence coverage, and production dependency, then requesting only the selected generation through Rewarx product photography after reference gaps are checked.

### [Create Watch Visuals with MCP Without Changing the Dial](https://www.rewarx.com/blogs/watch-mcp-dial-detail-workflow)

Build a targeted watch-image workflow around one exact reference, protecting the dial, indices, hands, window, logo, material, and strap while clearly distinguishing the known actual time from the time shown in a deliberately changed render. This guide uses Rewarx product photography with explicit art direction, review gates, and a practical validation matrix.

### [MCP Product Photography for Ceramic Tableware and Glaze Detail](https://www.rewarx.com/blogs/ceramic-tableware-mcp-glaze-review)

A practical workflow for using Rewarx product photography with ceramic tableware, preserving the identity of the actual bowl, plate, mug, or serving piece while directing lighting, angle, background, and detail shots. The workflow separates factual item attributes from creative presentation, distinguishes a one-of-a-kind glaze from a representative series, and uses idempotent generation settings for controlled retries.

### [How to Check Product Photo Reference Gaps Before an AI Photo Task](https://www.rewarx.com/blogs/product-photo-reference-gap-check)

A practical reference-coverage workflow for deciding whether three product images contain enough visible information to generate a specific product photograph without inventing unseen details.

### [Show Product Packaging and Included Items Accurately with MCP](https://www.rewarx.com/blogs/product-packaging-mcp-included-items)

A practical workflow for using the Rewarx group_shot tool to document what a product actually ships with: separating the retail box, the manual, and the included accessories from props that are only present in the scene, enforcing an exact item count, and using selections so nothing is invented or silently dropped.

### [Create a Made-to-Order Approval Preview with MCP](https://www.rewarx.com/blogs/made-to-order-mcp-approval-preview)

A practical workflow for producing a made-to-order approval preview by applying buyer-approved artwork to an exact blank product, documenting placement options, and tying the selected version to an order reference without exposing personal data. The workflow uses Rewarx MCP’s mockup tool for visual previews while keeping final production approval as an explicit human decision.

### [Product Image Accessibility Handoff for MCP Outputs](https://www.rewarx.com/blogs/mcp-product-image-accessibility-handoff)

Create a human-reviewable accessibility handoff for an actual Rewarx product photography output, including asset selection, informational versus decorative classification, a draft alt text and long description, commerce context, and clear uncertainty flags.

### [How to Choose a Product Image MCP Server for Ecommerce](https://www.rewarx.com/blogs/choose-product-image-mcp-server)

A vendor-neutral worksheet for comparing product-image MCP servers by input contract, specialized output, transport, authentication, job visibility, cost approval, and human review. Rewarx is included as one mapped example—not as a ranked winner—and the worksheet separates documented facts from claims that still need testing.

### [Prepare Wholesale Buyer Product Previews with Rewarx MCP](https://www.rewarx.com/blogs/wholesale-buyer-mcp-product-previews)

Use Rewarx Group Shot to create a buyer-facing visual preview from actual supplied product images. This workflow separates individual units from the ordered case quantity, states whether packaging is included, identifies the exact specification source, labels visual previews as non-proof, and produces a clear visual order and file list without pretending the preview is a PDF or a substitute for verified product specifications.

### [Build a WooCommerce Product Gallery Delivery Manifest with MCP](https://www.rewarx.com/blogs/woocommerce-mcp-gallery-delivery-manifest)

Use Rewarx product photography to create approved product visuals, then hand them off to a human for WooCommerce upload. Build a delivery manifest that separates the featured Product Image from the ordered gallery, records the source SKU, approved files, and draft alt text, and explains how theme cropping can affect the preview.

### [Build a Product Ad Creative Test Plan with MCP](https://www.rewarx.com/blogs/mcp-ad-creative-test-hypothesis)

Create a controlled product-ad creative test plan around Rewarx Studio’s ad poster tool. Define a hypothesis, hold offer, SKU, audience, and core copy constant, vary one composition or scene variable per candidate, record planned inputs in a manifest, and track actual delivery, spend, and outcomes after the test. The plan produces creative assets and a measurement-ready record; it does not publish ads or establish performance outcomes.

### [Plan Pet Accessory Images with MCP Without Misleading Scale](https://www.rewarx.com/blogs/pet-accessory-mcp-size-and-use-scenes)

Use Rewarx template photography to place a real collar, toy, or other pet accessory into a reference scene while keeping scale, species, and use context explicit. The workflow separates product facts from scene cues, preserves the supplied product artwork, records a size ledger, and defines when an animal may be included and when the accessory should remain the only foreground subject.

### [Listing Image Set or Ad Poster: Which MCP Workflow Do You Need?](https://www.rewarx.com/blogs/listing-image-set-vs-ad-poster-mcp)

Choose between rewarx_ecommerce_detail for localized, information-sequenced product listing images and rewarx_ad_poster for campaign posters with verbatim promotional copy. Compare inputs, outputs, approval criteria, production logic, and practical MCP request examples.

### [Create a Crop Handoff for Product Images Across Placements](https://www.rewarx.com/blogs/mcp-product-image-crop-handoff)

A practical crop-planning workflow for turning a product image into a square, portrait, and landscape handoff without pretending that Rewarx provides a deterministic crop editor or export API. It uses the supported aspect_ratio parameter for generation and defines protected bounds, safe areas, and a reviewer checklist for human cropping.

### [Plan a New Product Launch Image Set with MCP](https://www.rewarx.com/blogs/new-product-launch-mcp-shot-coverage)

A practical five-shot launch plan built around buyer questions, using Rewarx product photography to create missing angles from real source images while preserving accurate product appearance.

### [Etsy Product Images with MCP: Keep the Real Photo, Build Supporting Visuals](https://www.rewarx.com/blogs/etsy-mcp-real-photo-supplement-workflow)

A practical Etsy-specific workflow for separating an item's required real photograph from supporting visuals. The process preserves an immutable source file, records which image may fill each gallery slot, applies only permitted crop, resize, watermark, or format changes to the real-photo requirement, and uses Rewarx image_edit for separately approved supporting edits. It also distinguishes POD mockups, custom or personalized items, and items with item-specific exceptions.

### [Product Mockup or Virtual Try-On: Choose by the Required Inputs](https://www.rewarx.com/blogs/mockup-vs-virtual-try-on-product-mcp)

Choose Rewarx product mockups when artwork must be mapped onto a physical product template, and choose virtual try-on when apparel must be placed on a specific person or generated model. Compare input contracts, intended outputs, preservation checks, and two intersecting T-shirt production workflows using the actual Rewarx MCP tools.

### [Turn One Approved Packshot into a Campaign Asset Plan](https://www.rewarx.com/blogs/packshot-to-campaign-mcp-asset-plan)

A practical workflow for using one approved packshot as the authoritative product source in a Rewarx MCP campaign plan. It maps template photography outputs to hero, style, and poster assets, defines a dependency graph, identifies what cannot be inferred from one view, and provides a selected prompt, generation request, and approval hand-off without implying that a single photograph reveals every angle.

### [TikTok Shop Images with MCP: Listing Assets vs. Ad Creative](https://www.rewarx.com/blogs/tiktok-shop-mcp-listing-vs-ad-assets)

Create a seller-reviewed TikTok Shop image workflow that separates truthful listing assets from promotional posters. Use MCP-based production for the promotional queue, preserve product dimensions, quantity, included accessories, compatibility, materials, and functionality, and keep manual approval before any seller upload.

### [Use MCP for Electronics Product Images Without Inventing Ports](https://www.rewarx.com/blogs/electronics-mcp-port-and-accessory-images)

A practical workflow for creating electronics product photographs with Rewarx MCP while keeping visible ports, cable connectors, included accessories, and included case contents grounded in actual source images or approved product documentation. The central rule is simple: generate the scene from a verified product view, but never treat an AI-imagined rear panel as evidence of port placement or compatibility.

### [Product Image Agent or Manual Editor: Which Workflow Fits?](https://www.rewarx.com/blogs/product-image-agent-vs-manual-editor)

Choose between an agent-assisted product-image workflow and manual editing based on artwork control, SKU repetition, approval boundaries, source fidelity, and operational effort. This guide provides three workflow models, concrete handoff contracts, a break-even worksheet, a practical Rewarx request example, and an approval checklist without claiming measured ROI.

### [MCP Image Briefs for Packaged Food Without Inventing Ingredients](https://www.rewarx.com/blogs/food-packaging-mcp-image-brief)

A practical workflow for creating Rewarx product-photography briefs for packaged food while preserving label accuracy, distinguishing a product photograph from a serving illustration, and avoiding unsupported health or certification claims.

### [Use MCP for Eyewear Images While Preserving Frame Details](https://www.rewarx.com/blogs/eyewear-mcp-frame-detail-workflow)

A practical workflow for creating eyewear imagery with Rewarx Model Photography while protecting the recognizable details of the frame. The guide focuses on product photography, supplied reference images, hinge and temple inspection, lens-tint control, geometry, a frame-part checklist, and concrete rejection examples without promising fit, UV protection, or prescription accuracy.

### [Product Photography vs Model Photography in an MCP Workflow](https://www.rewarx.com/blogs/product-photography-vs-model-photography-mcp)

Choose Rewarx product photography for a product-led commercial image and model photography when the product must interact with a person. Compare the actual input contracts, review visible product accuracy, and use two concrete briefs to route an MCP workflow correctly.

### [Which AI Image Tool Needs a Product Photo, Artwork or Scene Reference?](https://www.rewarx.com/blogs/product-visual-tool-selection-reference-types)

A practical routing guide for choosing Rewarx tools when the required source image changes. It distinguishes artwork applied to a physical product, a product placed into an exact reference scene, and a product styled from a reference image or brand guide.

### [Prepare Product Image URLs for an MCP Workflow](https://www.rewarx.com/blogs/product-image-mcp-source-url-preflight)

A practical handoff guide for preparing product images before calling Rewarx product photography through MCP. It explains when to use a public HTTPS URL or base64, how to assess expiry, redirects, formats, and access control, and how to create a deterministic URL-label manifest without exposing private customer assets.

### [MCP Photo Editing for eBay Used Items Without Hiding Condition](https://www.rewarx.com/blogs/ebay-used-item-mcp-photo-editing)

A conservative Rewarx MCP workflow for editing real photos of used eBay items without replacing them with catalog imagery, concealing wear, or changing what the buyer receives. The workflow uses background_removal with optimize_repair disabled, preserves visible scratches, dents, labels, and serial markings, and maintains a before-and-after condition ledger before files are prepared for manual upload.

### [MCP vs REST API for Product Image Workflows](https://www.rewarx.com/blogs/mcp-vs-rest-api-product-image-workflows)

Choose MCP or application-owned REST integration for product-image automation by comparing tool selection, credential ownership, SKU binding, asynchronous jobs, schema discovery, and operational control. Rewarx provides a remote MCP endpoint for model-selected tools, including product photography, template photography, mockups, and localized ecommerce image sets. This guide provides a decision framework and implementation sequence without assuming a fictional Rewarx REST API.

### [MCP Product Images for Bags: Preserve Hardware and Pockets](https://www.rewarx.com/blogs/bags-mcp-hardware-and-pocket-images)

Create bag product photographs with Rewarx product photography while protecting visible hardware, zipper operation, strap length, pocket construction, and supplied interior views. The workflow combines a controlled shot list, source-reference rules, prompt-based preservation guidance, and an explicit review-and-approval field map so generated images remain useful for product listings without inventing capacity or hidden compartments.

### [AI Product Photo Editing or New Photography: Choose the Right Mode](https://www.rewarx.com/blogs/choose-ai-product-image-editing-mode)

Choose between preserving an existing product photo with AI retouching, recreating the product in a new commercial scene, or removing its background for a reusable cutout. This decision guide compares the actual input contracts of image_edit, product_photography, template_photography, lookalike, and background_removal, then assesses one hypothetical product through all three modes without claiming tested output.


## Integration, validation and delivery guides

### [Map MCP Product Images to Adobe Commerce Image Roles](https://www.rewarx.com/blogs/adobe-commerce-mcp-image-role-import)

Use Rewarx product photography outputs in an operator-reviewed Adobe Commerce CSV export that preserves the required base_image, small_image, thumbnail_image, and additional_images role fields. The workflow keeps image production, role decisions, SKU mapping, ordering, and import validation separate so a creative generation is not mistaken for a completed store import.

### [Check Color Profiles Before Delivering AI Product Images](https://www.rewarx.com/blogs/ai-product-images-color-profile-delivery)

A metadata-first workflow for checking product-image color management with Pillow before delivery. The script reports image mode, embedded ICC profile details, and profile-related warnings without modifying pixels or claiming that physical product color is accurate.

### [Antigravity MCP vs Agent Skills for Commerce Workflows](https://www.rewarx.com/blogs/antigravity-mcp-versus-agent-skills-commerce)

Antigravity MCP and Agent Skills solve different parts of a commerce production workflow: MCP connects external executable tools, while a Skill stores reusable instructions for directing those tools. This guide provides a decision map, a poster-copy scenario using a saved Skill with a connected Rewarx MCP server, and a practical responsibility model for commerce teams.

### [Share a Rewarx MCP Configuration with a Claude Code Team](https://www.rewarx.com/blogs/claude-code-team-mcp-configuration-scope)

A practical guide to sharing a Rewarx MCP server in Claude Code using project scope, a committed .mcp.json file, per-user OAuth authorization, and clear separation between project approval and account authorization.

### [Codex MCP Configuration: Project Scope vs User Scope for Commerce Teams](https://www.rewarx.com/blogs/codex-mcp-project-versus-user-configuration)

Configure Rewarx in Codex without exposing OAuth credentials or unintentionally replacing personal MCP settings. The guide compares project and user scopes, provides minimal TOML and CLI examples, and ends with a safe connection and read-only inventory review.

### [Turn a Product CSV into a Validated MCP Request Plan](https://www.rewarx.com/blogs/csv-to-mcp-product-image-request-plan)

A practical offline recipe for converting a five-column product CSV into a validated JSON request plan for Rewarx product photography. The script uses only Python’s standard library, checks duplicate SKUs and output labels, rejects missing or unsafe image URLs, validates supported aspect ratios, and produces tool arguments without making an MCP call.

### [Display MCP Image Results from a Returned URL](https://www.rewarx.com/blogs/display-mcp-image-results-returned-url)

This guide explains how to display a Rewarx image result returned as JSON text containing an output_url. It separates MCP content blocks from host-rendered links, uses the official MCP result model, and provides a safe output adapter pattern for user-selected, allowlisted HTTPS URLs. A completed public demo receipt is included as evidence, but it is not an MCP-native image preview guarantee.

### [Before Sharing an MCP-Generated Product Image URL](https://www.rewarx.com/blogs/mcp-generated-image-url-sharing-checklist)

A practical checklist for reviewing an MCP-generated product image URL before sending it to a client, publishing it, or storing it in a shared asset record. The workflow separates source-photo rights from generated-asset approval, verifies the delivered file and visible content, checks metadata and exposure, and records the URL without placing account secrets in the asset file.

### [Redact MCP Image Workflow Logs Without Losing Useful Evidence](https://www.rewarx.com/blogs/mcp-image-workflow-log-redaction)

A concrete logging design for MCP image workflows that removes authorization data, image payloads, and customer text while retaining an operation ID, tool name, parameter shape, artifact hash, and result status. Includes a fictional before-and-after record, a portable export filter, and review fixtures for regression testing.

### [Keep Product Copy Separate from MCP Agent Instructions](https://www.rewarx.com/blogs/mcp-product-copy-prompt-injection-boundary)

A practical boundary design for commerce agents that use Rewarx ad_poster: treat catalog descriptions, OCR, and reference captions as untrusted data, extract only explicitly approved facts, and pass only controlled copy to the tool. Includes a benign fixture, validation checklist, and a complete agent policy.

### [Product Mockup Images vs Editable 3D Models in an MCP Workflow](https://www.rewarx.com/blogs/mcp-product-mockups-versus-editable-3d-models)

A practical commissioning guide for deciding whether an MCP workflow needs rendered product mockups or editable 3D assets. It explains the Rewarx mockup image contract, the supplied-artwork-plus-blank workflow, and the limits of perspective images when a client actually needs a mesh, CAD file, Blender project, or dimensionally validated prototype.

### [Audit an Image MCP Tool Inventory Before Generating Anything](https://www.rewarx.com/blogs/mcp-tool-inventory-read-only-smoke-check)

Build a static inventory of Rewarx MCP tools before running any image-generation task. The audit separates tool definitions from executable permission, classifies read-only and output-producing tools, records required inputs and output units, and uses a small JSON artifact that teams can review without depending on an undocumented discovery command.

### [Prepare MCP Images for Google Merchant Center AI Metadata Review](https://www.rewarx.com/blogs/merchant-center-ai-image-metadata-mcp)

A practical workflow for preparing Rewarx-generated product images for Google Merchant Center review, covering image-link roles, AI-origin metadata inspection, output verification, and a human review handoff without claiming automatic approval.

### [Build an Offline Dry Run for MCP Image Requests](https://www.rewarx.com/blogs/offline-mcp-image-dry-run-manifest)

Use a local JSON manifest to validate planned Rewarx product_photography calls before any account-authenticated or paid operation. The artifact checks required image inputs, supported argument names, enum constraints, and the image_url/image_base64 source contract, then emits an audit report that separates schema acceptance from reachability and account validation.

### [Prepare Product Images for a Pinterest Catalog Handoff](https://www.rewarx.com/blogs/pinterest-catalog-image-mcp-handoff)

Use Rewarx product photography to prepare approved product images, then map them into a human-reviewed Pinterest catalog handoff with image_link, factual product data, and landing-page URLs. This workflow prepares assets only; it does not publish Pins or import a catalog.

### [Port a Commerce Skill Between Codex, Claude Code and Antigravity](https://www.rewarx.com/blogs/portable-commerce-skills-codex-claude-antigravity)

A practical guide to separating portable SKILL.md instructions from host-specific discovery paths, MCP registration, authentication, and permissions when moving a Rewarx commerce workflow between Codex, Claude Code, and Antigravity.

### [Test an MCP Tool Router with Commerce Input Fixtures](https://www.rewarx.com/blogs/product-image-mcp-tool-selection-test-fixtures)

Build an offline acceptance harness that routes artwork, product photography, and retouching fixtures to the correct Rewarx MCP tool without making generation calls. The fixture includes machine-readable expectations for tool names, required fields, and missing-input behavior, plus runnable Python and JSON examples.

### [Remote MCP OAuth: Check the Endpoint, Not the Documentation URL](https://www.rewarx.com/blogs/remote-mcp-oauth-endpoint-versus-docs-url)

Use this diagnostic to separate a Rewarx documentation URL from the real remote MCP endpoint, interpret an expected 401 OAuth challenge, and locate protected-resource metadata before attempting a paid product-photography call. The worked read-only workflow checks account access first, then verifies authorization and tool availability without exposing tokens or callback URLs.

### [Shopify MCP vs Image Generation MCP: Two Different Commerce Jobs](https://www.rewarx.com/blogs/shopify-mcp-versus-image-generation-mcp)

Shopify Storefront MCP and a Rewarx image-generation MCP solve different problems: one provides commerce data and cart-oriented capabilities, while the other creates product visuals from supplied images. This guide explains how to inspect server capabilities, route each request correctly, authorize store operations separately, and design a reliable commerce-to-image workflow without assuming that a server name guarantees a particular tool.

### [Shopify Product CSV Image Handoff from MCP Outputs](https://www.rewarx.com/blogs/shopify-product-csv-image-handoff-mcp)

Use Rewarx product photography outputs to prepare an image handoff for an existing Shopify Product CSV without importing into the store, replacing unrelated columns, or guessing CSV headers. The workflow separates image generation, URL hosting, row matching, position assignment, and CSV validation.

### [Streamable HTTP or SSE: Diagnose an MCP Transport Mismatch](https://www.rewarx.com/blogs/streamable-http-sse-mcp-transport-diagnostics)

A practical protocol-level guide for selecting and diagnosing MCP transports. It explains why a remote HTTPS endpoint cannot be treated as a local stdio executable, how to verify whether a client and server truly support Streamable HTTP versus legacy SSE, and how to record hostname, path, authentication challenge, and discovery results without claiming an unauthenticated RPC success.

### [Validate Transparent Product PNGs with an Alpha-Channel Check](https://www.rewarx.com/blogs/transparent-product-png-alpha-check)

A practical, read-only workflow for checking whether a PNG contains usable transparency: inspect the format and alpha extrema, distinguish partial transparency from a fully opaque RGBA image, and review cut-out edges against light and dark backgrounds before accepting the asset.

### [VS Code MCP Workspace Trust and Tool Approval for Rewarx](https://www.rewarx.com/blogs/vscode-mcp-workspace-trust-tool-approval)

A practical administrator review card for adding the Rewarx remote HTTP MCP server in native VS Code, distinguishing workspace configuration trust from individual tool-call approval, and confirming the available Rewarx tool before image production.

### [Map MCP Images to WooCommerce Product Variations Safely](https://www.rewarx.com/blogs/woocommerce-variable-product-image-mcp-mapping)

A practical handoff workflow for mapping Rewarx-generated product images to WooCommerce variable products, with exact parent-attribute and variation fixtures that prevent images from being assigned to the wrong SKU.

## Localized guides

- [Rewarx MCP 产品摄影工作流指南](https://www.rewarx.com/lang/zh/mcp-product-photography-workflow) (zh)
- [AIアシスタント向け Rewarx MCP 商品撮影ワークフローガイド](https://www.rewarx.com/lang/ja/mcp-product-photography-workflow) (ja)
- [Rewarx MCP: Workflow für Produktfotografie](https://www.rewarx.com/lang/de/mcp-product-photography-workflow) (de)
- [Flujo de fotografía de producto con Rewarx MCP para asistentes de IA](https://www.rewarx.com/lang/es/mcp-product-photography-workflow) (es)
- [使用 Rewarx MCP 和获批文案创建产品广告海报](https://www.rewarx.com/lang/zh/mcp-ad-poster-approved-copy) (zh)
- [Rewarx MCPで承認済みコピーの商品広告ポスターを作成する方法](https://www.rewarx.com/lang/ja/mcp-ad-poster-approved-copy) (ja)
- [Produktanzeigen mit Rewarx MCP und freigegebenem Copy erstellen](https://www.rewarx.com/lang/de/mcp-ad-poster-approved-copy) (de)
- [Crea carteles publicitarios de producto con Rewarx MCP y copy aprobado](https://www.rewarx.com/lang/es/mcp-ad-poster-approved-copy) (es)
- [MCP 与 REST API：商品图片工作流如何选择](https://www.rewarx.com/lang/zh/mcp-versus-rest-api-workflow) (zh)
- [商品画像ワークフローのMCPとREST APIの比較](https://www.rewarx.com/lang/ja/mcp-versus-rest-api-workflow) (ja)
- [MCP vs. REST-API für Produktbild-Workflows](https://www.rewarx.com/lang/de/mcp-versus-rest-api-workflow) (de)
- [MCP frente a REST API para flujos de imágenes de producto](https://www.rewarx.com/lang/es/mcp-versus-rest-api-workflow) (es)
