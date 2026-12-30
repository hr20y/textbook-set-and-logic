"""Two injections yielding continuum size; selected levels, not successor claims."""
from cardinal_diagram import (CardinalDiagram, BLUE, BLUE_BG, GREEN, GREEN_BG,
                              RED, PINK, PURPLE, LILAC, PALE, GRAY, RULE, INK)

d = CardinalDiagram(__file__, 460,
    "2値無限列を実数へ、実数を有理数のべき集合へ単射で写すと、両者の濃度は一致する。"
    "右の階層は代表例で、可算濃度と連続体濃度の間に濃度が存在しないという主張が連続体仮説である。")
d.panels("(a) 連続体濃度 $𝔠$ の挟み撃ち", "(b) 濃度の階層と連続体仮説", 449, 20)
d.node(121, 93, "{0, 1}^{ℕ} ≈ 𝒫(ℕ)", (GREEN, GREEN_BG), 202, 48, 19)
d.arrow(228, 93, 350, 93, GREEN, 3)
d.text(287, 78, "単射 $Φ$", 16, GREEN, 600)
d.text(287, 118, "$(0, 1) ⊆ ℝ$", 16, GREEN)
d.ellipse(406, 93, 43, 43, GREEN_BG, GREEN, 2.3)
d.text(406, 101, "$𝔠 = |ℝ|$", 20, GREEN)
d.node(121, 185, "𝒫(ℚ) ≈ 𝒫(ℕ)", (BLUE, BLUE_BG), 202, 48, 19)
d.path("M406 143 V171 Q406 185 392 185 H229", BLUE, 3, arrow=True)
d.text(315, 171, "単射 $Δ$（稠密性）", 16, BLUE, 600)
d.text(121, 146, "$≈$", 25, GRAY)
d.box(18, 229, 444, 69, RED, PINK, 9, 1.6)
d.text(240, 254, "シュレーダー＝ベルンシュタインの定理", 17, RED, 700)
d.text(240, 283, "$ℝ ≈ {0, 1}^{ℕ} ≈ 𝒫(ℕ)$", 21, RED)
d.box(18, 314, 444, 132, RULE, "white", 9, 1.4)
d.text(240, 339, "同じ濃度 $𝔠$ をもつ集合", 17, GREEN, 700)
for y, name, items in [
        (370, "区間", "$(a, b),  [a, b),  [a, b]$　$(a < b)$"),
        (401, "空間と数列", "$ℝ^{n}$　$(n ≥ 1)$、$ℕ^{ℕ}$、$ℝ^{ℕ}$"),
        (432, "除去と置換", "$ℝ ∖ ℚ$、Bij$(ℕ)$")]:
    d.text(42, y, name, 16, GRAY, 600, "start")
    d.text(173, y, items, 18, INK, 500, "start")

d.step(51, "べき集合", "$2^{𝔠} = |𝒫(ℝ)| = |ℝ^{ℝ}| < 2^{2^{𝔠}} < ⋯$", PURPLE, LILAC, 19)
d.step(151, "連続体", "$𝔠 = 2^{ℵ₀} = |ℝ| = |𝒫(ℕ)| = |ℝ^{n}| = |ℝ^{ℕ}|$", GREEN, GREEN_BG, 18)
d.step(269, "可算無限", "$ℵ₀ = |ℕ| = |ℤ| = |ℚ| = |𝒫_{fin}(ℕ)|$", BLUE, BLUE_BG, 19)
d.step(350, "有限", "$0 < 1 < 2 < ⋯ < n < ⋯$", GRAY, PALE, 20)
for bottom, top, color in [(151, 98, PURPLE), (269, 198, GREEN), (350, 316, BLUE)]:
    d.arrow(531, bottom-5, 531, top+5, color, 2.4)
d.text(748, 121, "各段は代表例。中間に別の濃度が", 15, GRAY)
d.text(748, 141, "存在しないとは限らない。", 15, GRAY)
d.box(564, 206, 365, 55, GRAY, "white", 8, 1.4, True)
d.text(746, 228, "$ℵ₀$ と $𝔠$ の間に別の濃度は存在するか？", 16)
d.text(746, 251, "連続体仮説（CH）は ZFC から独立", 15, PURPLE, 700)
d.text(746, 338, "どの有限濃度よりも大きい", 15, GRAY)
d.band(496, 408, 448, 38, "任意の2集合の比較可能性 ⇔ 選択公理（6.3 節）", 16, INK, PALE)
d.save()
