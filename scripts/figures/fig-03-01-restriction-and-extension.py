"""Graphs of extensions and glued maps, with domains shown as vertical strips."""
from diagram import BLUE, BLUE_BG, GRAY, GREEN, GREEN_BG, ORANGE
from map_diagram import MapDiagram, PURPLE, LILAC

d = MapDiagram(__file__, 960, 440,
               "左の二つの拡張は A の上で同じ青い曲線に一致する。右では A と B の共通部分で"
               "二つの曲線が重なり、全体で一つのグラフをなす。")
d.panels("制限 $f|_{A}$ と拡張の非一意性", "写像の貼り合わせ　$X = A ∪ B$")
for x, w, fill in [(157, 174, BLUE_BG), (526, 138, BLUE_BG),
                   (664, 119, LILAC), (783, 138, GREEN_BG)]:
    d.box(x, 69, w, 211, "none", fill, 0)
for x in (46, 526):
    d.arrow(x, 280, x, 53)
    d.arrow(x, 280, x+410, 280)
    d.text(x-20, 73, "$Y$", 21)
    d.text(x+411, 303, "$X$", 21)
for x, label, color in [(101, "X ∖ A", GRAY), (244, "A ⊆ X", BLUE), (386, "X ∖ A", GRAY),
                        (595, "A ∖ B", BLUE), (724, "A ∩ B", PURPLE), (852, "B ∖ A", GREEN)]:
    d.text(x, 99, f"${label}$", 21, color)
for curve, color, name, y in [
    ("M46 122 C103 122 110 219 157 219 M331 156 C370 156 396 111 441 115", GREEN, "f₁", 107),
    ("M46 249 C85 249 110 219 157 219 M331 156 C370 156 396 242 441 237", ORANGE, "f₂", 225)
]:
    d.path(curve, color, 3, "8 6")
    d.text(65, y, f"${name}$", 22, color)
d.path("M157 219 C226 219 244 156 331 156", BLUE, 4.5)
d.text(216, 165, "$G_{g}$", 23, BLUE)
d.path("M526 199 C580 120 620 139 664 181", BLUE, 4)
shared = "M664 181 C705 220 744 240 783 194"
d.path(shared, BLUE, 6)
d.path(shared, GREEN, 6, "9 9")
d.path("M783 194 C826 143 871 129 921 185", GREEN, 4)
d.text(599, 125, "$G_{g}$", 22, BLUE)
d.text(724, 160, "$g(x) = h(x)$", 20, PURPLE)
d.text(862, 125, "$G_{h}$", 22, GREEN)
d.text(240, 321, "$G_{g} = G_{f|A} = G_{f} ∩ (A × Y)$", 22, BLUE)
# Capital A is a nested subscript in the graph of the restriction.
d.items[-1] = d.items[-1].replace('|<tspan class="var">A',
                                  '|<tspan class="var" font-size="80%" baseline-shift="sub">A')
d.text(720, 321, "$A ∩ B$ 上で $g|_{A∩B} = h|_{A∩B}$", 21, PURPLE)
d.box(12, 343, 456, 83, "none", BLUE_BG)
d.box(492, 343, 456, 83, "none", GREEN_BG)
d.text(240, 375, "拡張 $f₁, f₂$ は $f₁|_{A} = f₂|_{A} = g$ だが $f₁ ≠ f₂$", 19)
d.text(240, 407, "$X ∖ A$ 上の値の選び方だけ拡張がある", 17)
d.text(720, 375, "$G_{f} = G_{g} ∪ G_{h}$", 23, GREEN)
d.text(720, 407, "このグラフが写像 $f : X → Y$ を一意に定める", 17)
d.save()
