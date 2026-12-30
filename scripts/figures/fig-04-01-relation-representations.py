"""Three equivalent views of the same relation on {1, 2, 3}."""
from itertools import product
from relation_diagram import RelationDiagram, BLUE, BLUE_BG, GRAY

d = RelationDiagram(__file__, 500,
    "1 から 1 と 2、2 から 3、3 から 1 へ矢印がある。下段では対角集合、空関係、全関係を比較する。")
d.columns(["(a) 順序対の集合（定義）", "(b) 直積格子表示　$X × X$", "(c) 有向グラフ表示"], end=247)
d.text(160, 73, "$X = {1, 2, 3}$", 21)
d.band(12, 89, 296, 49, "$R = {(1, 1), (1, 2), (2, 3), (3, 1)}$", 19, BLUE, BLUE_BG)
d.text(160, 165, "$R ⊆ X × X$", 21)
d.text(160, 202, "$1 R 1,　1 R 2,　2 R 3,　3 R 1$", 20, BLUE)
d.text(160, 236, "一方　$(2, 1) ∉ R$", 18, GRAY)

pairs = {(0, 0), (0, 1), (1, 2), (2, 0)}
d.lattice(480, 137, 62, "123", pairs)
d.text(578, 205, "$x$", 20)
d.text(391, 58, "$y$", 20)
d.text(576, 70, "$y = x$", 16, GRAY)
d.triangle(800, 178, 134, "123", pairs)
d.line(12, 262, 948, 262)
labels = ["対角集合（恒等関係）$Δ_{X}$", "空関係　$∅$", "全関係　$X × X$"]
d.columns(labels, 296)
for x, rel in zip((160, 480, 800), ({(i, i) for i in range(3)}, set(), set(product(range(3), repeat=2)))):
    d.lattice(x-82, 395, 34, "123", rel)
    d.triangle(x+63, 418, 75, "123", rel)
    d.text(x-82, 484, f"格子点 {len(rel)} 個", 15, GRAY)
d.save()
