"""Unit-circle factorization and maps of residue classes."""
from relation_diagram import (RelationDiagram, GROUPS, BLUE, BLUE_BG, GREEN, GREEN_BG,
                              PURPLE, ORANGE, RED, PINK, GRAY, RULE, INK)

d = RelationDiagram(__file__, 460,
    "差が整数の実数は単位円周上の同じ点に移る。法6から法2への自然な全射は定まるが、"
    "逆向きに同じ代表元をそのまま使うと値が定まらない。")
d.panels("(a) 標準分解　$ℝ → ℝ / ℤ → S¹ ↪ ℝ²$", "(b) 剰余類集合間の well-defined 性", 449, 19)
d.number_line(59, 101, 119, range(-1, 3))
for i, n in enumerate(["−0.75", "0.25", "1.25"]):
    x = 89+i*119
    if i < 2:
        d.path(f"M{x} 101 q59.5 -52 119 0", BLUE, 2, "5 4")
    d.dot(x, 101, BLUE, 6)
    d.text(x, 65, f"${n}$", 17, BLUE)
d.text(448, 87, "$ℝ$", 18)
d.arrow(117, 134, 117, 172, GREEN, 3)
d.text(172, 158, "$π$（全射）", 16, GREEN)
d.text(117, 197, "$ℝ / ℤ$", 21)
d.line(38, 246, 196, 246, BLUE, 4)
for x, label in [(38, "0"), (196, "1")]:
    d.dot(x, 246, INK, 6)
    d.text(x, 234, label, 16)
d.dot(77.5, 246, BLUE, 7)
d.text(90, 231, "$[0.25]$", 16, BLUE)
d.path("M38 255 C41 302 193 302 196 255", GRAY, 2, "5 5", True)
d.text(117, 317, "$0 ∼ 1　[0] = [1]$", 17)
d.text(117, 343, "閉区間の両端を同一視", 16)
d.arrow(208, 246, 298, 246, PURPLE, 3)
d.text(253, 226, "$f̃$", 21, PURPLE)
d.text(253, 273, "全単射", 16, PURPLE)
d.ellipse(364, 240, 55, 55, BLUE_BG, BLUE, 2.3)
d.dot(364, 185, BLUE, 7)
d.text(364, 167, "$(0, 1)$", 18, BLUE)
d.text(364, 247, "$S¹$", 23, BLUE)
d.arrow(364, 302, 364, 342, ORANGE, 3)
d.text(411, 326, "$ι$（単射）", 16, ORANGE)
d.box(271, 348, 187, 102, RULE, "white", 7)
d.arrow(290, 400, 442, 400, GRAY, 1.6)
d.arrow(364, 442, 364, 355, GRAY, 1.6)
d.ellipse(364, 400, 31, 31, "none", BLUE, 2.2)
d.dot(364, 369, BLUE, 5)
d.text(425, 379, "$ℝ²$", 17)
d.text(135, 386, "$f(x) = (cos 2πx, sin 2πx)$", 18)
d.text(135, 421, "$f̃([0.25]) = (0, 1)$", 19, BLUE)

d.band(493, 49, 454, 38, "○　$p([a]₆) = [a]₂$　well-defined・全射", 17, GREEN, GREEN_BG)
d.text(590, 108, "$ℤ / 6ℤ$", 18)
d.text(831, 108, "$ℤ / 2ℤ$", 18)
for i, (color, bg) in enumerate(GROUPS[:2]):
    y = 146+i*68
    d.box(551, y-31, 78, 63, "none", bg, 9)
    d.node(831, y, f"[{i}]₂", (color, bg), 76, 42)
    for j in range(3):
        v = y+(j-1)*20
        d.text(590, v+5, f"$[{2*j+i}]₆$", 17, color)
        d.arrow(632, v, 791, y+(j-1)*10, color, 1.9)
d.text(720, 269, "差が6の倍数なら、差は2の倍数", 16, GREEN)
d.band(493, 281, 454, 36, "×　$[a]₂ ↦ [a]₆$　代表元によって値が異なる", 17, RED, PINK)
d.text(602, 365, "$[0]₂ = [2]₂ = [4]₂$", 19, RED)
for i in range(3):
    y = 359+(i-1)*24
    d.path(f"M693 359 L837 {y}", RED, 1.9, "5 5", True)
    d.text(866, y+6, f"$[{2*i}]₆$", 18, RED)
d.cross(766, 359, 9)
d.band(494, 404, 452, 42, "$[a]₂ ↦ [3a]₆$ は単射　$[0]₂ ↦ [0]₆,　[1]₂ ↦ [3]₆$", 16, BLUE, BLUE_BG)
d.save()
