"""Compare each source's outgoing arrows with the points in its graph column."""
from diagram import BLUE, GREEN, GREEN_BG, GRAY, RULE
from map_diagram import MapDiagram, RED, PINK

d = MapDiagram(__file__, 960, 500,
               "各入力からの矢印の本数がグラフの各列の点の個数になる。"
               "入力 2 の行き先は左から順に a、なし、a と b。")
for x in (320, 640):
    d.line(x, 10, x, 439)
for i, (title, note, pairs, count) in enumerate([
    ("○  (a) 写像（全域かつ一価）", "$a$ に2本、$b$ に0本でもよい",
     [(0, 0), (1, 0), (2, 2)], "各縦線に点がちょうど1個"),
    ("×  (b) 全域性の破れ（写像でない）", "$2$ の行き先なし",
     [(0, 0), (2, 2)], "$x = 2$ に点が0個（存在性違反）"),
    ("×  (c) 一価性の破れ（写像でない）", "$2$ の行き先が2つ",
     [(0, 0), (1, 0), (1, 1), (2, 2)], "$x = 2$ に点が2個（一意性違反）"),
]):
    x = 160 + 320*i
    color, fill = (RED, PINK) if i else (GREEN, GREEN_BG)
    d.text(x, 26, title, 17, color, 700)
    colors = [RED if i and a == 1 else BLUE for a, b in pairs]
    d.pair(x, 128, 86, 40, ["123", "abc"], pairs, colors, rx=44, pad=26,
           branch=(0, 1) if i else None, names=("", ""))
    for dx, name in [(-86, "X = {1, 2, 3}"), (86, "Y = {a, b, c}")]:
        d.text(x+dx, 54, f"${name}$", 18, GRAY)
    d.text(x, 218, note, 17, color, 600)
    d.line(x-143, 231, x+143, 231)
    d.text(x, 255, "グラフ $G ⊆ X × Y$", 18, GRAY)
    for k, value in enumerate("abc"):
        u, v = x-72+72*k, 365-39*k
        if not i or k == 1:
            d.box(u-18, 268, 36, 116, "none", fill, 6)
        d.line(u, 270, u, 382, "#a5b4c5")
        d.text(u, 402, str(k+1), 18, color if k == 1 else GRAY)
        d.text(x-111, v+6, f"${value}$", 20)
    for v in (287, 326, 365):
        d.line(x-94, v, x+94, v, RULE)
    d.text(x+125, 402, "$X$", 19)
    d.text(x-134, 282, "$Y$", 19)
    for (a, b), stroke in zip(pairs, colors):
        d.dot(x-72+72*a, 365-39*b, stroke, 7)
    d.text(x, 432, count, 17, color, 700)
d.band(10, 448, 940, 46, "写像の条件　$∀x ∈ X, ∃! y ∈ Y, (x, y) ∈ G$　$⇔$　各 $x ∈ X$ の縦線が $G$ とちょうど1点で交わる", 18)
d.save()
