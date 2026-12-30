"""The five equivalent forms and a transversal of a tagged family."""
from choice_diagram import (ChoiceDiagram, BLUE, BLUE_BG, GREEN, GREEN_BG, GRAY,
                            LILAC, ORANGE, ORANGE_BG, PINK, PURPLE, RED)

d = ChoiceDiagram(__file__, 450,
    "AC1 から AC2、AC3、AC4 を経て AC1 に戻り、AC1 と AC5 は互いに導ける。"
    "共通元 y に所属集合のタグを付けると別々の順序対となり、両方を選んでよい。")
d.panels("(a) 5つの同値表現と証明の循環", "(b) タグ付けによる互いに素化", 438, 20)

# AC5 is outside the cycle. The two directions use different constructions.
d.card(133, 89, 212, 70, "(AC1) 集合族の選択関数", "$c : ℱ → ⋃ℱ$")
d.card(382, 89, 172, 70, "(AC5) 選択関数", "$𝒫(X) ∖ {∅} → X$", PURPLE, LILAC)
d.arrow(246, 89, 289, 89, PURPLE, 2.7, True)
d.text(267, 74, "特殊化", 15, PURPLE)
d.text(267, 114, "制限", 15, PURPLE)
d.card(105, 243, 186, 80, "(AC4) 選択集合 $S$", "完全代表系", RED, PINK)
d.card(362, 243, 210, 80, "(AC2) 直積の非空性", "$∏_{λ ∈ Λ} A_{λ} ≠ ∅$", size=20)
d.card(232, 400, 216, 72, "(AC3) 全射の右逆写像", "$f ∘ h = id_{Y}$", size=20)
d.path("M64 196 Q64 155 92 130", RED, 3.4, arrow=True)
d.text(151, 153, "タグ付け", 16, RED, 700)
d.text(151, 180, "$A × {A}$", 19, RED)
d.path("M220 130 Q294 153 294 196", BLUE, 3, arrow=True)
d.text(381, 153, "値域の集合族", 16, BLUE, 700)
d.text(381, 180, "$ℱ = {A_{λ} ∣ λ ∈ Λ}$", 17, BLUE)
d.path("M410 290 Q410 371 347 394", BLUE, 3, arrow=True)
d.text(320, 311, "ファイバー族", 16, BLUE, 700)
d.text(320, 339, "$f^{−1}({y})$", 19, BLUE)
d.path("M117 395 Q45 371 45 290", BLUE, 3, arrow=True)
d.text(146, 311, "標準射影 $π_{R}$ の", 16, BLUE, 700)
d.text(146, 338, "右逆写像", 16, BLUE, 700)

d.text(720, 64, "元の集合族 $ℱ = {A, B}$", 18, GRAY, 600)
for x, label, color, fill in [(646, "A = {x, y}", BLUE, BLUE_BG),
                                (794, "B = {y, z}", GREEN, GREEN_BG)]:
    d.ellipse(x, 126, 108, 48, fill, color, 2)
    d.text(x, 108, f"${label}$", 18, color)
# The lens is bounded by the two original ellipses.
d.items.append('<clipPath id="overlap"><ellipse cx="646" cy="126" rx="108" ry="48"/></clipPath>')
d.items.append('<g clip-path="url(#overlap)">')
d.ellipse(794, 126, 108, 48, ORANGE_BG, ORANGE, 1.5)
d.items.append("</g>")
d.ellipse(646, 126, 108, 48, "none", BLUE, 2)
for x, name, color in [(633, "x", BLUE), (720, "y", ORANGE), (807, "z", GREEN)]:
    d.dot(x, 124, color, 5)
    d.text(x, 148, f"${name}$", 20, color)
d.arrow(720, 182, 720, 220, GRAY, 4)
d.text(609, 207, "$A ↦ A × {A}$", 19, BLUE)
d.text(831, 207, "$B ↦ B × {B}$", 19, GREEN)
d.text(720, 244, "タグ付き集合族 $𝒟$（対ごとに互いに素）", 17, GRAY, 600)
for x, name, labels, color, fill in [(606, "A", "xy", BLUE, BLUE_BG),
                                     (834, "B", "yz", GREEN, GREEN_BG)]:
    d.box(x-101, 258, 202, 85, color, fill, 14)
    d.text(x, 285, f"${name} × {{{name}}}$", 19, color)
    for dx, a in zip((-44, 44), labels):
        if a == "y":
            d.items.append('<g stroke-dasharray="5 3">')
            d.ellipse(x+dx, 315, 39, 20, PINK, RED, 2)
            d.items.append("</g>")
        d.text(x+dx, 321, f"$({a}, {name})$", 19, RED if a == "y" else color)
d.text(720, 367, "選択集合 $S$ の 2 点　$(y, A) ≠ (y, B)$", 18, RED, 700)
d.text(720, 399, "第1成分を取り出して選択関数 $c$ を構成", 17)
d.text(720, 430, "$c(A) = c(B) = y ∈ A ∩ B$", 21, ORANGE)
d.save()
