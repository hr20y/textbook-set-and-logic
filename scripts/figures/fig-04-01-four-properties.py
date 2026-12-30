"""The same property in predicate, graph and lattice form."""
from relation_diagram import RelationDiagram, BLUE, GREEN, RED, INK

d = RelationDiagram(__file__, 540,
    "反射律は対角線、対称律は鏡映、反対称律は禁止された逆向きの辺、推移律は近道の辺で確認する。")
d.line(480, 10, 480, 530)
d.line(12, 270, 948, 270)
examples = [
    ("反射律", "∀x,　x R x", "Δ_{X} ⊆ R", "各頂点に自己ループ", {(0, 0), (1, 1), (2, 2)}, None),
    ("対称律", "x R y ⇒ y R x", "R^{−1} = R", "逆向きの辺も存在", {(0, 1), (1, 0)}, None),
    ("反対称律", "(x R y ∧ y R x) ⇒ x = y", "R ∩ R^{−1} ⊆ Δ_{X}", "異なる頂点の往復は禁止", {(0, 1), (2, 2)}, (2, 2)),
    ("推移律", "(x R y ∧ y R z) ⇒ x R z", "R ∘ R ⊆ R", "2歩で行ければ1歩でも行ける", {(0, 1), (1, 2), (0, 2)}, (0, 2))
]
for i, (title, formula, rule, note, pairs, accent) in enumerate(examples):
    x, y = (i % 2)*480, (i//2)*270
    d.band(x+12, y+9, 456, 43, f"({i+1}) {title}　${formula}$", 19)
    d.triangle(x+129, y+158, 89, "xyz", pairs, accent)
    d.lattice(x+362, y+133, 47, "xyz", pairs, accent, i == 1)
    d.text(x+128, y+253, note, 16, GREEN if i == 3 else INK)
    d.text(x+358, y+253, f"${rule}$", 20, BLUE)
# The forbidden converse is offset from the required edge.
d.path("M71 435 Q55 370 109 369", RED, 2, "5 5", True)
d.cross(70, 390)
d.cross(362, 450)
d.text(211, 417, "○ ループ可", 14, GREEN)
d.save()
