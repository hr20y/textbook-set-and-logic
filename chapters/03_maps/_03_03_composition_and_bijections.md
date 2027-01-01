## 合成写像と単射・全射・全単射

### 導入

3.1 節では[写像](@def-03-01-map)を三つ組 $(X, Y, G_f)$ として厳密に定義し、[恒等写像](@def-03-01-basic-maps)・[包含写像](@def-03-01-basic-maps)・[射影](@def-03-01-basic-maps)・[特性関数](@def-03-01-basic-maps)・[制限と拡張](@def-03-01-restriction-and-extension)を導入した。続く 3.2 節では、[写像](@def-03-01-map)による[部分集合](@def-02-01-subset)の[像](@def-03-02-image-and-preimage) $f(A)$ と[逆像](@def-03-02-image-and-preimage) $f^{-1}(B)$ を調べ、[逆像](@def-03-02-image-and-preimage)がすべての集合演算を等号で保つのに対し、[像](@def-03-02-image-and-preimage)では[共通部分](@def-02-02-union-intersection)・[差集合](@def-02-02-difference)・[補集合](@def-02-02-universal-and-complement)の等号が一般には成り立たないことを見た。

本節では、[写像](@def-03-01-map)の理論における最も中心的な3つの概念——**合成写像**、**単射・全射・全単射**、そして**逆写像**——を厳密に定義し、それらの相互関係を確立する。

1. **合成写像:** 2つの[写像](@def-03-01-map) $f: X \to Y$ と $g: Y \to Z$ を連続して適用する操作 $g \circ f: X \to Z$ を定義し、結合法則・[恒等写像](@def-03-01-basic-maps)との単位律・[像](@def-03-02-image-and-preimage)や[逆像](@def-03-02-image-and-preimage)との整合性を証明する。
2. **単射・全射・全単射:** [写像](@def-03-01-map)が「異なる元を異なる値へ送るか（単射）」「[終域](@def-03-01-map)のすべての元を覆い尽くすか（全射）」「その双方を満たすか（全単射）」を厳密に定式化する。3.2 節で観察した[像](@def-03-02-image-and-preimage)の演算の非対称性や往復関係におけるずれは、まさに単射性・全射性によって完全に特徴づけられることがここで回収される。
3. **片側逆写像と逆写像:** [写像](@def-03-01-map) $f: X \to Y$ の働きを元に戻す逆向きの[写像](@def-03-01-map) $Y \to X$ を考え、「逆写像が存在すること」と「$f$ が全単射であること」が[同値](@def-01-01-biconditional)であり、さらに逆写像が存在するときはただ一つに定まることを証明する。あわせて、全単射に対する逆写像 $f^{-1}$ による[像](@def-03-02-image-and-preimage)が 3.2 節の[逆像](@def-03-02-image-and-preimage)記法 $f^{-1}(B)$ と完全に一致し、記法上の[矛盾](@def-01-02-tautology-contradiction)が一切生じないことも確認する。

本節の結果は、次節（3.4 節）の一般の直積集合、第4章の商集合と写像の標準分解、第5章の集合の濃度（全単射による対等と単射による大小比較）、そして第6章の選択公理（全射の右逆写像）へと直結する、本書全体の要となる。

---

### 合成写像とその基本性質

[写像](@def-03-01-map) $f: X \to Y$ の[終域](@def-03-01-map) $Y$ と、別の[写像](@def-03-01-map) $g: Y \to Z$ の[定義域](@def-03-01-map) $Y$ が一致するとき、まず $x \in X$ に $f$ を施して $f(x) \in Y$ を得て、さらにその結果に $g$ を施して $g(f(x)) \in Z$ を得る操作を考えることができる。3.1 節の[制限の定義](@def-03-01-restriction-and-extension)と同様に、まず[グラフ](@def-03-01-correspondence)によって[対応](@def-03-01-correspondence)として厳密に定義し、直後の命題でそれが確かに[写像](@def-03-01-map)をなすことを証明しよう。

::: {#def-03-03-composition}
## 合成写像
2つの[写像](@def-03-01-map) $f = (X, Y, G_f)$（$f: X \to Y$）および $g = (Y, Z, G_g)$（$g: Y \to Z$）に対し、[直積集合](@def-02-03-cartesian-product) $X \times Z$ の[部分集合](@def-02-01-subset)
$$G_{g \circ f} = \bigl\{(x, z) \in X \times Z \;\big|\; \exists y \in Y,\; \bigl((x, y) \in G_f \land (y, z) \in G_g\bigr)\bigr\}$$ {#eq-03-03-composition-graph}
を[グラフ](@def-03-01-correspondence)にもつ[順序 $3$ 組](@def-02-03-finite-cartesian-product)
$$g \circ f = (X, Z, G_{g \circ f})$$
を、$f$ と $g$ の**合成写像**（composite map / composition）という（直後の命題で、$g \circ f$ が $X$ から $Z$ への[写像](@def-03-01-map)であることを証明する）。
:::

::: {.callout-note}
## 合成写像の順序・定義条件・可換図式に関する注意
1. **適用の順序（右から左）:** 記号 $g \circ f$ では、右側にある $f$ を**先に**適用し、左側にある $g$ を**後から**適用する（直後に証明する通り $(g \circ f)(x) = g(f(x))$ であり、引数の $x$ に近い方から順に施すと覚えるとよい）。
2. **合成可能性の条件:** 本書では[写像](@def-03-01-map)を三つ組 $(X, Y, G_f)$ として定義しているため、$g \circ f$ が定義される条件は $\operatorname{cod}(f) = \operatorname{dom}(g)$（$f$ の[終域](@def-03-01-map)と $g$ の[定義域](@def-03-01-map)の一致）を原則とする。もし $f: X \to Y$ と $g: Y' \to Z$ で $Y \subseteq Y'$ のときは、[包含写像](@def-03-01-basic-maps) $\iota: Y \to Y'$ を挟んで $g \circ \iota \circ f$（または $g|_Y \circ f$）とみなせば厳密に合成できる。
3. **可換図式（commutative diagram）:** 複数の[集合](@def-02-01-set-and-membership)と[写像](@def-03-01-map)の関係を、[集合](@def-02-01-set-and-membership)を頂点、[写像](@def-03-01-map)を矢印として平面上に描いた図を**図式**といい、同じ始点から同じ終点へ至るどの矢印の経路をたどって合成しても同じ[写像](@def-03-01-map)になるとき、その図式は**可換である**（commute する）という（後述の @fig-03-03-composition-and-associativity を参照）。本書では[合成写像](@def-03-03-composition)の等式を視覚化する補助表現として可換図式を用いる。
:::

[合成写像](@def-03-03-composition)の[写像](@def-03-01-map)としての正当性、結合法則、[恒等写像](@def-03-01-basic-maps)との単位律、および[包含写像](@def-03-01-basic-maps)を用いた[制限](@def-03-01-restriction-and-extension)の表示をまとめて確立しよう。

::: {#prp-03-03-composition-basic}
## 合成写像の正当性・結合法則・単位律・制限の表示
以下が成り立つ。

1. **[写像](@def-03-01-map)としての正当性と各点での値:** 任意の[写像](@def-03-01-map) $f: X \to Y$ および $g: Y \to Z$ に対し、$g \circ f$ は $X$ から $Z$ への[写像](@def-03-01-map)であり、すべての $x \in X$ に対して
   $$(g \circ f)(x) = g\bigl(f(x)\bigr)$$ {#eq-03-03-composition-value}
   を満たす。
2. **結合法則（associativity）:** 任意の[写像](@def-03-01-map) $f: X \to Y$、$g: Y \to Z$、$h: Z \to W$ に対し、
   $$h \circ (g \circ f) = (h \circ g) \circ f$$ {#eq-03-03-associativity}
   が成り立つ（したがって括弧を省いて $h \circ g \circ f: X \to W$ と表記してよい）。
3. **[恒等写像](@def-03-01-basic-maps)との単位律:** 任意の[写像](@def-03-01-map) $f: X \to Y$ に対し、
   $$f \circ \mathrm{id}_X = f \qquad \text{かつ} \qquad \mathrm{id}_Y \circ f = f$$ {#eq-03-03-identity-law}
   が成り立つ。
4. **[包含写像](@def-03-01-basic-maps)による[制限](@def-03-01-restriction-and-extension)の表示:** 任意の[写像](@def-03-01-map) $f: X \to Y$、任意の[部分集合](@def-02-01-subset) $A \subseteq X$、および[包含写像](@def-03-01-basic-maps) $\iota: A \to X$ に対し、
   $$f|_A = f \circ \iota$$
   が成り立つ。
:::

::: {.proof}
**(1)** @eq-03-03-composition-graph より $G_{g \circ f} \subseteq X \times Z$ であるから、$g \circ f = (X, Z, G_{g \circ f})$ は $X$ から $Z$ への[対応](@def-03-01-correspondence)である。これが[写像の条件](@eq-03-01-map-condition)を満たすことを示す。

* **存在性（全域性）:** 任意の $x \in X$ をとる。$f: X \to Y$ は[写像](@def-03-01-map)であるから $y = f(x) \in Y$ に対し $(x, y) \in G_f$ が成り立つ（[グラフと値の対応](@eq-03-01-graph-value)）。さらに $y \in Y$ に対し $g: Y \to Z$ も[写像](@def-03-01-map)であるから、$z = g(y) = g(f(x)) \in Z$ に対し $(y, z) \in G_g$ が成り立つ。したがって $(x, z) \in X \times Z$ であり、かつ $y \in Y$ が存在して $(x, y) \in G_f \land (y, z) \in G_g$ を満たすため、@eq-03-03-composition-graph より $(x, g(f(x))) = (x, z) \in G_{g \circ f}$ である。よって存在性が成り立つ。
* **一意性（一価性）:** 任意の $x \in X$ と任意の $z_1, z_2 \in Z$ に対し、$(x, z_1) \in G_{g \circ f}$ かつ $(x, z_2) \in G_{g \circ f}$ と仮定する。@eq-03-03-composition-graph より、ある $y_1 \in Y$ が存在して $(x, y_1) \in G_f \land (y_1, z_1) \in G_g$ を満たし、またある $y_2 \in Y$ が存在して $(x, y_2) \in G_f \land (y_2, z_2) \in G_g$ を満たす。$f$ の一意性（[写像の定義](@def-03-01-map)）により $y_1 = y_2$ であるから、$(y_1, z_1) \in G_g$ かつ $(y_1, z_2) \in G_g$ を得る。したがって $g$ の一意性により $z_1 = z_2$ である。

以上より $g \circ f$ は $X$ から $Z$ への[写像](@def-03-01-map)である。さらに存在性の議論から任意の $x \in X$ に対して $(x, g(f(x))) \in G_{g \circ f}$ かつ $g(f(x)) \in Z$ が成り立つから、[グラフと値の対応](@eq-03-01-graph-value)により $(g \circ f)(x) = g(f(x))$ を得る（なお $X = \emptyset$ のときも存在性・一意性・@eq-03-03-composition-value はすべて[空集合上の全称命題の性質](@prp-02-01-vacuous-quantifiers)により[空虚な真](@prp-02-01-vacuous-quantifiers)として成り立つ）。

**(2)** $h \circ (g \circ f)$ と $(h \circ g) \circ f$ は、いずれも[定義域](@def-03-01-map)が $X$、[終域](@def-03-01-map)が $W$ の[写像](@def-03-01-map)である。任意の $x \in X$ をとると、(1)（@eq-03-03-composition-value）を繰り返し適用して、
$$\bigl(h \circ (g \circ f)\bigr)(x) = h\bigl((g \circ f)(x)\bigr) = h\bigl(g(f(x))\bigr) = (h \circ g)\bigl(f(x)\bigr) = \bigl((h \circ g) \circ f\bigr)(x)$$
を得る。したがって[写像の相等条件](@prp-03-01-map-equality)により $h \circ (g \circ f) = (h \circ g) \circ f$ である。

**(3)** $f \circ \mathrm{id}_X$、$\mathrm{id}_Y \circ f$、$f$ はいずれも[定義域](@def-03-01-map)が $X$、[終域](@def-03-01-map)が $Y$ の[写像](@def-03-01-map)である。任意の $x \in X$ に対し、(1) と[恒等写像の定義](@def-03-01-basic-maps)より、
$$(f \circ \mathrm{id}_X)(x) = f\bigl(\mathrm{id}_X(x)\bigr) = f(x), \qquad (\mathrm{id}_Y \circ f)(x) = \mathrm{id}_Y\bigl(f(x)\bigr) = f(x)$$
である。したがって[写像の相等条件](@prp-03-01-map-equality)により $f \circ \mathrm{id}_X = f$ かつ $\mathrm{id}_Y \circ f = f$ を得る。

**(4)** $f|_A$ と $f \circ \iota$ はいずれも[定義域](@def-03-01-map)が $A$、[終域](@def-03-01-map)が $Y$ の[写像](@def-03-01-map)である。任意の $a \in A$ に対し、(1)、[包含写像の定義](@def-03-01-basic-maps)、および[制限の基本性質](@prp-03-01-restriction-properties)より、
$$(f \circ \iota)(a) = f\bigl(\iota(a)\bigr) = f(a) = (f|_A)(a)$$
である。したがって[写像の相等条件](@prp-03-01-map-equality)により $f|_A = f \circ \iota$ を得る。
:::

続いて、3.2 節で学んだ[像](@def-03-02-image-and-preimage)と[逆像](@def-03-02-image-and-preimage)が[合成写像](@def-03-03-composition)に対してどのように振る舞うかを確定しておこう。特に[逆像](@def-03-02-image-and-preimage)では、合成の順序が逆転する点に注意が必要である。

::: {#prp-03-03-composition-image-preimage}
## 合成写像による像と逆像
任意の[写像](@def-03-01-map) $f: X \to Y$ および $g: Y \to Z$ に対し、以下が成り立つ。

1. **[合成写像](@def-03-03-composition)の[像](@def-03-02-image-and-preimage):** 任意の[部分集合](@def-02-01-subset) $A \subseteq X$ に対し、
   $$(g \circ f)(A) = g\bigl(f(A)\bigr)$$ {#eq-03-03-composition-image}
   が成り立つ。特に $A = X$ とおけば、$\operatorname{Im}(g \circ f) = g\bigl(\operatorname{Im}(f)\bigr) \subseteq \operatorname{Im}(g)$ である。
2. **[合成写像](@def-03-03-composition)の[逆像](@def-03-02-image-and-preimage):** 任意の[部分集合](@def-02-01-subset) $C \subseteq Z$ に対し、
   $$(g \circ f)^{-1}(C) = f^{-1}\bigl(g^{-1}(C)\bigr)$$ {#eq-03-03-composition-preimage}
   が成り立つ。
:::

::: {.proof}
**(1)** $A \subseteq X$ とする。[双方向包含](@prp-02-01-inclusion-properties)によって示す。

* **（$\subseteq$）:** 任意の $z \in (g \circ f)(A)$ をとる。[像の帰属条件](@eq-03-02-image-membership)および @eq-03-03-composition-value より、ある $x \in A$ が存在して $z = (g \circ f)(x) = g(f(x))$ を満たす。$y = f(x)$ とおくと、$x \in A$ より[像の帰属条件](@eq-03-02-image-membership)から $y \in f(A)$ であり、さらに $z = g(y)$ であるから再び[像の帰属条件](@eq-03-02-image-membership)より $z \in g(f(A))$ を得る。
* **（$\supseteq$）:** 任意の $z \in g(f(A))$ をとる。[像の帰属条件](@eq-03-02-image-membership)より、ある $y \in f(A)$ が存在して $z = g(y)$ を満たす。さらに $y \in f(A)$ と[像の帰属条件](@eq-03-02-image-membership)より、ある $x \in A$ が存在して $y = f(x)$ を満たす。したがって $x \in A$ かつ $z = g(f(x)) = (g \circ f)(x)$ であるから、[像の帰属条件](@eq-03-02-image-membership)より $z \in (g \circ f)(A)$ を得る。

以上より @eq-03-03-composition-image が成り立つ。特に $A = X$ とおくと、[像と逆像の基本性質](@prp-03-02-basic-properties)より $\operatorname{Im}(g \circ f) = (g \circ f)(X) = g(f(X)) = g(\operatorname{Im}(f))$ であり、$\operatorname{Im}(f) \subseteq Y$ と[像の単調性](@prp-03-02-basic-properties)により $g(\operatorname{Im}(f)) \subseteq g(Y) = \operatorname{Im}(g)$ を得る。

**(2)** $C \subseteq Z$ とする。[逆像の定義](@def-03-02-image-and-preimage)より $(g \circ f)^{-1}(C) \subseteq X$ かつ $f^{-1}(g^{-1}(C)) \subseteq X$ であるから、$x \notin X$ のときは両辺のいずれにも属さない。そこで任意の $x \in X$ をとる。$f(x) \in Y$ であるから、[逆像の帰属条件](@eq-03-02-preimage-membership)（$g \circ f$、$g$、$f$ に対してそれぞれ適用）および @eq-03-03-composition-value により、
$$\begin{aligned}
x \in (g \circ f)^{-1}(C)
&\;\Leftrightarrow\; (g \circ f)(x) \in C \\
&\;\Leftrightarrow\; g\bigl(f(x)\bigr) \in C \\
&\;\Leftrightarrow\; f(x) \in g^{-1}(C) \\
&\;\Leftrightarrow\; x \in f^{-1}\bigl(g^{-1}(C)\bigr)
\end{aligned}$$
が成り立つ。したがって[外延性の原理](@def-02-01-set-equality)により @eq-03-03-composition-preimage を得る。
:::

[合成写像](@def-03-03-composition)の具体例と、[結合法則](@prp-03-03-composition-basic)は成り立つ一方で**交換法則（$g \circ f = f \circ g$）は一般には成り立たない**ことを確認しよう。

::: {#exm-03-03-composition-examples}
## 合成写像の具体例・非可換性・境界ケース
1. **合成の非可換性:** 2つの[写像](@def-03-01-map) $f: \mathbb{R} \to \mathbb{R},\; x \mapsto x + 1$ および $g: \mathbb{R} \to \mathbb{R},\; x \mapsto x^2$ を考える。任意の $x \in \mathbb{R}$ に対し、
   $$(g \circ f)(x) = g\bigl(f(x)\bigr) = (x + 1)^2 = x^2 + 2x + 1, \qquad (f \circ g)(x) = f\bigl(g(x)\bigr) = x^2 + 1$$
   である。たとえば $x = 1$ で $(g \circ f)(1) = 4 \neq 2 = (f \circ g)(1)$ であるから、[写像の相等条件](@prp-03-01-map-equality)より **$g \circ f \neq f \circ g$** である。このように、[定義域](@def-03-01-map)と[終域](@def-03-01-map)がすべて同じ[集合](@def-02-01-set-and-membership)であっても、[写像](@def-03-01-map)の合成は一般に可換ではない。
2. **[定義域](@def-03-01-map)・[終域](@def-03-01-map)が異なる2つの合成:** 2つの[写像](@def-03-01-map) $f: \mathbb{R} \to \mathbb{R}_{\ge 0},\; x \mapsto x^2$ および $g: \mathbb{R}_{\ge 0} \to \mathbb{R},\; y \mapsto \sqrt{y}$ を考える。このとき両方の合成 $g \circ f: \mathbb{R} \to \mathbb{R}$ と $f \circ g: \mathbb{R}_{\ge 0} \to \mathbb{R}_{\ge 0}$ がともに定義され、
   $$\forall x \in \mathbb{R},\; (g \circ f)(x) = \sqrt{x^2} = |x|, \qquad \forall y \in \mathbb{R}_{\ge 0},\; (f \circ g)(y) = (\sqrt{y})^2 = y = \mathrm{id}_{\mathbb{R}_{\ge 0}}(y)$$
   となる。すなわち $f \circ g = \mathrm{id}_{\mathbb{R}_{\ge 0}}$ である一方、$g \circ f$ は絶対値関数であり $g \circ f \neq \mathrm{id}_{\mathbb{R}}$ である（$(g \circ f)(-1) = 1 \neq -1$）。
3. **[空写像](@prp-03-01-boundary-maps)との合成:** 任意の[集合](@def-02-01-set-and-membership) $Y, Z$ と[空写像](@prp-03-01-boundary-maps) $f_0 = (\emptyset, Y, \emptyset): \emptyset \to Y$、および任意の[写像](@def-03-01-map) $g: Y \to Z$ に対し、[合成写像](@def-03-03-composition) $g \circ f_0: \emptyset \to Z$ は $\emptyset$ から $Z$ への唯一の[写像](@def-03-01-map)であるから、[空写像](@prp-03-01-boundary-maps) $(\emptyset, Z, \emptyset)$ に一致する。
:::

[合成写像](@def-03-03-composition)の2段階の対応と[結合法則](@prp-03-03-composition-basic)の可換図式を @fig-03-03-composition-and-associativity に示す。

![合成写像 g ◦ f の構造と結合法則 h ◦ (g ◦ f) = (h ◦ g) ◦ f の可換図式](../../assets/figures/fig-03-03-composition-and-associativity.svg){#fig-03-03-composition-and-associativity}

<!-- FIGURE_SPEC
id: fig-03-03-composition-and-associativity
output: assets/figures/fig-03-03-composition-and-associativity.svg
type: svg
size: 960x420
description: |
  左右2パネル構成で、合成写像の働きと結合法則を視覚化する。
  左パネル「(a) 合成写像 g ◦ f: X → Z」:
    3つの集合 X, Y, Z を楕円で横に並べ、X 内の点 x から Y 内の点 f(x) へ青矢印 f を引き、f(x) から Z 内の点 g(f(x)) へ緑矢印 g を引く。
    下側を大きく弧を描く紫矢印 g ◦ f で x から直接 g(f(x)) へ結び、「(g ◦ f)(x) = g(f(x))（右の f を先に適用）」と注記する。
  右パネル「(b) 結合法則の可換図式」:
    4つの集合 X, Y, Z, W を左から右へ弧状または四角形（X 左上、Y 右上、Z 右下、W 左下、あるいは X→Y→Z→W の水平配置＋上下の対角矢印）に配置する。
    水平配置 X →f→ Y →g→ Z →h→ W の上側に X →(g◦f)→ Z の弧矢印と X →(h◦(g◦f))→ W の大きな上弧矢印（青）を描き、下側に Y →(h◦g)→ W の弧矢印と X →((h◦g)◦f)→ W の大きな下弧矢印（橙）を描いて、中央または右下に「h ◦ (g ◦ f) = (h ◦ g) ◦ f」と明示する。
labels:
  - "(a) 合成写像 g ◦ f: X → Z"
  - "(b) 結合法則の可換図式"
  - "X"
  - "Y"
  - "Z"
  - "W"
  - "f"
  - "g"
  - "h"
  - "g ◦ f"
  - "h ◦ g"
  - "h ◦ (g ◦ f) = (h ◦ g) ◦ f"
  - "x ↦ f(x) ↦ g(f(x))"
style_notes: "白背景、クリーンな学術図表スタイル。左パネルは集合の楕円と元の軌跡、右パネルはすっきりした可換図式として描き、矢印とラベルが重ならないよう十分な余白を確保する。"
-->

---

### 単射・全射・全単射

[写像の定義](@def-03-01-map)自体は、「異なる2つの元 $x_1 \neq x_2$ が同じ値に移ること」も「[終域](@def-03-01-map) $Y$ にどの元からも到達しない元 $y$ が残ること」も許容していた。これら2つの現象をそれぞれ禁じたものが、**単射**と**全射**である。

::: {#def-03-03-injective-surjective-bijective}
## 単射・全射・全単射
[写像](@def-03-01-map) $f: X \to Y$ に対し、以下を定義する。

1. **単射（injective / injection）:** 任意の $x_1, x_2 \in X$ に対し、
   $$f(x_1) = f(x_2) \;\Rightarrow\; x_1 = x_2$$ {#eq-03-03-injective}
   が成り立つとき、$f$ は**単射**であるという。[対偶の同値性](@thm-01-02-contrapositive)により、条件 @eq-03-03-injective は
   $$\forall x_1, x_2 \in X,\; \bigl(x_1 \neq x_2 \Rightarrow f(x_1) \neq f(x_2)\bigr)$$
   （「異なる元は必ず異なる値へ送られる」）と[論理的に同値](@def-01-02-logical-equivalence)である。
2. **全射（surjective / surjection）:** すべての $y \in Y$ に対し、ある $x \in X$ が存在して $f(x) = y$ が成り立つとき、すなわち
   $$\forall y \in Y,\; \exists x \in X,\; f(x) = y$$ {#eq-03-03-surjective}
   が成り立つとき、$f$ は**全射**であるという。
3. **全単射（bijective / bijection）:** $f$ が単射であり、かつ全射であるとき、$f$ は**全単射**であるという。
:::

::: {.callout-note}
## 定義の運用に関する3つの注意
1. **[否定](@def-01-01-negation)の表現（反例の示し方）:** [量化子の否定](@thm-01-03-quantifier-negation)および[含意を含む全称命題の否定](@cor-01-03-universal-implication-negation)を適用すると、
   * $f$ が**[単射](@def-03-03-injective-surjective-bijective)でない** $\;\Leftrightarrow\; \exists x_1, x_2 \in X,\; \bigl(x_1 \neq x_2 \land f(x_1) = f(x_2)\bigr)$
   * $f$ が**[全射](@def-03-03-injective-surjective-bijective)でない** $\;\Leftrightarrow\; \exists y \in Y,\; \forall x \in X,\; f(x) \neq y$
   となる。[単射](@def-03-03-injective-surjective-bijective)性を証明するときは @eq-03-03-injective（$f(x_1) = f(x_2)$ を仮定して $x_1 = x_2$ を導く）を使うのが扱いやすいことが多く、[単射](@def-03-03-injective-surjective-bijective)でないことを示すには同じ値に移る相異なる2元 $x_1 \neq x_2$ を1組挙げればよい。
2. **[終域](@def-03-01-map)の選び方と[全射](@def-03-03-injective-surjective-bijective)性:** [単射](@def-03-03-injective-surjective-bijective)性の条件 @eq-03-03-injective は[終域](@def-03-01-map) $Y$ を一切含まず、[グラフ](@def-03-01-correspondence) $G_f$ だけから決まる。これに対して[全射](@def-03-03-injective-surjective-bijective)性の条件 @eq-03-03-surjective は「$\forall y \in Y$」と[終域](@def-03-01-map) $Y$ に依存するため、同じ計算式・同じ[グラフ](@def-03-01-correspondence)であっても[終域](@def-03-01-map)を変えれば[全射](@def-03-03-injective-surjective-bijective)になったりならなかったりする（3.1 節で[写像](@def-03-01-map)を三つ組 $(X, Y, G_f)$ として定義した最大の理由がここにある）。
3. **用語の統一:** 文献によっては[単射](@def-03-03-injective-surjective-bijective)を「一対一写像（one-to-one）」、[全射](@def-03-03-injective-surjective-bijective)を「上への写像（onto）」、[全単射](@def-03-03-injective-surjective-bijective)を「一対一対応（one-to-one correspondence）」と呼ぶこともある。ただし日本語でも英語でも「一対一」が[単射](@def-03-03-injective-surjective-bijective)と[全単射](@def-03-03-injective-surjective-bijective)のどちらを指すか紛らわしいため、本書では常に**[単射](@def-03-03-injective-surjective-bijective)**・**[全射](@def-03-03-injective-surjective-bijective)**・**[全単射](@def-03-03-injective-surjective-bijective)**で統一する。
:::

[単射](@def-03-03-injective-surjective-bijective)・[全射](@def-03-03-injective-surjective-bijective)・[全単射](@def-03-03-injective-surjective-bijective)は、[値域](@def-03-01-map) $\operatorname{Im}(f)$、[ファイバー](@def-03-02-image-and-preimage) $f^{-1}(\{y\})$、および[一意存在量化子](@def-01-03-unique-existence) $\exists!$ を用いて次のように明快に特徴づけられる。

::: {#prp-03-03-fiber-characterization}
## 値域・ファイバー・一意存在による特徴づけ
任意の[写像](@def-03-01-map) $f: X \to Y$ に対し、以下が成り立つ。

1. **[単射](@def-03-03-injective-surjective-bijective)の特徴づけ:** $f$ が[単射](@def-03-03-injective-surjective-bijective)であるための[必要十分条件](@def-01-02-necessary-sufficient)は、すべての $y \in Y$ に対し[ファイバー](@def-03-02-image-and-preimage) $f^{-1}(\{y\})$ の元が高々1つであること、すなわち
   $$\forall y \in Y,\; \forall x_1, x_2 \in f^{-1}(\{y\}),\; x_1 = x_2$$
   が成り立つことである。
2. **[全射](@def-03-03-injective-surjective-bijective)の特徴づけ:** 次の3条件は互いに[同値](@def-01-01-biconditional)である。
   * **(i)** $f$ は[全射](@def-03-03-injective-surjective-bijective)である。
   * **(ii)** $\operatorname{Im}(f) = Y$。
   * **(iii)** すべての $y \in Y$ に対し、$f^{-1}(\{y\}) \neq \emptyset$（各[ファイバー](@def-03-02-image-and-preimage)に元が少なくとも1つ属する）。
3. **[全単射](@def-03-03-injective-surjective-bijective)の特徴づけ:** 次の3条件は互いに[同値](@def-01-01-biconditional)である。
   * **(i)** $f$ は[全単射](@def-03-03-injective-surjective-bijective)である。
   * **(ii)** すべての $y \in Y$ に対し、$f(x) = y$ を満たす $x \in X$ がただ一つ存在する。すなわち、
     $$\forall y \in Y,\; \exists! x \in X,\; f(x) = y$$ {#eq-03-03-bijective}
   * **(iii)** すべての $y \in Y$ に対し、[ファイバー](@def-03-02-image-and-preimage) $f^{-1}(\{y\})$ は単元集合である。すなわち、
     $$\forall y \in Y,\; \exists x \in X,\; f^{-1}(\{y\}) = \{x\}$$
:::

::: {.proof}
**(1)** [同値と双方向の含意の一致](@prp-01-01-biconditional-decomposition)に従い両方向を示す。

* **（$\Rightarrow$）:** $f$ が[単射](@def-03-03-injective-surjective-bijective)であると仮定する。任意の $y \in Y$ と任意の $x_1, x_2 \in f^{-1}(\{y\})$ をとると、[ファイバーの定義](@eq-03-02-fiber)より $x_1, x_2 \in X$ かつ $f(x_1) = y$ かつ $f(x_2) = y$ である。よって $f(x_1) = f(x_2)$ であり、[単射](@def-03-03-injective-surjective-bijective)性（@eq-03-03-injective）より $x_1 = x_2$ を得る。
* **（$\Leftarrow$）:** 条件 $\forall y \in Y,\; \forall x_1, x_2 \in f^{-1}(\{y\}),\; x_1 = x_2$ を仮定する。任意の $x_1, x_2 \in X$ が $f(x_1) = f(x_2)$ を満たすと仮定し、$y = f(x_1) \in Y$ とおく。すると $f(x_1) = y$ かつ $f(x_2) = y$ であるから[ファイバーの定義](@eq-03-02-fiber)より $x_1 \in f^{-1}(\{y\})$ かつ $x_2 \in f^{-1}(\{y\})$ となり、仮定から $x_1 = x_2$ を得る。よって $f$ は[単射](@def-03-03-injective-surjective-bijective)である。

**(2)** **(i) $\Rightarrow$ (ii) $\Rightarrow$ (iii) $\Rightarrow$ (i)** の循環で示す。

* **(i) $\Rightarrow$ (ii):** $f$ が[全射](@def-03-03-injective-surjective-bijective)であると仮定する。[値域の定義](@eq-03-01-image)より $\operatorname{Im}(f) \subseteq Y$ はつねに成り立つ。逆に任意の $y \in Y$ をとると、[全射](@def-03-03-injective-surjective-bijective)性（@eq-03-03-surjective）よりある $x \in X$ が存在して $f(x) = y$ を満たすから、[値域の定義](@eq-03-01-image)より $y \in \operatorname{Im}(f)$ である。よって $Y \subseteq \operatorname{Im}(f)$ であり、[包含関係の反対称律](@prp-02-01-inclusion-properties)より $\operatorname{Im}(f) = Y$ を得る。
* **(ii) $\Rightarrow$ (iii):** $\operatorname{Im}(f) = Y$ と仮定する。任意の $y \in Y$ をとると $y \in \operatorname{Im}(f)$ であるから、[値域の定義](@eq-03-01-image)よりある $x \in X$ が存在して $y = f(x)$ を満たす。すると[ファイバーの定義](@eq-03-02-fiber)より $x \in f^{-1}(\{y\})$ であるから、[空集合の定義](@def-02-01-empty-set)により $f^{-1}(\{y\}) \neq \emptyset$ である。
* **(iii) $\Rightarrow$ (i):** 任意の $y \in Y$ に対し $f^{-1}(\{y\}) \neq \emptyset$ と仮定する。すると[空集合の定義](@def-02-01-empty-set)よりある元 $x \in f^{-1}(\{y\})$ が存在し、[ファイバーの定義](@eq-03-02-fiber)より $x \in X$ かつ $f(x) = y$ が成り立つ。よって $f$ は[全射](@def-03-03-injective-surjective-bijective)である。

**(3)** **(i) $\Rightarrow$ (ii) $\Rightarrow$ (iii) $\Rightarrow$ (i)** の循環で示す。

* **(i) $\Rightarrow$ (ii):** $f$ が[単射](@def-03-03-injective-surjective-bijective)かつ[全射](@def-03-03-injective-surjective-bijective)であると仮定し、任意の $y \in Y$ をとる。まず[全射](@def-03-03-injective-surjective-bijective)性より、ある $x \in X$ が存在して $f(x) = y$ が成り立つ（存在性）。次に任意の $x_1, x_2 \in X$ が $f(x_1) = y$ かつ $f(x_2) = y$ を満たすとすると、$f(x_1) = f(x_2)$ であるから[単射](@def-03-03-injective-surjective-bijective)性より $x_1 = x_2$ を得る（一意性）。したがって[一意存在量化子の定義](@def-01-03-unique-existence)（[展開式](@eq-01-03-unique-existence)）により $\exists! x \in X,\; f(x) = y$ が成り立つ。
* **(ii) $\Rightarrow$ (iii):** (ii) を仮定し、任意の $y \in Y$ をとる。[一意存在の展開式](@eq-01-03-unique-existence)より、$f(x_0) = y$ を満たす $x_0 \in X$ が存在し、かつ $f(x) = y$ を満たす任意の $x \in X$ は $x = x_0$ を満たす。ここで[ファイバーの定義](@eq-03-02-fiber)より $f^{-1}(\{y\}) \subseteq X$ であり、$x_0 \in X$ より $\{x_0\} \subseteq X$ であるから、$x \notin X$ のときは両辺のいずれにも属さない。そこで任意の $x \in X$ をとると、[ファイバーの定義](@eq-03-02-fiber)および上記の一意性により
  $$x \in f^{-1}(\{y\}) \;\Leftrightarrow\; f(x) = y \;\Leftrightarrow\; x = x_0 \;\Leftrightarrow\; x \in \{x_0\}$$
  が成り立つ。したがって[外延性の原理](@def-02-01-set-equality)より $f^{-1}(\{y\}) = \{x_0\}$ を得る。
* **(iii) $\Rightarrow$ (i):** (iii) を仮定し、任意の $y \in Y$ をとる。ある $x_0 \in X$ が存在して $f^{-1}(\{y\}) = \{x_0\}$ である。まず $x_0 \in f^{-1}(\{y\})$ ゆえ $f^{-1}(\{y\}) \neq \emptyset$ であり、(2) より $f$ は[全射](@def-03-03-injective-surjective-bijective)である。さらに任意の $x_1, x_2 \in f^{-1}(\{y\}) = \{x_0\}$ に対しては $x_1 = x_0$ かつ $x_2 = x_0$ より $x_1 = x_2$ であるから、(1) より $f$ は[単射](@def-03-03-injective-surjective-bijective)である。以上より $f$ は[全単射](@def-03-03-injective-surjective-bijective)である。
:::

[単射](@def-03-03-injective-surjective-bijective)・[全射](@def-03-03-injective-surjective-bijective)の有無による4つの分類と、[空写像](@prp-03-01-boundary-maps)などの境界ケースを具体的な[写像](@def-03-01-map)で確認しよう。

::: {#exm-03-03-inj-surj-bij-examples}
## 単射・全射・全単射の4分類と境界例
1. **[全単射](@def-03-03-injective-surjective-bijective)（[単射](@def-03-03-injective-surjective-bijective)かつ[全射](@def-03-03-injective-surjective-bijective)）:**
   * 任意の[集合](@def-02-01-set-and-membership) $X$ 上の[恒等写像](@def-03-01-basic-maps) $\mathrm{id}_X: X \to X$ は[全単射](@def-03-03-injective-surjective-bijective)である（実際 $\mathrm{id}_X(x_1) = \mathrm{id}_X(x_2) \Rightarrow x_1 = x_2$ であり、任意の $y \in X$ に対し $x = y \in X$ が $\mathrm{id}_X(x) = y$ を満たす）。
   * $f: \mathbb{R} \to \mathbb{R},\; x \mapsto 2x + 1$ は[全単射](@def-03-03-injective-surjective-bijective)である（$2x_1 + 1 = 2x_2 + 1 \Rightarrow x_1 = x_2$ であり、任意の $y \in \mathbb{R}$ に対し $x = \frac{y - 1}{2} \in \mathbb{R}$ が $f(x) = y$ を満たす）。
   * 指数関数 $\exp: \mathbb{R} \to (0, \infty),\; x \mapsto e^x$ は[全単射](@def-03-03-injective-surjective-bijective)である（高校数学の既知事実より狭義単調増加で各 $y > 0$ に対し $x = \log y \in \mathbb{R}$ が $e^x = y$ を満たす）。
2. **[単射](@def-03-03-injective-surjective-bijective)だが[全射](@def-03-03-injective-surjective-bijective)でない:**
   * [真部分集合](@def-02-01-subset) $A \subsetneq X$ からの[包含写像](@def-03-01-basic-maps) $\iota: A \to X$ は、$\iota(a_1) = \iota(a_2) \Rightarrow a_1 = a_2$ より[単射](@def-03-03-injective-surjective-bijective)だが、$\operatorname{Im}(\iota) = A \subsetneq X$ より[全射](@def-03-03-injective-surjective-bijective)ではない（$A = X$ のときのみ[全単射](@def-03-03-injective-surjective-bijective)となり $\mathrm{id}_X$ に一致する）。
   * $f: \mathbb{N} \to \mathbb{N},\; n \mapsto 2n$ は $2n_1 = 2n_2 \Rightarrow n_1 = n_2$ より[単射](@def-03-03-injective-surjective-bijective)だが、$1 \in \mathbb{N}$ に対して $2n = 1$ となる $n \in \mathbb{N}$ は存在しないため[全射](@def-03-03-injective-surjective-bijective)ではない。
   * 指数関数でも[終域](@def-03-01-map)を $\mathbb{R}$ に広げた $g: \mathbb{R} \to \mathbb{R},\; x \mapsto e^x$ は[単射](@def-03-03-injective-surjective-bijective)だが、$-1 \notin (0, \infty) = \operatorname{Im}(g)$ より[全射](@def-03-03-injective-surjective-bijective)ではない。
3. **[全射](@def-03-03-injective-surjective-bijective)だが[単射](@def-03-03-injective-surjective-bijective)でない:**
   * $f: \mathbb{R} \to \mathbb{R}_{\ge 0},\; x \mapsto x^2$ は、任意の $y \in \mathbb{R}_{\ge 0}$ に対し $x = \sqrt{y} \in \mathbb{R}$ が $f(x) = y$ を満たすため[全射](@def-03-03-injective-surjective-bijective)であるが、$f(1) = 1 = f(-1)$ かつ $1 \neq -1$ より[単射](@def-03-03-injective-surjective-bijective)ではない。
   * $X \neq \emptyset$ かつ $Y$ が2つ以上の相異なる元 $y_1 \neq y_2$ をもつとき、[第1射影](@def-03-01-basic-maps) $\pi_1: X \times Y \to X$ は[全射](@def-03-03-injective-surjective-bijective)だが[単射](@def-03-03-injective-surjective-bijective)ではない。実際、任意の $x \in X$ に対し $(x, y_1) \in X \times Y$ が $\pi_1(x, y_1) = x$ を満たすため[全射](@def-03-03-injective-surjective-bijective)であり、ある $x_0 \in X$ に対し $(x_0, y_1) \neq (x_0, y_2)$（[順序対の相等条件](@thm-02-03-ordered-pair-equality)）だが $\pi_1(x_0, y_1) = x_0 = \pi_1(x_0, y_2)$ であるため[単射](@def-03-03-injective-surjective-bijective)ではない（なお、$X \neq \emptyset$ かつ $Y = \emptyset$ のときは $X \times \emptyset = \emptyset$ ゆえ[第1射影](@def-03-01-basic-maps) $\pi_1: \emptyset \to X$ は[空写像](@prp-03-01-boundary-maps)となり、下記の通り[全射](@def-03-03-injective-surjective-bijective)ではない。一方、$X = \emptyset$ のときは $Y$ にかかわらず $\emptyset \times Y = \emptyset$ より $\pi_1: \emptyset \to \emptyset$ となり、[全単射](@def-03-03-injective-surjective-bijective)である）。
4. **[単射](@def-03-03-injective-surjective-bijective)でも[全射](@def-03-03-injective-surjective-bijective)でもない:**
   * $f: \mathbb{R} \to \mathbb{R},\; x \mapsto x^2$ は $f(1) = f(-1)$ より[単射](@def-03-03-injective-surjective-bijective)でなく、$-1 \notin \operatorname{Im}(f)$ より[全射](@def-03-03-injective-surjective-bijective)でもない。
   * $X$ が2つ以上の相異なる元 $x_1 \neq x_2$ をもち、$Y$ も2つ以上の相異なる元 $b \neq y'$ をもつとき、[定値写像](@def-03-01-basic-maps) $c_b: X \to Y$ は $c_b(x_1) = b = c_b(x_2)$ より[単射](@def-03-03-injective-surjective-bijective)でなく、$y' \notin \{b\} = \operatorname{Im}(c_b)$ より[全射](@def-03-03-injective-surjective-bijective)でもない。
5. **境界ケース（[空写像](@prp-03-01-boundary-maps)）:** 任意の[集合](@def-02-01-set-and-membership) $Y$ に対し、[空写像](@prp-03-01-boundary-maps) $f_0 = (\emptyset, Y, \emptyset): \emptyset \to Y$ を考える。
   * **[単射](@def-03-03-injective-surjective-bijective)性:** 条件 $\forall x_1, x_2 \in \emptyset,\; (f_0(x_1) = f_0(x_2) \Rightarrow x_1 = x_2)$ は[空集合](@def-02-01-empty-set)上の[全称命題](@def-01-03-quantifiers)（[空虚な真](@prp-02-01-vacuous-quantifiers)）であるため、**$Y$ にかかわらず $f_0$ はつねに[単射](@def-03-03-injective-surjective-bijective)**である。
   * **[全射](@def-03-03-injective-surjective-bijective)性:** $\operatorname{Im}(f_0) = f_0(\emptyset) = \emptyset$ であるから、[全射の特徴づけ](@prp-03-03-fiber-characterization)より **$f_0$ が[全射](@def-03-03-injective-surjective-bijective)（したがって[全単射](@def-03-03-injective-surjective-bijective)）であるための[必要十分条件](@def-01-02-necessary-sufficient)は $Y = \emptyset$** である。
:::

[単射](@def-03-03-injective-surjective-bijective)・[全射](@def-03-03-injective-surjective-bijective)・[全単射](@def-03-03-injective-surjective-bijective)の4分類を矢印図と[ファイバー](@def-03-02-image-and-preimage)の条件で比較したものを @fig-03-03-injective-surjective-bijective に示す。

![単射・全射・全単射の4分類と各ファイバーの条件](../../assets/figures/fig-03-03-injective-surjective-bijective.svg){#fig-03-03-injective-surjective-bijective}

<!-- FIGURE_SPEC
id: fig-03-03-injective-surjective-bijective
output: assets/figures/fig-03-03-injective-surjective-bijective.svg
type: svg
size: 960x540
description: |
  2×2の4パネル構成で、有限集合 X から Y への写像における単射・全射の組み合わせ4パターンを矢印図で比較する。
  左上「(a) 単射だが非全射」:
    X = {1, 2} から Y = {a, b, c} へ 1→a, 2→c（b には矢印が入らない。b を淡赤枠で示し「f^{-1}({b}) = ∅」と注記）。
    下部要約「各 y に入る矢印は高々1本（単射 ○ / 全射 ×）」。
  右上「(b) 全射だが非単射」:
    X = {1, 2, 3} から Y = {a, b} へ 1→a, 2→a, 3→b（a へ2本合流する矢印を橙で強調し「f^{-1}({a}) = {1, 2}」と注記）。
    下部要約「各 y に入る矢印は少なくとも1本（単射 × / 全射 ○）」。
  左下「(c) 全単射（単射かつ全射）」:
    X = {1, 2, 3} から Y = {a, b, c} へ 1→a, 2→c, 3→b（各 y にちょうど1本ずつ青緑の矢印が入る）。
    下部要約「各 y に入る矢印はちょうど1本：f^{-1}({y}) は単元集合（単射 ○ / 全射 ○）」。
  右下「(d) 単射でも全射でもない」:
    X = {1, 2, 3} から Y = {a, b, c} へ 1→a, 2→a, 3→c（a へ2本合流し、b には0本）。
    下部要約「合流（非単射）と未到達（非全射）の双方がある（単射 × / 全射 ×）」。
labels:
  - "(a) 単射だが非全射"
  - "(b) 全射だが非単射"
  - "(c) 全単射（単射かつ全射）"
  - "(d) 単射でも全射でもない"
  - "X"
  - "Y"
  - "f^{-1}({b}) = ∅"
  - "f^{-1}({a}) = {1, 2}"
style_notes: "白背景、クリーンな学術図表スタイル。単射・全射が成立する良好な対応は青・緑系、合流や未到達など条件を破る箇所は橙・赤系で強調し、4パターンの違いが一目でわかるように配置する。"
-->

---

### 合成写像および像・逆像との関係

次に、[単射](@def-03-03-injective-surjective-bijective)・[全射](@def-03-03-injective-surjective-bijective)・[全単射](@def-03-03-injective-surjective-bijective)が[写像](@def-03-01-map)の合成とどのように関わるかを定理としてまとめる。前半 (1)〜(3) は性質の保存則、後半 (4)〜(6) は[合成写像](@def-03-03-composition)の性質から元の[写像](@def-03-01-map)の性質を引き出す判定定理である。

::: {#thm-03-03-composition-inj-surj}
## 合成写像と単射・全射・全単射の関係
2つの[写像](@def-03-01-map) $f: X \to Y$ および $g: Y \to Z$ に対し、以下が成り立つ。

1. $f$ と $g$ がともに[単射](@def-03-03-injective-surjective-bijective)ならば、$g \circ f$ も[単射](@def-03-03-injective-surjective-bijective)である。
2. $f$ と $g$ がともに[全射](@def-03-03-injective-surjective-bijective)ならば、$g \circ f$ も[全射](@def-03-03-injective-surjective-bijective)である。
3. $f$ と $g$ がともに[全単射](@def-03-03-injective-surjective-bijective)ならば、$g \circ f$ も[全単射](@def-03-03-injective-surjective-bijective)である。
4. $g \circ f$ が[単射](@def-03-03-injective-surjective-bijective)ならば、$f$ は[単射](@def-03-03-injective-surjective-bijective)である（ただし $g$ は[単射](@def-03-03-injective-surjective-bijective)とは限らない）。
5. $g \circ f$ が[全射](@def-03-03-injective-surjective-bijective)ならば、$g$ は[全射](@def-03-03-injective-surjective-bijective)である（ただし $f$ は[全射](@def-03-03-injective-surjective-bijective)とは限らない）。
6. 特に $g \circ f$ が[全単射](@def-03-03-injective-surjective-bijective)ならば、$f$ は[単射](@def-03-03-injective-surjective-bijective)であり、かつ $g$ は[全射](@def-03-03-injective-surjective-bijective)である。
:::

::: {.proof}
**(1)** $f$ と $g$ がともに[単射](@def-03-03-injective-surjective-bijective)であると仮定する。任意の $x_1, x_2 \in X$ に対し $(g \circ f)(x_1) = (g \circ f)(x_2)$ と仮定すると、@eq-03-03-composition-value より $g(f(x_1)) = g(f(x_2))$ である。$f(x_1), f(x_2) \in Y$ に対し $g$ の[単射](@def-03-03-injective-surjective-bijective)性（@eq-03-03-injective）を適用すると $f(x_1) = f(x_2)$ を得る。さらに $f$ の[単射](@def-03-03-injective-surjective-bijective)性を適用して $x_1 = x_2$ を得る。よって $g \circ f$ は[単射](@def-03-03-injective-surjective-bijective)である。

**(2)** $f$ と $g$ がともに[全射](@def-03-03-injective-surjective-bijective)であると仮定する。任意の $z \in Z$ をとる。$g$ の[全射](@def-03-03-injective-surjective-bijective)性（@eq-03-03-surjective）より、ある $y \in Y$ が存在して $g(y) = z$ を満たす。さらにこの $y \in Y$ に対して $f$ の[全射](@def-03-03-injective-surjective-bijective)性を適用すると、ある $x \in X$ が存在して $f(x) = y$ を満たす。したがって @eq-03-03-composition-value より
$$(g \circ f)(x) = g\bigl(f(x)\bigr) = g(y) = z$$
となる $x \in X$ が存在する。よって $g \circ f$ は[全射](@def-03-03-injective-surjective-bijective)である。

**(3)** $f$ と $g$ がともに[全単射](@def-03-03-injective-surjective-bijective)ならば、ともに[単射](@def-03-03-injective-surjective-bijective)かつ[全射](@def-03-03-injective-surjective-bijective)であるから、(1) より $g \circ f$ は[単射](@def-03-03-injective-surjective-bijective)、(2) より $g \circ f$ は[全射](@def-03-03-injective-surjective-bijective)であり、したがって[全単射](@def-03-03-injective-surjective-bijective)である。

**(4)** $g \circ f$ が[単射](@def-03-03-injective-surjective-bijective)であると仮定する。任意の $x_1, x_2 \in X$ に対し $f(x_1) = f(x_2)$ と仮定する。[写像](@def-03-01-map) $g: Y \to Z$ の一価性により同じ元には同じ値が対応するから $g(f(x_1)) = g(f(x_2))$、すなわち @eq-03-03-composition-value より $(g \circ f)(x_1) = (g \circ f)(x_2)$ である。ここで $g \circ f$ の[単射](@def-03-03-injective-surjective-bijective)性を用いると $x_1 = x_2$ を得る。よって $f$ は[単射](@def-03-03-injective-surjective-bijective)である。

**(5)** $g \circ f$ が[全射](@def-03-03-injective-surjective-bijective)であると仮定する。任意の $z \in Z$ をとると、$g \circ f$ の[全射](@def-03-03-injective-surjective-bijective)性よりある $x \in X$ が存在して $(g \circ f)(x) = z$ を満たす。$y = f(x) \in Y$ とおけば、@eq-03-03-composition-value より $g(y) = g(f(x)) = (g \circ f)(x) = z$ である。したがって任意の $z \in Z$ に対し $g(y) = z$ を満たす $y \in Y$ が存在するため、$g$ は[全射](@def-03-03-injective-surjective-bijective)である。

**(6)** $g \circ f$ が[全単射](@def-03-03-injective-surjective-bijective)ならば[単射](@def-03-03-injective-surjective-bijective)かつ[全射](@def-03-03-injective-surjective-bijective)であるから、(4) より $f$ は[単射](@def-03-03-injective-surjective-bijective)であり、(5) より $g$ は[全射](@def-03-03-injective-surjective-bijective)である。
:::

[合成写像の単射・全射の判定定理](@thm-03-03-composition-inj-surj)の (4)〜(6) において「$g$ は[単射](@def-03-03-injective-surjective-bijective)とは限らない」「$f$ は[全射](@def-03-03-injective-surjective-bijective)とは限らない」という注意が不可欠であることを、具体的な反例で確認しよう。

::: {#exm-03-03-composition-counterexample}
## $g \circ f$ が全単射でも $f$ は全射・$g$ は単射とは限らない反例
1. **有限集合による最小反例:** $X = \{1\}$、$Y = \{a, b\}$（$a \neq b$）、$Z = \{u\}$ とし、[写像](@def-03-01-map) $f: X \to Y$ を $f(1) = a$、[写像](@def-03-01-map) $g: Y \to Z$ を $g(a) = g(b) = u$ で定める。このとき[合成写像](@def-03-03-composition) $g \circ f: \{1\} \to \{u\}$ は $(g \circ f)(1) = u$ であり、[単射](@def-03-03-injective-surjective-bijective)かつ[全射](@def-03-03-injective-surjective-bijective)（すなわち[全単射](@def-03-03-injective-surjective-bijective)）である。しかし、
   * $b \in Y$ に対し $f(x) = b$ となる $x \in X$ は存在しないため、**$f$ は[全射](@def-03-03-injective-surjective-bijective)ではない**。
   * $a \neq b$ だが $g(a) = u = g(b)$ であるため、**$g$ は[単射](@def-03-03-injective-surjective-bijective)ではない**。
2. **実数上の反例:** [包含写像](@def-03-01-basic-maps) $\iota: \mathbb{R}_{\ge 0} \to \mathbb{R},\; x \mapsto x$ と2乗写像 $g: \mathbb{R} \to \mathbb{R}_{\ge 0},\; y \mapsto y^2$ を考える。[合成写像](@def-03-03-composition) $g \circ \iota: \mathbb{R}_{\ge 0} \to \mathbb{R}_{\ge 0}$ は $(g \circ \iota)(x) = x^2$ であり、$x \ge 0$ の範囲では[全単射](@def-03-03-injective-surjective-bijective)（各 $z \ge 0$ に対し唯一の非負平方根 $x = \sqrt{z}$ が対応）である。にもかかわらず、$\iota$ は $-1 \notin \operatorname{Im}(\iota)$ ゆえ[全射](@def-03-03-injective-surjective-bijective)でなく、$g$ は $g(-1) = 1 = g(1)$ ゆえ[単射](@def-03-03-injective-surjective-bijective)ではない。
:::

続いて、3.2 節で予告した「[像](@def-03-02-image-and-preimage)・[逆像](@def-03-02-image-and-preimage)・[補集合](@def-02-02-universal-and-complement)の等式による[単射](@def-03-03-injective-surjective-bijective)・[全射](@def-03-03-injective-surjective-bijective)・[全単射](@def-03-03-injective-surjective-bijective)の特徴づけ」を本文の[命題](@def-01-01-proposition)として厳密に証明・回収しよう。これにより、3.2 節の[像と集合演算の関係](@thm-03-02-image-operations)や[像と逆像の往復関係](@prp-03-02-round-trip)における「なぜ一般には一方向の包含しか成り立たないのか」という問いに完全な決着がつく。

::: {#prp-03-03-image-preimage-characterization}
## 像・逆像・補集合による単射・全射・全単射の特徴づけ
任意の[写像](@def-03-01-map) $f: X \to Y$ に対し、以下が成り立つ（ただし (3) の[補集合](@def-02-02-universal-and-complement)はそれぞれ $X, Y$ を[全体集合](@def-02-02-universal-and-complement)としてとる）。

1. **[単射](@def-03-03-injective-surjective-bijective)の特徴づけ:** 次の5条件は互いに[同値](@def-01-01-biconditional)である。
   * **(a)** $f$ は[単射](@def-03-03-injective-surjective-bijective)である。
   * **(b)** 任意の[部分集合](@def-02-01-subset) $A \subseteq X$ に対し、$f^{-1}\bigl(f(A)\bigr) = A$。
   * **(c)** 空でない任意の添字集合 $\Lambda \neq \emptyset$ 上の $X$ の[部分集合](@def-02-01-subset)からなる任意の[添字付き集合族](@def-02-04-set-family) $(A_\lambda)_{\lambda \in \Lambda}$ に対し、
     $$f\!\left(\bigcap_{\lambda \in \Lambda} A_\lambda\right) = \bigcap_{\lambda \in \Lambda} f(A_\lambda)$$
   * **(d)** 任意の[部分集合](@def-02-01-subset) $A_1, A_2 \subseteq X$ に対し、$f(A_1 \cap A_2) = f(A_1) \cap f(A_2)$。
   * **(e)** 任意の[部分集合](@def-02-01-subset) $A_1, A_2 \subseteq X$ に対し、$f(A_1 \setminus A_2) = f(A_1) \setminus f(A_2)$。
2. **[全射](@def-03-03-injective-surjective-bijective)の特徴づけ:** 次の2条件は[同値](@def-01-01-biconditional)である。
   * **(a)** $f$ は[全射](@def-03-03-injective-surjective-bijective)である。
   * **(b)** 任意の[部分集合](@def-02-01-subset) $B \subseteq Y$ に対し、$f\bigl(f^{-1}(B)\bigr) = B$。
3. **[全単射](@def-03-03-injective-surjective-bijective)の特徴づけ（[補集合](@def-02-02-universal-and-complement)との可換性）:** 次の2条件は[同値](@def-01-01-biconditional)である。
   * **(a)** $f$ は[全単射](@def-03-03-injective-surjective-bijective)である。
   * **(b)** 任意の[部分集合](@def-02-01-subset) $A \subseteq X$ に対し、$f(A^c) = f(A)^c$。
:::

::: {.proof}
**(1)** まず **(a) $\Rightarrow$ (b) $\Rightarrow$ (c) $\Rightarrow$ (d) $\Rightarrow$ (a)** の循環を示し、続けて **(a) $\Leftrightarrow$ (e)** を示す。

* **(a) $\Rightarrow$ (b):** $f$ が[単射](@def-03-03-injective-surjective-bijective)であると仮定し、任意の $A \subseteq X$ をとる。[像と逆像の往復関係](@prp-03-02-round-trip)より $A \subseteq f^{-1}(f(A))$ はつねに成り立つ。逆に任意の $x \in f^{-1}(f(A))$ をとると、[逆像の定義](@def-03-02-image-and-preimage)と[逆像の帰属条件](@eq-03-02-preimage-membership)より $x \in X$ かつ $f(x) \in f(A)$ である。[像の帰属条件](@eq-03-02-image-membership)より、ある $a \in A$ が存在して $f(x) = f(a)$ を満たす。$a \in A \subseteq X$ であるから $f$ の[単射](@def-03-03-injective-surjective-bijective)性より $x = a$ であり、したがって $x \in A$ を得る。よって $f^{-1}(f(A)) \subseteq A$ であり、[包含関係の反対称律](@prp-02-01-inclusion-properties)より $f^{-1}(f(A)) = A$ である。
* **(b) $\Rightarrow$ (c):** (b) を仮定し、$\Lambda \neq \emptyset$ および $X$ の部分集合族 $(A_\lambda)_{\lambda \in \Lambda}$ を任意にとる。[共通部分の像の包含](@thm-03-02-image-operations)より $f(\bigcap_{\lambda \in \Lambda} A_\lambda) \subseteq \bigcap_{\lambda \in \Lambda} f(A_\lambda)$ はつねに成り立つ。逆に任意の $y \in \bigcap_{\lambda \in \Lambda} f(A_\lambda)$ をとる。$\Lambda \neq \emptyset$ よりある添字 $\lambda_0 \in \Lambda$ が存在し、[一般の共通部分の定義](@def-02-04-general-union-intersection)より $y \in f(A_{\lambda_0})$ である。[像の帰属条件](@eq-03-02-image-membership)より、ある $x_0 \in A_{\lambda_0}$ が存在して $y = f(x_0)$ を満たす（$A_{\lambda_0} \subseteq X$ より $x_0 \in X$）。このとき任意の $\lambda \in \Lambda$ に対し $f(x_0) = y \in f(A_\lambda)$ であるから、[逆像の帰属条件](@eq-03-02-preimage-membership)と仮定 (b) により
  $$x_0 \in f^{-1}\bigl(f(A_\lambda)\bigr) = A_\lambda$$
  を得る。したがってすべての $\lambda \in \Lambda$ に対して $x_0 \in A_\lambda$ であるから、[一般の共通部分の定義](@def-02-04-general-union-intersection)より $x_0 \in \bigcap_{\lambda \in \Lambda} A_\lambda$ かつ $y = f(x_0)$ となり、[像の帰属条件](@eq-03-02-image-membership)より $y \in f(\bigcap_{\lambda \in \Lambda} A_\lambda)$ を得る。よって[包含関係の反対称律](@prp-02-01-inclusion-properties)より等号が成り立つ。
* **(c) $\Rightarrow$ (d):** (c) において $\Lambda = \{1, 2\} \neq \emptyset$ とおけば直ちに (d) を得る。
* **(d) $\Rightarrow$ (a):** (d) を仮定し、任意の $x_1, x_2 \in X$ が $f(x_1) = f(x_2)$ を満たすと仮定する。$A_1 = \{x_1\}$、$A_2 = \{x_2\}$ に対し (d) と[単元集合の像](@prp-03-02-basic-properties)を適用すると、
  $$f(\{x_1\} \cap \{x_2\}) = f(\{x_1\}) \cap f(\{x_2\}) = \{f(x_1)\} \cap \{f(x_2)\} = \{f(x_1)\} \neq \emptyset$$
  を得る。したがって[像の空集合判定](@prp-03-02-basic-properties)より $\{x_1\} \cap \{x_2\} \neq \emptyset$ であるから、ある元 $z \in \{x_1\} \cap \{x_2\}$ が存在する。すると $z \in \{x_1\}$ かつ $z \in \{x_2\}$ より $x_1 = z = x_2$ である。よって $f$ は[単射](@def-03-03-injective-surjective-bijective)である。
* **(a) $\Rightarrow$ (e):** $f$ が[単射](@def-03-03-injective-surjective-bijective)であると仮定し、任意の $A_1, A_2 \subseteq X$ をとる。[差集合の像の包含](@thm-03-02-image-operations)より $f(A_1) \setminus f(A_2) \subseteq f(A_1 \setminus A_2)$ はつねに成り立つ。逆に任意の $y \in f(A_1 \setminus A_2)$ をとると、[像の帰属条件](@eq-03-02-image-membership)と[差集合の定義](@def-02-02-difference)より、ある $x \in A_1$ が存在して $x \notin A_2$ かつ $y = f(x)$ を満たす。よって $y \in f(A_1)$ である。ここで[背理法](@thm-01-04-inference-laws)のため $y \in f(A_2)$ と仮定すると、ある $a \in A_2$ が存在して $y = f(a)$ であるから $f(x) = f(a)$ となり、[単射](@def-03-03-injective-surjective-bijective)性より $x = a \in A_2$ を得て $x \notin A_2$ に[矛盾](@def-01-02-tautology-contradiction)する。したがって[背理法](@eq-01-04-reductio)により $y \notin f(A_2)$ であり、$y \in f(A_1) \setminus f(A_2)$ を得る。よって[包含関係の反対称律](@prp-02-01-inclusion-properties)より $f(A_1 \setminus A_2) = f(A_1) \setminus f(A_2)$ である。
* **(e) $\Rightarrow$ (a):** (e) を仮定し、任意の $x_1, x_2 \in X$ が $f(x_1) = f(x_2)$ を満たすと仮定する。[背理法](@thm-01-04-inference-laws)のため $x_1 \neq x_2$ と仮定し、$A_1 = \{x_1\}$、$A_2 = \{x_2\}$ とおく。$x_1 \neq x_2$ より $A_1 \setminus A_2 = \{x_1\}$ であるから、[単元集合の像](@prp-03-02-basic-properties)と (e) より
  $$\{f(x_1)\} = f(\{x_1\}) = f(A_1 \setminus A_2) = f(A_1) \setminus f(A_2) = \{f(x_1)\} \setminus \{f(x_2)\} = \{f(x_1)\} \setminus \{f(x_1)\} = \emptyset$$
  となり、$f(x_1) \in \emptyset$ となって[空集合の定義](@def-02-01-empty-set)に[矛盾](@def-01-02-tautology-contradiction)する。よって $x_1 = x_2$ であり、$f$ は[単射](@def-03-03-injective-surjective-bijective)である。

**(2)**
* **(a) $\Rightarrow$ (b):** $f$ が[全射](@def-03-03-injective-surjective-bijective)であると仮定すると、[全射の特徴づけ](@prp-03-03-fiber-characterization)より $\operatorname{Im}(f) = Y$ である。したがって任意の $B \subseteq Y$ に対し、[像と逆像の往復関係](@prp-03-02-round-trip)および[集合演算の同一律](@thm-02-02-basic-laws)（$B \cap Y = B$）により、
  $$f\bigl(f^{-1}(B)\bigr) = B \cap \operatorname{Im}(f) = B \cap Y = B$$
  を得る。
* **(b) $\Rightarrow$ (a):** (b) を $B = Y$ に適用し、[像と逆像の境界値](@prp-03-02-basic-properties)（$f^{-1}(Y) = X$、$f(X) = \operatorname{Im}(f)$）を用いると、
  $$\operatorname{Im}(f) = f(X) = f\bigl(f^{-1}(Y)\bigr) = Y$$
  を得る。よって[全射の特徴づけ](@prp-03-03-fiber-characterization)より $f$ は[全射](@def-03-03-injective-surjective-bijective)である。

**(3)**
* **(a) $\Rightarrow$ (b):** $f$ が[全単射](@def-03-03-injective-surjective-bijective)であると仮定し、任意の $A \subseteq X$ をとる。[全射](@def-03-03-injective-surjective-bijective)性より $f(X) = \operatorname{Im}(f) = Y$ であり、[単射](@def-03-03-injective-surjective-bijective)性より (1) の (e) を $A_1 = X, A_2 = A$ に適用できるから、[補集合の定義](@def-02-02-universal-and-complement)より
  $$f(A^c) = f(X \setminus A) = f(X) \setminus f(A) = Y \setminus f(A) = f(A)^c$$
  を得る。
* **(b) $\Rightarrow$ (a):** 任意の $A \subseteq X$ に対し $f(A^c) = f(A)^c$ と仮定する。
  * **[全射](@def-03-03-injective-surjective-bijective)性:** $A = \emptyset$ に仮定を適用し、[像の境界値](@prp-03-02-basic-properties)および[補元律](@thm-02-02-basic-laws)（[全体集合](@def-02-02-universal-and-complement) $X$ で $\emptyset^c = X$、[全体集合](@def-02-02-universal-and-complement) $Y$ で $\emptyset^c = Y$）を用いると、
    $$\operatorname{Im}(f) = f(X) = f(\emptyset^c) = f(\emptyset)^c = \emptyset^c = Y$$
    を得る。よって[全射の特徴づけ](@prp-03-03-fiber-characterization)より $f$ は[全射](@def-03-03-injective-surjective-bijective)である。
  * **[単射](@def-03-03-injective-surjective-bijective)性:** 任意の $x_1, x_2 \in X$ が $f(x_1) = f(x_2)$ を満たすと仮定し、[背理法](@thm-01-04-inference-laws)のため $x_1 \neq x_2$ と仮定する。$A = \{x_1\}$ とおくと $x_2 \in X \setminus \{x_1\} = A^c$ であるから、仮定と[単元集合の像](@prp-03-02-basic-properties)により
    $$f(x_2) \in f(A^c) = f(\{x_1\})^c = Y \setminus \{f(x_1)\}$$
    となり $f(x_2) \neq f(x_1)$ を得て[矛盾](@def-01-02-tautology-contradiction)する。よって $x_1 = x_2$ であり、$f$ は[単射](@def-03-03-injective-surjective-bijective)である。

  以上より $f$ は[全単射](@def-03-03-injective-surjective-bijective)である。
:::

---

### 左逆写像・右逆写像と逆写像

[写像](@def-03-01-map) $f: X \to Y$ に対して、その働きを打ち消して[恒等写像](@def-03-01-basic-maps)に戻す逆向きの[写像](@def-03-01-map) $Y \to X$ を考えよう。合成の左右どちらから掛けるかに応じて、まず**左逆写像**・**右逆写像**・**逆写像**を定義する。

::: {#def-03-03-inverses}
## 左逆写像・右逆写像・逆写像
[写像](@def-03-01-map) $f: X \to Y$ に対し、以下を定義する。

1. **左逆写像（left inverse / 引き込み retraction）:** [写像](@def-03-01-map) $g: Y \to X$ が
   $$g \circ f = \mathrm{id}_X$$
   を満たすとき、$g$ を $f$ の**左逆写像**という。
2. **右逆写像（right inverse / 切断 section）:** [写像](@def-03-01-map) $h: Y \to X$ が
   $$f \circ h = \mathrm{id}_Y$$
   を満たすとき、$h$ を $f$ の**右逆写像**という。
3. **逆写像（inverse map）:** [写像](@def-03-01-map) $g: Y \to X$ が $f$ の左逆写像かつ右逆写像であるとき、すなわち
   $$g \circ f = \mathrm{id}_X \qquad \text{かつ} \qquad f \circ g = \mathrm{id}_Y$$ {#eq-03-03-inverse-condition}
   をともに満たすとき、$g$ を $f$ の**逆写像**という。また、逆写像をもつ[写像](@def-03-01-map) $f$ を**可逆（invertible）**であるという。
:::

[左逆写像](@def-03-03-inverses)は[単射](@def-03-03-injective-surjective-bijective)性と、[右逆写像](@def-03-03-inverses)は[全射](@def-03-03-injective-surjective-bijective)性と密接に結びついており、さらに[左逆写像](@def-03-03-inverses)と[右逆写像](@def-03-03-inverses)がともに存在するときは必ず両者が一致する。

::: {#prp-03-03-one-sided-inverses}
## 片側逆写像と単射・全射、左右逆写像の一致
任意の[写像](@def-03-01-map) $f: X \to Y$ に対し、以下が成り立つ。

1. **[左逆写像](@def-03-03-inverses)と[単射](@def-03-03-injective-surjective-bijective)性:**
   * $f$ が[左逆写像](@def-03-03-inverses)をもてば、$f$ は[単射](@def-03-03-injective-surjective-bijective)である。
   * 逆に、**$X \neq \emptyset$** かつ $f$ が[単射](@def-03-03-injective-surjective-bijective)ならば、$f$ は[左逆写像](@def-03-03-inverses)をもつ。
2. **[右逆写像](@def-03-03-inverses)と[全射](@def-03-03-injective-surjective-bijective)性:** $f$ が[右逆写像](@def-03-03-inverses)をもてば、$f$ は[全射](@def-03-03-injective-surjective-bijective)である。
3. **左右[逆写像](@def-03-03-inverses)の一致と一意性:** $f$ が[左逆写像](@def-03-03-inverses) $g: Y \to X$ と[右逆写像](@def-03-03-inverses) $h: Y \to X$ をともにもつならば、$g = h$ が成り立ち、$g$ は $f$ の唯一の[逆写像](@def-03-03-inverses)である。
:::

::: {.proof}
**(1)**
* **（[左逆写像](@def-03-03-inverses)の存在 $\Rightarrow$ [単射](@def-03-03-injective-surjective-bijective)）:** $g: Y \to X$ が $g \circ f = \mathrm{id}_X$ を満たすと仮定する。任意の $x_1, x_2 \in X$ に対し $\mathrm{id}_X(x_1) = \mathrm{id}_X(x_2) \Rightarrow x_1 = x_2$ より $\mathrm{id}_X$ は[単射](@def-03-03-injective-surjective-bijective)であるから、[合成写像の単射判定](@thm-03-03-composition-inj-surj)により $f$ は[単射](@def-03-03-injective-surjective-bijective)である。
* **（$X \neq \emptyset$ かつ[単射](@def-03-03-injective-surjective-bijective) $\Rightarrow$ [左逆写像](@def-03-03-inverses)の存在）:** $X \neq \emptyset$ かつ $f$ が[単射](@def-03-03-injective-surjective-bijective)であると仮定する。$X \neq \emptyset$ より、[空集合の定義](@def-02-01-empty-set)から元 $x_0 \in X$ を1つ固定する。$B_1 = \operatorname{Im}(f)$、$B_2 = Y \setminus \operatorname{Im}(f)$ とおくと、[全体集合](@def-02-02-universal-and-complement) $Y$ における[補元律](@thm-02-02-basic-laws)より $Y = B_1 \cup B_2$ かつ $B_1 \cap B_2 = \emptyset$ である。
  まず、[部分集合](@def-02-01-subset) $G_1 = \{(y, x) \in B_1 \times X \mid (x, y) \in G_f\} \subseteq B_1 \times X$ に対し、[対応](@def-03-01-correspondence) $g_1 = (B_1, X, G_1)$ が $B_1$ から $X$ への[写像](@def-03-01-map)であることを確かめる。
  * **存在性:** 任意の $y \in B_1 = \operatorname{Im}(f)$ に対し、[値域の定義](@eq-03-01-image)よりある $x \in X$ が存在して $y = f(x)$ すなわち $(x, y) \in G_f$（[グラフと値の対応](@eq-03-01-graph-value)）を満たす。よって $(y, x) \in G_1$ である。
  * **一意性:** 任意の $y \in B_1$ と $x_1, x_2 \in X$ が $(y, x_1) \in G_1$ かつ $(y, x_2) \in G_1$ を満たすとすると、$(x_1, y) \in G_f$ かつ $(x_2, y) \in G_f$ であるから[グラフと値の対応](@eq-03-01-graph-value)より $f(x_1) = y = f(x_2)$ であり、$f$ の[単射](@def-03-03-injective-surjective-bijective)性により $x_1 = x_2$ を得る。
  したがって $g_1: B_1 \to X$ は[写像](@def-03-01-map)であり、任意の $x \in X$ に対し $f(x) \in B_1$ かつ $(f(x), x) \in G_1$ であるから[グラフと値の対応](@eq-03-01-graph-value)より $g_1(f(x)) = x$ である。
  次に、$B_2$ 上の[定値写像](@def-03-01-basic-maps) $g_2 = c_{x_0}: B_2 \to X$ をとる。$Y = B_1 \cup B_2$ かつ $B_1 \cap B_2 = \emptyset$ であるから、[写像の貼り合わせ](@prp-03-01-gluing-maps)により、$g|_{B_1} = g_1$ かつ $g|_{B_2} = g_2$ を満たす[写像](@def-03-01-map) $g: Y \to X$ がただ一つ存在する。
  このとき $g \circ f$ と $\mathrm{id}_X$ はともに[定義域](@def-03-01-map)・[終域](@def-03-01-map)が $X$ であり、任意の $x \in X$ に対し $f(x) \in \operatorname{Im}(f) = B_1$ であるから、@eq-03-03-composition-value および[制限の基本性質](@prp-03-01-restriction-properties)より
  $$(g \circ f)(x) = g\bigl(f(x)\bigr) = (g|_{B_1})\bigl(f(x)\bigr) = g_1\bigl(f(x)\bigr) = x = \mathrm{id}_X(x)$$
  を得る。よって[写像の相等条件](@prp-03-01-map-equality)により $g \circ f = \mathrm{id}_X$ であり、$g$ は $f$ の[左逆写像](@def-03-03-inverses)である。

**(2)** $h: Y \to X$ が $f \circ h = \mathrm{id}_Y$ を満たすと仮定する。任意の $y \in Y$ に対し $x = y \in Y$ が $\mathrm{id}_Y(x) = y$ を満たすため $\mathrm{id}_Y$ は[全射](@def-03-03-injective-surjective-bijective)であるから、[合成写像の全射判定](@thm-03-03-composition-inj-surj)により $f$ は[全射](@def-03-03-injective-surjective-bijective)である。

**(3)** $g: Y \to X$ が[左逆写像](@def-03-03-inverses)（$g \circ f = \mathrm{id}_X$）、$h: Y \to X$ が[右逆写像](@def-03-03-inverses)（$f \circ h = \mathrm{id}_Y$）であると仮定する。[合成写像の結合法則と単位律](@prp-03-03-composition-basic)を順に適用すると、
$$g = g \circ \mathrm{id}_Y = g \circ (f \circ h) = (g \circ f) \circ h = \mathrm{id}_X \circ h = h$$
を得る。したがって $g = h$ であり、$g \circ f = \mathrm{id}_X$ かつ $f \circ g = f \circ h = \mathrm{id}_Y$ となるから $g$ は $f$ の[逆写像](@def-03-03-inverses)である。さらに $f$ の任意の[逆写像](@def-03-03-inverses) $k: Y \to X$ は特に[右逆写像](@def-03-03-inverses)（$f \circ k = \mathrm{id}_Y$）でもあるから、上の等式で $h$ を $k$ に置き換えることで $g = k$ を得る。よって $f$ の[逆写像](@def-03-03-inverses)は $g$ ただ一つである。
:::

::: {.callout-note}
## 2つの重要な補足：$X = \emptyset$ の例外と「全射の右逆写像」における選択公理
1. **[片側逆写像の命題](@prp-03-03-one-sided-inverses)の (1) で $X \neq \emptyset$ を仮定した理由:** $X = \emptyset$ かつ $Y \neq \emptyset$ のとき、[空写像](@prp-03-01-boundary-maps) $f_0: \emptyset \to Y$ は @exm-03-03-inj-surj-bij-examples の (5) で確認した通り**[単射](@def-03-03-injective-surjective-bijective)**である。しかし[非空集合から空集合への写像の非存在](@prp-03-01-boundary-maps)より $\emptyset^Y = \emptyset$ であるため、そもそも $Y$ から $\emptyset$ への[写像](@def-03-01-map)が1つも存在せず、$f_0$ は[左逆写像](@def-03-03-inverses)をもたない（$X = \emptyset$ かつ $Y = \emptyset$ のときは $f_0 = \mathrm{id}_\emptyset$ が自分自身を[逆写像](@def-03-03-inverses)にもつ）。
2. **[片側逆写像の命題](@prp-03-03-one-sided-inverses)の (2) の逆と選択公理（第6章への予告）:** [単射](@def-03-03-injective-surjective-bijective)（$X \neq \emptyset$）に対する[左逆写像](@def-03-03-inverses)の構成では、$Y \setminus \operatorname{Im}(f)$ の元をすべて1つの固定元 $x_0 \in X$ へ送るだけで済み、無限回の選択を必要としなかった。これに対し、一般の[全射](@def-03-03-injective-surjective-bijective) $f: X \to Y$ に対して[右逆写像](@def-03-03-inverses) $h: Y \to X$（$f(h(y)) = y$）を構成しようとすると、**すべての $y \in Y$ の空でない[ファイバー](@def-03-02-image-and-preimage) $f^{-1}(\{y\})$ から同時に1つずつ元 $h(y)$ を選び出す操作**が必要になる。具体的な公式が書ける[写像](@def-03-01-map)（たとえば $f: \mathbb{R} \to \mathbb{R}_{\ge 0},\; x \mapsto x^2$ に対する $h(y) = \sqrt{y}$）では[右逆写像](@def-03-03-inverses)を直接構成できるが、「**任意の**[全射](@def-03-03-injective-surjective-bijective)が[右逆写像](@def-03-03-inverses)をもつ」という一般的[命題](@def-01-01-proposition)は、選択公理を含まないツェルメロ＝フレンケル集合論（**ZF**）のもとで**選択公理**と[同値](@def-01-01-biconditional)である。この[同値](@def-01-01-biconditional)性については第6章 6.1 節で厳密に証明する（なお、ZF に選択公理を加えた公理系が第2章で言及した ZFC である。ZF が無矛盾であるという仮定のもとでは選択公理は ZF から独立であり、ZF のみからは証明も反証もできないことが知られているが、この独立性の証明は公理的集合論の専門領域に属するため本書の対象外とする）。
:::

一方、**両側逆写像（[逆写像](@def-03-03-inverses)）**については選択公理を一切使わずに、$X = \emptyset$ の場合も含めて例外なく「[可逆](@def-03-03-inverses) $\Leftrightarrow$ [全単射](@def-03-03-injective-surjective-bijective)」かつ一意であることが証明できる。これが[写像](@def-03-01-map)の理論における基本定理である。

::: {#thm-03-03-inverse-existence-uniqueness}
## 逆写像の存在と一意性
任意の[写像](@def-03-01-map) $f: X \to Y$ に対し、次の2条件は[同値](@def-01-01-biconditional)である。

1. $f$ は[全単射](@def-03-03-injective-surjective-bijective)である。
2. $f$ は[逆写像](@def-03-03-inverses)をもつ（$f$ は[可逆](@def-03-03-inverses)である）。

さらに、$f$ が[逆写像](@def-03-03-inverses)をもつとき、それは**ただ一つ**に定まる。この唯一の[逆写像](@def-03-03-inverses)を **$f^{-1}: Y \to X$** と表記する。このとき $f^{-1}$ の[グラフ](@def-03-01-correspondence)は
$$G_{f^{-1}} = \bigl\{(y, x) \in Y \times X \;\big|\; (x, y) \in G_f\bigr\}$$ {#eq-03-03-inverse-graph}
で与えられ、任意の $x \in X$ および任意の $y \in Y$ に対し、次の[同値](@def-01-01-biconditional)が成り立つ。
$$y = f(x) \;\Leftrightarrow\; x = f^{-1}(y)$$ {#eq-03-03-inverse-equivalence}
:::

::: {.proof}
まず (1) と (2) の[同値](@def-01-01-biconditional)性を示す。

* **(2) $\Rightarrow$ (1):** $f$ が[逆写像](@def-03-03-inverses) $g: Y \to X$ をもつと仮定する。$g$ は $f$ の[左逆写像](@def-03-03-inverses)かつ[右逆写像](@def-03-03-inverses)であるから、[片側逆写像の性質](@prp-03-03-one-sided-inverses)より $f$ は[単射](@def-03-03-injective-surjective-bijective)かつ[全射](@def-03-03-injective-surjective-bijective)、すなわち[全単射](@def-03-03-injective-surjective-bijective)である。
* **(1) $\Rightarrow$ (2):** $f$ が[全単射](@def-03-03-injective-surjective-bijective)であると仮定する。$Y \times X$ の[部分集合](@def-02-01-subset)
  $$G' = \bigl\{(y, x) \in Y \times X \;\big|\; (x, y) \in G_f\bigr\}$$
  をとり、[対応](@def-03-01-correspondence) $g = (Y, X, G')$ を考える（$X = \emptyset$ のときは[全射](@def-03-03-injective-surjective-bijective)性より $Y = \emptyset$ かつ $G' = \emptyset$ となり、以下の議論はそのまま成り立つ）。
  任意の $y \in Y$ と $x \in X$ に対し、$G'$ の定義および[グラフと値の対応](@eq-03-01-graph-value)より
  $$(y, x) \in G' \;\Leftrightarrow\; (x, y) \in G_f \;\Leftrightarrow\; y = f(x)$$
  が成り立つ。一方、$f$ が[全単射](@def-03-03-injective-surjective-bijective)であることから[全単射の特徴づけ](@prp-03-03-fiber-characterization)（@eq-03-03-bijective）により $\forall y \in Y,\; \exists! x \in X,\; f(x) = y$ が成り立つため、
  $$\forall y \in Y,\; \exists! x \in X,\; (y, x) \in G'$$
  を得る。よって $g = (Y, X, G')$ は $Y$ から $X$ への[写像](@def-03-01-map)であり、さらに[グラフと値の対応](@eq-03-01-graph-value)を $g$ に適用すれば、任意の $x \in X,\; y \in Y$ に対し
  $$y = f(x) \;\Leftrightarrow\; (y, x) \in G' \;\Leftrightarrow\; x = g(y)$$
  が成り立つ。これを用いて $g \circ f = \mathrm{id}_X$ および $f \circ g = \mathrm{id}_Y$ を確認する。
  * 任意の $x \in X$ をとる。$y = f(x) \in Y$ とおくと上の[同値](@def-01-01-biconditional)より $x = g(y) = g(f(x)) = (g \circ f)(x)$ である。$g \circ f$ と $\mathrm{id}_X$ はともに[定義域](@def-03-01-map)・[終域](@def-03-01-map)が $X$ であるから、[写像の相等条件](@prp-03-01-map-equality)により $g \circ f = \mathrm{id}_X$ を得る。
  * 任意の $y \in Y$ をとる。$x = g(y) \in X$ とおくと上の[同値](@def-01-01-biconditional)より $y = f(x) = f(g(y)) = (f \circ g)(y)$ である。$f \circ g$ と $\mathrm{id}_Y$ はともに[定義域](@def-03-01-map)・[終域](@def-03-01-map)が $Y$ であるから、[写像の相等条件](@prp-03-01-map-equality)により $f \circ g = \mathrm{id}_Y$ を得る。
  以上より $g$ は $f$ の[逆写像](@def-03-03-inverses)である。

**【一意性とグラフ・同値式】** $f$ が[逆写像](@def-03-03-inverses)をもつならば、(2) $\Rightarrow$ (1) より $f$ は[全単射](@def-03-03-injective-surjective-bijective)であり、上で構成した[写像](@def-03-01-map) $g = (Y, X, G')$ が $f$ の[逆写像](@def-03-03-inverses)である。さらに $g$ は[左逆写像](@def-03-03-inverses)かつ[右逆写像](@def-03-03-inverses)であるから、[左右逆写像の一致と一意性](@prp-03-03-one-sided-inverses)により $f$ の[逆写像](@def-03-03-inverses)は $g$ ただ一つに限られる。したがって $f^{-1} = g$ であり、[グラフ](@def-03-01-correspondence) @eq-03-03-inverse-graph および[同値](@def-01-01-biconditional) @eq-03-03-inverse-equivalence が成り立つ。
:::

最後に、[逆写像](@def-03-03-inverses)の基本性質と、3.2 節で導入した[逆像](@def-03-02-image-and-preimage)記法 $f^{-1}(B)$ との完全な整合性を[命題](@def-01-01-proposition)として証明しておこう。

::: {#prp-03-03-inverse-properties}
## 逆写像の基本性質と逆像記法との整合性
以下が成り立つ。

1. **[恒等写像](@def-03-01-basic-maps)の[逆写像](@def-03-03-inverses):** 任意の[集合](@def-02-01-set-and-membership) $X$ に対し、$\mathrm{id}_X$ は[全単射](@def-03-03-injective-surjective-bijective)であり、$(\mathrm{id}_X)^{-1} = \mathrm{id}_X$。
2. **[逆写像](@def-03-03-inverses)の[逆写像](@def-03-03-inverses):** [写像](@def-03-01-map) $f: X \to Y$ が[全単射](@def-03-03-injective-surjective-bijective)ならば、$f^{-1}: Y \to X$ も[全単射](@def-03-03-injective-surjective-bijective)であり、
   $$(f^{-1})^{-1} = f$$
   が成り立つ。
3. **[合成写像](@def-03-03-composition)の[逆写像](@def-03-03-inverses):** [写像](@def-03-01-map) $f: X \to Y$ および $g: Y \to Z$ がともに[全単射](@def-03-03-injective-surjective-bijective)ならば、$g \circ f: X \to Z$ も[全単射](@def-03-03-injective-surjective-bijective)であり、
   $$(g \circ f)^{-1} = f^{-1} \circ g^{-1}$$ {#eq-03-03-composition-inverse}
   が成り立つ。
4. **[逆像](@def-03-02-image-and-preimage)記法との整合性:** [写像](@def-03-01-map) $f: X \to Y$ が[全単射](@def-03-03-injective-surjective-bijective)のとき、任意の[部分集合](@def-02-01-subset) $B \subseteq Y$ に対し、**[逆写像](@def-03-03-inverses) $f^{-1}: Y \to X$ による $B$ の[像](@def-03-02-image-and-preimage)**は、3.2 節（[逆像の定義](@def-03-02-image-and-preimage)）で定義した **$f$ による $B$ の[逆像](@def-03-02-image-and-preimage) $f^{-1}(B)$** と完全に一致する。特に任意の $y \in Y$ に対し、$y$ 上の[ファイバー](@def-03-02-image-and-preimage)は $f^{-1}(\{y\}) = \{f^{-1}(y)\}$ である。
:::

::: {.proof}
**(1)** [合成写像の単位律](@prp-03-03-composition-basic)より $\mathrm{id}_X \circ \mathrm{id}_X = \mathrm{id}_X$ であるから、$\mathrm{id}_X$ は自分自身を[逆写像](@def-03-03-inverses)にもつ。したがって[逆写像の存在と一意性](@thm-03-03-inverse-existence-uniqueness)により、$\mathrm{id}_X$ は[全単射](@def-03-03-injective-surjective-bijective)かつ $(\mathrm{id}_X)^{-1} = \mathrm{id}_X$ である。

**(2)** $f: X \to Y$ が[全単射](@def-03-03-injective-surjective-bijective)であるから、[逆写像](@def-03-03-inverses) $f^{-1}: Y \to X$ が存在して $f^{-1} \circ f = \mathrm{id}_X$ かつ $f \circ f^{-1} = \mathrm{id}_Y$ を満たす。これを[写像](@def-03-01-map) $f^{-1}: Y \to X$ の立場から見れば、$f: X \to Y$ は $f^{-1}$ に対する条件 @eq-03-03-inverse-condition を満たす[逆写像](@def-03-03-inverses)である。よって[逆写像の存在と一意性](@thm-03-03-inverse-existence-uniqueness)により $f^{-1}$ は[全単射](@def-03-03-injective-surjective-bijective)であり、かつ $(f^{-1})^{-1} = f$ を得る。

**(3)** $f: X \to Y$、$g: Y \to Z$ がともに[全単射](@def-03-03-injective-surjective-bijective)であるから、[逆写像](@def-03-03-inverses) $f^{-1}: Y \to X$ および $g^{-1}: Z \to Y$ が存在する。[合成写像](@def-03-03-composition) $h = f^{-1} \circ g^{-1}: Z \to X$ を考える。[合成写像の結合法則と単位律](@prp-03-03-composition-basic)を用いると、
$$\begin{aligned}
h \circ (g \circ f)
&= (f^{-1} \circ g^{-1}) \circ (g \circ f)
= f^{-1} \circ \bigl((g^{-1} \circ g) \circ f\bigr)
= f^{-1} \circ (\mathrm{id}_Y \circ f)
= f^{-1} \circ f = \mathrm{id}_X, \\
(g \circ f) \circ h
&= (g \circ f) \circ (f^{-1} \circ g^{-1})
= g \circ \bigl((f \circ f^{-1}) \circ g^{-1}\bigr)
= g \circ (\mathrm{id}_Y \circ g^{-1})
= g \circ g^{-1} = \mathrm{id}_Z
\end{aligned}$$
が成り立つ。したがって $h = f^{-1} \circ g^{-1}$ は $g \circ f$ の[逆写像](@def-03-03-inverses)である。よって[逆写像の存在と一意性](@thm-03-03-inverse-existence-uniqueness)により $g \circ f$ は[全単射](@def-03-03-injective-surjective-bijective)であり、かつ $(g \circ f)^{-1} = f^{-1} \circ g^{-1}$ を得る。

**(4)** 記法の混同を避けるため、[逆写像](@def-03-03-inverses) $f^{-1}: Y \to X$ を一時的に $g$ と書く。任意の[部分集合](@def-02-01-subset) $B \subseteq Y$ に対し、$g$ による $B$ の[像](@def-03-02-image-and-preimage) $g(B)$ と、$f$ による $B$ の[逆像](@def-03-02-image-and-preimage) $f^{-1}(B)$ が[集合](@def-02-01-set-and-membership)として等しいことを示す。
定義より $g(B) \subseteq X$ かつ $f^{-1}(B) \subseteq X$ であるから、$x \notin X$ のときは両辺のいずれにも属さない。そこで任意の $x \in X$ をとる。[像の帰属条件](@eq-03-02-image-membership)、@eq-03-03-inverse-equivalence（任意の $y \in Y$ に対し $x = g(y) \Leftrightarrow y = f(x)$）、および[逆像の帰属条件](@eq-03-02-preimage-membership)により、
$$x \in g(B) \;\Leftrightarrow\; \exists y \in B,\; x = g(y) \;\Leftrightarrow\; \exists y \in B,\; y = f(x) \;\Leftrightarrow\; f(x) \in B \;\Leftrightarrow\; x \in f^{-1}(B)$$
が成り立つ（第3[同値](@def-01-01-biconditional)について：$y \in B$ かつ $y = f(x)$ ならば $f(x) \in B$ であり、逆に $f(x) \in B$ ならば $y = f(x) \in B$ を選べばよい）。したがって[外延性の原理](@def-02-01-set-equality)により $g(B) = f^{-1}(B)$ である。特に任意の $y \in Y$ に対し $B = \{y\}$ とおけば、[単元集合の像](@prp-03-02-basic-properties)より $f^{-1}(\{y\}) = g(\{y\}) = \{g(y)\} = \{f^{-1}(y)\}$ を得る。
:::

[合成写像の逆写像](@prp-03-03-inverse-properties)における $(g \circ f)^{-1} = f^{-1} \circ g^{-1}$ は、「靴下（$f$）を履いてから靴（$g$）を履いた状態を元に戻すには、まず靴（$g^{-1}$）を脱いでから靴下（$f^{-1}$）を脱ぐ必要がある」という直感から、しばしば**靴下と靴の法則**と呼ばれる。また (4) により、[全単射](@def-03-03-injective-surjective-bijective) $f$ に対して記号 $f^{-1}(B)$ を「$f$ による $B$ の[逆像](@def-03-02-image-and-preimage)」と読んでも「[逆写像](@def-03-03-inverses) $f^{-1}$ による $B$ の[像](@def-03-02-image-and-preimage)」と読んでも同一の[集合](@def-02-01-set-and-membership)を指すことが保証された。

[全単射](@def-03-03-injective-surjective-bijective)では矢印を反転しても[写像](@def-03-01-map)の条件が保たれることと、非単射・非全射では矢印を反転すると[写像](@def-03-01-map)の条件が破綻する理由を @fig-03-03-inverse-map に示す。

![全単射の逆写像と、非単射・非全射で逆写像が存在しない理由](../../assets/figures/fig-03-03-inverse-map.svg){#fig-03-03-inverse-map}

<!-- FIGURE_SPEC
id: fig-03-03-inverse-map
output: assets/figures/fig-03-03-inverse-map.svg
type: svg
size: 960x440
description: |
  左右2パネル構成で、逆写像の存在条件が全単射と一致する仕組みを「矢印の反転」として視覚化する。
  左パネル「(a) 全単射 f と逆写像 f^{-1}（矢印の反転が写像をなす）」:
    左の楕円 X = {1, 2, 3} と右の楕円 Y = {a, b, c} の間に、青色実線の右向き矢印 f（1→a, 2→c, 3→b）と、それらと対になる緑色破線の左向き矢印 f^{-1}（a→1, c→2, b→3）を描く。
    下に「f^{-1} ◦ f = id_X, f ◦ f^{-1} = id_Y」「y = f(x) ⇔ x = f^{-1}(y)」と明記する。
  右パネル「(b) 反転が写像にならない2つの理由」:
    上下2段に分け、
    上段「非単射の反転 → 一価性の破れ」: X = {1, 2} から Y = {a} へ 1→a, 2→a（淡灰矢印）を反転すると、a から 1 と 2 へ2本の赤矢印が出てしまい写像にならない様子を示す。
    下段「非全射の反転 → 全域性の破れ」: X = {1} から Y = {a, b} へ 1→a を反転すると、b から出る矢印が0本（赤×印）になり写像にならない様子を示す。
labels:
  - "(a) 全単射 f と逆写像 f^{-1}"
  - "(b) 矢印の反転が写像にならない理由"
  - "X"
  - "Y"
  - "f"
  - "f^{-1}"
  - "非単射の反転 → 一価性違反"
  - "非全射の反転 → 全域性違反"
  - "y = f(x) ⇔ x = f^{-1}(y)"
style_notes: "白背景、クリーンな学術図表スタイル。左パネルは青（f）と緑（f^{-1}）の対比で往復の対称性を明瞭に表現し、右パネルは違反箇所（分岐・行き先なし）を赤で強調する。"
-->

最後に、[逆写像](@def-03-03-inverses)の具体例と、[全単射](@def-03-03-injective-surjective-bijective)でない[写像](@def-03-01-map)における片側逆写像の非一意性を例で確認しよう。

::: {#exm-03-03-inverse-and-one-sided-examples}
## 逆写像および片側逆写像の具体例
1. **1次関数と指数・対数関数の[逆写像](@def-03-03-inverses):**
   * $f: \mathbb{R} \to \mathbb{R},\; x \mapsto 2x + 1$ に対し、$g: \mathbb{R} \to \mathbb{R},\; y \mapsto \frac{y - 1}{2}$ をとると、任意の $x, y \in \mathbb{R}$ で $(g \circ f)(x) = \frac{(2x + 1) - 1}{2} = x$ かつ $(f \circ g)(y) = 2 \cdot \frac{y - 1}{2} + 1 = y$ が成り立つ。よって[逆写像の存在と一意性](@thm-03-03-inverse-existence-uniqueness)より $f$ は[全単射](@def-03-03-injective-surjective-bijective)であり、[逆写像](@def-03-03-inverses)は $f^{-1}(y) = \frac{y - 1}{2}$ である（この例のように、左逆・右逆の両方を満たす $g$ を直接見つけて示すことは、[全単射](@def-03-03-injective-surjective-bijective)性と[逆写像](@def-03-03-inverses)を同時に証明する極めて実用的な手法である）。
   * 同様に、$\exp: \mathbb{R} \to (0, \infty),\; x \mapsto e^x$ と $\log: (0, \infty) \to \mathbb{R},\; y \mapsto \log y$ は $\log(e^x) = x$ かつ $e^{\log y} = y$ を満たすため互いに[逆写像](@def-03-03-inverses)である。
2. **[左逆写像](@def-03-03-inverses)が無限に存在し、[右逆写像](@def-03-03-inverses)は存在しない例:**
   [写像](@def-03-01-map) $f: \mathbb{N} \to \mathbb{N},\; n \mapsto n + 1$ は[単射](@def-03-03-injective-surjective-bijective)だが $1 \notin \operatorname{Im}(f)$ より[全射](@def-03-03-injective-surjective-bijective)ではない。したがって[右逆写像と全射性の関係](@prp-03-03-one-sided-inverses)の[対偶](@thm-01-02-contrapositive)により、$f$ には[右逆写像](@def-03-03-inverses)が存在しない。一方、任意の固定された $k \in \mathbb{N}$ に対し、[写像](@def-03-01-map) $g_k: \mathbb{N} \to \mathbb{N}$ を
   $$g_k(m) = \begin{cases} k & (m = 1 \text{ のとき}) \\ m - 1 & (m \ge 2 \text{ のとき}) \end{cases}$$
   と定めると（[写像の貼り合わせ](@prp-03-01-gluing-maps)による正当な[写像](@def-03-01-map)）、任意の $n \in \mathbb{N}$ で $n + 1 \ge 2$ であるから $(g_k \circ f)(n) = g_k(n + 1) = (n + 1) - 1 = n$ となり、すべての $g_k$ が $f$ の[左逆写像](@def-03-03-inverses)になる（$k_1 \neq k_2$ のとき $g_{k_1}(1) \neq g_{k_2}(1)$ ゆえ相異なる[左逆写像](@def-03-03-inverses)が無数に存在する）。
3. **[右逆写像](@def-03-03-inverses)が複数存在し、[左逆写像](@def-03-03-inverses)は存在しない例:**
   [写像](@def-03-01-map) $f: \mathbb{Z} \to \mathbb{N}_0,\; n \mapsto |n|$ は[全射](@def-03-03-injective-surjective-bijective)だが $f(-1) = 1 = f(1)$ より[単射](@def-03-03-injective-surjective-bijective)ではない。したがって[左逆写像と単射性の関係](@prp-03-03-one-sided-inverses)の[対偶](@thm-01-02-contrapositive)により、$f$ には[左逆写像](@def-03-03-inverses)が存在しない。一方、2つの[写像](@def-03-01-map) $h_+, h_-: \mathbb{N}_0 \to \mathbb{Z}$ をそれぞれ $h_+(k) = k$ および $h_-(k) = -k$ と定めると、任意の $k \in \mathbb{N}_0$ に対し $(f \circ h_+)(k) = |k| = k$ かつ $(f \circ h_-)(k) = |-k| = k$ であるから、$h_+$ と $h_-$ はともに $f$ の[右逆写像](@def-03-03-inverses)であり、$h_+(1) = 1 \neq -1 = h_-(1)$ より相異なる。このように、片側逆写像は一般には一意ではない。
:::

---

### 演習問題

1. 次の各[写像](@def-03-01-map)について、[単射](@def-03-03-injective-surjective-bijective)・[全射](@def-03-03-injective-surjective-bijective)・[全単射](@def-03-03-injective-surjective-bijective)であるかを判定し、[全単射](@def-03-03-injective-surjective-bijective)であるものについては[逆写像](@def-03-03-inverses)を求めよ。また、(1) と (2) の[合成写像](@def-03-03-composition) $g \circ f$ および $f \circ g$（定義できるもの）を求めよ。
   1. $f: \mathbb{R} \to \mathbb{R},\; x \mapsto 3x - 2$
   2. $g: \mathbb{R} \to \mathbb{R},\; x \mapsto x^3$
   3. $h_1: \mathbb{Z} \to \mathbb{Z},\; n \mapsto 2n + 1$
   4. $h_2: \mathbb{R} \setminus \{1\} \to \mathbb{R} \setminus \{2\},\; x \mapsto \dfrac{2x + 1}{x - 1}$

2. （合成と[単射](@def-03-03-injective-surjective-bijective)・[全射](@def-03-03-injective-surjective-bijective)の判定の精密化）2つの[写像](@def-03-01-map) $f: X \to Y$ および $g: Y \to Z$ に対し、以下を証明せよ（@exm-03-03-composition-counterexample で成り立たなかった逆向きが、どの追加仮定のもとで成り立つかを確認する）。
   1. $g \circ f$ が[単射](@def-03-03-injective-surjective-bijective)であり、かつ $f$ が[全射](@def-03-03-injective-surjective-bijective)ならば、$g$ は[単射](@def-03-03-injective-surjective-bijective)である。
   2. $g \circ f$ が[全射](@def-03-03-injective-surjective-bijective)であり、かつ $g$ が[単射](@def-03-03-injective-surjective-bijective)ならば、$f$ は[全射](@def-03-03-injective-surjective-bijective)である。

3. （消約律による[単射](@def-03-03-injective-surjective-bijective)・[全射](@def-03-03-injective-surjective-bijective)の特徴づけ）任意の[写像](@def-03-01-map) $f: X \to Y$ に対し、以下の2つの[同値](@def-01-01-biconditional)性を証明せよ。
   1. **左消約律:** $f$ が[単射](@def-03-03-injective-surjective-bijective)であるための[必要十分条件](@def-01-02-necessary-sufficient)は、任意の[集合](@def-02-01-set-and-membership) $W$ と任意の2つの[写像](@def-03-01-map) $h_1, h_2: W \to X$ に対し、
      $$f \circ h_1 = f \circ h_2 \;\Rightarrow\; h_1 = h_2$$
      が成り立つことである。
   2. **右消約律:** $f$ が[全射](@def-03-03-injective-surjective-bijective)であるための[必要十分条件](@def-01-02-necessary-sufficient)は、任意の[集合](@def-02-01-set-and-membership) $Z$ と任意の2つの[写像](@def-03-01-map) $k_1, k_2: Y \to Z$ に対し、
      $$k_1 \circ f = k_2 \circ f \;\Rightarrow\; k_1 = k_2$$
      が成り立つことである。

4. （[制限](@def-03-01-restriction-and-extension)・[終域](@def-03-01-map)の縮小と[写像](@def-03-01-map)の分解）[写像](@def-03-01-map) $f: X \to Y$ と[部分集合](@def-02-01-subset) $A \subseteq X$ について、以下を証明せよ。
   1. $f$ が[単射](@def-03-03-injective-surjective-bijective)ならば、[制限](@def-03-01-restriction-and-extension) $f|_A: A \to Y$ も[単射](@def-03-03-injective-surjective-bijective)である。
   2. $f|_A: A \to Y$ が[全射](@def-03-03-injective-surjective-bijective)ならば、$f: X \to Y$ も[全射](@def-03-03-injective-surjective-bijective)である。
   3. [終域](@def-03-01-map)を[値域](@def-03-01-map) $\operatorname{Im}(f)$ に狭めた[対応](@def-03-01-correspondence) $\tilde{f} = (X, \operatorname{Im}(f), G_f)$ は $X$ から $\operatorname{Im}(f)$ への**[全射](@def-03-03-injective-surjective-bijective)**[写像](@def-03-01-map)を定め、[包含写像](@def-03-01-basic-maps) $\iota: \operatorname{Im}(f) \to Y$ に対して $f = \iota \circ \tilde{f}$ が成り立つ。さらに、$f$ が[単射](@def-03-03-injective-surjective-bijective)であるとき、$\tilde{f}: X \to \operatorname{Im}(f)$ は**[全単射](@def-03-03-injective-surjective-bijective)**である。

5. （対合とべき等写像）[集合](@def-02-01-set-and-membership) $X$ から $X$ 自身への[写像](@def-03-01-map) $f: X \to X$ について、以下を証明せよ。
   1. $f \circ f = \mathrm{id}_X$ が成り立つとき（このような $f$ を**対合** involution という）、$f$ は[全単射](@def-03-03-injective-surjective-bijective)であり $f^{-1} = f$ である。
   2. $f \circ f = f$ が成り立つとき（このような $f$ を**べき等写像** idempotent map という）、$f$ が[単射](@def-03-03-injective-surjective-bijective)であるか、または $f$ が[全射](@def-03-03-injective-surjective-bijective)であるならば、$f = \mathrm{id}_X$ が成り立つ。

6. （[特性関数](@def-03-01-basic-maps)による[べき集合](@def-02-03-power-set)と $\{0, 1\}^X$ の[全単射](@def-03-03-injective-surjective-bijective)）任意の[集合](@def-02-01-set-and-membership) $X$ に対し、3.1 節の[特性関数](@def-03-01-basic-maps)および[写像全体の集合](@def-03-01-set-of-maps)を用いて、2つの[写像](@def-03-01-map)
   $$\Phi: \mathcal{P}(X) \to \{0, 1\}^X,\; A \mapsto \chi_A \qquad \text{および} \qquad \Psi: \{0, 1\}^X \to \mathcal{P}(X),\; g \mapsto g^{-1}(\{1\})$$
   を考える。$\Psi \circ \Phi = \mathrm{id}_{\mathcal{P}(X)}$ かつ $\Phi \circ \Psi = \mathrm{id}_{\{0, 1\}^X}$ が成り立つことを証明し、したがって $\Phi$ が[全単射](@def-03-03-injective-surjective-bijective)でありその[逆写像](@def-03-03-inverses)が $\Psi$ であることを導け。

::: {.callout-tip collapse="true"}
## ヒント・解答方針

**問1**

* (1) $f$ は[全単射](@def-03-03-injective-surjective-bijective)であり、[逆写像](@def-03-03-inverses)は $f^{-1}(y) = \frac{y + 2}{3}$。
* (2) $g$ は[全単射](@def-03-03-injective-surjective-bijective)であり、[逆写像](@def-03-03-inverses)は $g^{-1}(y) = \sqrt[3]{y}$（高校数学で既知の実数の3乗根を用いる）。[合成写像](@def-03-03-composition)はいずれも $\mathbb{R} \to \mathbb{R}$ として定義され、$(g \circ f)(x) = (3x - 2)^3$、$(f \circ g)(x) = 3x^3 - 2$（非可換）。
* (3) $h_1$ は[単射](@def-03-03-injective-surjective-bijective)（$2n_1 + 1 = 2n_2 + 1 \Rightarrow n_1 = n_2$）だが[全射](@def-03-03-injective-surjective-bijective)ではない（たとえば $0 \in \mathbb{Z}$ に対し $2n + 1 = 0$ を満たす $n \in \mathbb{Z}$ は存在しない）。よって[全単射](@def-03-03-injective-surjective-bijective)ではない。
* (4) まず任意の $x \in \mathbb{R} \setminus \{1\}$ に対し $\frac{2x + 1}{x - 1} = 2 + \frac{3}{x - 1} \neq 2$ ゆえ[写像](@def-03-01-map)として well-defined である。次に $k: \mathbb{R} \setminus \{2\} \to \mathbb{R} \setminus \{1\}$ を $k(y) = \frac{y + 1}{y - 2} = 1 + \frac{3}{y - 2} \neq 1$ で定めると、直接計算により $(k \circ h_2)(x) = x$ かつ $(h_2 \circ k)(y) = y$ が成り立つ。よって[逆写像の存在と一意性](@thm-03-03-inverse-existence-uniqueness)より $h_2$ は[全単射](@def-03-03-injective-surjective-bijective)であり、[逆写像](@def-03-03-inverses)は $h_2^{-1}(y) = \frac{y + 1}{y - 2}$ である。

**問2**

* (1) 任意の $y_1, y_2 \in Y$ に対し $g(y_1) = g(y_2)$ と仮定する。$f$ の[全射](@def-03-03-injective-surjective-bijective)性より、ある $x_1, x_2 \in X$ が存在して $f(x_1) = y_1$ かつ $f(x_2) = y_2$ を満たす。このとき $(g \circ f)(x_1) = g(y_1) = g(y_2) = (g \circ f)(x_2)$ となるから、$g \circ f$ の[単射](@def-03-03-injective-surjective-bijective)性により $x_1 = x_2$ を得る。よって $y_1 = f(x_1) = f(x_2) = y_2$ であり、$g$ は[単射](@def-03-03-injective-surjective-bijective)である。
* (2) 任意の $y \in Y$ をとる。$z = g(y) \in Z$ に対し $g \circ f$ の[全射](@def-03-03-injective-surjective-bijective)性を適用すると、ある $x \in X$ が存在して $(g \circ f)(x) = z$ すなわち $g(f(x)) = g(y)$ を満たす。ここで $g$ の[単射](@def-03-03-injective-surjective-bijective)性より $f(x) = y$ を得る。よって $f$ は[全射](@def-03-03-injective-surjective-bijective)である。

**問3**

* (1)
  * **（$\Rightarrow$）:** $f$ が[単射](@def-03-03-injective-surjective-bijective)であり $f \circ h_1 = f \circ h_2$ と仮定する。任意の $w \in W$ に対し $f(h_1(w)) = (f \circ h_1)(w) = (f \circ h_2)(w) = f(h_2(w))$ であるから、$f$ の[単射](@def-03-03-injective-surjective-bijective)性より $h_1(w) = h_2(w)$ を得る。よって[写像の相等条件](@prp-03-01-map-equality)より $h_1 = h_2$。
  * **（$\Leftarrow$）:** 左消約律を仮定し、任意の $x_1, x_2 \in X$ が $f(x_1) = f(x_2)$ を満たすとする。単元集合 $W = \{0\}$ と2つの[定値写像](@def-03-01-basic-maps) $h_1 = c_{x_1}: \{0\} \to X$、$h_2 = c_{x_2}: \{0\} \to X$ を考える。$0 \in W$ に対し $(f \circ h_1)(0) = f(x_1) = f(x_2) = (f \circ h_2)(0)$ であるから、[写像の相等条件](@prp-03-01-map-equality)より $f \circ h_1 = f \circ h_2$ を得る。左消約律より $h_1 = h_2$ であるから、$x_1 = h_1(0) = h_2(0) = x_2$ となり $f$ は[単射](@def-03-03-injective-surjective-bijective)である。
* (2)
  * **（$\Rightarrow$）:** $f$ が[全射](@def-03-03-injective-surjective-bijective)であり $k_1 \circ f = k_2 \circ f$ と仮定する。任意の $y \in Y$ をとると、$f$ の[全射](@def-03-03-injective-surjective-bijective)性よりある $x \in X$ が存在して $f(x) = y$ である。よって $k_1(y) = k_1(f(x)) = (k_1 \circ f)(x) = (k_2 \circ f)(x) = k_2(f(x)) = k_2(y)$ を得る。したがって[写像の相等条件](@prp-03-01-map-equality)より $k_1 = k_2$。
  * **（$\Leftarrow$）:** 右消約律を仮定する。$Z = \{0, 1\}$ とし、[値域](@def-03-01-map) $\operatorname{Im}(f) \subseteq Y$ の[特性関数](@def-03-01-basic-maps) $k_1 = \chi_{\operatorname{Im}(f)}: Y \to \{0, 1\}$ および[定値写像](@def-03-01-basic-maps) $k_2 = c_1: Y \to \{0, 1\}$ を考える。任意の $x \in X$ に対し $f(x) \in \operatorname{Im}(f)$ であるから、$(k_1 \circ f)(x) = \chi_{\operatorname{Im}(f)}(f(x)) = 1 = (k_2 \circ f)(x)$ となり $k_1 \circ f = k_2 \circ f$ を得る。右消約律より $k_1 = k_2$、すなわちすべての $y \in Y$ に対し $\chi_{\operatorname{Im}(f)}(y) = 1$（つまり $y \in \operatorname{Im}(f)$）が成り立つ。したがって $\operatorname{Im}(f) = Y$ であり、[全射の特徴づけ](@prp-03-03-fiber-characterization)より $f$ は[全射](@def-03-03-injective-surjective-bijective)である。

**問4**

* (1) [包含写像による制限の表示](@prp-03-03-composition-basic)より $f|_A = f \circ \iota$（$\iota: A \to X$ は[包含写像](@def-03-01-basic-maps)）。[包含写像](@def-03-01-basic-maps) $\iota$ は任意の $a_1, a_2 \in A$ で $\iota(a_1) = \iota(a_2) \Rightarrow a_1 = a_2$ を満たすため[単射](@def-03-03-injective-surjective-bijective)であり、$f$ も[単射](@def-03-03-injective-surjective-bijective)であるから、[合成写像の単射保存](@thm-03-03-composition-inj-surj)より $f|_A = f \circ \iota$ は[単射](@def-03-03-injective-surjective-bijective)である（定義から直接示してもよい）。
* (2) 同様に $f|_A = f \circ \iota$ が[全射](@def-03-03-injective-surjective-bijective)であるから、[合成写像の全射判定](@thm-03-03-composition-inj-surj)により $f$ は[全射](@def-03-03-injective-surjective-bijective)である。
* (3) まず任意の $(x, y) \in G_f$ に対し $y = f(x) \in \operatorname{Im}(f)$ であるから $G_f \subseteq X \times \operatorname{Im}(f)$ であり、各 $x \in X$ に対し $(x, y) \in G_f$ を満たす $y \in \operatorname{Im}(f)$ は $y = f(x)$ のただ一つである。よって $\tilde{f} = (X, \operatorname{Im}(f), G_f)$ は[写像](@def-03-01-map)であり、すべての $x \in X$ で $\tilde{f}(x) = f(x)$。[値域](@def-03-01-map)の定義より任意の $y \in \operatorname{Im}(f)$ に対しある $x \in X$ で $\tilde{f}(x) = f(x) = y$ であるから $\tilde{f}$ は[全射](@def-03-03-injective-surjective-bijective)である。また任意の $x \in X$ で $(\iota \circ \tilde{f})(x) = \iota(\tilde{f}(x)) = f(x)$ かつ[定義域](@def-03-01-map)・[終域](@def-03-01-map)が一致するため $f = \iota \circ \tilde{f}$。さらに $f = \iota \circ \tilde{f}$ が[単射](@def-03-03-injective-surjective-bijective)ならば[合成写像の単射判定](@thm-03-03-composition-inj-surj)より $\tilde{f}$ も[単射](@def-03-03-injective-surjective-bijective)であり、[全射](@def-03-03-injective-surjective-bijective)性とあわせて $\tilde{f}$ は[全単射](@def-03-03-injective-surjective-bijective)である。

**問5**

* (1) $f \circ f = \mathrm{id}_X$ より、$f$ 自身が $f$ の[左逆写像](@def-03-03-inverses)かつ[右逆写像](@def-03-03-inverses)（すなわち[逆写像](@def-03-03-inverses)）の条件 @eq-03-03-inverse-condition を満たす。よって[逆写像の存在と一意性](@thm-03-03-inverse-existence-uniqueness)により $f$ は[全単射](@def-03-03-injective-surjective-bijective)であり $f^{-1} = f$ である。
* (2) [合成写像の単位律](@prp-03-03-composition-basic)より $f \circ f = f = f \circ \mathrm{id}_X = \mathrm{id}_X \circ f$ であることに注目し、問3 の消約律を使うと一挙に示せる（直接示しても同様である）。
  * $f$ が[単射](@def-03-03-injective-surjective-bijective)のとき：$f \circ f = f \circ \mathrm{id}_X$ に左消約律（あるいは任意の $x \in X$ で $f(f(x)) = f(x)$ に[単射](@def-03-03-injective-surjective-bijective)性を直接適用）を用いると $f(x) = x = \mathrm{id}_X(x)$ を得て $f = \mathrm{id}_X$。
  * $f$ が[全射](@def-03-03-injective-surjective-bijective)のとき：$f \circ f = \mathrm{id}_X \circ f$ に右消約律（あるいは任意の $y \in X$ に対し[全射](@def-03-03-injective-surjective-bijective)性より $y = f(x)$ なる $x \in X$ をとり $f(y) = f(f(x)) = f(x) = y$ と直接計算）を用いると $f = \mathrm{id}_X$。

**問6**

* まず各 $A \in \mathcal{P}(X)$ に対し $\chi_A \in \{0, 1\}^X$ がただ一つ定まり、各 $g \in \{0, 1\}^X$ に対し $g^{-1}(\{1\}) \subseteq X$ すなわち $g^{-1}(\{1\}) \in \mathcal{P}(X)$ がただ一つ定まるため、$\Phi$ と $\Psi$ はいずれも well-defined な[写像](@def-03-01-map)である。
* **$\Psi \circ \Phi = \mathrm{id}_{\mathcal{P}(X)}$ の確認:** 任意の $A \in \mathcal{P}(X)$（すなわち $A \subseteq X$）をとると、[特性関数の定義](@eq-03-01-characteristic-function)および[ファイバーの定義](@eq-03-02-fiber)より、任意の $x \in X$ に対し $x \in \chi_A^{-1}(\{1\}) \Leftrightarrow \chi_A(x) = 1 \Leftrightarrow x \in A$ である。両辺とも $X$ の[部分集合](@def-02-01-subset)ゆえ[外延性の原理](@def-02-01-set-equality)により
  $$(\Psi \circ \Phi)(A) = \Psi(\chi_A) = \chi_A^{-1}(\{1\}) = A = \mathrm{id}_{\mathcal{P}(X)}(A)$$
  を得る。よって[写像の相等条件](@prp-03-01-map-equality)より $\Psi \circ \Phi = \mathrm{id}_{\mathcal{P}(X)}$ である。
* **$\Phi \circ \Psi = \mathrm{id}_{\{0, 1\}^X}$ の確認:** 任意の $g \in \{0, 1\}^X$（すなわち[写像](@def-03-01-map) $g: X \to \{0, 1\}$）をとり、$A = \Psi(g) = g^{-1}(\{1\}) \subseteq X$ とおく。$(\Phi \circ \Psi)(g) = \chi_A$ と $g$ はともに[定義域](@def-03-01-map)が $X$、[終域](@def-03-01-map)が $\{0, 1\}$ の[写像](@def-03-01-map)である。任意の $x \in X$ をとると $g(x) \in \{0, 1\}$ であるから、[場合分け](@thm-01-04-inference-laws)により、
  * $x \in A$ のとき：[特性関数の定義](@eq-03-01-characteristic-function)より $\chi_A(x) = 1$、また $x \in g^{-1}(\{1\})$ より $g(x) = 1$ であるから $\chi_A(x) = g(x)$。
  * $x \notin A$ のとき：[特性関数の定義](@eq-03-01-characteristic-function)より $\chi_A(x) = 0$、また $x \notin g^{-1}(\{1\})$ より $g(x) \neq 1$ であり $g(x) \in \{0, 1\}$ とあわせて $g(x) = 0$ であるから $\chi_A(x) = g(x)$。
  よってすべての $x \in X$ で $\chi_A(x) = g(x)$ が成り立ち、[写像の相等条件](@prp-03-01-map-equality)より $(\Phi \circ \Psi)(g) = \chi_A = g = \mathrm{id}_{\{0, 1\}^X}(g)$ である。したがって再び[写像の相等条件](@prp-03-01-map-equality)より $\Phi \circ \Psi = \mathrm{id}_{\{0, 1\}^X}$ を得る。
* 以上より $\Psi$ は $\Phi$ の[逆写像](@def-03-03-inverses)であるから、[逆写像の存在と一意性](@thm-03-03-inverse-existence-uniqueness)により $\Phi$ は[全単射](@def-03-03-injective-surjective-bijective)であり、$\Phi^{-1} = \Psi$ である。
:::
