"""Two round trips and the two reasons for strict inclusions."""
from diagram import BLUE, BLUE_BG, GRAY, GREEN, GREEN_BG
from map_diagram import MapDiagram, RED, PURPLE, LILAC

d = MapDiagram(__file__, 960, 480,
               "左では x₁ と x₂ が同じ y に移るため、逆像をとると A の外の x₂ が加わる。"
               "右では y₀ が値域に属さないため、像をとり直すと y₀ は含まれない。")
d.panels("(a) 像 $f(A)$ と往復　$A ⊆ f^{−1}(f(A))$",
         "(b) 逆像 $f^{−1}(B)$・ファイバーと往復　$f(f^{−1}(B)) ⊆ B$", 467, 18)
for x in (115, 365, 595, 845):
    d.oval(x, 215, 98, 145, "X" if x in (115, 595) else "Y")
d.items.append('<g stroke-dasharray="6 4">')
d.ellipse(115, 195, 80, 111, LILAC, PURPLE, 2)
d.items.append('</g>')
d.text(115, 116, "$f^{−1}(f(A))$", 19, PURPLE)
for x, name in [(115, "A"), (365, "f(A)")]:
    d.ellipse(x, 181, 61, 52, BLUE_BG, BLUE, 2)
    d.text(x, 172, f"${name}$", 21, BLUE)
for y1, y2, color in [(153, 153, BLUE), (210, 210, BLUE), (270, 210, PURPLE), (329, 329, GRAY)]:
    d.dot(142, y1, color)
    if y1 == y2:
        d.dot(346, y2, color)
    d.arrow(150, y1, 338, y2+(6 if y1 != y2 else -5 if y1 == 210 else 0), color)
d.text(112, 216, "$x₁$", 22, BLUE)
d.text(112, 276, "$x₂$", 22, PURPLE)
d.text(372, 216, "$y$", 22, BLUE)
d.text(240, 386, "$y = f(x₁) = f(x₂)$", 21, PURPLE)
d.band(10, 399, 460, 69, "同じ値に移る $x₂ ∈ X ∖ A$ も戻るため　$A ⊊ f^{−1}(f(A))$", 17, PURPLE, LILAC)

# In Y, clip Im(f) to B to distinguish their intersection from the remainder.
d.ellipse(845, 173, 76, 92, "#dfece7", "#61877d")
d.ellipse(845, 258, 76, 90, GREEN_BG, GREEN, 2)
d.items.append('<defs><clipPath id="B"><ellipse cx="845" cy="258" rx="76" ry="90"/>'
               '</clipPath></defs><g clip-path="url(#B)">')
d.ellipse(845, 173, 76, 92, "#92d8b8", GREEN)
d.items.append("</g>")
d.text(846, 119, "Im$(f)$", 18, GREEN)
d.text(881, 291, "$B$", 23, GREEN)
d.ellipse(595, 233, 83, 107, GREEN_BG, GREEN, 2)
d.text(595, 160, "$f^{−1}(B)$", 21, GREEN)
d.ellipse(595, 229, 68, 55, "white", GREEN, 1.6)
d.text(579, 220, "ファイバー", 15, GREEN, 600)
d.text(579, 246, "$f^{−1}({y₁})$", 19, GREEN)
for a, b, offset, color in [(105, 136, 0, GRAY), (201, 210, -6, GREEN),
                             (257, 210, 6, GREEN), (305, 240, 0, GREEN)]:
    d.dot(634, a, color)
    d.arrow(642, a, 815, b+offset, color)
    d.dot(824, b, color)
d.text(855, 216, "$y₁$", 22, GREEN)
d.text(822, 317, "×", 25, RED, 700)
d.text(852, 317, "$y₀$", 22, RED)
d.text(720, 386, "$y₀ ∈ B ∖ $Im$(f)$　$⇒$　$f^{−1}({y₀}) = ∅$", 20, RED)
d.band(490, 399, 460, 69, "$f(f^{−1}(B)) = B ∩ $Im$(f) ⊆ B$", 21, GREEN, GREEN_BG)
d.save()
