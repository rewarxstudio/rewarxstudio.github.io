# Offline commerce MCP preflight utilities

[Connect Rewarx MCP](https://www.rewarx.com/lang/en/rewarx-mcp). These project-authored helpers do not call a network, generate images, authenticate a client, import products or publish to a store.

Python3 standard library supports CSV planning, bounded product-photography manifest validation, log projection, routing and a precise current-Shopify-export row patch. Image inspection additionally requires Pillow; it reads metadata/effective alpha only and does not change files or assess physical color fidelity. The JavaScript adapter returns link-view data; its host must implement safe text/link rendering and actual user selection. It does not fetch images or inspect redirects.

```sh
python3 commerce_mcp_preflight.py csv-plan example-products.csv
python3 commerce_mcp_preflight.py lint-plan example-plan.json
python3 commerce_mcp_preflight.py redact-log example-log.json
python3 commerce_mcp_preflight.py route example-route.json
python3 commerce_mcp_preflight.py inspect-image /path/to/your/image.png
```

All example domains/assets are placeholders; URL validation is syntax only. The validator supports product photography only, with explicit stronger local policies (one source form; unique nonempty idempotency keys). The router tests deterministic input handling, not an LLM or image quality. Log projection is a bounded typed diagnostic policy, not proof that arbitrary historical records contain no secrets. Review exports before sharing. The 17-tool inventory is a dated snapshot of connected descriptors, not permission to execute them. Conditional source summaries are nonexhaustive; inspect full_contract before production use.

Initial QA exercised57 cases; two key-identity checks and16 adapter cases were reviewed separately. No new paid calls were made by these utilities.
