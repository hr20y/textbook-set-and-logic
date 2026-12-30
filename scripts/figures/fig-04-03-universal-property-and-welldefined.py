"""Commuting diagrams and two choices of representatives."""
from relation_diagram import (RelationDiagram, BLUE, BLUE_BG, GREEN,
                              PURPLE, RED, PINK, GRAY, PALE)

d = RelationDiagram(__file__, 480,
    "同じ同値類の元がすべて同じ値に移るとき、代表元に依存しない写像が一意に定まる。")
d.panels("(a) 商集合の普遍性", "(b) 代表元の選び方と well-defined 性", 468, 20)
d.line(14, 256, 466, 256)
d.line(495, 256, 946, 256)
for dy, condition, equality in [
        (0, "$f$　$R ⊆ R_{f}$（整合的）", "$f̄ ∘ π_{R} = f$"),
        (211, "$f$　$R ⊆ f^{∗}(S)$", "$f̄ ∘ π_{R} = π_{S} ∘ f$")]:
    d.text(82, 98+dy, "$X$", 26)
    d.text(390, 98+dy, "$Y$", 26)
    d.text(82, 187+dy, "$X / R$", 25)
    d.arrow(105, 90+dy, 367, 90+dy, BLUE, 2.8)
    d.text(236, 74+dy, condition, 17, BLUE)
    d.arrow(82, 109+dy, 82, 161+dy, GREEN, 2.8)
    d.text(56, 137+dy, "$π_{R}$", 21, GREEN)
    d.text(119, 141+dy, "全射", 16, GREEN)
    if dy == 0:
        d.path("M128 180 L369 103", PURPLE, 2.8, "7 6", True)
        d.text(276, 166, "$∃! f̄$", 22, PURPLE)
    else:
        d.text(390, 187+dy, "$Y / S$", 25)
        d.arrow(390, 109+dy, 390, 161+dy, GREEN, 2.8)
        d.text(419, 137+dy, "$π_{S}$", 21, GREEN)
        d.path("M128 390 H344", PURPLE, 2.8, "7 6", True)
        d.text(236, 376, "$∃! f̄$", 22, PURPLE)
    d.band(29, 205+dy, 422, 41, equality, 21, PURPLE)

for dy, color, bg, title in [(0, BLUE, BLUE_BG, "○ well-defined　$R ⊆ R_{f}$"),
                            (211, RED, PINK, "× well-defined でない　$R ⊈ R_{f}$")]:
    d.band(500, 49+dy, 440, 36, title, 18, color, bg)
    d.box(536, 98+dy, 113, 65, color, bg, 17, 1.6, True)
    d.text(517, 135+dy, "$X$", 21)
    d.text(920, 135+dy, "$Y$", 21)
    d.oval(847, 131+dy, 52, 38, "", GRAY, PALE)
    for k, y in enumerate([115, 146]):
        d.text(588, y+6+dy, f"$x_{{{k+1}}}$", 20, color)
        d.arrow(616, y+dy, 819, y+dy if dy else 128+5*k, color)
        if dy:
            d.text(847, y+6+dy, f"$y_{{{k+1}}}$", 20, color)
    d.text(716, 107+dy, "$f$", 18, color)
    if dy:
        d.text(590, 197+dy, "$[x₁]$", 20, RED)
        for y in [176, 204]:
            d.path(f"M620 {191+dy} L820 {y+dy}", RED, 2, "5 5", True)
        d.text(851, 182+dy, "$y₁$", 19, RED)
        d.text(851, 210+dy, "$y₂$", 19, RED)
        d.cross(720, 191+dy, 10)
        d.text(720, 448, "$f(x₁) ≠ f(x₂)$　同じ同値類に異なる値が対応", 17, RED)
    else:
        d.text(847, 136, "$y$", 21, BLUE)
        d.text(580, 196, "$[x₁] ∈ X / R$", 17, PURPLE)
        d.arrow(650, 190, 822, 190, PURPLE)
        d.text(736, 179, "$f̄$", 21, PURPLE)
        d.text(847, 196, "$y$", 21, PURPLE)
        d.text(720, 234, "$f(x₁) = f(x₂)$　代表元によらず値が一つに定まる", 17, GREEN)
d.save()
