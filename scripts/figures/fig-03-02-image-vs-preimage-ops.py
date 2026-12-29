"""The two counterexamples for the image of subsets under x ↦ x²."""
from diagram import BLUE, BLUE_BG, GRAY, ORANGE, ORANGE_BG
from map_diagram import MapDiagram, LILAC

d = MapDiagram(__file__, 960, 440,
               "二乗すると −1 と 1 はともに 1 に移る。左では交わらない二集合の像が重なり、"
               "右では 1 を取り除いても −1 の像が残る。")
plum = "#952565"
d.panels("(a) 共通部分　$f(A₁ ∩ A₂) ⊊ f(A₁) ∩ f(A₂)$",
         "(b) 差集合　$f(A₁) ∖ f(A₂) ⊊ f(A₁ ∖ A₂)$", 381, 20)
for dx in (0, 480):
    d.text(dx+240, 65, "$A₁ = {−1, 1},　A₂ = {1}$" if dx else "$A₁ = {−1},　A₂ = {1}$", 21)
    for x, name in [(110, "X"), (370, "Y")]:
        d.ellipse(dx+x, 180, 89, 99, "#f6f8fb", GRAY)
        d.text(dx+x, 103, f"${name} = ℝ$", 17, GRAY)
    if dx:
        d.box(dx+50, 111, 120, 145, BLUE, BLUE_BG, 36, 2)
    for y, label, value, color, bg in [(147, "A₁ ∖ A₂" if dx else "A₁", "−1", BLUE, "#c6e1ff"),
                                        (220, "A₂", "1", ORANGE, ORANGE_BG)]:
        d.ellipse(dx+110, y, 53, 30, bg, color)
        d.text(dx+91, y+6, f"${label}$", 17, color)
        d.text(dx+141, y+6, f"${value}$", 20, color)
        d.arrow(dx+159, y, dx+348, 184+(6 if y > 184 else -6), color, 2.6)
    d.text(dx+240, 130, "$f(x) = x²$", 21)
    d.dot(dx+356, 184, plum, 7)
    d.text(dx+394, 191, "$y = 1$", 21, plum)
    d.text(dx+240, 305, "$f(A₁) = f(A₂) = {1}$" if dx else "異なる $−1$ と $1$ が同じ値に移る", 18, GRAY)
    d.text(dx+240, 338, "$f(A₁) ∖ f(A₂) = ∅$" if dx else "$A₁ ∩ A₂ = ∅　⇒　f(A₁ ∩ A₂) = f(∅) = ∅$", 20, BLUE)
    d.text(dx+240, 371, "$A₁ ∖ A₂ = {−1}　⇒　f(A₁ ∖ A₂) = {1}$" if dx else "$f(A₁) ∩ f(A₂) = {1}$", 21, plum)
d.band(10, 392, 940, 42, "異なる元が同じ値に移ると、像では $∩$ や $∖$ で等号が崩れうる。逆像では各 $x$ の値 $f(x)$ が一意なので等号が成り立つ。", 16, fill=LILAC)
d.save()
