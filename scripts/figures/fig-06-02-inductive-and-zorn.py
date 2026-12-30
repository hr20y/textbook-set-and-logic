"""Upper bounds of chains, two maximal elements, and two unbounded chains."""
from choice_diagram import (ChoiceDiagram, BLUE, BLUE_BG, GRAY, GREEN, GREEN_BG,
                            MUTED, ORANGE, ORANGE_BG, PALE, PINK, RED, RULE)

d = ChoiceDiagram(__file__, 450,
    "左の鎖 C に上界 u があり、この順序集合には比較できない極大元が二つある。"
    "自然数の鎖と有限部分集合の鎖には、それぞれの順序集合内に上界がない。"
    "いずれの例でも、各元より真に大きい元が存在する。")
d.panels("(a) 帰納的順序集合とツォルンの補題", "(b) 帰納的でない反例（極大元なし）", 440, 19)
d.box(20, 52, 440, 266, RULE, PALE, 20)
d.text(46, 83, "$X$", 22, GRAY)
# The right branch and the two maxima. Only the highlighted chain is in C.
left = [(240, 290), (172, 244), (126, 196)]
right = [left[0], (308, 244), (357, 196), (357, 139), (357, 91)]
for a, b in zip(right, right[1:]):
    d.edge(a, b, MUTED, gap=11)
for p in right[1:-1]:
    d.dot(*p, GRAY, 8)
for a, b in zip(left, left[1:]):
    d.edge(a, b, BLUE, gap=12)
d.arrow(126, 183, 126, 154, GREEN, 2.6)
d.arrow(126, 124, 126, 103, GRAY, 2.3)
for p in left:
    d.dot(*p, BLUE, 10)
d.dot(126, 139, GREEN, 12)
d.text(88, 243, "鎖 $C$", 20, BLUE, 700)
d.text(236, 138, "上界 $u ∈ X$", 19, GREEN, 700)
d.text(236, 167, "$∀c ∈ C,　c ≤ u$", 19, GREEN)
for x, i in [(126, 1), (357, 2)]:
    d.box(x-59, 66, 118, 35, ORANGE, ORANGE_BG, 16, 2.3)
    d.text(x, 89, f"極大元 $m_{{{i}}}$", 18, ORANGE, 700)
d.text(240, 347, "どの鎖も $X$ 内に上界をもつ", 19, BLUE, 600)
d.text(240, 379, "$⇒$　極大元 $m$ が少なくとも1つ存在", 19, ORANGE, 700)
d.text(240, 414, "この例では $m_{1}$ と $m_{2}$ は比較できず、最大元はない。", 16, GRAY)

d.text(720, 70, "$(ℕ, ≤)$　自然数の鎖", 19, BLUE, 700)
for i, x in enumerate((548, 635, 722, 809), 1):
    d.circle(x, 109, str(i), r=19)
    if i < 4:
        d.arrow(x+24, 109, x+63, 109, BLUE, 2.5)
d.path("M835 109 H895", RED, 2.4, "5 5", True)
d.text(914, 115, "…", 21, RED)
d.text(720, 155, "鎖 $ℕ$ 自体に $ℕ$ 内の上界はない。", 17, RED, 600)
d.text(720, 182, "各 $n$ に対し $n < n + 1$ なので極大元もない。", 16)
d.line(502, 200, 938, 200)
d.text(720, 231, "$(𝒫_{fin}(ℕ), ⊆)$　有限部分集合の鎖", 19, BLUE, 700)
d.box(500, 250, 273, 95, BLUE, BLUE_BG, 11)
d.text(636, 274, "鎖 $𝒦 = {I_{n} ∣ n ∈ ℕ}$", 17, BLUE)
for x, w, name in [(531, 20, "{1}"), (607, 28, "{1, 2}"), (697, 36, "{1, 2, 3}")]:
    d.ellipse(x, 310, w, 22, "white", BLUE)
    d.text(x, 316, f"${name}$", 16, BLUE)
for x in (565, 648):
    d.text(x, 316, "$⊊$", 17, BLUE)
d.text(754, 315, "…", 17, BLUE)
d.path("M777 298 H807", RED, 2, "4 4", True)
d.box(812, 250, 133, 95, RED, PINK, 10, 1.8, True)
d.text(878, 277, "族の外", 16, RED, 700)
d.text(878, 304, "$⋃𝒦 = ℕ$", 19, RED)
d.text(878, 329, "$ℕ ∉ 𝒫_{fin}(ℕ)$", 17, RED)
d.text(720, 379, "有限集合は $ℕ$ を含めないため、この鎖に上界はない。", 16, RED, 600)
d.text(720, 411, "どの有限集合にも新たな自然数を加えられ、極大元もない。", 15)
d.save()
