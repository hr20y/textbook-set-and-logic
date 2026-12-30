"""The same diagonal order on pairs and on reduced positive fractions."""
from math import gcd
from cardinal_diagram import (CardinalDiagram, BLUE, BLUE_BG, GREEN, GREEN_BG,
                              GRAY, PALE)

d = CardinalDiagram(__file__, 460,
    "対角線上では行番号が1増えるごとに対関数の値も1増える。"
    "正の分数は分子と分母が互いに素なものだけを残して列挙する。")
d.panels("(a) カントールの対関数 $φ : ℕ × ℕ → ℕ$", "(b) 有理数集合 $ℚ$ の可算性", 448, 20)
d.band(16, 50, 448, 41, "対角線の番号　$s = m + n − 1$", 18, BLUE, BLUE_BG)
d.band(496, 50, 448, 41, "全射　$q : ℤ × ℕ → ℚ$　　$q(a, b) = a / b$", 18, GREEN, GREEN_BG)
d.text(720, 114, "定義域・終域は可算無限。表は正の有理数の例。", 15, GRAY)

for side, (x0, y0, dx, dy, color, row, col) in enumerate([
        (121, 150, 88, 65, BLUE, "m", "n"),
        (607, 163, 83, 61, GREEN, "a", "b")]):
    d.grid(x0, y0, dx, dy, 4, 4)
    d.text(x0-80, y0-29, f"${row} ↓$", 17, GRAY)
    d.text(x0-38, y0-29, f"${col} →$", 17, GRAY)
    for k in range(4):
        d.text(x0+k*dx, y0-29, f"${k+1}$", 17, GRAY)
        d.text(x0-51, y0+k*dy+6, f"${k+1}$", 17, GRAY)
        d.text(x0+3*dx+51, y0+k*dy+5, "$⋯$", 18, GRAY)
    if not side:
        # Return in the space between adjacent diagonals.
        for k in range(3):
            d.path(f"M{x0+22} {y0+dy*k+14} L{x0+dx*(k+1)-22} {y0-12}",
                   BLUE, 1.8, "4 5", True)
    for m in range(1, 5):
        for n in range(1, 5):
            x, y = x0+dx*(n-1), y0+dy*(m-1)
            s = m+n-1
            if m < 4 and n > 1 and (side or s <= 4):
                d.edge((x, y), (x-dx, y+dy), color, gap=24)
            if side:
                reduced = gcd(m, n) == 1
                d.circle(x, y, f"{m}/{n}", GREEN if reduced else "#73869b",
                         GREEN_BG if reduced else PALE, 21, 17)
                if not reduced:
                    d.line(x-16, y+13, x+16, y-13, GRAY, 1.9)
            else:
                value = (s-1)*s//2 + m
                d.circle(x, y, value, BLUE if s <= 4 else GRAY,
                         BLUE_BG if s <= 4 else PALE, 19, 19)
d.text(240, 389, "実線は同じ対角線、破線は次の対角線へ", 16, GRAY)
d.band(14, 403, 452, 44, "$φ(m, n) = (m + n − 2)(m + n − 1) / 2 + m = T_{s} + m$", 17, BLUE, BLUE_BG)
d.text(609, 389, "既約分数（採用）", 16, GREEN, 700)
d.text(817, 389, "重複（約分で既出）", 16, GRAY)
d.band(494, 403, 452, 44, "対角線順に重複を飛ばすと $ℚ_{>0}$ を列挙できる", 16, GREEN, GREEN_BG)
d.save()
