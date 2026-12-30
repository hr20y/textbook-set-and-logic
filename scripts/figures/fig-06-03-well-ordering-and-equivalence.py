"""End extensions, a counterexample, and the cycle AC → ZL → WO → AC."""
from choice_diagram import (ChoiceDiagram, BLUE, BLUE_BG, GREEN, GREEN_BG,
                            LILAC, PINK, PURPLE, RED, RULE)

d = ChoiceDiagram(__file__, 460,
    "始切片を保って末尾にだけ元を追加すれば、鎖の和集合も整列する。"
    "手前に追加し続けた場合には最小元が消えることがある。"
    "選択公理、ツォルンの補題、整列可能定理は互いに同値である。")
d.panels("(a) 始切片延長順序 $(𝒲(X), ≼)$ の構造",
         "(b) 選択公理と同値な諸命題", 449, 19)
d.text(240, 65, "$(A_{1}, R_{1}) ≼ (A_{2}, R_{2}) ≼ ⋯ ≼ (U, R)$", 20, BLUE)
# A common left endpoint shows that each earlier well-order is an initial segment.
for i, label in enumerate(["(A_{1}, R_{1})", "(A_{2}, R_{2})", "(U, R)"]):
    y = 92+36*i
    d.text(68, y+6, f"${label}$", 17)
    d.box(120, y-12, 126, 24, BLUE, BLUE_BG, 4)
    d.text(183, y+3, "$A_{1}$", 16, BLUE)
    if i >= 1:
        d.box(248, y-12, 106, 24, GREEN, GREEN_BG, 4)
        d.text(301, y+3, "$A_{2} ∖ A_{1}$", 16, GREEN)
    if i == 2:
        d.box(356, y-12, 100, 24, GREEN, GREEN_BG, 4)
        d.text(406, y+3, "$U ∖ A_{2}$", 16, GREEN)
d.text(354, 97, "末尾にだけ追加", 16, GREEN, 700)
d.arrow(365, 128, 450, 128, GREEN, 2.6)
d.text(240, 202, "鎖の上界　$U = ⋃_{i} A_{i}$、$R = ⋃_{i} R_{i}$", 18, BLUE, 600)
# The chain itself need not have a first member meeting S.
d.text(240, 230, "$∅ ≠ S ⊆ U$ と交わる鎖の元 $(A_{0}, R_{0})$ を1つとると", 16)
d.text(240, 255, "$min S = min(S ∩ A_{0})$", 19, GREEN)
d.line(20, 268, 460, 268, RULE)
d.box(28, 282, 212, 35, BLUE, BLUE_BG, 7)
d.text(134, 305, "極大元 $(M, R_{M})$", 18, BLUE, 600)
d.path("M248 299 H305", RED, 2.4, "5 4", True)
d.dot(318, 299, RED, 8)
d.text(392, 305, "$x_{0} ∈ X ∖ M$", 18, RED)
d.text(240, 343, "末尾に $x_{0}$ を追加できれば極大性に矛盾　$⇒　M = X$", 16, RED, 600)
d.box(17, 361, 446, 85, RED, PINK, 10)
d.arrow(113, 383, 37, 383, RED, 2.5)
d.text(275, 388, "反例　手前に元を追加し続ける場合", 16, RED, 700)
d.text(240, 414, "${−1} ⊊ {−2, −1} ⊊ {−3, −2, −1} ⊊ ⋯$", 17, RED)
d.text(240, 437, "和集合 $ℤ_{<0}$ に最小元がなく、整列しない。", 16, RED)

# Arrows follow the direction of the proofs, not just the equivalences.
d.card(659, 83, 150, 66, "選択公理", "AC（6.1節）", size=16)
d.card(563, 253, 132, 68, "整列可能定理", "WO（6.3節）", title_size=16, size=16)
d.card(755, 253, 134, 68, "ツォルンの補題", "ZL（6.2節）", title_size=16, size=16)
d.arrow(682, 122, 735, 213, BLUE, 3.8)
d.arrow(681, 253, 636, 253, BLUE, 3.8)
d.arrow(583, 213, 636, 122, BLUE, 3.8)
d.text(553, 147, "$c(A)$", 18, BLUE)
d.text(553, 171, "$= min A$", 18, BLUE)
d.text(830, 145, "ブルバキ＝ヴィット", 16, BLUE, 600)
d.text(830, 170, "＋ (AC5)", 16, BLUE, 600)
d.text(700, 311, "部分整列集合の族 $(𝒲(X), ≼)$", 16, BLUE, 600)
d.arrow(826, 253, 854, 253, PURPLE, 2.3, True)
d.box(855, 201, 100, 104, PURPLE, LILAC, 10)
for i, part in enumerate(["ハウスドルフ", "の極大原理", "（6.2節）"]):
    d.text(905, 233+i*24, part, 15, PURPLE, 600)
d.path("M531 293 V377", GREEN, 2.5, arrow=True)
d.path("M557 377 V293", GREEN, 2.5, arrow=True)
d.text(601, 341, "WO → CC　整列集合の比較定理", 16, GREEN, 600, "start")
d.text(601, 368, "CC → WO　ハルトークスの定理", 16, GREEN, 600, "start")
d.card(720, 415, 440, 61, "濃度の比較可能性 CC ⇔ 三分律 CT", "6.3節", GREEN, GREEN_BG, 17, 16)
d.save()
