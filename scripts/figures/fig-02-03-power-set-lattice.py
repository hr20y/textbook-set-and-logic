"""python scripts/figures/fig-02-03-power-set-lattice.py"""
from itertools import combinations

from diagram import BLUE, BLUE_BG, GRAY, GREEN, GREEN_BG, INK, RULE, Drawing

d = Drawing(__file__, 860, 480,
            "下から上へ元を一つ追加した集合どうしを結ぶ。空集合から始まり、"
            "1 元集合と 2 元集合が各 3 個、3 元集合は {1, 2, 3} のみである。")
palette = [(GRAY, "#f1f5fa"), (BLUE, BLUE_BG), (GREEN, GREEN_BG), ("#684799", "#f0e9ff")]
positions = {}
for size, (color, fill) in enumerate(palette):
    level = list(combinations((1, 2, 3), size))
    y = 414 - 116 * size
    d.box(10, y-24, 106, 48, "none", fill, 8)
    d.text(63, y+6, f"{size}元 ({len(level)}個)", 17, color, 700)
    for x, subset in zip([335] if len(level) == 1 else [185, 335, 485], level):
        positions[subset] = (x, y)

# Crossings between the two middle ranks are not vertices.
edges = [(p, q) for s, p in positions.items() for t, q in positions.items()
         if len(t) == len(s)+1 and set(s) < set(t)]
assert len(positions) == 8 and len(edges) == 12
for p, q in edges:
    if p[0] > q[0]:
        d.line(*p, *q, "white", 9)
    d.line(*p, *q, GRAY, 2.3)
for subset, (x, y) in positions.items():
    color, fill = palette[len(subset)]
    label = "{" + ", ".join(map(str, subset)) + "}" if subset else "∅"
    w = 144 if len(subset) == 3 else 112
    d.box(x-w//2, y-25, w, 50, color, fill)
    d.text(x, y+8, f"${label}$", 24, color)

d.box(566, 41, 282, 398, RULE, "#f8fafd")
d.text(707, 85, "$𝒫({1, 2, 3})$ の元の個数", 21, INK, 700)
d.line(586, 106, 828, 106)
d.text(707, 147, "各元 $1, 2, 3$ について", 18)
d.text(707, 178, "含む・含まないの 2 通り", 18)
d.text(707, 230, "$1 + 3 + 3 + 1 = 8$", 25, BLUE)
d.box(589, 250, 236, 54, "none", "#e4f0ff", 8)
d.text(707, 285, "合計　$2^{3} = 8$ 個", 22, BLUE, 700)
d.text(707, 350, "線を下から上へたどると", 18)
d.text(707, 385, "真の包含関係 $⊊$ が成り立つ", 18)
d.save()
