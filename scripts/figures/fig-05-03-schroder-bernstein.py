"""The piecewise bijection and the least fixed point of its set operator."""
from cardinal_diagram import (CardinalDiagram, BLUE, BLUE_BG, GREEN, GREEN_BG,
                              GRAY, RED, ORANGE, PALE)

d = CardinalDiagram(__file__, 450,
    "不動点 M では f、補集合 g(N) では g₂ の逆写像を用いる。"
    "最小不動点は g の像の外から f と g を交互にたどって得られる A 側の部分集合の和である。")
d.panels("(a) 不動点 $M$ による分解と貼り合わせ", "(b) 最小不動点 $X_{∗}$ と反復鎖", 439, 20)
d.text(240, 67, "$M = Γ(M)$　　$N = B ∖ f(M)$", 20)
d.text(720, 66, "青の実線は $f$、橙の破線は $g$", 16, GRAY)
for x, name, top, bottom in [(99, "A", "M", "g(N)"), (381, "B", "f(M)", "N")]:
    d.text(x, 100, f"${name}$", 22)
    for sweep, fill, stroke in [(1, BLUE_BG, BLUE), (0, GREEN_BG, GREEN)]:
        d.items.append(f'<path d="M{x-80} 219 a80 111 0 0 {sweep} 160 0 Z" '
                       f'fill="{fill}" stroke="{stroke}" stroke-width="1.8"/>')
    d.text(x, 175, f"${top}$", 23, BLUE)
    d.text(x, 277, f"${bottom}$", 23, GREEN)
d.text(240, 150, "$h = f$", 21, BLUE)
d.arrow(176, 168, 304, 168, BLUE, 4)
d.text(240, 194, "全単射 $f_{1}$", 16, BLUE)
d.text(240, 231, "全単射 $g_{2}$", 16, GRAY)
d.path("M295 245 H185", GRAY, 1.9, "5 6", True)
d.arrow(178, 275, 302, 275, GREEN, 4)
d.text(240, 306, "$h = g₂^{−1}$", 21, GREEN)
d.text(240, 358, "$A ∖ M = g(N)$　　$B ∖ f(M) = N$", 18)
d.box(18, 373, 444, 66, "none", PALE, 8)
d.text(83, 412, "$h(a) =$", 20)
d.path("M132 381 Q125 381 125 389 V398 Q125 406 118 406 Q125 406 125 414 V422 Q125 431 132 431", GRAY, 1.8)
d.text(146, 397, "$f(a)$　$(a ∈ M)$", 18, BLUE, 500, "start")
d.text(146, 425, "$g₂^{−1}(a)$　$(a ∈ A ∖ M)$", 18, GREEN, 500, "start")
d.text(384, 399, "全単射", 16, GRAY, 700)
d.text(384, 425, "$h : A → B$", 19)

d.box(502, 85, 196, 237, BLUE, "none", 12, 1.7, True)
d.text(600, 107, "$g$ の像の外から開始", 15, RED, 600)
for i, label in enumerate(["C₀ = A ∖ g(B)", "C₁ = g(f(C₀))", "C₂ = g(f(C₁))"]):
    y = 137+65*i
    d.node(600, y, label, (BLUE, BLUE_BG), 168, 38, 18)
    d.node(858, y, f"f(C{['₀','₁','₂'][i]})", (BLUE, BLUE_BG), 144, 38, 19)
    d.arrow(702, y, 780, y, BLUE, 2.8)
    d.text(741, y-7, "$f$", 17, BLUE)
    if i < 2:
        d.path(f"M784 {y+9} l-96 48", ORANGE, 2.2, "6 5", True)
        d.text(766, y+39, "$g$", 17, ORANGE)
    else:
        d.path(f"M784 {y+9} l-80 31", ORANGE, 2.2, "6 5", True)
d.text(600, 311, "$⋮$", 20, BLUE)
d.text(858, 311, "$⋮$", 20, BLUE)
d.text(720, 348, "$X_{∗} = ⋃_{n ≥ 0} C_{n}$　ここでは $f$ を使う", 17, BLUE, 600)
d.node(600, 389, "A ∖ X_{∗}", (GREEN, GREEN_BG), 172, 38, 19)
d.node(858, 389, "B ∖ f(X_{∗})", (GREEN, GREEN_BG), 172, 38, 19)
d.arrow(691, 389, 766, 389, GREEN, 3)
d.text(729, 381, "$g₂^{−1}$", 17, GREEN)
d.text(720, 433, "残りの元は $g₂$ の逆写像で一対一に対応", 16, GREEN, 600)
d.save()
