"""The fixed point on the least admissible set, then AC applied to chains."""
from choice_diagram import (ChoiceDiagram, BLUE, BLUE_BG, GREEN, GREEN_BG,
                            LILAC, PALE, PINK, PURPLE, RED, RULE)

d = ChoiceDiagram(__file__, 460,
    "最小の許容部分集合 M は鎖で、その上限 m は膨張写像 F の不動点である。"
    "極大元がないと仮定すると、選択公理で各鎖に真の上界を付け加える膨張写像を作れる。"
    "この写像は不動点をもたず、左の定理に矛盾する。")
d.panels("(a) ブルバキ＝ヴィットの不動点定理（AC 不要）",
         "(b) AC ⇒ ツォルンの補題（背理法）", 449, 18)
d.band(18, 50, 444, 40, "最小の許容部分集合　$M = ⋂𝒜$", 18, BLUE, BLUE_BG)
# A schematic chain. The upper limit of a chain C illustrates the case c < F(c).
axis = 84
for bottom, top in [(418, 379), (379, 340), (340, 259), (259, 202), (202, 132)]:
    if bottom in (340, 202):
        d.path(f"M{axis} {bottom-10} V{top+12}", BLUE, 3.2, "3 6", True)
    else:
        d.arrow(axis, bottom-10, axis, top+10, BLUE, 3.4)
for y, name in [(418, "基準元　$a = min M$"), (379, "$F(a)$"), (340, "$F(F(a))$"),
                (259, "$c = sup C$"), (202, "$F(c)$")]:
    d.dot(axis, y, BLUE, 8)
    d.text(108, y+6, name, 18, BLUE, 500, "start")
d.path("M74 124 C18 76 18 184 72 142", GREEN, 2.7, arrow=True)
d.dot(axis, 132, GREEN, 12)
d.text(112, 123, "上限　$m = sup M ∈ M$", 18, GREEN, 700, "start")
d.text(112, 151, "$m ≤ F(m) ≤ m　⇒　F(m) = m$（不動点）", 17, GREEN, 600, "start")
d.path("M67 202 H52 V259 H67", PURPLE, 2.4)
d.path("M98 230 H210", PURPLE, 1.8, "4 5")
d.box(211, 177, 251, 112, PURPLE, LILAC, 10)
d.text(336, 203, "極端元 $c ∈ E$ による二分", 17, PURPLE, 700)
d.text(336, 229, "$M = M_{c}$ の各 $x$ について", 16, PURPLE)
d.text(336, 264, "$x ≤ c$ または $F(c) ≤ x$", 18, PURPLE)
d.arrow(336, 294, 336, 314, PURPLE, 2.6)
d.box(211, 318, 251, 79, "none", BLUE_BG, 10)
d.text(336, 346, "すべての元が極端元 $E = M$", 16, BLUE, 600)
d.text(336, 377, "$⇒$　$M$ は1本の鎖", 18, BLUE, 700)
d.flow([
    (RULE, PALE, "帰納的順序集合 $(X, ≤)$ に極大元がないと仮定",
     "任意の鎖 $C ∈ 𝒞(X)$ に対し、上界 $u ∈ X$ が存在"),
    (RULE, PALE, "上界 $u$ は極大でないので $u < v$ となる $v$ が存在",
     "各 $c ∈ C$ で $c ≤ u < v$ より、真上界集合は空でない",
     "$S(C) = {y ∈ X ∣ ∀c ∈ C,　c < y} ≠ ∅$"),
    (RED, PINK, "選択公理 (AC5) を使うのはこの段階だけ",
     "選択関数 $g$ で $g(S(C)) ∈ S(C)$ を選び、膨張写像を定義",
     "$F(C) = C ∪ {g(S(C))} ∈ 𝒞(X)$"),
    (GREEN, GREEN_BG, "$g(S(C)) ∉ C$ より $C ⊊ F(C)$ で不動点がない",
     "一方、$(𝒞(X), ⊆)$ は空でなく鎖完備",
     "左の不動点定理に矛盾　$⇒$　極大元が存在"),
])
d.save()
