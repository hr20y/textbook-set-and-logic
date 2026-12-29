"""python scripts/figures/fig-02-02-basic-operations.py"""
from diagram import BLUE, GRAY, GREEN, INK, ORANGE, RULE, Drawing

d = Drawing(__file__, 880, 560,
            "和集合は両円の内部全体、共通部分は両円の重なり、差集合は A のうち B の外側、"
            "補集合は全体集合 U のうち A の外側を表す。")

for i, (title, condition, color, fill) in enumerate([
    ("和集合　$A ∪ B$", "$x ∈ A ∪ B ⇔ x ∈ A ∨ x ∈ B$", BLUE, "#b7d9ff"),
    ("共通部分　$A ∩ B$", "$x ∈ A ∩ B ⇔ x ∈ A ∧ x ∈ B$", GREEN, "#9ce4cb"),
    ("差集合　$A ∖ B$", "$x ∈ A ∖ B ⇔ x ∈ A ∧ x ∉ B$", ORANGE, "#ffcf99"),
    ("補集合　$A^{c} = U ∖ A$", "$x ∈ A^{c} ⇔ x ∈ U ∧ x ∉ A$（$U$ に依存）",
     "#67409d", "#dfccfa"),
]):
    x, y = 220 + 440 * (i % 2), 132 + 280 * (i // 2)
    d.box(x-212, y-124, 424, 264, RULE, "white")
    d.text(x, y-93, title, 22, color, 700)
    d.box(x-180, y-78, 360, 156, GRAY, fill if i == 3 else "white", 0)
    d.text(x+159, y-51, "$U$", 21)
    a, b, r = x-45, x+45, 66
    if i == 3:
        d.ellipse(x, y, r, r, "white", INK, 2)
        d.text(x, y+8, "$A$", 26)
    else:
        if i == 1:
            d.items.append(f'<defs><clipPath id="A"><circle cx="{a}" cy="{y}" r="{r}"/>'
                           '</clipPath></defs><g clip-path="url(#A)">')
            d.ellipse(b, y, r, r, fill)
            d.items.append("</g>")
        else:
            d.ellipse(a, y, r, r, fill)
            d.ellipse(b, y, r, r, fill if i == 0 else "white")
        for cx, offset, label in [(a, -21, "$A$"), (b, 21, "$B$")]:
            d.ellipse(cx, y, r, r, "none", INK, 2)
            d.text(cx+offset, y+8, label, 26)
    d.text(x, y+119, condition, 21 if i != 3 else 19)
d.save()
