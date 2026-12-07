# Rewarx MCP background-removal demonstration

[Connect Rewarx MCP](https://www.rewarx.com/lang/en/rewarx-mcp?utm_source=github&utm_medium=referral&utm_campaign=rewarx_mcp_workflows_20261207) · [Workflow library](mcp-workflow-library)

This is one real connected-tool execution on a public-domain reference photograph, not a customer case study or a conversion test. The request returned one completed image and reported 1 credit used. No generation retry was made.

## Source and result

Source: “Mug image.jpg” by Mohanraj55, [Wikimedia Commons source and CC0 declaration](https://commons.wikimedia.org/wiki/File:Mug_image.jpg). The source is a photograph of a pale plastic mug with green markings, a handle and a pouring lip.

![CC0 source photograph of the green-marked mug](../assets/mcp-demo/source.jpg)

![Actual output from the single Rewarx MCP background-removal request](../assets/mcp-demo/output.png)

The original patterned fabric and wall are replaced by a pale background. The mug's principal outline, pouring lip, green handle and major markings remain recognizable. Framing, shadows, color rendering and some fine details changed. Disabling lighting and repair options is a request setting, not a guarantee of unchanged product pixels. A condition-sensitive listing still needs a side-by-side check and may need the untouched original.

## Executed arguments

The following records the connected-tool invocation. The returned job receipt does not echo every request flag.

```json
{
  "image_url": "https://upload.wikimedia.org/wikipedia/commons/0/00/Mug_image.jpg",
  "aspect_ratio": "3:4",
  "resolution": "1K",
  "bg_id": "white",
  "platform": "none",
  "is_transparent": false,
  "focus_subject": "The entire pale translucent plastic mug with green stripes and its green handle and pouring lip. Keep the exact visible shape, green marks, surface wear and discoloration. Remove only the patterned fabric and wall background; do not clean or repair the mug.",
  "optimize_lighting": false,
  "optimize_repair": false,
  "preserve_edges": true,
  "idempotency_key": "rewarx-mcp-cc0-mug-condition-cutout-v1"
}
```

## Returned result

```json
{
  "success": true,
  "job_id": "mcp_e5ec1807-8609-4ef3-a418-eded921788dd",
  "status": "done",
  "output_url": "https://cdn.rewarx.com/photos/original/1796650873709_2334200a.png",
  "images_generated": 1,
  "images_requested": 1,
  "credits_used": 1,
  "resolution": "1K",
  "aspect_ratio": "3:4"
}
```

The actual output is 896 × 1200 pixels; the request selected the tool's 1K resolution and 3:4 aspect-ratio options. One successful sample does not establish a general success rate, a speed benchmark, exact pixel preservation, or marketplace approval.

[See Rewarx MCP tools and connection instructions](https://www.rewarx.com/lang/en/rewarx-mcp?utm_source=github&utm_medium=referral&utm_campaign=rewarx_mcp_workflows_20261207).
