"""Track a point, then compare the two bracketings of a triple composition."""
from diagram import BLUE, BLUE_BG, GREEN, GREEN_BG, ORANGE, GRAY
from map_diagram import MapDiagram, PURPLE, LILAC

d = MapDiagram(__file__, 960, 420,
               "まず f、次に g を適用すると g(f(x)) に移る。さらに h を適用する場合、"
               "最初の二つを合成しても最後の二つを合成しても、同じ X から W への写像になる。")
d.panels("(a) 合成写像　$g ∘ f : X → Z$", "(b) 結合法則の可換図式", 406)
for x, name, value, stroke, fill in [
    (73, "X", "x", BLUE, BLUE_BG), (240, "Y", "f(x)", GREEN, GREEN_BG),
    (407, "Z", "g(f(x))", PURPLE, LILAC),
]:
    d.oval(x, 164, 56, 76, name, stroke, fill)
    d.dot(x, 178, stroke, 6)
    d.text(x, 157, f"${value}$", 23, stroke)
for x, label, color in [(73, "f", BLUE), (240, "g", GREEN)]:
    d.arrow(x+11, 178, x+156, 178, color, 2.8)
    d.text(x+84, 167, f"${label}$", 25, color)
d.path("M73 190 C73 322 407 322 407 190", PURPLE, 3, arrow=True)
d.text(240, 273, "$g ∘ f$", 23, PURPLE)
d.text(240, 332, "$x ↦ f(x) ↦ g(f(x))$", 23)
d.band(12, 355, 456, 52, "$(g ∘ f)(x) = g(f(x))$　右の $f$ を先に適用", 19, PURPLE, LILAC)

for x, name in zip([537, 659, 781, 903], "XYZW"):
    d.text(x, 205, f"${name}$", 27)
for x, name in zip([537, 659, 781], "fgh"):
    d.arrow(x+21, 197, x+101, 197, GRAY)
    d.text(x+61, 186, f"${name}$", 22)
for curve, x, y, label, color in [
    ("M528 178 C520 50 920 50 912 178", 720, 67, "h ∘ (g ∘ f)", BLUE),
    ("M547 176 C582 114 736 114 771 176", 659, 117, "g ∘ f", BLUE),
    ("M669 216 C704 278 858 278 893 216", 781, 285, "h ∘ g", ORANGE),
    ("M528 216 C520 344 920 344 912 216", 720, 337, "(h ∘ g) ∘ f", ORANGE),
]:
    d.path(curve, color, 2.6, arrow=True)
    d.text(x, y, f"${label}$", 21, color)
d.band(492, 355, 456, 52, "$h ∘ (g ∘ f) = (h ∘ g) ∘ f$", 24)
d.save()
