"""Separate symmetry and antisymmetry, and exhibit the missing hypothesis."""
from relation_diagram import (RelationDiagram, BLUE, BLUE_BG, GREEN, GREEN_BG,
                              RED, PINK, GRAY, RULE)

d = RelationDiagram(__file__, 480,
    "対称律と反対称律には4通りの組合せがある。孤立点があると対称律と推移律だけでは反射律は導けない。")
d.columns(["(a) 対称律と反対称律の4分類", "(b) 対称＋推移 $⇏$ 反射", "(c) 第4章の展開マップ"])
d.box(12, 54, 296, 271, RULE, "white")
d.text(160, 82, "$X = {1, 2, 3}$", 19)
for x, (color, bg), name in [(109, (BLUE, BLUE_BG), "対称的"), (211, (GREEN, GREEN_BG), "反対称的")]:
    d.ellipse(x, 195, 90, 90, bg)
    d.text(x+(-20 if x < 160 else 20), 150, name, 16, color, 700)
for x, color in [(109, BLUE), (211, GREEN)]:
    d.ellipse(x, 195, 90, 90, "none", color)
d.text(160, 192, "$R₁ = Δ_{X}$", 17)
d.text(160, 223, "$∅$", 20)
d.text(71, 185, "$R₂ =$", 18, BLUE)
d.text(71, 208, "${(1, 2),$", 17, BLUE)
d.text(71, 231, "$(2, 1)}$", 17, BLUE)
d.text(249, 192, "$R₃ =$", 18, GREEN)
d.text(249, 219, "${(1, 2)}$", 18, GREEN)
d.text(160, 312, "$R₄ = {(1, 2), (2, 1), (1, 3)}$", 18)
d.band(13, 340, 294, 42, "$R ⊆ Δ_{X} ⇒$ 推移的", 18)
d.text(160, 416, "2元集合では両円の外側が空", 17)
d.text(160, 450, "全4通りには3元以上が必要", 17, BLUE, 700)

d.text(480, 85, "$X = {1, 2},　R = {(1, 1)}$", 21)
d.vertex(411, 183, "1", r=22, loop=360)
d.box(505, 138, 86, 90, RED, PINK, 13, 1.8, True)
d.vertex(548, 183, "2", (RED, "white"), 22)
d.text(480, 266, "孤立点 $2$ では $∃y,　2 R y$ が偽", 17, RED, 700)
d.text(480, 302, "$(2, 2) ∉ R$　反射律が不成立", 18, RED)
d.box(335, 340, 290, 120, "none", GREEN_BG)
d.text(480, 369, "対称律 ＋ 推移律 ＋ 左全域性", 17, GREEN, 700)
d.text(480, 404, "$∀x ∈ X,　∃y ∈ X,　x R y$", 19, GREEN)
d.text(480, 440, "この3条件から反射律が従う", 17, GREEN)

d.band(661, 73, 278, 59, "反射律 ＋ 推移律", 21)
for x, color, bg, law, title, sec, topics in [
    (725, BLUE, BLUE_BG, "対称律", "同値関係", "4.2〜4.3 節", ["同値類", "商集合", "分割", "普遍性"]),
    (875, GREEN, GREEN_BG, "反対称律", "順序関係", "4.4 節", ["半順序", "全順序", "上限", "整列集合"])]:
    d.path(f"M800 133 V157 H{x} V183", color, 2.4, arrow=True)
    d.text(x, 208, "＋ "+law, 18, color, 700)
    d.box(x-65, 228, 130, 232, color, bg)
    d.text(x, 263, title, 21, color, 700)
    d.text(x, 291, sec, 16, color)
    d.line(x-49, 305, x+49, 305, color)
    for j, topic in enumerate(topics):
        d.text(x, 335+34*j, topic, 18)
d.save()
