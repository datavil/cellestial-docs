"""Build the performance pipeline sketch: python design/performance/build.py sphinx/_static/performance.svg

Numbers are measured on cl.datasets.bone_marrow() with cl.umap(data, "sample"):
the AnnData is 17,041 x 23,427 with 26 obs columns and 3 embeddings, the plot
frame is 17,041 x 8 (Barcode, sample, two dimensions of each embedding).
"""

import random
import sys

random.seed(11)
CW, CH_, M, G = 272, 300, 20, 40
out = []
add = out.append


def text(x, y, s, cls, anchor="start"):
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    add(f'<text x="{x:.1f}" y="{y:.1f}" class="{cls}" text-anchor="{anchor}">{s}</text>')


def bar(x, y, w, h, cls):
    add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="1" class="{cls}"/>')


def card(i, x, y, head, note, stat):
    add(f'<rect x="{x}" y="{y}" width="{CW}" height="{CH_}" rx="14" class="pr-card"/>')
    text(x + 24, y + 36, f"0{i}", "pr-num")
    text(x + 24, y + 64, head, "pr-title")
    text(x + 24, y + 86, note, "pr-note")
    add(f'<line x1="{x + 24}" y1="{y + 252}" x2="{x + CW - 24}" y2="{y + 252}" class="pr-rule"/>')
    text(x + 24, y + 278, stat, "pr-stat")


def anndata(x, y):
    top, h = y + 112, 112
    bar(x + 24, top, 4, h, "pr-k")  # obs_names, the barcode
    for k in range(26):  # obs columns, one of them is the key
        bar(x + 31 + k * 3.5, top, 2.5, h, "pr-o" if k == 3 else "pr-off")
    add(f'<rect x="{x + 130}" y="{top}" width="56" height="{h}" rx="2" class="pr-matrix"/>')
    for group in range(3):  # obsm embeddings, two dimensions of each are used
        for k in range(4):
            gx = x + 194 + group * 18 + k * 3.5
            bar(gx, top, 2.5, h, "pr-b" if k < 2 else "pr-off")
    text(x + 31, top + h + 18, "obs", "pr-label")
    text(x + 158, top + h + 18, "X", "pr-label", "middle")
    text(x + 194, top + h + 18, "obsm", "pr-label")


def frame(x, y):
    top, h = y + 112, 112
    bar(x + 24, top, 14, h, "pr-k")  # Barcode
    bar(x + 44, top, 14, h, "pr-o")  # the key
    for group in range(3):  # two dimensions of each embedding
        for k in range(2):
            bar(x + 76 + group * 44 + k * 20, top, 14, h, "pr-b")
    text(x + 24, top + h + 18, "id", "pr-label")
    text(x + 44, top + h + 18, "key", "pr-label")
    text(x + 76, top + h + 18, "2 dims × 3 embeddings", "pr-label")


def plot(x, y):
    size, px, py = 132, x + (CW - 132) / 2, y + 104
    add(f'<rect x="{px:.1f}" y="{py}" width="{size}" height="{size}" rx="6" class="pr-plot"/>')
    for cx, cy, cls in [(0.3, 0.35, "pr-o"), (0.68, 0.4, "pr-b"), (0.47, 0.72, "pr-k")]:
        for _ in range(16):
            dx = px + size * (cx + random.gauss(0, 0.085))
            dy = py + size * (cy + random.gauss(0, 0.075))
            add(f'<circle cx="{dx:.1f}" cy="{dy:.1f}" r="{2.4 * random.uniform(0.6, 1.2):.2f}" class="{cls}"/>')


def arrow(x1, y1, x2, y2):
    add(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" class="pr-arrow"/>')
    if y1 == y2:
        add(f'<path d="M{x2 - 7},{y2 - 4} L{x2},{y2} L{x2 - 7},{y2 + 4}" class="pr-arrow"/>')
    else:
        add(f'<path d="M{x2 - 4},{y2 - 7} L{x2},{y2} L{x2 + 4},{y2 - 7}" class="pr-arrow"/>')


def sketch(wide, cls):
    if wide:
        at = [(M + i * (CW + G), M) for i in range(3)]
        w, h = 2 * M + 3 * CW + 2 * G, 2 * M + CH_
    else:
        at = [(M, M + i * (CH_ + G)) for i in range(3)]
        w, h = 2 * M + CW, 2 * M + 3 * CH_ + 2 * G
    add(f'<svg class="cl-sketch {cls}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" role="img" '
        'aria-label="AnnData to a narrow Polars frame to a ggrust plot">')
    stages = [
        ("AnnData", "as loaded", "17,041 × 23,427 + metadata", anndata),
        ("Polars frame", "only what is plotted", "17,041 × 8", frame),
        ("ggrust", "rendered in Rust", "PlotSpec", plot),
    ]
    for i, ((x, y), (head, note, stat, draw)) in enumerate(zip(at, stages), start=1):
        card(i, x, y, head, note, stat)
        draw(x, y)
    for (x1, y1), (x2, y2) in zip(at, at[1:]):
        if wide:
            arrow(x1 + CW + 8, y1 + 168, x2 - 8, y2 + 168)
        else:
            arrow(x1 + CW / 2, y1 + CH_ + 8, x2 + CW / 2, y2 - 8)
    add("</svg>")


sketch(True, "cl-sketch-wide")
sketch(False, "cl-sketch-narrow")
open(sys.argv[1], "w").write("\n".join(out) + "\n")
