from pathlib import Path
from playwright.sync_api import sync_playwright

REPO = Path(r"C:\Users\admin\Downloads\Legacy_final")
DIAGRAMS_DIR = REPO / "docs" / "final_report" / "diagrams"
MERMAID_JS = (REPO / "frontend" / "node_modules" / "mermaid" / "dist" / "mermaid.min.js").read_text(encoding="utf-8")

HTML_TEMPLATE = """<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8" />
<style>
  body { margin: 0; padding: 24px; background: #ffffff; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; }
  #container { display: block; width: 1500px; }
  #container svg { display: block; height: auto !important; }
</style>
</head>
<body>
<div id="container"></div>
<script>__MERMAID_JS__</script>
<script>
mermaid.initialize({
  startOnLoad: false,
  theme: 'default',
  securityLevel: 'loose',
  flowchart: { useMaxWidth: false, htmlLabels: true },
  sequence: { useMaxWidth: false },
  er: { useMaxWidth: false }
});
window.renderDiagram = async (code) => {
  const { svg } = await mermaid.render('mmd-svg-' + Math.random().toString(36).slice(2), code);
  const cont = document.getElementById('container');
  cont.innerHTML = svg;
  const el = cont.querySelector('svg');
  const vb = el.getAttribute('viewBox');
  let targetW = 1200;
  if (vb) {
    const parts = vb.trim().split(/\\s+/).map(Number);
    if (parts.length === 4 && parts[2] > 0) {
      targetW = Math.max(900, Math.min(1500, Math.ceil(parts[2] * 1.25)));
    }
  }
  el.style.maxWidth = 'none';
  el.style.width = targetW + 'px';
  el.removeAttribute('height');
  const rect = el.getBoundingClientRect();
  return { svg, width: Math.ceil(rect.width), height: Math.ceil(rect.height) };
};
</script>
</body>
</html>
"""


def main():
    mmd_files = sorted(DIAGRAMS_DIR.glob("*.mmd"))
    html = HTML_TEMPLATE.replace("__MERMAID_JS__", MERMAID_JS)
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="msedge", headless=True)
        context = browser.new_context(viewport={"width": 1700, "height": 2200}, device_scale_factor=2)
        page = context.new_page()
        page.set_content(html)

        for mmd in mmd_files:
            code = mmd.read_text(encoding="utf-8")
            res = page.evaluate("code => window.renderDiagram(code)", code)
            svg_path = mmd.with_suffix(".svg")
            png_path = mmd.with_suffix(".png")
            svg_path.write_text(res["svg"], encoding="utf-8")
            container = page.locator("#container svg")
            container.screenshot(path=str(png_path))
            print(f"[RENDERED] {mmd.name} -> {png_path.name} ({res['width']}x{res['height']})", flush=True)

        browser.close()


if __name__ == "__main__":
    main()
