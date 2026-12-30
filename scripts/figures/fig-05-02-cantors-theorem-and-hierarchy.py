"""Membership diagonal and the successive power sets starting with N."""
from cardinal_diagram import (CardinalDiagram, BLUE, BLUE_BG, GREEN, GREEN_BG,
                              PURPLE, LILAC, RED, PINK, GRAY, PALE, INK)

d = CardinalDiagram(__file__, 450,
    "各 a について f(a) への所属を反転した集合 D はどの f(a) とも異なる。"
    "有限集合から自然数への包含と、自然数から始まるべき集合の反復を分けて示す。")
d.panels("(a) カントールの定理の対角集合 $D$", "(b) べき集合の反復による無限の階層", 438, 20)
d.text(240, 65, "$f : A → 𝒫(A)$　　○ $a_{j} ∈ f(a_{i})$　　× $a_{j} ∉ f(a_{i})$", 17)
# A finite excerpt of the table. a_0 denotes the hypothetical preimage of D.
data = ["1010", "1001", "0110", "1100"]
xs = [156, 221, 286, 416]
ys = [121, 154, 187, 235]
for j, k in enumerate([1, 2, 3, 0]):
    d.text(xs[j], 93, f"$a_{{{k}}}$", 18, GRAY)
    d.text(66, ys[j]+5, f"$f(a_{{{k}}})$", 17)
d.line(23, 101, 456, 101)
d.line(111, 75, 111, 251)
d.text(351, 93, "$⋯$", 18, GRAY)
for x in [66, *xs]:
    d.text(x, 216, "$⋮$", 15, GRAY)

def mark(x, y, yes, color):
    if yes:
        d.ellipse(x, y, 7, 7, "none", color, 2.1)
    else:
        for sign in (-1, 1):
            d.line(x-6, y-sign*6, x+6, y+sign*6, color, 2.2)

for i, row in enumerate(data):
    d.text(351, ys[i]+5, "$⋯$", 17, GRAY)
    for j, v in enumerate(row):
        if i == j:
            d.box(xs[j]-19, ys[i]-14, 38, 28, BLUE, BLUE_BG, 5)
        mark(xs[j], ys[i], v == "1", BLUE if i == j else GRAY)
d.box(23, 259, 434, 39, RED, PINK, 7)
d.text(66, 285, "$D$", 20, RED)
for i, row in enumerate(data):
    mark(xs[i], 279, row[i] == "0", RED)
d.text(351, 284, "$⋯$", 18, RED)
d.text(240, 325, "対角を反転　$D = {a ∈ A | a ∉ f(a)}$", 18, RED)
d.band(19, 337, 442, 39, "もし $D = f(a₀)$ なら $a₀ ∈ D ⇔ a₀ ∉ D$ で矛盾", 17, RED, PINK)
d.text(240, 403, "純粋集合論で普遍集合 $V = 𝒫(V)$ を仮定し、$f =$ id$_{V}$", 15, GRAY)
d.text(240, 428, "$D = {x ∈ V | x ∉ x}$　ラッセルのパラドックス", 16, GRAY)

d.step(49, "非可算", "$𝒫(𝒫(ℕ)) → 𝒫(𝒫(𝒫(ℕ))) → ⋯$", PURPLE, LILAC, 18)
d.box(504, 150, 432, 61, "none", GREEN_BG, 8)
d.box(504, 155, 5, 51, "none", GREEN, 2)
d.text(520, 186, "非可算", 15, GREEN, 700, "start")
d.text(755, 175, "$𝒫(ℕ) ≈ {0, 1}^{ℕ}$", 20, GREEN)
d.text(755, 199, "単射 $Φ$ で $ℝ$ へ。対等性は 5.3 節で証明", 15, GREEN)
d.step(268, "可算無限", "$ℕ ≈ ℤ ≈ ℚ$", BLUE, BLUE_BG, 21)
d.step(365, "有限", "$I_{n}$　$(n = 0, 1, 2, …)$", GRAY, PALE, 19)
for y in (96, 211):
    d.arrow(530, y+49, 530, y+5, GREEN, 2.6)
    d.path(f"M558 {y+49} v-50", RED, 1.9, "5 5", True)
    d.cross(558, y+34, 6)
    d.text(755, y+23, "単射　$j(a) = {a}$", 16, GREEN, 600)
    d.text(755, y+46, "全射なし・非対等　カントールの定理", 15, RED)
d.arrow(544, 360, 544, 320, GRAY, 2.4)
d.text(754, 337, "包含 $ι : I_{n} → ℕ$ は単射。全射は存在しない。", 15, GRAY)
d.text(754, 357, "この段階はべき集合の反復に含めない", 14, GRAY)
d.text(720, 438, "最大の濃度は存在しない", 18, PURPLE, 700)
d.save()
