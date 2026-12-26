"""Isolated Streamlit entry point for the MSFT visual fixture."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from market_lens.ui import DESIGN, render


def asset(name):
    return (DESIGN / name).read_text(encoding="utf-8")


# The auto-sized iframe includes the full page. Use the viewport for chart height.
viewport = """<script>
function sizeChart() {
    document.getElementById("plot").style.height = `clamp(230px, ${parent.innerHeight / 4}px, 390px)`;
}
sizeChart();
window.addEventListener("resize", sizeChart);
</script>"""

render(asset("index.html")
       .replace('<link rel="stylesheet" href="style.css">', f'<style>{asset("style.css")}</style>')
       .replace('<script src="demo.js"></script>', viewport + f'<script>{asset("demo.js")}</script>'))
