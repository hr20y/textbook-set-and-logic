"""Strength of choice principles and the shift on a countably infinite subset."""
from choice_diagram import (ChoiceDiagram, BLUE, BLUE_BG, GRAY, GREEN, GREEN_BG,
                            LILAC, PALE, PURPLE, RULE)

d = ChoiceDiagram(__file__, 450,
    "AC から DC、可算選択公理の順に弱くなる。無限集合 X への各単射 fₙ を同時に選び、"
    "像の和集合 C を列挙する。C だけを一つずつずらすと、X はその真部分集合と対等になる。")
d.panels("(a) 選択原理の強さの階層", "(b) $AC_{ω}$ からデデキント無限性へ", 439, 20)
d.text(240, 60, "ZF が無矛盾なら、各矢印の逆は ZF で証明できない", 15, GRAY)
for i, (name, detail, color, fill) in enumerate([
        ("AC　選択公理", "ツォルンの補題・整列可能定理と同値", PURPLE, LILAC),
        ("DC　従属選択公理", "直前の選択に依存する可算列の構成", BLUE, BLUE_BG),
        ("$AC_{ω}$　可算選択公理", "空でない集合の列 $(A_{n})_{n ∈ ℕ}$ からの同時選択", GREEN, GREEN_BG)]):
    y = 104+82*i
    d.card(240, y, 434, 60, name, detail, color, fill, 18, 16)
    if i < 2:
        d.arrow(240, y+32, 240, y+50, color, 3.3)
for x, title, detail in [(128, "可算個の可算集合", "その和集合も可算"),
                          (352, "無限 ⇔ デデキント無限", "$ℵ_{0} ≤ |X|$")]:
    d.arrow(x, 300, x, 318, GREEN, 3)
    d.card(x, 348, 212, 56, title, detail, GREEN, GREEN_BG, 16, 16)
d.card(240, 414, 434, 55, "ZF のみで成立", "有限族の選択・列挙族付き可算和の可算性・SB 定理",
       GRAY, PALE, 16, 15)

d.text(720, 64, "無限集合 $X$ に対し　$E_{n} = {f : I_{n} → X ∣ f$ は単射$} ≠ ∅$", 17)
for i, x in enumerate((544, 633, 722), 1):
    d.ellipse(x, 99, 34, 21, GREEN_BG, GREEN)
    d.text(x, 105, f"$E_{{{i}}}$", 19, GREEN)
    d.arrow(x, 122, x, 144, GREEN, 2.8)
    d.text(x, 165, f"$f_{{{i}}}$", 20, GREEN)
d.text(786, 106, "…", 21, GREEN)
d.text(786, 163, "…", 21, GREEN)
d.text(877, 109, "$AC_{ω}$ で", 18, GREEN, 700)
d.text(877, 135, "同時に選択", 17, GREEN, 700)
d.text(877, 161, "$f_{n} ∈ E_{n}$", 19, GREEN)
d.ellipse(720, 222, 216, 48, PALE, GRAY)
d.text(529, 229, "$X$", 21)
for i, (x, radius) in enumerate([(579, 26), (651, 40), (718, 40)], 1):
    d.ellipse(x, 222, radius, 25, BLUE_BG, BLUE, 1.5)
    d.text(x, 228, f"$A_{{{i}}}$", 18, BLUE)
d.ellipse(651, 222, 40, 25, "none", BLUE, 1.5)
d.text(776, 227, "…", 18, BLUE)
d.text(842, 214, "$C = ⋃_{n} A_{n}$", 18, BLUE)
d.text(842, 239, "$A_{n} = Im(f_{n})$", 16, BLUE)
d.text(720, 293, "単射 $g_{n} : A_{n} → ℕ$ が明示できるので $C$ は可算", 17)
d.text(720, 320, "$|A_{m+1}| = m + 1$ より $C$ は無限　$⇒$　$C ≈ ℕ$", 18, BLUE)
d.line(502, 333, 938, 333, RULE)
for i, x in enumerate((534, 614, 694), 1):
    d.text(x, 367, f"$β({i})$", 19, BLUE)
    d.arrow(x+23, 361, x+55, 361, BLUE, 2.3)
d.text(773, 366, "…", 19, BLUE)
d.text(872, 355, "$X ∖ C$", 18, GRAY)
d.text(872, 378, "恒等写像", 16, GRAY)
d.band(502, 390, 436, 48, "$X ≈ X ∖ {β(1)}$　デデキント無限", 19, GREEN, GREEN_BG)
d.save()
