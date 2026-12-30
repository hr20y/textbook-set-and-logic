"""Distinguish the image, codomain and different induced maps."""
from relation_diagram import (RelationDiagram, GROUPS, BLUE, BLUE_BG, GREEN,
                              PURPLE, ORANGE, GRAY, PALE)

d = RelationDiagram(__file__, 480,
    "標準射影で同値類にまとめ、値域と一対一に対応させ、値域を終域に含める。"
    "右の例では d は終域に属するが値域には属さない。")
d.line(416, 12, 416, 465)
d.text(208, 32, "(a) 写像の標準分解", 20, weight=700)
d.text(687, 32, "(b) 具体例での3段階分解", 20, weight=700)
d.text(72, 104, "$X$", 28)
d.text(344, 104, "$Y$", 28)
d.arrow(100, 95, 316, 95, BLUE, 3.6)
d.text(208, 79, "$f$", 26, BLUE)
d.arrow(72, 123, 72, 262, GREEN, 3)
d.text(42, 178, "$π_{R_{f}}$", 23, GREEN)
d.text(42, 215, "全射", 17, GREEN, 600)
d.arrow(344, 262, 344, 123, ORANGE, 3)
d.text(374, 178, "$ι$", 25, ORANGE)
d.text(374, 211, "単射", 17, ORANGE, 600)
d.text(374, 238, "包含", 16, ORANGE)
d.text(72, 300, "$X / R_{f}$", 25)
d.text(344, 300, "Im$(f)$", 23)
d.path("M121 292 H291", PURPLE, 3, "7 6", True)
d.text(208, 275, "$∃! f̃$", 23, PURPLE)
d.text(208, 326, "全単射", 18, PURPLE, 700)
d.path("M101 269 L317 116", GRAY, 2, "3 6", True)
d.text(194, 184, "$f̄ = ι ∘ f̃$", 22, GRAY, angle=-35)
d.band(14, 360, 388, 54, "$f = ι ∘ f̃ ∘ π_{R_{f}}$", 24, BLUE, BLUE_BG)
d.text(208, 451, "$f̃$ の終域は値域 Im$(f)$、$f̄$ の終域は $Y$", 17)
for x, label, rx in [(483, "$X$", 50), (631, "$X / R_{f}$", 52),
                     (765, "Im$(f)$", 39), (898, "$Y$", 48)]:
    d.text(x, 79, label, 21)
    d.oval(x, 225, rx, 134, "", GRAY, PALE)
d.box(871, 118, 54, 169, PURPLE, "white", 22, 1.6, True)
for y, nums, name, (color, bg) in zip([149, 204, 259], ["12", "3", "45"], "abc", GROUPS):
    d.box(456, y-23, 54, 46, color, bg, 14)
    for i, n in enumerate(nums):
        offset = (2*i-len(nums)+1)*11
        d.text(479, y+offset+6, f"${n}$", 17, color)
        d.arrow(496, y+offset, 600, y+offset*.5, GREEN, 2)
    d.text(631, y+6, f"$[{nums[0]}]" + "_{R_{f}}$", 19, color)
    d.path(f"M659 {y} H744", PURPLE, 2.5, "6 5", True)
    d.text(765, y+6, f"${name}$", 22, color)
    d.arrow(785, y, 878, y, ORANGE, 2.6)
    d.text(898, y+6, f"${name}$", 22, color)
d.text(898, 326, "$d$", 22, GRAY)
for x, label, color in [(555, "$π_{R_{f}}$", GREEN), (701, "$f̃$", PURPLE), (833, "$ι$", ORANGE)]:
    d.text(x, 115, label, 21, color)
d.text(689, 389, "$[1] = {1, 2},　[3] = {3},　[4] = {4, 5}$", 18)
d.band(435, 412, 510, 48, "Im$(f) = {a, b, c}$　　 $d ∈ Y ∖$ Im$(f)$", 19)
d.save()
