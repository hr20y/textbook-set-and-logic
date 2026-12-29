"""Classify finite maps by the sizes of their fibers."""
from diagram import BLUE, GREEN, GREEN_BG, ORANGE, GRAY
from map_diagram import MapDiagram, RED, PINK

d = MapDiagram(__file__, 960, 540,
               "各 y に入る矢印が高々1本なら単射、少なくとも1本なら全射、"
               "ちょうど1本なら全単射。右下の例では a に2本、b に0本。")
d.line(480, 12, 480, 528)
d.line(12, 270, 948, 270)
cases = [
    ("(a) 単射だが非全射", "12", "abc", [0, 2], "$f^{−1}({b}) = ∅$", "各 $y$ に入る矢印は高々1本"),
    ("(b) 全射だが非単射", "123", "ab", [0, 0, 1], "$f^{−1}({a}) = {1, 2}$", "各 $y$ に入る矢印は少なくとも1本"),
    ("(c) 全単射（単射かつ全射）", "123", "abc", [0, 2, 1], "$f^{−1}({y})$ は単元集合", "各 $y$ に入る矢印はちょうど1本"),
    ("(d) 単射でも全射でもない", "123", "abc", [0, 0, 2], "$a$ に2本、$b$ に0本", "合流と未到達の両方がある"),
]
for k, (title, X, Y, values, fiber, note) in enumerate(cases):
    x, y = (k % 2)*480, (k // 2)*270
    d.text(x+240, y+30, title, 20, weight=700)
    inj, surj = len(set(values)) == len(X), len(set(values)) == len(Y)
    colors = [ORANGE if values.count(v) > 1 else GREEN if inj and surj else BLUE for v in values]
    d.pair(x+140, y+145, 75, 44, [X, Y], list(enumerate(values)), colors,
           rx=39, pad=32, missing=None if surj else (1, 1))
    for j, (name, ok) in enumerate([("単射", inj), ("全射", surj)]):
        d.band(x+278+95*j, y+88, 83, 38, name+(" ○" if ok else " ×"),
               17, GREEN if ok else RED, GREEN_BG if ok else PINK)
    d.text(x+367, y+173, fiber, 19, GREEN if inj and surj else RED if not surj else ORANGE)
    d.text(x+240, y+252, note, 18, GRAY, 600)
d.save()
