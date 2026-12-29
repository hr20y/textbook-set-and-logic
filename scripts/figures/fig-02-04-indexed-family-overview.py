"""python scripts/figures/fig-02-04-indexed-family-overview.py"""
from diagram import BLUE, GRAY, GREEN, INK, RULE, Drawing

d = Drawing(__file__, 900, 440,
            "添字 λ に集合 Aλ を対応させる。右は三集合の例。和集合の外側はすべての補集合の"
            "共通部分、共通部分の外側は補集合の和集合に等しい。")
purple = "#67409d"
d.line(396, 12, 396, 384)
d.text(198, 32, "添字集合 $Λ$ と対応づけ", 22, weight=700)
d.text(198, 65, "$(A_{λ})_{λ ∈ Λ}$　　 $λ ↦ A_{λ}$", 23, purple)
d.ellipse(60, 219, 44, 129, "#f1eaff", purple, 2)
d.text(60, 122, "$Λ$", 22, purple)
d.text(60, 328, "$⋮$", 23, purple)
d.box(136, 85, 241, 270, GRAY, "white", 0)
d.text(256, 381, "全体集合 $U$", 18, GRAY)
d.text(354, 112, "$U$", 22)
colors = [BLUE, purple, GREEN]
for x, y, color in zip([274, 232, 274], [162, 220, 278], colors):
    d.ellipse(x, y, 68, 68, "none", color, 2.1)
for sub, y, tx, ty, ax, ay, color in zip(
        "₁₂₃", [149, 220, 291], [290, 189, 290], [135, 226, 317],
        [207, 162, 207], [137, 220, 303], colors):
    d.text(53, y+7, f"$λ{sub}$", 23, purple)
    d.ellipse(78, y, 4, 4, purple)
    d.arrow(86, y, ax, ay, color, 2)
    d.text(tx, ty, f"$A_{{λ{sub}}}$", 23, color)

for i, (name, op, dual, quantifier, color, fill) in enumerate([
    ("和集合", "⋃", "⋂", "∃", BLUE, "#b7d9ff"),
    ("共通部分", "⋂", "⋃", "∀", GREEN, "#83dfbe"),
]):
    y = 99 + 191*i
    d.box(413, y-80, 218, 160, GRAY, "white", 0)
    d.text(612, y-56, "$U$", 18)
    disks = [(522, y-24), (487, y+24), (557, y+24)]
    r = 52
    if i == 0:
        for cx, cy in disks:
            d.ellipse(cx, cy, r, r, fill)
    else:
        # Nested clipping takes the intersection, not the union of clip shapes.
        for k, (cx, cy) in enumerate(disks[:2]):
            d.items.append(f'<defs><clipPath id="disk{k}"><circle cx="{cx}" cy="{cy}" '
                           f'r="{r}"/></clipPath></defs><g clip-path="url(#disk{k})">')
        d.ellipse(*disks[2], r, r, fill)
        d.items.append("</g></g>")
    for (cx, cy), stroke in zip(disks, colors):
        d.ellipse(cx, cy, r, r, "none", stroke, 1.7)
    for sub, x, dy, stroke in zip("₁₂₃", [522, 469, 575], [-45, 48, 48], colors):
        d.text(x, y+dy, f"$A_{{λ{sub}}}$", 20, stroke)
    d.text(762, y-48, f"{name}　${op}_{{λ∈Λ}} A_{{λ}}$", 21, color, 700)
    d.text(762, y-7, f"${quantifier}λ ∈ Λ,　x ∈ A_{{λ}}$", 21)
    d.arrow(677, y+33, 619, y+42, GRAY, 1.6)
    d.text(769, y+36, "$U$ 内の白い部分", 16, GRAY)
    d.text(762, y+72, f"$({op} A_{{λ}})^{{c}} = {dual} A_{{λ}}^{{c}}$", 22, color)
d.line(412, 194, 882, 194)
d.box(10, 394, 880, 40, "none", "#f1f5fa", 8)
d.text(450, 420, "右図は $Λ = {λ₁, λ₂, λ₃}$ の例。無限集合族でも和集合は $∃λ$、共通部分は $∀λ$ で定義できる。", 17)
d.save()
