"""The three complete components are exactly the classes of the quotient."""
from itertools import combinations
from relation_diagram import RelationDiagram, BLUE, GROUPS, GRAY, RULE, PALE

d = RelationDiagram(__file__, 440,
    "集合 X の6元は {1, 4}、{2, 5, 6}、{3} に分かれる。各同値類は商集合の1元である。")
for x, title in [(145, "(a) 同値関係 $∼$ の有向グラフ"), (475, "(b) 同値類（$X$ の部分集合）"),
                 (812, "(c) 商集合 $X / ∼$")]:
    d.text(x, 32, title, 19, weight=700)
d.text(145, 71, "$X = {1, 2, 3, 4, 5, 6}$", 21)
d.text(475, 71, "同じ色の枠が一つの同値類", 16, GRAY)
d.text(812, 71, "$X / ∼ = {[1], [2], [3]}$", 21)
d.box(325, 91, 300, 315, RULE, PALE, 24)
d.oval(812, 240, 99, 146, "", GRAY, PALE)
blocks = [
    [(78, 123, 270), (212, 123, 90)],
    [(145, 211, 360), (74, 288, 270), (216, 288, 90)],
    [(145, 365, 90)]
]
for i, (block, pts, y, palette) in enumerate(zip(
        ["14", "256", "3"], blocks, [130, 252, 355], GROUPS)):
    color, bg = palette
    for p, q in combinations(pts, 2):
        d.edge(p[:2], q[:2], color, True, 21)
    for name, (x, v, rot) in zip(block, pts):
        d.vertex(x, v, name, palette, 19, rot)
    eq = " = ".join(f"[{k}]" for k in block)
    d.box(338, y-29, 274, 58, color, bg, 12, 1.9, True)
    d.text(475, y+7, "$"+eq+" = {"+", ".join(block)+"}$", 20, color)
    d.dot(781, y if i == 1 else y+(1-i)*16, color, 13)
    d.text(837, y+8 if i == 1 else y+(1-i)*16+8, f"$[{block[0]}]$", 25, color)
d.text(475, 189, "代表元が $1$ でも $4$ でも同じ", 17, BLUE)
for x in [268, 638]:
    d.arrow(x, 247, x+46, 247, GRAY, 4.5)
d.text(145, 426, "同値な元どうしを結ぶ", 17, GRAY)
d.text(811, 423, "$1 ∈ [1] ⊆ X,　[1] ∈ X / ∼ ⊆ 𝒫(X)$", 18)
d.save()
