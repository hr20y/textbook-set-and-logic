"""Finite tuples and functions selecting a coordinate at every index."""
from diagram import BLUE, BLUE_BG, GREEN, GREEN_BG, GRAY
from map_diagram import MapDiagram, PURPLE, LILAC

d = MapDiagram(__file__, 960, 440,
               "順序3組の第 i 成分を x(i) と読むと添字からの写像になる。一般の直積の元も、"
               "各添字 λ に対して対応する集合 Aλ の中に値をとる写像である。")
d.panels("(a) 有限直積と写像表示の対応（全単射 $Φ$）", "(b) 一般の直積集合　$∏_{λ∈Λ} A_{λ}$", 370, 20)
d.text(240, 72, "$(a₁, a₂, a₃) ∈ A₁ × A₂ × A₃$", 23)
colors = [(BLUE, BLUE_BG), (GREEN, GREEN_BG), (PURPLE, LILAC)]
for k, (sub, (color, fill)) in enumerate(zip("₁₂₃", colors)):
    d.box(34+142*k, 90, 128, 46, color, fill, 8)
    d.text(98+142*k, 120, f"$a{sub} ∈ A{sub}$", 22, color)
d.arrow(167, 145, 167, 192, PURPLE, 3, both=True)
d.text(269, 175, "自然な全単射 $Φ$", 18, PURPLE, 600)
d.oval(82, 295, 45, 77, "{1, 2, 3}", BLUE, BLUE_BG)
d.text(331, 210, "$U = A₁ ∪ A₂ ∪ A₃$", 20)
d.box(213, 218, 238, 154, GRAY, "white")
d.text(172, 228, "$x$", 22, BLUE)
d.oval(569, 221, 60, 149, "Λ", BLUE, BLUE_BG)
d.box(707, 72, 228, 298, GRAY, "white")
d.text(821, 61, "$U = ⋃_{λ∈Λ} A_{λ}$", 20)
d.text(678, 110, "$x$", 23, BLUE)
for k, (sub, (color, fill)) in enumerate(zip("₁₂₃", colors)):
    y = 248+47*k
    d.text(82, y+7, str(k+1), 20)
    d.arrow(102, y, 235, y, BLUE)
    d.ellipse(333, y, 91, 21, fill, color)
    d.text(333, y+6, f"$x({k+1}) = a{sub} ∈ A{sub}$", 20, color)
    v = 134+79*k
    d.text(555, v+7, f"$λ{sub}$", 22, BLUE)
    d.dot(588, v, BLUE)
    d.ellipse(821, v, 101, 46, fill, color)
    d.arrow(597, v, 738, v, BLUE, 2.4)
    d.dot(746, v, BLUE)
    d.text(796, v+7, f"$x(λ{sub})$", 22)
    d.text(875, v+7, f"$A_{{λ{sub}}}$", 23, color)
for x in [568, 821]:
    d.text(x, 359, "$⋮$", 23, GRAY)
d.band(10, 386, 940, 46, "$x ∈ ∏_{λ∈Λ} A_{λ}　⇔　x : Λ → ⋃_{λ∈Λ} A_{λ}$　かつ　$∀λ ∈ Λ,　x(λ) ∈ A_{λ}$", 22, BLUE, BLUE_BG)
d.save()
