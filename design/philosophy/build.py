"""Build the design-principles sketch: python design/philosophy/build.py sphinx/_static/philosophy.svg"""

import random
import sys

random.seed(7)
W, H, PW, PH, M, G = 944, 624, 440, 280, 20, 24
out = []
add = out.append
CH = 7.25  # DM Mono advance at 12px


def text(x, y, s, cls, anchor="start"):
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    add(f'<text x="{x:.1f}" y="{y:.1f}" class="{cls}" text-anchor="{anchor}">{s}</text>')


def chip(x, y, s, cls="pr-chip", plus=False):
    w = len(s) * CH + 20 + (14 if plus else 0)
    add(f'<rect x="{x}" y="{y}" width="{w:.1f}" height="26" rx="7" class="{cls}"/>')
    tx = x + 10
    if plus:
        text(tx, y + 17.5, "+", "pr-plus")
        tx += 14
    text(tx, y + 17.5, s, "pr-code")
    return x + w


def struck(x, y, s):
    text(x, y, s, "pr-code pr-faint")
    add(f'<line x1="{x - 2}" y1="{y - 4}" x2="{x + len(s) * CH + 2:.1f}" y2="{y - 4}" class="pr-strike"/>')


def arrow(x1, y, x2):
    add(f'<line x1="{x1}" y1="{y}" x2="{x2 - 6}" y2="{y}" class="pr-arrow"/>')
    add(f'<path d="M{x2 - 7},{y - 4} L{x2},{y} L{x2 - 7},{y + 4}" class="pr-arrow"/>')


def scatter(x, y, size, n, r):
    """A tiny UMAP: three clusters in the logo colors."""
    add(f'<rect x="{x}" y="{y}" width="{size}" height="{size}" rx="6" class="pr-plot"/>')
    centres = [(0.32, 0.36, "pr-o"), (0.68, 0.42, "pr-b"), (0.45, 0.72, "pr-k")]
    for cx, cy, cls in centres:
        for _ in range(n):
            px = x + size * (cx + random.gauss(0, 0.085))
            py = y + size * (cy + random.gauss(0, 0.075))
            add(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{r * random.uniform(0.6, 1.2):.2f}" class="{cls}"/>')


def panel(i, x, y, head, tail):
    add(f'<rect x="{x}" y="{y}" width="{PW}" height="{PH}" rx="14" class="pr-card"/>')
    text(x + 24, y + 36, f"0{i}", "pr-num")
    add(f'<text x="{x + 24}" y="{y + 64}" class="pr-title">{head}<tspan class="pr-soft"> {tail}</tspan></text>')


def sketch(cols, cls):
    rows = 4 // cols
    w, h = 2 * M + cols * PW + (cols - 1) * G, 2 * M + rows * PH + (rows - 1) * G

    def at(i):
        return M + (i % cols) * (PW + G), M + (i // cols) * (PH + G)

    add(f'<svg class="cl-principles {cls}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" role="img" '
        'aria-label="Cellestial design principles: modularity, predictability, explicitness, simplicity">')

    # 01 modularity: layers add up to the plot; no width/height parameters
    x, y = at(0)
    panel(1, x, y, "Modularity", "over abstraction")
    chip(x + 24, y + 96, 'cl.umap(data, "leiden")')
    chip(x + 24, y + 132, "ggsize(800, 600)", plus=True)
    end = chip(x + 24, y + 168, "theme_minimal()", plus=True)
    arrow(x + 238, y + 150, x + 290)
    scatter(x + 300, y + 96, 116, 14, 2.6)
    struck(x + 24, y + 238, "umap(..., width=800, height=600)")

    # 02 predictability: singular returns a plot, plural returns a grid
    x, y = at(1)
    panel(2, x, y, "Predictability", "over flexibility")
    end = chip(x + 24, y + 104, 'cl.umap(data, "leiden")')
    arrow(end + 10, y + 117, end + 44)
    scatter(end + 52, y + 95, 44, 6, 1.6)
    text(end + 52, y + 156, "PlotSpec", "pr-type")
    end = chip(x + 24, y + 186, "cl.umaps(data, keys)")
    arrow(end + 10, y + 199, end + 44)
    for gx in range(2):
        for gy in range(2):
            scatter(end + 52 + gx * 24, y + 177 + gy * 24, 21, 3, 1.1)
    text(end + 52, y + 241, "SupPlotsSpec", "pr-type")
    text(x + PW - 24, y + 36, "one function, one return type", "pr-note", "end")

    # 03 explicitness: names you can read, not remember
    x, y = at(2)
    panel(3, x, y, "Explicitness", "over implicitness")
    rows = [("vln()", "violin()"), ("inc_dims=", "include_dimensions="),
            ("hi_exp_genes()", "highest_expressed_genes()")]
    for k, (short, full) in enumerate(rows):
        ry = y + 98 + k * 52
        struck(x + 24, ry + 17.5, short)
        arrow(x + 150, ry + 13, x + 188)
        chip(x + 196, ry, full)

    # 04 simplicity: one flat namespace, plain verbs
    x, y = at(3)
    panel(4, x, y, "Simplicity", "&amp; expressiveness")
    struck(x + 24, y + 108, "cl.plotting.plot_umap()")
    text(x + 24, y + 150, "cl.", "pr-ns")
    names = ["umap", "pca", "tsne", "spatial", "violin", "boxplot", "dotplot", "heatmap", "volcano"]
    cx, cy = x + 58, y + 132
    for name in names:
        w = len(name) * CH + 20
        if cx + w > x + PW - 24:
            cx, cy = x + 58, cy + 36
        chip(cx, cy, name, "pr-chip pr-chip-on")
        cx += w + 8

    add("</svg>")


sketch(2, "cl-principles-wide")
sketch(1, "cl-principles-narrow")
open(sys.argv[1], "w").write("\n".join(out) + "\n")
