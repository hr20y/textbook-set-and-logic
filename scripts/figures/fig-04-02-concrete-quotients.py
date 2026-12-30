"""Congruence, integer differences and equal fractions."""
from relation_diagram import (RelationDiagram, GROUPS, BLUE, BLUE_BG, GREEN, RED,
                              PINK, INK, GRAY, MUTED)

d = RelationDiagram(__file__, 440,
    "左では余り、中央では小数部分、右では分母 b と分子 a の比 a/b が同じ元を分類する。")
d.columns(["(a) 剰余類集合 $ℤ / 3ℤ$", "(b) 実数直線の整数差 $ℝ / ℤ$", "(c) 有理数の構成モデル"])
d.text(160, 70, "同じ余りを同じ色で表示", 17, GRAY)
for k, (color, bg) in enumerate(GROUPS):
    d.band(20+96*k, 96, 88, 43, f"$[{k}]₃$", 21, color, bg)
d.box(125, 173, 72, 61, BLUE, BLUE_BG, 8, 1.6, True)
d.number_line(35, 195, 25, range(-4, 6))
for n in range(-4, 6):
    d.dot(135+n*25, 195, GROUPS[n % 3][0], 7)
d.text(288, 160, "$⋯$", 19, GRAY)
d.text(27, 160, "$⋯$", 19, GRAY)
d.line(160, 234, 160, 256, BLUE)
d.band(16, 258, 288, 44, "完全代表系の一例　${0, 1, 2}$", 17, BLUE, BLUE_BG)
for i, (color, _) in enumerate(GROUPS):
    d.text(160, 340+36*i, f"$[{i}]₃ = {{…, {i-3}, {i}, {i+3}, …}}$", 20, color)

d.text(480, 70, "差が整数なら同値", 17, GRAY)
d.number_line(355, 166, 81, range(-1, 3))
for i, value in enumerate(["−0.7", "0.3", "1.3"]):
    x = 379.3+i*81
    if i < 2:
        d.path(f"M{x} 165 q40.5 -78 81 0", RED, 2, "5 5")
    d.dot(x, 166, RED, 6)
    d.text(x, 110, f"${value}$", 18, RED)
d.text(480, 230, "$[−0.7] = [0.3] = [1.3]$", 20, RED)
d.number_line(355, 290, 81, range(-1, 3))
d.line(436, 290, 517, 290, BLUE, 7)
d.dot(436, 290, INK, 7)
d.ellipse(517, 290, 6, 6, "white", BLUE, 2.4)
d.band(337, 343, 286, 42, "完全代表系　$[0, 1)$", 19, BLUE, BLUE_BG)
d.text(480, 418, "$0 ∼ 1$ なので $[0, 1]$ は不可", 17)

d.text(800, 66, "$ℤ × (ℤ ∖ {0})$　傾き $a/b$", 18)
d.text(800, 95, "分子 $a$", 15)
d.arrow(676, 211, 933, 211, GRAY, 1.7)
d.path("M800 320 V105", RED, 1.9, "5 5", True)
for slope, color in [(1, GREEN), (0.5, BLUE)]:
    d.line(702, 211+98*slope, 898, 211-98*slope, color, 2.2)
for b in range(-4, 5):
    if b == 0:
        continue
    for a in range(-4, 5):
        color = GREEN if a == b else BLUE if 2*a == b else MUTED
        d.dot(800+23*b, 211-23*a, color, 5.3 if color != MUTED else 2.7)
d.ellipse(800, 211, 10, 10, "white")
d.cross(800, 211, 6)
d.text(919, 237, "分母 $b$", 15)
for x, label in [(686, "−4"), (914, "4")]:
    d.text(x, 201, f"${label}$", 15, GRAY)
d.text(779, 111, "$4$", 15, GRAY)
d.text(823, 322, "$−4$", 15, GRAY)
for x, name, color in [(730, "[(1, 2)]", BLUE), (861, "[(1, 1)]", GREEN)]:
    d.line(x-56, 344, x-29, 344, color, 3)
    d.dot(x-42, 344, color, 5)
    d.text(x+14, 350, f"${name}$", 18, color)
d.band(651, 368, 298, 35, "分母 $b = 0$ は除外", 17, RED, PINK)
d.text(800, 427, "$(0, 0)$ を含めると推移律が破綻", 16, RED)
d.save()
