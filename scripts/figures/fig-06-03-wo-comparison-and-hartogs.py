"""Three exclusive order comparisons and Hartogs' argument for CC → WO."""
from choice_diagram import (ChoiceDiagram, BLUE, BLUE_BG, GRAY, GREEN, GREEN_BG,
                            LILAC, ORANGE, ORANGE_BG, PURPLE, RED, RULE)

d = ChoiceDiagram(__file__, 460,
    "整列集合 X と Y を始切片で対応させると、両方を使い切るか、どちらか一方だけが残る。"
    "ハルトークスの整列集合 H(A) から A への単射はない。比較可能性により逆向きの単射を得て、"
    "H(A) の整列順序を A に引き戻す。")
d.panels("(a) 整列集合の比較定理（AC 不要）", "(b) ハルトークスの定理と CC ⇒ WO", 449, 19)
d.text(240, 64, "$F = {(x, y) ∈ X × Y ∣ X_{<x} ≅ Y_{<y}}$", 20, BLUE)
d.text(240, 93, "左端から対応させると、次のどれか1つだけが成立", 16, GRAY)
for i, (case, result) in enumerate([
        ("(i)　$X ≅ Y$", "同時に終了　$|X| = |Y|$"),
        ("(ii)　$X ≅ Y_{<b}$", "$X$ が先に終了　$|X| ≤ |Y|$"),
        ("(iii)　$X_{<a} ≅ Y$", "$Y$ が先に終了　$|Y| ≤ |X|$")]):
    y = 107+114*i
    d.line(20, y, 460, y, RULE)
    d.text(29, y+25, case, 18, BLUE, 700, "start")
    d.text(451, y+25, result, 17, GRAY, 500, "end")
    for j, (name, color, fill) in enumerate([("X", BLUE, BLUE_BG), ("Y", GREEN, GREEN_BG)]):
        v = y+52+41*j
        end = 441 if i == 0 or i+j == 2 else 311
        d.text(45, v+6, f"${name}$", 20, color)
        d.box(70, v-8, end-70, 16, color, fill, 4)
        if i+j == 2:
            d.dot(311, v, RED, 7)
            d.text(335, v+6, "$b$" if j else "$a$", 19, RED, 600)
    # Bidirectional dashed guides stop before the excluded endpoint a or b.
    for x in [95, 157, 219, 281] + ([343, 405] if not i else []):
        d.path(f"M{x} {y+66} v13", GRAY, 1.5, "2 3")
        for sign, v in [(1, y+62), (-1, y+83)]:
            d.path(f"M{x-3} {v+4*sign} L{x} {v} l3 {4*sign}", GRAY, 1.5)

d.flow([
    (BLUE, BLUE_BG, "任意の集合 $A$ から整列集合を構成（AC 不要）",
     "部分整列集合の族 $𝒲(A)$ を順序同型で分類",
     "商集合 $H(A) = 𝒲(A) / ≅$ に始切片順序 $≤_{H}$ を入れる"),
    (PURPLE, LILAC, "ハルトークスの定理　$|H(A)| ≰ |A|$（AC 不要）",
     "単射 $H(A) → A$ があれば自身の真始切片と同型になり",
     "$H(A) ≅ H(A)_{<α⁎}$ という矛盾が生じる"),
    (ORANGE, ORANGE_BG, "濃度の比較可能性 CC を $A$ と $H(A)$ に適用",
     "$|H(A)| ≤ |A|$ が成り立たないので $|A| ≤ |H(A)|$",
     "単射 $f : A → H(A)$ が存在"),
    (GREEN, GREEN_BG, "単射 $f$ で整列順序を引き戻す",
     "次の関係が $A$ 上の整列順序になる（WO）",
     "$x ≤_{A} y　⇔　f(x) ≤_{H} f(y)$"),
])
d.save()
