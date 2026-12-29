"""python scripts/figures/fig-02-02-demorgan-venn.py"""
from diagram import BLUE, GRAY, GREEN, INK, ORANGE, RULE, Drawing

d = Drawing(__file__, 900, 480,
            "青の斜線は A の補集合、橙の斜線は B の補集合。上段では両方が交差する領域が"
            "和集合の補集合に、下段では少なくとも一方がある領域が共通部分の補集合に等しい。")
d.hatch("outside-a", "#6795c8")
d.hatch("outside-b", "#dd9260", rising=False)


def outside(cx, cy, x, y, radius, pattern):
    # The rectangle minus one disk. Each family's hatch is independent.
    d.items.append(f'<path d="M{x-184} {y-75} h368 v150 h-368 Z '
                   f'M{cx-radius} {cy} a{radius} {radius} 0 1 0 {2*radius} 0 '
                   f'a{radius} {radius} 0 1 0 {-2*radius} 0 Z" '
                   f'fill="url(#{pattern})" fill-rule="evenodd"/>')


for row, (y, lhs, rhs, color, fill) in enumerate([
    (116, "(A ∪ B)^{c}", "A^{c} ∩ B^{c}", BLUE, "#cde6ff"),
    (320, "(A ∩ B)^{c}", "A^{c} ∪ B^{c}", GREEN, "#c8f1df"),
]):
    d.text(450, y+11, "=", 38, color, 700)
    for x, formula in [(221, lhs), (679, rhs)]:
        d.text(x, y-88, f"${formula}$", 25, color)
        d.box(x-184, y-75, 368, 150, "none", fill, 0)
        a, b, r = x-43, x+43, 63
        if row == 0:
            d.ellipse(a, y, r, r, "white")
            d.ellipse(b, y, r, r, "white")
        else:
            d.items.append(f'<defs><clipPath id="a{x}"><circle cx="{a}" cy="{y}" r="{r}"/>'
                           f'</clipPath></defs><g clip-path="url(#a{x})">')
            d.ellipse(b, y, r, r, "white")
            d.items.append("</g>")
        if x == 679:
            outside(a, y, x, y, r, "outside-a")
            outside(b, y, x, y, r, "outside-b")
        d.box(x-184, y-75, 368, 150, GRAY, "none", 0)
        for cx in (a, b):
            d.ellipse(cx, y, r, r, "none", INK, 2)
        for cx, cy, label in [(a-20, y, "A"), (b+20, y, "B"), (x+161, y-53, "U")]:
            if x == 679:
                d.box(cx-15, cy-14, 30, 28, "none", "white", 6)
            d.text(cx, cy+7, f"${label}$", 21)
d.line(25, 205, 875, 205, RULE)
for x, pattern, label, color in [(174, "outside-a", "A", BLUE), (480, "outside-b", "B", ORANGE)]:
    d.box(x, 411, 38, 21, color, f"url(#{pattern})", 2, 1)
    d.text(x+51, 428, f"${label}^{{c}}$（${label}$ の外側）", 18, color, anchor="start")
d.text(450, 464, "※ ベン図は直感的な確認のための図であり、証明は定理の論理変形による。", 16, GRAY)
d.save()
