"""
Reference Solutions: Visual Data Exploration
Instructor: Ronit | Assignee: Arun Gupta
"""
from collections import Counter, defaultdict
from pathlib import Path


def histogram_bins(values: list[float], num_bins: int = 6) -> list[tuple[float, float, int]]:
    if not values or num_bins < 1:
        raise ValueError("Invalid input")
    lo, hi = min(values), max(values)
    width = (hi - lo) / num_bins if hi > lo else 1.0
    counts = [0] * num_bins
    for v in values:
        idx = int((v - lo) / width)
        idx = min(max(idx, 0), num_bins - 1)
        counts[idx] += 1
    return [(round(lo + i * width, 2), round(lo + (i + 1) * width, 2), counts[i]) for i in range(num_bins)]


def bar_chart_counts(records: list[dict], cat_col: str) -> dict[str, int]:
    return dict(Counter(r[cat_col] for r in records))


def _quantile(s: list[float], q: float) -> float:
    pos = (len(s) - 1) * q
    lo = int(pos)
    hi = min(lo + 1, len(s) - 1)
    return s[lo] + (pos - lo) * (s[hi] - s[lo])


def grouped_boxplot_stats(records: list[dict], cat_col: str, num_col: str) -> dict[str, dict]:
    buckets = defaultdict(list)
    for r in records:
        buckets[r[cat_col]].append(float(r[num_col]))
    out = {}
    for k, vals in buckets.items():
        s = sorted(vals)
        out[k] = {
            "min": s[0],
            "q1": round(_quantile(s, 0.25), 2),
            "median": round(_quantile(s, 0.5), 2),
            "q3": round(_quantile(s, 0.75), 2),
            "max": s[-1],
        }
    return out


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
        f'<text x="{w/2}" y="26" text-anchor="middle" font-family="sans-serif" font-size="16" font-weight="bold">{title}</text>'
        f'<line x1="{pad}" y1="{h-pad}" x2="{w-pad}" y2="{h-pad}" stroke="#94A3B8" stroke-width="1.5"/>'
        f'<line x1="{pad}" y1="{pad}" x2="{pad}" y2="{h-pad}" stroke="#94A3B8" stroke-width="1.5"/>'
        + "".join(circles)
        + "</svg>"
    )
    out_path.write_text(svg, encoding="utf-8")
    return out_path
