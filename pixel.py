#!/usr/bin/env python3
"""Study-and-graph pixel banner for Awesome Craft SecondBrain. Original scene, no brand marks."""
from pathlib import Path

P = 8
W = 100
H = 34  # 800x272
out = []


def r(x, y, w, h, c, cls=None, extra=""):
    a = f' class="{cls}"' if cls else ""
    out.append(
        f'<rect x="{x*P}" y="{y*P}" width="{w*P}" height="{h*P}" fill="{c}"{a}{extra}/>'
    )


# 3x5 pixel font
F = {
    "A": ["010", "101", "111", "101", "101"],
    "B": ["110", "101", "110", "101", "110"],
    "C": ["011", "100", "100", "100", "011"],
    "D": ["110", "101", "101", "101", "110"],
    "E": ["111", "100", "110", "100", "111"],
    "F": ["111", "100", "110", "100", "100"],
    "I": ["111", "010", "010", "010", "111"],
    "N": ["101", "111", "111", "101", "101"],
    "O": ["010", "101", "101", "101", "010"],
    "R": ["110", "101", "110", "101", "101"],
    "S": ["011", "100", "010", "001", "110"],
    "T": ["111", "010", "010", "010", "010"],
    " ": ["000", "000", "000", "000", "000"],
}

style = """
<style>
.tw{animation:tw 2.4s steps(2) infinite}
.tw2{animation:tw 3.1s steps(2) infinite .8s}
.tw3{animation:tw 1.9s steps(2) infinite 1.4s}
@keyframes tw{0%,100%{opacity:1}50%{opacity:.15}}
.blink{animation:tw 1s steps(1) infinite}
.glow{animation:glow 1.6s steps(3) infinite}
.glow2{animation:glow 1.8s steps(3) infinite .5s}
.glow3{animation:glow 2s steps(3) infinite 1s}
@keyframes glow{0%,100%{opacity:.35}50%{opacity:1}}
.pulse{animation:pulse 1.4s steps(2) infinite}
@keyframes pulse{0%,100%{opacity:.45}50%{opacity:1}}
.led{animation:led 1.2s steps(2) infinite}
.led2{animation:led 1.6s steps(2) infinite .4s}
.led3{animation:led 2s steps(2) infinite .8s}
@keyframes led{0%,100%{opacity:1}50%{opacity:.2}}
.link{animation:link 2.2s steps(2) infinite}
.link2{animation:link 2.6s steps(2) infinite .6s}
@keyframes link{0%,100%{opacity:.4}50%{opacity:1}}
</style>
"""

# Night study wall, cool dusk
wall = ["#0b1220", "#101828", "#152030", "#1a2838", "#203040", "#243448", "#283850"]
for i, c in enumerate(wall):
    r(0, i * 4, W, 4, c)
r(0, 28, W, 6, "#1a2430")

# Soft window, upper left: night sky and a lamp-lit pane
r(3, 9, 14, 12, "#0f172a")
r(4, 10, 12, 10, "#1e3a5f")
# moon
r(12, 12, 3, 3, "#e2e8f0", "glow")
r(13, 13, 1, 1, "#f8fafc", "glow2")
# stars
r(6, 12, 1, 1, "#fde68a", "tw")
r(9, 14, 1, 1, "#93c5fd", "tw2")
r(7, 17, 1, 1, "#e2e8f0", "tw3")
# frame
r(3, 9, 14, 1, "#334155")
r(3, 20, 14, 1, "#334155")
r(3, 9, 1, 12, "#334155")
r(16, 9, 1, 12, "#334155")
r(9, 9, 1, 12, "#334155")
r(3, 14, 14, 1, "#334155")

# Title: CRAFT SECONDBRAIN
title = "CRAFT SECONDBRAIN"
# 16 glyphs * 4 = 64, start at 18
tx, ty = 18, 2


def glyph(ch, x, y, col="#ecfeff"):
    rows = F[ch]
    for dy, row in enumerate(rows):
        for dx, bit in enumerate(row):
            if bit == "1":
                r(x + dx, y + dy, 1, 1, col)


for i, ch in enumerate(title):
    glyph(ch, tx + i * 4, ty, "#ecfeff")

# Small node lights under the title
for i, x in enumerate(range(4, 96, 6)):
    cls = ["led", "led2", "led3"][i % 3]
    col = ["#67e8f9", "#a5b4fc", "#fde68a", "#86efac"][i % 4]
    r(x, 8, 1, 1, col, cls)

# Desk
r(22, 24, 76, 2, "#78350f")
r(22, 26, 76, 5, "#3b1c14")
r(22, 26, 76, 1, "#9a3412")

# Desk lamp
r(24, 14, 1, 10, "#64748b")
r(24, 13, 6, 1, "#94a3b8")
r(29, 14, 2, 1, "#fde68a", "glow")
r(28, 15, 4, 2, "#fbbf24", "glow2")
# lamp pool on desk
r(26, 23, 8, 1, "#f59e0b")

# Open notebook on the desk
r(36, 18, 14, 7, "#e7e5e4")
r(43, 18, 1, 7, "#a8a29e")
r(36, 18, 7, 7, "#fafaf9")
r(44, 18, 6, 7, "#f5f5f4")
# ruled lines
for y in (20, 21, 22, 23):
    r(37, y, 5, 1, "#cbd5e1")
    r(45, y, 4, 1, "#cbd5e1")
r(38, 20, 2, 1, "#0f766e")

# Stack of index cards
r(52, 20, 8, 5, "#fef3c7")
r(53, 19, 8, 5, "#fde68a")
r(54, 18, 8, 5, "#fefce8")
r(55, 19, 5, 1, "#a16207")
r(55, 21, 4, 1, "#a16207")

# Knowledge graph on the right: nodes and edges, no logos
def line(x1, y1, x2, y2, c, cls=None):
    steps = max(abs(x2 - x1), abs(y2 - y1), 1)
    for s in range(steps + 1):
        x = x1 + round((x2 - x1) * s / steps)
        y = y1 + round((y2 - y1) * s / steps)
        r(x, y, 1, 1, c, cls)


nodes = [
    (72, 12, "#67e8f9", "glow"),
    (80, 10, "#a5b4fc", "glow2"),
    (88, 13, "#86efac", "glow3"),
    (76, 17, "#fde68a", "glow"),
    (85, 18, "#fca5a5", "glow2"),
    (93, 16, "#67e8f9", "glow3"),
    (70, 19, "#c4b5fd", "pulse"),
    (90, 21, "#7dd3fc", "pulse"),
]
edges = [
    (0, 1, "link"),
    (1, 2, "link2"),
    (0, 3, "link"),
    (3, 4, "link2"),
    (2, 4, "link"),
    (2, 5, "link2"),
    (3, 6, "link"),
    (4, 7, "link2"),
    (5, 7, "link"),
    (6, 3, "link2"),
]
for a, b, cls in edges:
    x1, y1, _, _ = nodes[a]
    x2, y2, _, _ = nodes[b]
    line(x1, y1, x2, y2, "#334155", cls)
for x, y, c, cls in nodes:
    r(x, y, 2, 2, c, cls)

# Small bookshelf on the far left, floor
r(3, 22, 16, 9, "#1e293b")
r(3, 22, 16, 1, "#334155")
# shelves
r(3, 25, 16, 1, "#334155")
r(3, 28, 16, 1, "#334155")
r(3, 30, 16, 1, "#283850")
spines = [
    (4, 23, 2, "#fb7185"),
    (7, 23, 1, "#fbbf24"),
    (9, 23, 2, "#34d399"),
    (12, 23, 1, "#60a5fa"),
    (14, 23, 3, "#c084fc"),
    (4, 26, 3, "#38bdf8"),
    (8, 26, 2, "#f472b6"),
    (11, 26, 2, "#a3e635"),
    (14, 26, 3, "#f59e0b"),
]
for x, y, w, c in spines:
    r(x, y, w, 2, c)

# Status bar
out.append(
    f'<text x="{8}" y="{H*P-8}" font-family="monospace" font-size="12" fill="#99f6e4">'
    f"&gt; notes linked, memory online"
    f'<tspan class="blink">_</tspan></text>'
)

svg = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W*P} {H*P}" '
    f'width="{W*P}" height="{H*P}" shape-rendering="crispEdges">'
    + style
    + "".join(out)
    + "</svg>"
)

dest = Path(__file__).resolve().parent / "assets" / "craft-secondbrain.svg"
dest.write_text(svg)
print(f"wrote {dest} ({dest.stat().st_size} bytes)")
