# ## TL-VIZ-403: Diagnostic Scatter Plot SVG Renderer
# **Story Points:** 5 | **Timebox:** 25 mins | **File:** `starter_viz.py`

# Implement `render_scatter_svg(x, y, title, out_path)`:
# - Render a clean 640x380 SVG scatter plot with `<circle>` markers for every `(study_hours, exam_score)` point and save to `out_path`.
import pandas as pd 
import matplotlib as plt
from pathlib import Path
data  = pd.read_csv('D:/Python Data Handling TL/python-data-handling/04-visual-data-exploration/data/student_performance_viz.csv')
def render_scatter_svg(x: list[float], y: list[float], title: str, out_path: Path) -> Path:
    w, h, pad = 640, 380, 48
    plot_w, plot_h = w - 2 * pad, h - 2 * pad
    min_x, max_x = min(x), max(x)
    min_y, max_y = min(y), max(y)
    dx = max_x - min_x or 1.0
    dy = max_y - min_y or 1.0
    circles = []
    for xi, yi in zip(x, y):
        cx = pad + ((xi - min_x) / dx) * plot_w
        cy = h - pad - ((yi - min_y) / dy) * plot_h
        circles.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="5" fill="#7C3AED" opacity="0.85"/>')
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
        f'<rect width="{w}" height="{h}" fill="#FFFFFF"/>'
        + "".join(circles)
        + "</svg>"
    )
    out_path.write_text(svg, encoding="utf-8")
    return out_path

result = render_scatter_svg(
    data["study_hours"].tolist(),
    data["exam_score"].tolist(),
    "Study Hours vs Exam Score",
    Path("scatter_plot.svg")
)
print("SVG file created successfully!")
print("File location:", result.resolve())