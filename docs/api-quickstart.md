# Rewarx developer integration guide

**Assistant integration:** [Rewarx MCP setup and workflows](https://www.rewarx.com/lang/en/rewarx-mcp)

Use the remote MCP endpoint `https://www.rewarx.com/mcp` with Streamable HTTP and OAuth 2.1. See the [README connection commands](../README.md#rewarx-mcp-for-codex-claude-code-and-compatible-assistants) and [product photography guide](https://www.rewarx.com/blogs/rewarx-mcp-product-photography-guide).

**REST access enquiries:** [Rewarx API access page](https://www.rewarx.com/tools/rewarx-api.html)

An earlier version of this guide listed `api.rewarxstudio.com` as an API host. That address was incorrect. It is not an integration endpoint and must not receive API keys or product images. The official website is the current contact and access route; a verified machine API base URL is not published here.

## Before an integration

1. Request the current API documentation and access details through the [official website](https://www.rewarx.com/tools/rewarx-api.html) or [studio@rewarx.com](mailto:studio@rewarx.com).
2. Confirm the exact endpoint, authentication method, supported operations, request fields, response schema, error behavior, rate limits, and test environment with Rewarx.
3. Start with one product image you own or may process. Keep credentials in a secret store or environment variables, never in a repository or URL.
4. Verify the returned image against the source product, including color, material, shape, included items, text, and variant identity. Check applicable marketplace rules yourself before publication.
5. Record request and result identifiers for support, but keep customer and merchant data out of public GitHub issues.

The earlier Python and Node.js samples were removed because they targeted the incorrect host and asserted an unverified request contract. A working example will be added after the live API contract is confirmed.
