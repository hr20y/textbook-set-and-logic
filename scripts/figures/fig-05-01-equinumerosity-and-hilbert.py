"""Finite collisions, a shift and a bijective enumeration of the integers."""
from cardinal_diagram import (CardinalDiagram, BLUE, BLUE_BG, GREEN, GREEN_BG,
                              GRAY, PALE, RED, PINK, INK, RULE)

d = CardinalDiagram(__file__, 440,
    "4点から3点への写像では像が重なる。自然数は全員を隣室に移して1号室を空けられる。"
    "整数は 0, 1, −1, 2, −2, … の順で重複なく列挙できる。")
d.columns(["(a) 鳩の巣原理", "(b) ヒルベルトのホテル", "(c) 整数の交互列挙"], size=19)
d.text(160, 69, "$f : I_{4} → I_{3}$", 22)
d.text(480, 69, "$ℕ ≈ ℕ ∖ {1}$", 22, BLUE)
d.text(800, 69, "$ℤ ≈ ℕ$", 22, GREEN)

for i in range(4):
    d.circle(73, 116+62*i, i+1, GRAY, PALE, 19, 21)
for i in range(3):
    d.circle(247, 147+62*i, i+1, RED if i == 2 else BLUE, PINK if i == 2 else BLUE_BG, 19, 21)
d.ellipse(247, 271, 26, 26, "none", RED, 2)
for i, j in enumerate([0, 1, 2, 2]):
    d.arrow(97, 116+62*i, 217, 147+62*j+(-8 if i == 2 else 8 if i == 3 else 0),
            RED if j == 2 else GRAY, 2.5)
d.text(160, 345, "$f(3) = f(4) = 3$", 20, RED)
d.box(15, 361, 290, 64, "none", PINK, 8)
d.text(160, 386, "$m > n$ なら必ず衝突", 17, RED, 700)
d.text(160, 412, "単射 $I_{m} → I_{n}$ は存在しない", 16, RED)

d.text(480, 108, "移動前の部屋番号", 16, GRAY)
for k in range(6):
    x = 359+42*k
    if k < 5:
        d.circle(x, 143, k+1, r=16)
        d.arrow(x+6, 163, x+36, 244, BLUE, 2.5)
    if k:
        d.circle(x, 264, k+1, r=16)
for y in [143, 264]:
    d.text(615, y+6, "$⋯$", 21, GRAY)
d.path("M343 264 a16 16 0 1 0 32 0 a16 16 0 1 0 -32 0", GRAY, 1.8, "4 4")
d.text(359, 270, "$1$", 18, GRAY)
d.text(359, 303, "空き", 15, GRAY, 600)
d.text(506, 303, "移動後の部屋番号", 16, GRAY)
d.text(480, 345, "$s(n) = n + 1$", 21, BLUE)
d.box(335, 361, 290, 64, "none", BLUE_BG, 8)
d.text(480, 386, "真部分集合と全単射で対応", 17, BLUE, 700)
d.text(480, 412, "有限集合では不可能", 16, BLUE)

d.text(800, 105, "上段は自然数の番号 $f(n)$", 16, GRAY)
# Alternate arcs above and below the axis. The integers sit directly on the axis.
d.line(654, 228, 946, 228, RULE, 2)
for n in range(-3, 4):
    x = 800+39*n
    d.circle(x, 135, 2*n if n > 0 else 1-2*n, GREEN, GREEN_BG, 14, 17)
    d.text(x, 234, f"${str(n).replace('-', '−')}$", 19, INK)
for x in [659, 941]:
    d.text(x, 234, "$…$", 16, GRAY)
seq = [0, 1, -1, 2, -2, 3, -3]
for i, (a, b) in enumerate(zip(seq, seq[1:])):
    x, u = 800+39*a, 800+39*b
    sign = 1 if i%2 else -1
    y = 228+sign*16
    v = y+sign*(22+9*i)
    d.path(f"M{x} {y} C{x} {v} {u} {v} {u} {y}", GREEN, 2.1, arrow=True)
d.text(800, 345, "$0 → 1 → −1 → 2 → −2 → ⋯$", 18, GREEN)
d.box(655, 361, 290, 64, "none", GREEN_BG, 8)
d.text(800, 387, "$f(n) = 2n$　$(n > 0)$", 19, GREEN)
d.text(800, 413, "$f(n) = 1 − 2n$　$(n ≤ 0)$", 19, GREEN)
d.save()
