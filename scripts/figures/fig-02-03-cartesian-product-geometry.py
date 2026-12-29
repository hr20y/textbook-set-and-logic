"""python scripts/figures/fig-02-03-cartesian-product-geometry.py"""
from diagram import BLUE, BLUE_BG, GRAY, GREEN, GREEN_BG, INK, ORANGE, ORANGE_BG, RULE, Drawing

d = Drawing(__file__, 920, 440,
            "有限集合の直積では (1, a) と (a, 1) は異なる。右は実数の閉区間の例で、"
            "和集合の直積には実線の二領域に加えて A × D と C × B が含まれる。")
d.line(446, 12, 446, 428)
d.text(223, 30, "有限集合の直積と非可換性", 21, weight=700)
d.text(223, 59, "$A = {1, 2, 3},　B = {a, b}$", 21)
d.text(223, 83, "$a, b$ は互いに異なり、いずれも $1, 2, 3$ と異なる", 15, GRAY)


def table(y, name, xs, ys, color, fill):
    # Coordinates in the first row and column determine every ordered pair.
    w, h = 288 // len(xs), 33
    d.text(52, y+44, f"${name}$", 20, color)
    d.text(52, y+69, "（6 個）", 16, color)
    for i, x in enumerate(xs):
        d.text(138+w*(i+0.5), y+16, f"${x}$", 18, GRAY)
    for j, v in enumerate(reversed(ys)):
        cy = y+39+j*h
        d.text(113, cy+6, f"${v}$", 18, GRAY)
        for i, x in enumerate(xs):
            cx = 138+w*(i+0.5)
            focus = (x, v) == (xs[0], ys[0])
            d.box(cx-w/2, cy-h/2, w, h, RULE, fill if focus else "white", 0, 1)
            if focus:
                d.ellipse(cx-32, cy, 5, 5, color)
            d.text(cx, cy+6, f"$({x}, {v})$", 19, color if focus else INK)


table(94, "A × B", "123", "ab", BLUE, BLUE_BG)
table(198, "B × A", "ab", "123", ORANGE, ORANGE_BG)
d.box(12, 343, 422, 85, "none", "#f1f5fa", 8)
d.text(223, 377, "$(1, a) ∈ A × B$ かつ $(1, a) ∉ B × A$", 19)
d.text(223, 410, "$⇒　A × B ≠ B × A$", 22, BLUE)

d.text(683, 30, "和集合と直積の比較", 21, weight=700)
d.text(683, 58, "横軸・縦軸にそれぞれ交わらない 2 つの閉区間", 16, GRAY)
d.arrow(530, 295, 892, 295, INK, 1.7)
d.arrow(530, 295, 530, 72, INK, 1.7)
d.text(901, 301, "$x$", 20)
d.text(512, 83, "$y$", 20)
d.hatch("extra", "#efba95", step=10)
for x, a in [(555, "A"), (725, "C")]:
    d.line(x, 295, x+133, 295, BLUE, 3)
    for u in [x, x+133]:
        d.line(u, 288, u, 302, BLUE, 2.5)
    d.text(x+66.5, 323, f"${a}$", 21, BLUE)
    for y, b in [(204, "B"), (94, "D")]:
        if a == "A":
            d.line(530, y, 530, y+74, GREEN, 3)
            for v in [y, y+74]:
                d.line(523, v, 537, v, GREEN, 2.5)
            d.text(504, y+44, f"${b}$", 21, GREEN)
        extra = (a, b) in [("A", "D"), ("C", "B")]
        if extra:
            color = ORANGE
            d.box(x, y, 133, 74, "none", ORANGE_BG, 0)
            d.box(x, y, 133, 74, color, "url(#extra)", 0, 2, dashed=True)
            d.box(x+24, y+21, 85, 32, "none", ORANGE_BG, 5)
        else:
            color, fill = (BLUE, "#cce5ff") if a == "A" else (GREEN, "#bdebd9")
            d.box(x, y, 133, 74, color, fill, 0, 2)
        d.text(x+66.5, y+44, f"${a} × {b}$", 22, color)
d.box(458, 343, 450, 85, "none", "#f1f5fa", 8)
d.text(683, 376, "$(A × B) ∪ (C × D) ⊊ (A ∪ C) × (B ∪ D)$", 20)
d.text(683, 409, "左辺は実線の 2 領域、右辺は斜線を含む全 4 領域", 16)
d.save()
