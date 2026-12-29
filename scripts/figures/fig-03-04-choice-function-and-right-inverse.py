"""Choosing one point in each set and one preimage over each target."""
from diagram import BLUE, BLUE_BG, GREEN, GREEN_BG, ORANGE, ORANGE_BG, GRAY
from map_diagram import MapDiagram, PURPLE, LILAC, RED, MUTED, PALE

d = MapDiagram(__file__, 960, 460,
               "左の赤い点は各集合から一つずつ選ばれた元。右の緑の点は各 y のファイバーから"
               "選んだ h(y) であり、f で y に戻る。この選び方が右逆写像を定める。")
d.panels("(a) 集合族の選択関数　$c : ℱ → ⋃ ℱ$", "(b) 全射のファイバー族と右逆写像 $h$（切断）", 446, 20)
colors = [(BLUE, BLUE_BG), (GREEN, GREEN_BG), (ORANGE, ORANGE_BG), (PURPLE, LILAC)]
chosen = [178, 243, 142, 203]
for i, (sub, (color, fill)) in enumerate(zip("₁₂₃₄", colors)):
    x = 67+109*i
    d.oval(x, 203, 46, 112, f"A{sub}", color, fill)
    for dx, y in [(-10, 130), (18, 158), (-18, 202), (19, 238), (-5, 283)]:
        if abs(y-chosen[i]) > 28:
            d.dot(x+dx, y, color, 5)
    d.text(x, 348, f"$c(A{sub})$", 21, RED)
d.text(464, 213, "$⋯$", 21, GRAY)
d.path("M67 178 C104 178 132 243 176 243 S241 142 285 142 S358 203 394 203", RED, 2.6, "6 6")
for i, y in enumerate(chosen):
    d.dot(67+109*i, y, RED, 8)
d.text(241, 382, "各集合から元を1つずつ選ぶ", 18, GRAY)
d.band(10, 397, 460, 50, "$∀A ∈ ℱ,　c(A) ∈ A$　（$c ∈ ∏_{A∈ℱ} A$）", 19, RED)

d.text(507, 158, "$X$", 23)
d.text(507, 358, "$Y$", 23)
d.box(527, 64, 419, 179, GRAY, PALE, 8)
d.box(527, 320, 419, 63, GRAY, PALE, 8)
for i, (sub, y) in enumerate(zip("₁₂₃", [171, 125, 192])):
    x = 590+124*i
    d.box(x-57, 70, 114, 167, "none", [BLUE_BG, LILAC, ORANGE_BG][i], 5)
    d.text(x, 95, f"$f^{{−1}}({{y{sub}}})$", 19)
    for dx, v in [(-26, 124), (28, 143), (-14, 165), (-26, 210), (31, 223)]:
        if abs(v-y) > 26 and not (i == 1 and v == 165):
            d.dot(x+dx, v, MUTED)
    d.arrow(x-24, 244, x-6, 331, GRAY, 2.5)
    d.text(x-35, 289, "$f$", 23, GRAY)
    d.arrow(x+4, 330, x+14, y+11, GREEN, 2.8)
    d.text(x+29, 289, "$h$", 22, GREEN)
    d.dot(x, 340)
    d.text(x, 372, f"$y{sub}$", 22)
    d.text(x-24, y+35 if i == 1 else y+6, f"$h(y{sub})$", 17, GREEN)
d.path("M604 171 C651 171 687 125 728 125 S806 192 852 192", GREEN, 3)
for x, y in [(604, 171), (728, 125), (852, 192)]:
    d.dot(x, y, GREEN, 7)
for y in [166, 356]:
    d.text(922, y, "$⋯$", 22, GRAY)
d.band(490, 397, 460, 50, "$∏_{y∈Y} f^{−1}({y}) = {h ∈ X^{Y} ∣ f ∘ h = $id$_{Y}}$", 20, GREEN, GREEN_BG)
d.save()
