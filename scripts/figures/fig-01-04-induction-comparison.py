"""python scripts/figures/fig-01-04-induction-comparison.py"""
from diagram import BLUE, BLUE_BG, GREEN, GREEN_BG, ORANGE, ORANGE_BG, Drawing

d = Drawing(__file__, 860, 360,
            "通常の数学的帰納法では P(k) から P(k+1) を導く。"
            "累積帰納法では P(1) から P(k) までのすべてを仮定して P(k+1) を導く。")
d.text(24, 36, "通常の数学的帰納法", 21, weight=700, anchor="start")
d.text(832, 36, "帰納段階　$P(k) ⇒ P(k+1)$", 20, BLUE, 600, anchor="end")
d.line(22, 174, 838, 174)
d.text(24, 210, "累積帰納法（完全帰納法）", 21, weight=700, anchor="start")
d.text(832, 210, "累積帰納段階　$(∀m ∈ ℕ, m ≤ k ⇒ P(m)) ⇒ P(k+1)$",
       19, BLUE, 600, anchor="end")

d.box(22, 230, 586, 117, BLUE, "#f8fbff", dashed=True)
for y in (93, 273):
    for x, width, name, color, fill in [
        (95, 104, "P(1)", GREEN, GREEN_BG),
        (250, 104, "P(2)", BLUE, BLUE_BG),
        (535, 104, "P(k)", BLUE, BLUE_BG),
        (760, 146, "P(k+1)", ORANGE, ORANGE_BG),
    ]:
        d.box(x - width // 2, y - 27, width, 54, color, fill)
        d.text(x, y + 8, f"${name}$", 25)
    d.text(392, y + 8, "$⋯$", 30)
d.arrow(155, 93, 190, 93)
d.arrow(310, 93, 364, 93)
d.arrow(421, 93, 475, 93)
d.arrow(596, 93, 678, 93, BLUE, 4)
d.text(95, 150, "基底段階", 17, GREEN, 700)
d.text(535, 150, "帰納仮定", 17, BLUE, 700)
d.arrow(617, 273, 678, 273, BLUE, 4)
d.text(315, 332, "累積仮定　$P(1) ∧ P(2) ∧ … ∧ P(k)$", 19, BLUE, 600)
d.save()
