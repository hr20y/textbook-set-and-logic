"""python scripts/figures/fig-01-03-quantifier-order.py"""
from diagram import BLUE, BLUE_BG, GRAY, GREEN, GREEN_BG, ORANGE, ORANGE_BG, Drawing

d = Drawing(__file__, 840, 400,
            "矢印は P(x, y) が真であることを表す。左では x₁, x₂, x₃ がそれぞれ y₁, y₂, y₃ に対応し、"
            "右ではすべての x から同じ y₀ に矢印が集まる。右の主張が真ならば左の主張も真（逆は一般には偽）。")
d.line(420, 15, 420, 308)
for center, formula, label in [
    (210, "∀x ∈ X, ∃y ∈ Y, P(x, y)", "$x$ ごとに $y$ を選んでよい"),
    (630, "∃y ∈ Y, ∀x ∈ X, P(x, y)", "すべての $x$ に共通の $y₀$ が存在"),
]:
    d.text(center, 34, f"${formula}$", 25)
    d.text(center, 63, label, 17, GRAY, 600)
    for offset, name, color, fill in [(-110, "X", BLUE, BLUE_BG), (110, "Y", GREEN, GREEN_BG)]:
        d.ellipse(center + offset, 192, 65, 111, fill, color)
        d.text(center + offset, 116, f"${name}$", 26, color)

for n, y in zip("₁₂₃", (152, 206, 260)):
    for x in (116, 536):
        d.ellipse(x, y, 5.5, 5.5, BLUE)
        d.text(x - 34, y + 7, f"$x{n}$", 24)
    d.arrow(128, y, 292, y, GREEN, 2.6)
    d.ellipse(304, y, 5.5, 5.5, GREEN)
    d.text(338, y + 7, f"$y{n}$", 24)
    if y != 206:
        d.ellipse(724, y, 5, 5, "#789e96")
    d.arrow(548, y, 706, 206 + (y - 206) // 6, ORANGE, 3)

d.ellipse(724, 206, 13, 13, ORANGE_BG, ORANGE, 1.5)
d.ellipse(724, 206, 7, 7, ORANGE)
d.text(761, 214, "$y₀$", 26, ORANGE)
d.text(420, 333, "矢印は $P(x, y)$ が真であることを表す", 16, GRAY)
d.box(18, 348, 804, 44, "none", "#f1f5fa", 8)
d.text(420, 377, "右 $⇒$ 左 は常に真、逆（左 $⇒$ 右）は一般には偽", 18, weight=700)
d.save()
