"""Extremal elements belong to the subset; bounds need not."""
from relation_diagram import (RelationDiagram, GROUPS, NEUTRAL, ORANGE, ORANGE_BG,
                              BLUE, BLUE_BG, GRAY, GREEN, GREEN_BG, RED, PINK,
                              RULE, PURPLE, LILAC)

d = RelationDiagram(__file__, 480,
    "左の極大元 d と e は比較不能。中央の孤立点は唯一の極大元だが最大元ではない。"
    "右では {a, b} の上界 c と d のどちらも最小上界ではない。")
d.columns(["(a) 極大元が複数・最大元なし", "(b) 唯一の極大元 $≠$ 最大元", "(c) 上に有界だが上限なし"], size=18)

d.band(14, 62, 292, 42, "極大元 $d, e$ は比較不能", 17, ORANGE, ORANGE_BG)
points = dict(a=(160, 324), b=(83, 229), c=(237, 229), d=(83, 137), e=(237, 137))
for a, b in ["ab", "ac", "bd", "cd", "ce"]:
    d.line(*points[a], *points[b], GRAY, 2.5)
for k, p in points.items():
    d.node(*p, k, GROUPS[2] if k in "de" else GROUPS[1] if k == "a" else NEUTRAL, 58, 40, 23)
d.band(14, 360, 292, 42, "最小元 $a$ ＝ 唯一の極小元", 17, GREEN, GREEN_BG)
d.text(160, 443, "$a$ から全頂点へ上向きにたどれる", 16)

d.text(480, 77, "$X = ℤ ∪ {∗}$", 21)
d.path("M404 140 V94", GRAY, 2.4, "4 5", True)
d.path("M404 314 V360", GRAY, 2.4, "4 5", True)
d.line(404, 140, 404, 314, GRAY, 2.5)
for i, label in enumerate(["2", "1", "0", "−1"]):
    d.node(404, 140+i*58, label)
d.text(544, 140, "孤立元", 18, ORANGE, 700)
d.node(544, 196, "∗", GROUPS[2], 70, 54, 32, 3)
d.text(544, 263, "唯一の極大元", 17, ORANGE, 700)
d.text(544, 293, "かつ", 16, GRAY)
d.text(544, 324, "唯一の極小元", 17, ORANGE, 700)
d.box(334, 381, 292, 82, "none", PINK)
d.text(480, 413, "$0 ≰ ∗$ なので最大元ではない", 17, RED)
d.text(480, 445, "$∗ ≰ 0$ なので最小元でもない", 17, RED)

d.text(800, 68, "UB$(A) = {c, d}$", 19, PURPLE)
for y, (color, bg) in [(107, (PURPLE, LILAC)), (200, GROUPS[0])]:
    d.box(694, y-29, 212, 58, color, bg, 14, 1.7, True)
for x in [731, 869]:
    for u in [731, 869]:
        d.line(x, 107, u, 200, GRAY, 2.4)
for y, pair, color in [(107, "cd", PURPLE), (200, "ab", BLUE)]:
    for x, name in zip([731, 869], pair):
        d.node(x, y, name, (color, "white"), 44, 36)
d.text(800, 253, "$A = {a, b}$", 19, BLUE)
d.text(800, 283, "$c, d$ は比較不能で上界に最小元なし", 16)
d.text(800, 308, "したがって sup $A$ は存在しない", 17, RED, 600)
d.line(654, 323, 946, 323)
d.text(800, 351, "開区間　$A = (0, 1) ⊊ ℝ$", 17)
d.arrow(673, 377, 927, 377, GRAY, 1.7)
d.line(726, 377, 874, 377, BLUE, 6)
for x, n in [(726, "0"), (874, "1")]:
    d.ellipse(x, 377, 6, 6, "white", BLUE, 2.6)
    d.text(x, 403, n, 16)
d.band(654, 420, 292, 41, "sup $A = 1 ∉ A$　最大元なし", 17, BLUE, BLUE_BG)
d.save()
