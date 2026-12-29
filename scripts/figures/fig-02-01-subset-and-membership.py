"""python scripts/figures/fig-02-01-subset-and-membership.py"""
from diagram import BLUE, BLUE_BG, GRAY, GREEN, GREEN_BG, ORANGE, ORANGE_BG, Drawing

d = Drawing(__file__, 880, 400,
            "A の元はすべて B に属し、B には A に属さない元 y もある。"
            "S の元は 1 と {2} の二つである。2 は {2} の元だが S の元ではない。"
            "空集合と空集合を唯一の元とする集合は異なる。")
d.line(414, 14, 414, 386)

d.text(207, 34, "包含関係  $A ⊊ B$", 23, weight=700)
d.text(207, 62, "$A$ の元はすべて $B$ にも属する", 17, GRAY)
d.ellipse(207, 181, 178, 100, BLUE_BG, BLUE, 2)
d.ellipse(149, 181, 91, 65, GREEN_BG, GREEN, 2)
d.text(149, 155, "$A$", 26, GREEN)
d.text(279, 135, "$B$", 26, BLUE)
for x, label, color in [(136, "x", GREEN), (297, "y", BLUE)]:
    d.ellipse(x, 193, 5.5, 5.5, color)
    d.text(x + 23, 200, f"${label}$", 25, color)
d.text(207, 312, "$x ∈ A  ⇒  x ∈ B$", 22, GREEN)
d.text(207, 342, "$y ∈ B$ かつ $y ∉ A$", 21, BLUE)
d.box(20, 354, 374, 38, "none", "#f1f5fa", 8)
d.text(207, 380, "$A ⊆ B$ かつ $A ≠ B$ なので $A ⊊ B$", 18)

d.text(647, 34, "集合を元とする集合  $S = {1, {2}}$", 22, weight=700)
d.text(647, 62, "帰属関係 $∈$ と包含関係 $⊆$ の違い", 17, GRAY)
d.box(469, 81, 356, 119, BLUE, BLUE_BG, 18, 2)
d.text(496, 114, "$S$", 25, BLUE)
d.text(565, 152, "$1$", 32, BLUE)
d.box(647, 96, 150, 89, ORANGE, ORANGE_BG, 12, 2)
d.text(679, 123, "${2}$", 19, ORANGE)
d.text(722, 161, "$2$", 30, ORANGE)

for y, member, subset, note, color in [
    (233, "1 ∈ S", "{1} ⊆ S", "1 は S の元", BLUE),
    (276, "{2} ∈ S", "{{2}} ⊆ S", "内枠全体が S の元", ORANGE),
    (319, "2 ∉ S", "{2} ⊈ S", "2 は内枠の中の元", GRAY),
]:
    d.text(500, y, f"${member}$", 20, color)
    d.text(564, y, "$⇔$", 21)
    d.text(635, y, f"${subset}$", 20, color)
    d.text(706, y, note, 16, anchor="start")
    if y < 319:
        d.line(445, y + 15, 850, y + 15)
d.box(434, 354, 426, 38, "none", "#f1f5fa", 8)
d.text(647, 380, "空集合の階層　$∅ ≠ {∅}$（元の数は 0 個と 1 個）", 17)
d.save()
