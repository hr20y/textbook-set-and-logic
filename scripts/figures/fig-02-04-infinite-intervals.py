"""python scripts/figures/fig-02-04-infinite-intervals.py"""
from fractions import Fraction

from diagram import BLUE, BLUE_BG, GRAY, GREEN, GREEN_BG, INK, ORANGE, ORANGE_BG, RULE, Drawing

d = Drawing(__file__, 900, 520,
            "白丸は含まない端点、黒丸は含む端点。原点を中心に縮む開区間の共通部分は {0}、"
            "左端が 0 の開区間の縮小列の共通部分は空集合、閉区間の拡大列の和集合は [0, 1)。")


def point(x, y, closed, color):
    ink = "#141d29" if closed else color
    d.ellipse(x, y, 4.7, 4.7, ink if closed else "white", ink, 2)


def segment(x, u, y, color, closed, right_closed=None):
    if x != u:
        d.line(x, y, u, y, color, 4)
        point(u, y, closed if right_closed is None else right_closed, color)
    point(x, y, closed, color)


for i, (letter, kind, interval, result, note, color, fill) in enumerate([
    ("A", "開区間の縮小列", "(−1/n, 1/n)", "{0}", "すべての区間に 0 が属する", BLUE, BLUE_BG),
    ("B", "開区間の縮小列", "(0, 1/n)", "∅", "どの区間にも 0 は属さない", ORANGE, ORANGE_BG),
    ("C", "閉区間の拡大列", "[0, 1 − 1/n]", "[0, 1)", "右端は 1 に近づき、1 に達しない", GREEN, GREEN_BG),
]):
    top = 174*i
    op = "⋃" if i == 2 else "⋂"
    d.text(22, top+28, f"{i+1}.　{kind}の" + ("和集合" if i == 2 else "共通部分"),
           19, color, 700, "start")
    d.text(22, top+63, f"${letter}_{{n}} = {interval}$", 23, INK, anchor="start")
    d.text(22, top+94, note, 16, GRAY, anchor="start")
    d.box(13, top+110, 875, 51, "none", fill, 8)
    d.text(36, top+142, "⇒", 24, color, 700)
    d.text(75, top+145, f"${op}$", 29, color)
    d.text(96, top+130, "$∞$", 17, color)
    d.text(105, top+153, "$n=1$", 15, color)
    d.text(131, top+143, f"${letter}_{{n}} = {result}$", 23, color, anchor="start")
    start, end = 504, 852
    zero = (start+end)//2 if i == 0 else start
    scale = end-zero
    for x, label in ([(start, "−1")] if i == 0 else []) + [(zero, "0"), (end, "1")]:
        d.text(x, top+17, f"${label}$", 17, GRAY)
        d.items.append(f'<path d="M{x} {top+22} v120" stroke="#93a6ba" '
                       'stroke-width="1.3" stroke-dasharray="4 4"/>')
    for n in range(1, 5):
        y = top+32+20*(n-1)
        d.text(334, y+5, f"$n = {n}$", 16, GRAY)
        d.line(start-21, y, end+21, y, RULE, 1)
        step = Fraction(1, n)
        left = -step if i == 0 else 0
        right = step if i < 2 else 1-step
        label = f"({left}, {right})" if i < 2 else ("{0}" if n == 1 else f"[0, {right}]")
        d.text(417, y+5, "$" + label.replace("-", "−") + "$", 16, color)
        segment(float(zero+scale*left), float(zero+scale*right), y, color, i == 2)
    d.text(334, top+115, "$⋮$", 16, GRAY)
    y = top+136
    d.text(417, y+6, "結果", 16, color, 700)
    d.line(start-21, y, end+21, y, "#a9bbce", 1.5)
    if i == 0:
        point(zero, y, True, color)
    elif i == 1:
        d.box(612, y-17, 132, 34, "none", fill, 4)
        d.text(678, y+6, "該当する点なし", 16, color)
    else:
        segment(zero, end, y, color, True, False)
    if i < 2:
        d.line(14, top+168, 886, top+168)
d.save()
