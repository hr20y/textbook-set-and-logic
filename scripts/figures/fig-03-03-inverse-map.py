"""Reverse each edge of a bijection and of two minimal counterexamples."""
from diagram import BLUE, BLUE_BG, GREEN, GREEN_BG, GRAY
from map_diagram import MapDiagram, RED, PINK, MUTED

d = MapDiagram(__file__, 960, 440,
               "全単射の矢印を逆向きにすると逆写像になる。合流を反転すると行き先が二つになり、"
               "到達しない元があると反転後に行き先がなくなる。")
d.panels("(a) 全単射 $f$ と逆写像 $f^{−1}$", "(b) 矢印の反転が写像にならない理由")
for x, name, labels, stroke, fill in [(93, "X", "123", BLUE, BLUE_BG), (387, "Y", "abc", GREEN, GREEN_BG)]:
    d.oval(x, 195, 64, 112, name, stroke, fill)
    for y, value in zip([125, 195, 265], labels):
        d.text(x, y+8, f"${value}$", 24)
for y, v in [(125, 125), (195, 265), (265, 195)]:
    d.arrow(113, y-8, 367, v-8, BLUE, 2.6)
    d.path(f"M367 {v+8} L113 {y+8}", GREEN, 2.4, "7 6", True)
d.text(240, 101, "$f$", 25, BLUE)
d.text(240, 169, "$f^{−1}$", 23, GREEN)
d.text(240, 349, "$f^{−1} ∘ f = $id$_{X}$　　 $f ∘ f^{−1} = $id$_{Y}$", 21)
d.band(12, 376, 456, 52, "$y = f(x)　⇔　x = f^{−1}(y)$", 23, GREEN, GREEN_BG)

d.line(500, 237, 940, 237)
for y, title, X, Y in [(157, "非単射の反転 → 一価性違反", "12", "a"),
                       (350, "非全射の反転 → 全域性違反", "1", "ab")]:
    d.text(720, y-81, title, 18, RED, 700)
    for x, name, labels in [(565, "X", X), (875, "Y", Y)]:
        d.ellipse(x, y, 46, 61, "#f4f7fb", GRAY)
        d.text(x-61 if name == "X" else x+61, y+7, f"${name}$", 20)
        for i, value in enumerate(labels):
            v = y+50*(i-(len(labels)-1)/2)
            d.text(x, v+7, f"${value}$", 22)
    if len(X) == 2:
        for sign in (-1, 1):
            d.arrow(585, y+34*sign, 855, y+20*sign, MUTED, 2)
            d.arrow(855, y+7*sign, 585, y+15*sign, RED, 2.6)
        d.text(720, y+60, "$a$ の行き先が2つ", 17, RED)
    else:
        d.arrow(585, y-8, 855, y-33, MUTED, 2)
        d.arrow(855, y-16, 585, y+8, GREEN)
        d.ellipse(842, y+25, 13, 13, PINK)
        d.text(842, y+32, "×", 20, RED, 700)
        d.text(720, y+57, "$b$ の行き先がない", 17, RED)
d.save()
