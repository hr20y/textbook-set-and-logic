"""python scripts/figures/fig-01-02-converse-inverse-contrapositive.py"""
from diagram import BLUE, BLUE_BG, GRAY, ORANGE, ORANGE_BG, Drawing

d = Drawing(__file__, 760, 440,
            "横は逆、縦は裏。対角線で結ばれた元の命題と対偶、逆と裏は、それぞれ論理的に同値である。")
for x, y, name, formula, color, fill in [
    (132, 70, "元の命題", "P ⇒ Q", BLUE, BLUE_BG),
    (628, 70, "逆", "Q ⇒ P", ORANGE, ORANGE_BG),
    (132, 370, "裏", "¬P ⇒ ¬Q", ORANGE, ORANGE_BG),
    (628, 370, "対偶", "¬Q ⇒ ¬P", BLUE, BLUE_BG),
]:
    d.box(x - 106, y - 48, 212, 96, color, fill)
    d.text(x, y - 12, name, 19, color, 700)
    d.text(x, y + 29, f"${formula}$", 31)

for y in (70, 370):
    d.arrow(250, y, 510, y, GRAY, 2, both=True)
    d.box(356, y - 20, 48, 40, "none", "white")
    d.text(380, y + 7, "逆", 20, GRAY, 700)
for x in (132, 628):
    d.arrow(x, 130, x, 310, GRAY, 2, both=True)
    d.box(x - 22, 198, 44, 44, "none", "white")
    d.text(x, 227, "裏", 20, GRAY, 700)

# The white underlay distinguishes a crossing from a junction.
d.arrow(534, 125, 226, 315, ORANGE, 4.5, both=True)
d.line(355, 204.58, 405, 235.42, "white", 11)
d.arrow(226, 125, 534, 315, BLUE, 4.5, both=True)
for x, angle, color in [(270, 31.67, BLUE), (490, -31.67, ORANGE)]:
    d.text(x, 186, "対偶（論理的同値 $≡$）", 16, color, 700, angle=angle)
d.save()
