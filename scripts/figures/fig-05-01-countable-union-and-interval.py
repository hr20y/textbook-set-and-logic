"""Choose the earliest occurrence; plot logit using its inverse as a parameter."""
from math import exp
from cardinal_diagram import (CardinalDiagram, BLUE, BLUE_BG, GREEN, GREEN_BG,
                              GRAY, PALE, MUTED, ORANGE, INK)

d = CardinalDiagram(__file__, 440,
    "第1行の第2列と第3行の第4列にある同じ元 x は (1, 2) に写す。"
    "右の曲線は開区間から実数全体への全単射で、水平線との交点は一つ。")
d.panels("(a) 可算和の単射 $F : U → ℕ × ℕ$", "(b) 開区間 $(0, 1)$ と実数直線 $ℝ$ の全単射", 428, 19)
d.text(240, 68, "$U = ⋃_{λ ∈ Λ} A_{λ}$　　行 $α(λ)$、列 $f_{λ}(x)$", 18)
d.text(720, 68, "$y = f(x) = $ln$(x / (1 − x))$", 21, GREEN)
d.text(60, 108, "$α(λ)$", 17, GRAY)
for j in range(5):
    d.text(150+61*j, 108, f"${j+1}$", 17, GRAY)
for i in range(3):
    y = 142+59*i
    d.box(20, y-24, 440, 48, "none", PALE, 7)
    d.text(60, y+6, f"${i+1}$", 17, GRAY)
    d.text(100, y+5, f"$A_{{λ{['₁','₂','₃'][i]}}}$", 18)
    for j in range(5):
        if (i, j) not in [(0, 1), (2, 3)]:
            d.dot(150+61*j, y, MUTED, 5)
    d.text(436, y+5, "$⋯$", 19, GRAY)
# The two occurrences use different column numbers because the injections differ.
d.path("M224 154 C290 157 318 186 323 241", BLUE, 2, "4 5")
d.circle(211, 142, "x", BLUE, BLUE_BG, 18, 22)
d.circle(333, 260, "x", GRAY, "white", 18, 21)
for s in (-1, 1):
    d.line(318, 260-s*15, 348, 260+s*15, MUTED, 2.6)
d.text(400, 231, "重複", 15, GRAY)
d.text(60, 306, "$⋮$", 20, GRAY)
d.text(240, 314, "同じ元 $x$ は最小の行番号で採用", 17, BLUE, 700)
d.text(240, 349, "$n_{x} = $min $N_{x} = 1$　　$F(x) = (1, 2)$", 19, BLUE)
d.band(15, 375, 450, 49, "$F(x) = (n_{x}, f_{λ_{x}}(x)) ∈ ℕ × ℕ$", 21, BLUE, BLUE_BG)

def point(y):
    return 559+321/(1+exp(-y)), 230-32*y

for x in [559, 880]:
    d.path(f"M{x} 95 V365", MUTED, 1.8, "6 5")
d.arrow(512, 230, 932, 230, GRAY, 1.7)
d.arrow(559, 363, 559, 88, GRAY, 1.6)
d.text(538, 100, "$y$", 20)
d.text(927, 216, "$x$", 20)
d.line(559, 230, 880, 230, BLUE, 5)
for x, label in [(559, "0"), (880, "1")]:
    d.ellipse(x, 230, 6, 6, "white", BLUE, 2.2)
    d.text(x+(-23 if x == 559 else 23), 255, f"$x = {label}$", 16, GRAY)
p, q = point(1.45)
d.path(f"M522 {q} H922 M{p:.2f} {q} V230", ORANGE, 2, "5 5")
d.text(534, q-9, "$y₀$", 19, ORANGE)
d.text(p, 253, "$x₀$", 19, ORANGE)
points = [point(i/80) for i in range(-326, 327)]
d.path("M"+" L".join(f"{x:.2f} {y:.2f}" for x, y in points), GREEN, 3.5)
d.dot(p, q, ORANGE, 6)
d.dot(*point(0), INK, 5)
d.text(707, 257, "$(0.5, 0)$", 17)
d.text(720, 351, "水平線 $y = y₀$ との交点はただ一つ", 16, ORANGE, 600)
d.band(495, 379, 450, 46, "逆写像　$x₀ = e^{y₀} / (1 + e^{y₀})$", 19, GREEN, GREEN_BG)
d.save()
