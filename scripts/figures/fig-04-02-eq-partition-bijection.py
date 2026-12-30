"""Bijection between equivalence relations and partitions, ordered by refinement."""
from relation_diagram import RelationDiagram, GROUPS, BLUE, GREEN, GRAY, RULE

d = RelationDiagram(__file__, 480,
    "同値関係を大きくすると分割は粗くなる。3元集合には1ブロックの分割が1通り、"
    "2ブロックが3通り、3ブロックが1通りある。")
d.line(402, 12, 402, 468)
d.text(201, 32, "(a) 同値関係と分割の全単射対応", 20, weight=700)
d.text(682, 32, "(b) $X = {1, 2, 3}$ 上の全5通りと細分階層", 19, weight=700)
for x, title, var, (color, bg) in zip([70, 332], ["Eq", "Part"], ["R", "𝒟"], GROUPS):
    d.oval(x, 210, 52, 71, "", color, bg)
    d.text(x, 198, title+"$(X)$", 18, color)
    d.text(x, 241, f"${var}$", 25, color)
d.path("M80 133 C117 74 283 74 322 133", BLUE, 2.8, arrow=True)
d.path("M322 287 C284 346 118 346 80 287", GREEN, 2.8, arrow=True)
d.text(201, 71, "$Φ(R) = X / R$", 22, BLUE)
d.text(201, 135, "商集合をとる", 16, BLUE)
d.text(201, 191, "$Ψ ∘ Φ = id_{Eq(X)}$", 18)
d.text(201, 231, "$Φ ∘ Ψ = id_{Part(X)}$", 18)
d.text(201, 279, "同じブロックの", 15, GREEN)
d.text(201, 301, "元を結ぶ", 15, GREEN)
d.text(201, 361, "$Ψ(𝒟) = R_{𝒟}$", 22, GREEN)
d.band(14, 382, 374, 41, "$Φ$ は全単射　$Φ^{−1} = Ψ$", 19)
d.text(201, 455, "$X = ∅$ のとき　Eq$(∅) = {∅}$ ↔ Part$(∅) = {∅}$", 16)


def partition(x, y, blocks, relation):
    d.box(x-75, y-48, 150, 96, RULE, "white", 10)
    left = x - (3*31 + (len(blocks)-1)*6)/2
    for block, (color, bg) in zip(blocks, GROUPS):
        d.box(left, y-41, len(block)*31, 31, color, bg, 10, 1.5)
        for i, n in enumerate(block):
            d.text(left+15.5+31*i, y-19, f"${n}$", 17, color)
        left += len(block)*31+6
    parts = ", ".join("{"+", ".join(b)+"}" for b in blocks)
    d.text(x, y+11, "$"+ "{"+parts+"}$", 16)
    d.text(x, y+36, f"${relation}$", 18, BLUE)


partition(662, 105, ["123"], "X × X")
partition(662, 374, ["1", "2", "3"], "Δ_{X}")
for i, blocks in enumerate([["12", "3"], ["13", "2"], ["23", "1"]]):
    x = 493+169*i
    partition(x, 239, blocks, "Δ_{X} ∪ E_{"+blocks[0]+"}")
    d.arrow(x, 187, 662+(i-1)*66, 156, GRAY, 1.9)
    d.arrow(662+(i-1)*66, 322, x, 291, GRAY, 1.9)
d.arrow(926, 362, 926, 129, BLUE)
d.text(848, 88, "粗い（関係が大きい）", 16, BLUE)
d.text(847, 403, "細かい（関係が小さい）", 16, BLUE)
d.text(493, 98, "下から上へ", 16, GRAY)
d.text(493, 126, "$R₁ ⊆ R₂$", 19, GRAY)
d.band(416, 433, 530, 37, "$E_{ij} = {(i, j), (j, i)}$　各枠の下段は対応する同値関係", 16)
d.save()
