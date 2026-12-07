# Rewarx Studio — product imagery for commerce

Rewarx provides browser-based tools for creating and reviewing product imagery. This repository is the public developer and integration entry point. Start with the [official Rewarx website](https://www.rewarx.com/) and the [API access page](https://www.rewarx.com/tools/rewarx-api.html).

## Product workflows

- [Product photography studio](https://www.rewarx.com/tools/photography-studio.html)
- [Background removal](https://www.rewarx.com/tools/ai-background-remover.html)
- [Model studio](https://www.rewarx.com/tools/model-studio.html)
- [Mockup generator](https://www.rewarx.com/tools/mockup-generator.html)

Check the output against your actual product, store requirements, and usage rights before publishing it. Generated imagery alone does not establish marketplace compliance.

## Rewarx MCP for Codex

The remote MCP connection at `https://www.rewarx.com/mcp` supports Streamable HTTP and browser OAuth. It was verified in Codex on December 7, 2026 with an account read and one completed image generation. This is separate from the earlier withdrawn REST API documentation below.

- [MCP setup, use cases and FAQ](docs/rewarx-mcp.md)
- [Installable Codex plugin package](plugins/rewarx-studio/README.md)
- [Public tool inventory](plugins/rewarx-studio/docs/tool-inventory.json)
- [Verification scope and untested paths](plugins/rewarx-studio/docs/verification.md)

```sh
codex mcp add rewarx --url https://www.rewarx.com/mcp
codex mcp login rewarx
```

Start safely: “Check my Rewarx account credits without generating an image.” Generation uses Rewarx credits; estimate and approve cost before creating images. Product images and prompts are processed by Rewarx. Review outputs before commercial use.

## Developer access

The previous repository documentation included an incorrect API hostname. It has been withdrawn. The public site currently does not provide a verified base URL and request schema for a runnable integration. See the [API access page](https://www.rewarx.com/tools/rewarx-api.html) or contact [studio@rewarx.com](mailto:studio@rewarx.com) for current integration details. Do not send credentials or product images to the former hostname.

The [integration guide](docs/api-quickstart.md) lists what to verify before connecting a production catalog. Code samples will return once an endpoint, authentication method, input format, and response contract have been confirmed against the live service.

## Feedback

If a developer guide or product link is incorrect, open a GitHub issue with the URL and expected behavior. Do not include API keys, merchant identifiers, or customer images in a public issue.
