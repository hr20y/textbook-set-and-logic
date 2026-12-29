"""python scripts/figures/fig-01-04-proof-strategies.py"""
from diagram import BLUE, BLUE_BG, GRAY, GREEN, GREEN_BG, ORANGE, ORANGE_BG, Drawing

d = Drawing(__file__, 860, 380,
            "P ⇒ Q を示すには、直接証明では P から Q、対偶証明法では ¬Q から ¬P、"
            "背理法では P ∧ ¬Q から矛盾を導く。")
for x in (290, 570):
    d.line(x, 22, x, 360)

for x, name, assumption, goal, reason in [
    (150, "直接証明", "P", "Q", "定義より直ちに $P ⇒ Q$"),
    (430, "対偶証明法", "¬Q", "¬P", "$(¬Q ⇒ ¬P) ≡ (P ⇒ Q)$"),
    (710, "背理法", "P ∧ ¬Q", None, "$((P ∧ ¬Q) ⇒ ⊥) ≡ (P ⇒ Q)$"),
]:
    d.text(x, 39, name, 22, weight=700)
    d.box(x - 116, 62, 232, 84, BLUE, BLUE_BG)
    d.text(x, 90, "仮定", 17, BLUE, 700)
    d.text(x, 129, f"${assumption}$", 30)
    d.arrow(x, 156, x, 210, GRAY, 3)
    d.text(x + 38, 188, "演繹", 16, GRAY, 600)
    color, fill = (GREEN, GREEN_BG) if goal else (ORANGE, ORANGE_BG)
    d.box(x - 116, 220, 232, 84, color, fill)
    d.text(x, 248, "目標", 17, color, 700)
    if goal:
        d.text(x, 287, f"${goal}$", 30)
    else:
        d.text(x, 284, "矛盾 $⊥$（$C ∧ ¬C$）", 21)
    d.text(x, 352, reason, 19 if goal else 18)
d.save()
