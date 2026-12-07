# Six actual Rewarx MCP image workflow tests

[Connect Rewarx MCP](https://www.rewarx.com/lang/en/rewarx-mcp) · [Workflow guides](../../docs/mcp-workflow-library.md)

Six calls returned six outputs, using8 credits in total, with zero generation retries. These are candid demonstrations, not six approved commercial assets. Outputs are unchanged. The source photos are CC0 fixtures; the DEMO artwork is original. See [source credits and licenses](source-licenses.json). The person is synthetic; there is no real endorsement.

Product identity, exact copy and geometry can change despite preservation instructions. Keep human comparison against source files. No manufacturing, marketplace approval or conversion result is established.

## product-photography

**Review: CHANGES_DISCLOSED_NOT_FIDELITY_PASS**

Bright light studio packshot, one complete green-marked mug, original patterned fabric/wall removed.

Pouring lip, open rim, green hanging handle, tapered body and curved grooves recognizably retained; lower camera elevation changes visible interior. Green streak shapes/intensity, mottling/wear and fine surface geometry differ.

Cannot claim exact source-surface, marking or wear preservation; requested angle front produces a new viewpoint versus original elevated photo.

Credits: 1; SHA256: `d95d51aac2c1fceb72d730c0de6f716a13f9f7f110047f431ea045903a527c36`.

[Request](product-photography/request.json) · [Actual result receipt](product-photography/result.json) · [Unchanged output](product-photography/output.png)

![Actual generated product-photography demonstration](product-photography/output.png)

## mockup

**Review: CONCEPT_PREVIEW_WITH_CHANGES**

DEMO artwork applied to outer front of a cup with misty mountain scene retained.

Square-loop right handle and cylindrical body recognizable; output cup is whiter/smoother than warm cream/beige source. Framing/camera angle and background layout changed.

Exact DEMO letters preserved by visual reading; border/underline bend with surface and are not pixel-identical. · Usable as concept preview only; not proof of manufactured print or exact product color/geometry.

Credits: 1; SHA256: `a3fbc8874680a353c0a4fb6c3bfcc739e8a30abeaa25297ca94d0f6c638d3801`.

[Request](mockup/request.json) · [Actual result receipt](mockup/result.json) · [Unchanged output](mockup/output.png)

![Actual generated mockup demonstration](mockup/output.png)

## ad-poster

**Review: FAIL_EXACT_COPY_GATE**

Cream poster with readable headline/subline/CTA and floating mug plus soft shadow.

Green mug, pouring lip and right handle recognizable, close to original elevated pose; minor surface/color/geometry changes remain.

Extra visible wordmark/logo prevents exact-copy-only PASS even though the three specified strings match. · Do not present the extra logo as an approved supplied brand asset.

Credits: 2; SHA256: `42cd7a36dceb482939db6ffc6f304c53cc318e8c8216518b1ef5f1591af397bb`.

[Request](ad-poster/request.json) · [Actual result receipt](ad-poster/result.json) · [Unchanged output](ad-poster/output.png)

![Actual generated ad-poster demonstration](ad-poster/output.png)

## model-photography

**Review: FAIL_UNSUPPORTED_PRODUCT_CODE**

Synthetic adult-presenting model holds a green-marked mug with one hand beneath base and other at handle in neutral interior.

Mug identity recognizable but green markings are smoother/brighter, grooves and wear differ; handle partly occluded by hand, so whole mug is not fully visible as requested.

Invented JUG-42 must be publicly disclosed as a failed factual element, not an actual SKU. · Synthetic disclosure does not establish a real endorsement or verified physical scale. · No approval for product-accurate commercial use.

Credits: 1; SHA256: `fad3471b3b3ee0299fd7a4ba2b645a48c53e8d83465a7773cbdd82a85a19f7d7`.

[Request](model-photography/request.json) · [Actual result receipt](model-photography/result.json) · [Unchanged output](model-photography/output.png)

![Actual generated model-photography demonstration](model-photography/output.png)

## group-shot

**Review: COMPOSITION_WORKS_IDENTITY_CHANGED**

Two mugs side by side on neutral gray surface, green mug left and cream cup right; mountains/original backgrounds removed.

Distinctive left pouring lip/green hanging handle and right squared-loop handle recognizable. Green mug is substantially smoother/more opaque and saturated, with redistributed green streaks and altered groove/detail rendering. White-source cup remains warm beige, body/rim/foot and handle are reinterpreted.

Count and arrangement meet request, but preserve-silhouette/detail instruction is not established as exact. · Unsuitable as evidence of exact colorway, surface condition or relative size.

Credits: 2; SHA256: `5b717f8cf092e80172232df432e8e8f3e4e9e040d8a05ab31fffabfd2e7c29c4`.

[Request](group-shot/request.json) · [Actual result receipt](group-shot/result.json) · [Unchanged output](group-shot/output.png)

![Actual generated group-shot demonstration](group-shot/output.png)

## listing-hero

**Review: FAIL_CONTROLLED_COPY_SCOPE**

One green mug hero on neutral background with large headline and additional subtitle/footer.

Pouring lip/right handle recognizable; camera elevation changed, surface grooves/wear and green markings altered, mug made smoother and more contrasted.

Do not describe this as strict approved-copy preservation. copywriting_hook is not a verbatim renderer. · This custom-site demonstration hero is not automatically Merchant Center eligible; overlay text is separate from feed requirements.

Credits: 1; SHA256: `1c361c375d21a80d777578f3a000a7410939f9167674c0136a68a459b470d5f8`.

[Request](listing-hero/request.json) · [Actual result receipt](listing-hero/result.json) · [Unchanged output](listing-hero/output.jpg)

![Actual generated listing-hero demonstration](listing-hero/output.jpg)

## Metadata observations

Five PNG outputs contain the observed embedded-XMP DigitalSourceType trainedAlgorithmicMedia. The listing-hero JPEG had no such field in readable XMP. This is a limited readout, not a full IPTC/C2PA audit or Merchant Center acceptance. The first attempt lacked an optional parser dependency and was correctly treated as unreadable; the readout linked here uses the installed parser.

[Actual XMP readout](xmp-readout.json) · [Rewarx MCP](https://www.rewarx.com/lang/en/rewarx-mcp)
