"""Toy band plot for a LiF-like periodic potential.

This dependency-free version writes an SVG so the portfolio has a reproducible
artifact even before a full NumPy/DFT environment is installed.
"""

from pathlib import Path
import math


def main() -> None:
    results = Path(__file__).resolve().parents[1] / "results"
    results.mkdir(exist_ok=True)
    width, height = 720, 420
    margin = 46
    ks = [(-math.pi + 2 * math.pi * i / 180) for i in range(181)]
    bands = []
    for band in range(6):
        values = []
        for k in ks:
            folded = min((k + 2 * math.pi * n) ** 2 for n in range(-2, 3))
            gap = 0.18 * (band + 1) * (1.0 + 0.2 * math.cos(2 * k))
            values.append(0.28 * folded + band * 1.15 + gap)
        bands.append(values)
    ymin = min(min(b) for b in bands)
    ymax = max(max(b) for b in bands)

    def xy(i: int, y: float) -> tuple[float, float]:
        xpix = margin + (width - 2 * margin) * i / (len(ks) - 1)
        ypix = height - margin - (height - 2 * margin) * (y - ymin) / (ymax - ymin)
        return xpix, ypix

    lines = []
    for band in bands:
        pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in (xy(i, val) for i, val in enumerate(band)))
        lines.append(f'<polyline points="{pts}" fill="none" stroke="#1d5f7a" stroke-width="2"/>')
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
<rect width="100%" height="100%" fill="#f7f8f4"/>
<line x1="{margin}" y1="{height-margin}" x2="{width-margin}" y2="{height-margin}" stroke="#17201b"/>
<line x1="{margin}" y1="{margin}" x2="{margin}" y2="{height-margin}" stroke="#17201b"/>
<text x="{width/2}" y="28" text-anchor="middle" font-family="Arial" font-size="18">LiF toy band structure</text>
<text x="{width/2}" y="{height-12}" text-anchor="middle" font-family="Arial" font-size="13">k path</text>
<text x="18" y="{height/2}" transform="rotate(-90 18 {height/2})" text-anchor="middle" font-family="Arial" font-size="13">energy</text>
{''.join(lines)}
</svg>
"""
    (results / "lif_bands.svg").write_text(svg, encoding="utf-8")


if __name__ == "__main__":
    main()
