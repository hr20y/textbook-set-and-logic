"""Well-ordering is tested on *every* nonempty subset."""
from relation_diagram import RelationDiagram, GROUPS, BLUE, GREEN, GREEN_BG, RED, GRAY

d = RelationDiagram(__file__, 460,
    "自然数は整列している。整数の負の部分と非負実数の開区間 (0, 1) には最小元がない。"
    "自然数の直積の辞書式順序では (2, 1) より前に第1行の全要素があり、直前の元はない。")
d.panels("(a) 通常の順序と整列性", "(b) $(ℕ × ℕ, ≤_{lex})$ の辞書式順序", 445, 20)
d.band(15, 49, 449, 38, "○　$(ℕ, ≤)$　空でない部分集合は必ず最小元をもつ", 16, GREEN, GREEN_BG)
d.number_line(56, 118, 54, range(1, 8))
for i in range(1, 8):
    selected = i == 3 or i >= 5
    d.dot(2+54*i, 118, BLUE if selected else GRAY, 7 if selected else 4)
d.text(434, 108, "$⋯$", 19, GRAY)
d.arrow(200, 161, 173, 128, GREEN, 2)
d.text(323, 167, "例　$A = {3, 5, 6, …}$　min $A = 3$", 16, GREEN)
d.line(16, 184, 464, 184)
d.text(240, 211, "×　$(ℤ, ≤)$　負の整数全体に最小元なし", 17, RED, 600)
d.number_line(73, 249, 59, range(-3, 3))
for i in range(-3, 3):
    d.dot(250+59*i, 249, RED if i < 0 else GRAY, 7 if i < 0 else 4)
d.text(411, 251, "$⋯$", 19, GRAY)
d.path("M193 231 H29", RED, 2.4, "5 5", True)
d.text(240, 305, "$A = {…, −3, −2, −1}$　どの元にも小さい元がある", 16, RED)
d.line(16, 318, 464, 318)
d.text(240, 345, "×　$(ℝ_{≥0}, ≤)$　開区間 $A = (0, 1)$ に最小元なし", 17, RED, 600)
d.number_line(73, 379, 158, range(3))
d.line(73, 379, 231, 379, BLUE, 7)
for x in [73, 231]:
    d.ellipse(x, 379, 6, 6, "white", BLUE, 2.5)
d.text(240, 440, "下に有界でも inf $A = 0 ∉ A$ なので最小元なし", 16, RED)

d.text(717, 68, "下へ第1成分 $i$ が増え、右へ第2成分 $j$ が増える", 16, GRAY)
for i, (color, bg) in enumerate(GROUPS, 1):
    y = 109+(i-1)*81
    d.text(532, y+6, f"$i = {i}$", 18, color)
    for j in range(1, 5):
        x = 504+92*j
        d.node(x, y, (i, j), (color, bg), 62, 34, 19, 3 if (i, j) == (2, 1) else 1.6)
        d.arrow(x+34, y, x+58, y, color, 1.9)
    d.text(931, y+6, "$⋯$", 20, color)
    if i < 3:
        d.path(f"M932 {y+12} v14 q0 14 -14 14 H610 q-14 0 -14 14 v6", GRAY, 1.8, "5 6", True)

d.text(532, 313, "$⋮$", 22, GRAY)
d.text(760, 316, "破線は行の順序を表す", 15, GRAY)
d.band(495, 330, 450, 40, "$(2, 1)$ は最小元ではなく、直前の元もない", 17, GREEN, GREEN_BG)
d.text(720, 394, "空でない $A$ で第1成分の最小値 $i₀$ を選び、", 16)
d.text(720, 420, "$i₀$ 行の $A$ の元から第2成分の最小値 $j₀$ を選ぶ。", 16)
d.text(720, 449, "最小元　min $A = (i₀, j₀)$", 18, BLUE, 700)
d.save()
