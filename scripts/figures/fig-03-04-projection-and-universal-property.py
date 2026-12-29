"""Read one coordinate; factor a family of maps through the product."""
from diagram import BLUE, BLUE_BG, GRAY, GREEN, GREEN_BG, RULE
from map_diagram import MapDiagram, PURPLE, LILAC

d = MapDiagram(__file__, 960, 440,
               "射影 πμ は x の μ 成分を返す。各 fλ が与えられると、すべての λ に対し"
               "πλ と f の合成が fλ になるような写像 f がただ一つ存在する。")
d.panels("(a) 第 $μ$ 射影　$π_{μ} : ∏_{λ∈Λ} A_{λ} → A_{μ}$", "(b) 一般の直積集合の普遍性", 424)
d.text(240, 78, "$P = ∏_{λ∈Λ} A_{λ}$　　 $x = (x_{λ})_{λ∈Λ} ∈ P$", 22)
d.box(23, 104, 190, 211, RULE, "white")
d.box(25, 184, 186, 49, "none", BLUE_BG, 5)
for y, label in [(139, "λ₁ ↦ x(λ₁)"), (171, "⋮"), (216, "μ ↦ x(μ)"),
                 (262, "⋮"), (295, "λ ↦ x(λ)")]:
    d.text(118, y, f"${label}$", 23, BLUE if y == 216 else GRAY)
d.arrow(180, 209, 346, 209, BLUE, 4)
d.text(273, 191, "$π_{μ}$", 26, BLUE)
d.oval(391, 209, 62, 74, "", BLUE, BLUE_BG)
d.text(391, 117, "$A_{μ}$", 22, BLUE)
d.dot(357, 209, BLUE)
d.text(404, 217, "$x(μ)$", 23, BLUE)
d.text(240, 354, "$π_{μ}(x) = x(μ)$　第 $μ$ 成分を取り出す", 20, BLUE)
d.band(12, 377, 456, 49, "$P ≠ ∅$ ならばすべての $μ ∈ Λ$ で $π_{μ}$ は全射", 18, BLUE, BLUE_BG)

# Route the middle component around the outside to avoid crossing projections.
d.text(720, 79, "$W$", 28)
d.path("M720 90 L720 149", PURPLE, 3, "7 6", True)
d.text(757, 124, "$∃! f$", 23, PURPLE)
d.box(645, 158, 150, 53, PURPLE, LILAC, 10)
d.text(720, 190, "$∏_{λ∈Λ} A_{λ}$", 22, PURPLE)
d.path("M699 70 Q557 77 557 271", GREEN, arrow=True)
d.path("M741 77 Q880 111 880 271", GREEN, arrow=True)
d.path("M745 64 C963 64 969 342 853 342 H754 Q720 342 720 316", GREEN, arrow=True)
for x, y, name in [(565, 120, "λ₁"), (871, 135, "λ"), (805, 363, "λ₂")]:
    d.text(x, y, f"$f_{{{name}}}$", 21, GREEN)
for x, start, label, lx in [(557, 653, "λ₁", 588), (720, 720, "λ₂", 748), (880, 787, "λ", 844)]:
    d.arrow(start, 216, x+(18 if x < 720 else -18 if x > 720 else 0), 271, BLUE)
    d.text(lx, 229, f"$π_{{{label}}}$", 21, BLUE)
    d.text(x, 302, f"$A_{{{label}}}$", 25)
for x in [639, 801, 937]:
    d.text(x, 302, "$⋯$", 20, GRAY)
d.box(492, 375, 456, 58, "none", GREEN_BG, 8)
d.text(720, 394, "$∀λ ∈ Λ,　π_{λ} ∘ f = f_{λ}$", 20, GREEN)
d.text(720, 425, "すなわち　$(f(w))(λ) = f_{λ}(w)$", 18)
d.save()
