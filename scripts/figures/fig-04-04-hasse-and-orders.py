"""Compute the cover relation, keeping crossings distinct from vertices."""
from itertools import combinations, product
from relation_diagram import (RelationDiagram, GROUPS, NEUTRAL, BLUE, BLUE_BG, GRAY,
                              GREEN, RED)

d = RelationDiagram(__file__, 480,
    "上向きの経路は順序を表す。べき集合の鎖を青で示す。12の約数では2から12への経路は2本ある。"
    "直積順序で比較不能な (1, 2) と (2, 1) は辞書式順序では比較できる。")
d.columns(["(a) べき集合と鎖", "(b) 整除順序　$(D_{12}, ∣)$", "(c) 直積順序と辞書式順序"])


def hasse(points, less, highlight=(), color=BLUE):
    edges = {(a, b) for a, b in product(points, repeat=2)
             if less(a, b) and not any(less(a, c) and less(c, b) for c in points)}
    chain = set(zip(highlight, highlight[1:]))
    assert chain <= edges
    for a, b in sorted(edges, key=lambda e: (e in chain, points[e[0]], points[e[1]])):
        assert points[a][1] > points[b][1]
        active = (a, b) in chain
        d.line(*points[a], *points[b], "white", 8)
        d.line(*points[a], *points[b], color if active else GRAY, 4.4 if active else 2.2)
    return edges


d.text(160, 68, "$(𝒫({1, 2, 3}), ⊆)$", 20)
subsets = {}
for n in range(4):
    for i, s in enumerate(combinations([1, 2, 3], n)):
        subsets[s] = (160 if n in (0, 3) else 58+102*i, 335-75*n)
chain = [(), (1,), (1, 2), (1, 2, 3)]
inclusions = hasse(subsets, lambda a, b: set(a) < set(b), chain)
assert len(inclusions) == 12
for s, p in subsets.items():
    name = "{"+", ".join(map(str, s))+"}" if s else "∅"
    d.node(*p, name, GROUPS[0] if s in chain else NEUTRAL,
           86 if len(s) >= 2 else 60, 37, 18, 2.8 if s in chain else 1.6)
d.band(13, 366, 294, 42, "鎖 $C$（全順序な部分集合）", 17, BLUE, BLUE_BG)
d.text(160, 434, "${1}$ と ${2}$ は比較不能", 17, RED)
d.text(160, 461, "${1} ⊈ {2}$ かつ ${2} ⊈ {1}$", 16, RED)

d.text(480, 68, "$D_{12} = {1, 2, 3, 4, 6, 12}$", 19)
divisors = {1: (446, 335), 2: (514, 260), 3: (378, 260),
            4: (582, 185), 6: (446, 185), 12: (514, 110)}
covers = hasse(divisors, lambda a, b: a != b and b % a == 0)
assert covers == {
    (1, 2), (1, 3), (2, 4), (2, 6), (3, 6), (4, 12), (6, 12)}
for n, p in divisors.items():
    d.node(*p, n, GROUPS[0] if n in (2, 12) else NEUTRAL)
d.band(333, 366, 294, 42, "$2 ∣ 12$ を示す上向きの経路", 17, BLUE, BLUE_BG)
d.text(480, 435, "$2 → 6 → 12$", 20)
d.text(480, 461, "$2 → 4 → 12$", 20)

d.text(800, 68, "直積順序　$≤_{prod}$（半順序）", 17, BLUE, 700)
grid = dict(zip(product((1, 2), repeat=2), [(800, 222), (707, 160), (893, 160), (800, 98)]))
hasse(grid, lambda a, b: a != b and a[0] <= b[0] and a[1] <= b[1])
d.path("M743 160 H857", RED, 2, "3 4")
d.box(762, 146, 76, 27, "none", "white")
d.text(800, 165, "比較不能", 15, RED)
for pair, p in grid.items():
    d.node(*p, pair, GROUPS[0], 71, 32, 18)
d.line(659, 250, 941, 250)
d.text(800, 277, "辞書式順序　$≤_{lex}$（全順序）", 17, GREEN, 700)
lex = {pair: (800, 448-47*i) for i, pair in enumerate(sorted(grid))}
hasse(lex, lambda a, b: a < b, list(lex), GREEN)
for pair, p in lex.items():
    d.node(*p, pair, GROUPS[1], 86, 31, 18)
d.save()
