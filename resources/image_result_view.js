const allowedOrigins = new Set(["https://cdn.rewarx.com"]);
function imageResultView(result, selectedByUser = false) {
  let payload = result;
  if (typeof result === "string") {
    try { payload = JSON.parse(result); }
    catch { return { kind: "text", text: result }; }
  }
  if (!payload || typeof payload !== "object" ||
      typeof payload.output_url !== "string") {
    return { kind: "standard", result }; // preserve normal host fallback
  }
  let url;
  try { url = new URL(payload.output_url); }
  catch { return { kind: "text", text: "Image URL could not be validated." }; }
  if (url.protocol !== "https:" || url.username || url.password ||
      !allowedOrigins.has(url.origin)) {
    return { kind: "text", text: "Image URL was not approved for display." };
  }
  if (selectedByUser !== true) return { kind: "pending", label: "Select to open the image." };
  return { kind: "link", href: url.href, label: "Open generated image" };
}

module.exports={imageResultView};
