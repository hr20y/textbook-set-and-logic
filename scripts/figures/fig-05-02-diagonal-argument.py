"""Flip a binary diagonal, then encode binary digits as decimal digits 4 and 5."""
from cardinal_diagram import (CardinalDiagram, BLUE, BLUE_BG, GREEN, GREEN_BG,
                              RED, PINK, GRAY, RULE, INK, ORANGE)

d = CardinalDiagram(__file__, 450,
    "第 n 行の第 n 成分を反転すると、どの行とも異なる列が得られる。"
    "0と1を4と5に置き換えると、最初の異なる桁で生じる差が後続の桁では消えない。")
d.panels("(a) 2値無限列 ${0, 1}^{ℕ}$ の対角線論法", "(b) 単射 $Φ : {0, 1}^{ℕ} → (0, 1)$ の構成", 439, 20)
rows = ["01101", "11010", "00011", "10110", "01000"]
flip = [1-int(row[i]) for i, row in enumerate(rows)]
d.text(64, 69, "列挙", 16, GRAY)
d.text(269, 69, "成分の番号 $n$", 16, GRAY)
d.line(24, 102, 453, 102)
d.line(112, 79, 112, 298)
d.line(149, 123, 389, 263, BLUE_BG, 30)
for j in range(5):
    d.text(149+j*60, 94, f"${j+1}$", 17, GRAY)
for i, row in enumerate(rows):
    y = 123+35*i
    d.text(64, y+6, f"$f({i+1})$", 19)
    for j, digit in enumerate(row):
        x = 149+j*60
        if i == j:
            d.box(x-20, y-15, 40, 30, BLUE, BLUE_BG, 6)
        d.text(x, y+7, f"${digit}$", 21, BLUE if i == j else INK)
    d.text(437, y+5, "$⋯$", 19, GRAY)
for x in [64, 149, 209, 269, 329, 389]:
    d.text(x, 296, "$⋮$", 16, GRAY)
d.arrow(64, 305, 64, 337, RED, 2.5)
d.text(269, 325, "対角反転　$u(n) = 1 − (f(n))(n)$", 18, RED, 600)
d.box(23, 343, 434, 42, RED, PINK, 7)
d.text(64, 371, "$u$", 22, RED)
for i, v in enumerate([*flip, "⋯"]):
    d.text(437 if i == 5 else 149+60*i, 371, f"${v}$", 22, RED)
d.text(240, 411, "各 $n$ で $f(n)$ と第 $n$ 成分が異なる", 17)
d.text(240, 436, "$u ∉$ Im$(f)$　全射は存在しない", 17, RED, 700)

d.text(720, 67, "変換例　$0 ↦ 4$　$1 ↦ 5$", 18, GREEN, 600)
d.text(580, 99, "$u =$", 21, INK)
d.text(580, 158, "$Φ(u) = 0.$", 20, GREEN)
for j, digit in enumerate(rows[0]):
    x = 645+j*49
    d.text(x, 99, f"${digit}$", 21)
    d.arrow(x, 107, x, 134, GREEN, 2)
    d.text(x, 158, f"${int(digit)+4}$", 22, GREEN)
for y in [99, 158]:
    d.text(887, y, "$⋯$", 19, GREEN)
d.text(720, 192, "$Φ(u) = ∑^{∞}_{k=1} (4 + u(k)) / 10^{k}$", 20, GREEN)
# [4/9, 5/9] is a bound on the image, not the whole image.
d.line(531, 228, 909, 228, GRAY, 2)
d.line(699, 228, 741, 228, GREEN, 9)
for x, label in [(531, "0"), (909, "1")]:
    d.ellipse(x, 228, 5, 5, "white", GRAY, 2)
    d.text(x, 252, label, 16, GRAY)
for x, label, dx in [(699, "4/9", -8), (741, "5/9", 8)]:
    d.line(x, 218, x, 237, GREEN, 2)
    d.text(x+dx, 254, f"${label}$", 16, GREEN)
d.text(720, 282, "$Φ({0, 1}^{ℕ}) ⊆ [4/9, 5/9] ⊊ (0, 1)$", 19, GREEN)
d.line(501, 296, 939, 296, RULE)
d.text(720, 321, "最初に異なる第 $m$ 桁で $u(m) = 1$、$v(m) = 0$", 16)
d.line(559, 344, 847, 344, GREEN, 8)
d.line(847, 344, 883, 344, ORANGE, 8)
d.text(663, 370, "差 $10^{−m}$ のうち $8/9$ 以上が残る", 15, GREEN)
d.text(855, 370, "後続の差は最大 $1/9$", 15, ORANGE)
d.band(499, 380, 442, 33, "$|Φ(u) − Φ(v)| ≥ 8 / (9 · 10^{m}) > 0$", 19, GREEN, GREEN_BG)
d.text(720, 437, "$0.1000… = 0.0999…$ のような重複は起こらない", 16, GRAY)
d.save()
