## 二項関係の基本性質

### 導入

これまでの第1章から第3章を振り返ると、私たちはさまざまな場面で「2つの対象の間の関係」を扱ってきた。たとえば、複合命題どうしの論理的同値 $A \equiv B$（1.2 節）、集合どうしの相等 $A = B$ や包含関係 $A \subseteq B$（2.1 節）、既知の数体系における大小関係 $x \le y$ や $x < y$、整数の整除関係「$a$ が $b$ を割り切る」などである。さらに第3章では、2つの集合 $X, Y$ の間の**対応**を直積集合 $X \times Y$ の部分集合（グラフ）を用いて厳密に定式化し、その特別な場合として**写像**を定義した（@def-03-01-correspondence, @def-03-01-map）。

これらの具体例を見比べると、一見すると別々の分野に属する関係であっても、共通の抽象的構造を共有していることに気づく。たとえば、

* 論理的同値 $\equiv$ や相等 $=$ や「同じ余りをもつ」という関係は、いずれも対象どうしを「同じ仲間」として分類する働きをもつ（**同値関係**の原型）。
* 包含関係 $\subseteq$ や実数の大小関係 $\le$ や自然数の整除関係は、いずれも対象どうしに「大きさや階層」の向きを与える働きをもつ（**順序関係**の原型）。

大学数学では、このような個別の関係を場当たり的に扱うのではなく、**二項関係**（binary relation）という単一の集合論的概念として定式化したうえで、それらが満たす基本的な公理（**反射律・対称律・反対称律・推移律**）によって関係を体系的に分類する。

本節では、第4章全体の土台として次の3つの柱を展開する。

1. **二項関係の定義と代表例:** 集合 $X$ 上の二項関係を直積集合 $X \times X$ の部分集合として厳密に定義し、対角集合（恒等関係）・空関係・全関係・補関係を導入する。
2. **二項関係の基本操作:** 逆関係・関係の合成・部分集合への制限を定義し、それらの代数法則および第3章の写像のグラフとの完全な整合性を確認する。
3. **4つの基本性質の定式化と構造分析:** 反射律・対称律・反対称律・推移律（および関連する非反射律・非対称律）を厳密に定義し、集合論的特徴づけ・保存則・代表的な具体例・境界ケース・典型的な誤証明の落とし穴を徹底的に整理する。

ここで確立する4つの基本性質は、次節以降の**同値関係と商集合**（4.2〜4.3 節）および**順序関係と順序集合**（4.4 節）へ直結する。

---

### 二項関係の定義と代表的な関係

3.1 節（@def-03-01-correspondence）では、2つの集合 $X, Y$ に対し、直積集合 $X \times Y$ の部分集合 $G \subseteq X \times Y$ をグラフとする順序 $3$ 組 $(X, Y, G)$ を対応と定義した。関係「$x$ と $y$ が関係 $R$ にある」を集合論の言葉だけで厳密に捉える発想もこれとまったく同じであり、「関係 $R$ が成り立つ順序対 $(x, y)$ をすべて集めた部分集合」そのものを二項関係と定義する。

::: {#def-04-01-binary-relation}
## 二項関係
集合 $X$ に対し、直積集合 $X \times X$（@def-02-03-cartesian-product）の任意の部分集合
$$R \subseteq X \times X$$
を、集合 $X$ 上の**二項関係**（binary relation on $X$、あるいは単に $X$ 上の**関係** relation）という。また、$X$ をこの二項関係の**台集合**（underlying set）という。

任意の $x, y \in X$ に対し、$(x, y) \in R$ であるとき「$x$ は $y$ と関係 $R$ にある（$x$ is related to $y$ by $R$）」といい、**中置記法**（infix notation）を用いて
$$x \mathrel{R} y \;\overset{\text{def}}{\Longleftrightarrow}\; (x, y) \in R$$ {#eq-04-01-infix}
と書く。逆に $(x, y) \notin R$ であることは
$$x \not R y \;\overset{\text{def}}{\Longleftrightarrow}\; (x, y) \notin R$$
と表記する。
:::

::: {.callout-note}
## 定義の細部に関する3つの注意
1. **異なる2つの集合の間の二項関係と「対応」:** より一般に、2つの集合 $X, Y$ に対し直積集合 $X \times Y$ の部分集合 $R \subseteq X \times Y$ を「$X$ から $Y$ への二項関係（$X$ と $Y$ の間の二項関係）」と呼ぶこともある。これは 3.1 節で定義した対応 $\Gamma = (X, Y, R)$（@def-03-01-correspondence）のグラフ $R$ そのものである。特に $X = Y$ の場合が @def-04-01-binary-relation の「集合 $X$ 上の二項関係」にあたり、本章では主として同一集合 $X$ 上の二項関係を扱う。
2. **台集合 $X$ の明示の重要性:** 集合 $R \subseteq X \times X$ が与えられても、より大きい集合 $X' \supseteq X$ をとれば $R \subseteq X \times X \subseteq X' \times X'$（@prp-02-03-cartesian-product-empty-and-subset）が成り立つため、グラフ $R$ だけからは台集合 $X$ を一意に復元できない（3.1 節で写像のグラフだけから終域を復元できなかった事情と同じである）。後述する**補関係**や**反射律**は台集合 $X$ の選び方に本質的に依存する。そのため、どの集合 $X$ 上の二項関係であるかは常に明示し、台集合を陽に区別したいときには順序対 $(X, R)$（@def-02-03-ordered-pair）として表す。
3. **慣用的な記号とべき集合の視点:** 具体的な二項関係に対しては、$R$ の代わりに $=, \le, <, \subseteq, \sim, \mid$ などの専用記号を中置して $x \le y, x \sim y, a \mid b$ のように書くのが標準的である。また、$X$ 上の二項関係は $X \times X$ の部分集合であるから、**$X$ 上の二項関係全体の集合**はべき集合（@def-02-03-power-set）として $\mathcal{P}(X \times X)$ にほかならない。したがって、同じ台集合 $X$ 上の2つの二項関係 $R, S \subseteq X \times X$ について、$R = S$ とは外延性の原理（@def-02-01-set-equality）より $\forall x, y \in X,\; (x \mathrel{R} y \Leftrightarrow x \mathrel{S} y)$ であり、$R \subseteq S$ とは $\forall x, y \in X,\; (x \mathrel{R} y \Rightarrow x \mathrel{S} y)$ である。
:::

任意の集合 $X$ 上には、台集合 $X$ のみから定まる3つの基本的な二項関係（対角集合・空関係・全関係）がつねに存在し、さらに与えられた二項関係 $R$ からその補関係が定まる。

::: {#def-04-01-special-relations}
## 代表的な二項関係（対角集合・空関係・全関係・補関係）
任意の集合 $X$ および $X$ 上の二項関係 $R \subseteq X \times X$ に対し、以下の $X$ 上の二項関係を定める。

1. **対角集合（恒等関係・等号関係、diagonal / identity relation）:**
   $$\Delta_X = \bigl\{(x, y) \in X \times X \;\big|\; x = y\bigr\} = \bigl\{(x, x) \;\big|\; x \in X\bigr\}$$ {#eq-04-01-diagonal}
   すなわち任意の $x, y \in X$ に対し、$x \mathrel{\Delta_X} y \Leftrightarrow x = y$ である。これは恒等写像 $\mathrm{id}_X: X \to X$（@def-03-01-basic-maps の (1)）のグラフ $G_{\mathrm{id}_X}$ に一致する。
2. **空関係（empty relation）:** 空集合 $\emptyset \subseteq X \times X$（@prp-02-01-empty-set-properties の (1)）。任意の $x, y \in X$ に対し $(x, y) \notin \emptyset$ である。
3. **全関係（universal relation / complete relation）:** 直積集合全体 $X \times X \subseteq X \times X$。任意の $x, y \in X$ に対し $(x, y) \in X \times X$ である。
4. **補関係（complementary relation）:** 全体集合を $X \times X$ と固定したときの $R$ の補集合（@def-02-02-universal-and-complement）
   $$R^c = (X \times X) \setminus R = \bigl\{(x, y) \in X \times X \;\big|\; (x, y) \notin R\bigr\}$$ {#eq-04-01-complement-relation}
   すなわち任意の $x, y \in X$ に対し、$x \mathrel{R^c} y \Leftrightarrow x \not R y$ である。
:::

二項関係の具体的な姿と、有限集合上での視覚化手法を確認しておこう。

::: {.callout-note}
## 補足：有限集合上の二項関係の視覚化（直積格子と有向グラフ）
有限集合 $X$ 上の二項関係 $R \subseteq X \times X$ を直感的に把握するには、次の2つの図示法が有効である（いずれも理解を助ける補助表現であり、証明の論拠には @def-04-01-binary-relation を用いる）。

1. **直積格子表示（グラフ表示）:** 横軸と縦軸に $X$ の元を並べた格子点 $X \times X$ のうち、$(x, y) \in R$ となる点に印をつける方法。対角集合 $\Delta_X$ は左下から右上へ伸びる対角線上の点全体に対応する。
2. **有向グラフ表示（矢印図）:** $X$ の各元を**頂点**（点）として描き、$(x, y) \in R$ が成り立つときに $x$ から $y$ へ向かう**有向辺**（矢印 $x \to y$）を引く方法。特に $(x, x) \in R$ のときは頂点 $x$ から自身へ戻る矢印（**自己ループ**）を描く。
:::

::: {#exm-04-01-basic-relations}
## 二項関係の具体例
1. **有限集合上の二項関係:** $X = \{1, 2, 3\}$ とし、
   $$R = \bigl\{(1, 1),\; (1, 2),\; (2, 3),\; (3, 1)\bigr\} \subseteq X \times X$$
   と定める。このとき $1 \mathrel{R} 1$、$1 \mathrel{R} 2$、$2 \mathrel{R} 3$、$3 \mathrel{R} 1$ が成り立ち、たとえば $(2, 1) \notin R$ より $2 \not R 1$ である。また補関係は
   $$R^c = (X \times X) \setminus R = \bigl\{(1, 3),\; (2, 1),\; (2, 2),\; (3, 2),\; (3, 3)\bigr\}$$
   である。なお、$X = \{1, 2, 3\}$ 上の二項関係は、直積 $X \times X$ の9個の順序対のそれぞれを含めるか含めないかの $2^9 = 512$ 通り存在する。
2. **実数上の大小関係:** $X = \mathbb{R}$ 上の通常の大小関係 $\le$ と狭義の大小関係 $<$ は、厳密には直積 $\mathbb{R} \times \mathbb{R}$ の部分集合
   $$R_{\le} = \bigl\{(x, y) \in \mathbb{R} \times \mathbb{R} \;\big|\; x \le y\bigr\}, \qquad R_{<} = \bigl\{(x, y) \in \mathbb{R} \times \mathbb{R} \;\big|\; x < y\bigr\}$$
   として表される二項関係である。幾何学的には、$R_{\le}$ は座標平面 $\mathbb{R}^2$ の直線 $y = x$ とその上側領域、$R_{<}$ は直線 $y = x$ を除いた真上側領域である。また $(R_{\le})^c = \{(x, y) \in \mathbb{R}^2 \mid x > y\}$ である。
3. **べき集合上の包含関係:** 任意の集合 $U$ に対し、そのべき集合 $\mathcal{P}(U)$ 上の包含関係 $\subseteq$（@def-02-01-subset）は
   $$R_{\subseteq} = \bigl\{(A, B) \in \mathcal{P}(U) \times \mathcal{P}(U) \;\big|\; A \subseteq B\bigr\}$$
   で定まる $\mathcal{P}(U)$ 上の二項関係である。
4. **整除関係（$\mathbb{N}$ 上と $\mathbb{Z}$ 上）:** 整数論で既知の「$a$ が $b$ を割り切る（$b$ が $a$ の倍数である）」という関係（記号 $a \mid b$）は、台集合を $\mathbb{N}$ にとった二項関係
   $$D_{\mathbb{N}} = \bigl\{(a, b) \in \mathbb{N} \times \mathbb{N} \;\big|\; \exists k \in \mathbb{N},\; b = ak\bigr\}$$
   あるいは台集合を $\mathbb{Z}$ にとった二項関係
   $$D_{\mathbb{Z}} = \bigl\{(a, b) \in \mathbb{Z} \times \mathbb{Z} \;\big|\; \exists k \in \mathbb{Z},\; b = ak\bigr\}$$
   として厳密に定義される。たとえば $D_{\mathbb{Z}}$ において $3 \mid (-6)$（$k = -2$）であり、$0 \mid 0$（$0 = 0 \cdot 0$）も成り立つ一方、$0 \nmid 5$ である。
5. **法 $m$ の合同条件:** 固定した自然数 $m \in \mathbb{N}$ に対し、整数集合 $\mathbb{Z}$ 上の二項関係 $\equiv_m$ を
   $$R_{\equiv_m} = \bigl\{(a, b) \in \mathbb{Z} \times \mathbb{Z} \;\big|\; \exists k \in \mathbb{Z},\; a - b = mk\bigr\}$$
   （すなわち $a - b$ が $m$ の倍数であること、通常 $a \equiv b \pmod{m}$ と書く）によって定める。たとえば $m = 3$ のとき $(7, 1) \in R_{\equiv_3}$（$7 - 1 = 3 \cdot 2$）、$(-2, 4) \in R_{\equiv_3}$（$-2 - 4 = 3 \cdot (-2)$）である（この関係の同値関係・商集合としての本格的展開は 4.2 節で扱う）。
6. **自己写像のグラフ:** 任意の写像 $f: X \to X$ のグラフ $G_f = \{(x, y) \in X \times X \mid y = f(x)\}$（@def-03-01-map）は、$X$ 上の二項関係である。逆に、$X$ 上の二項関係 $R \subseteq X \times X$ が写像のグラフになるための必要十分条件は、@eq-03-01-map-condition より $\forall x \in X,\; \exists! y \in X,\; x \mathrel{R} y$ が成り立つことである。
:::

有限集合 $X = \{1, 2, 3\}$ 上の二項関係に対する3つの表現（順序対の集合・直積格子・有向グラフ）の対応と、代表的な特殊関係（$\Delta_X, \emptyset, X \times X$）の姿を @fig-04-01-relation-representations に示す。

![有限集合上の二項関係の3つの表現と代表的な二項関係](../../assets/figures/fig-04-01-relation-representations.svg){#fig-04-01-relation-representations}

<!-- FIGURE_SPEC
id: fig-04-01-relation-representations
output: assets/figures/fig-04-01-relation-representations.svg
type: svg
size: 960x500
description: |
  上下2段構成の比較図で、集合 X = {1, 2, 3} 上の二項関係の3つの表現と3つの代表的な二項関係を示す。
  上段「二項関係 R = {(1, 1), (1, 2), (2, 3), (3, 1)} の3つの表現」を3パネル横並びで配置する:
    左パネル「(a) 順序対の集合（厳密定義）」: ボックス内に R = {(1, 1), (1, 2), (2, 3), (3, 1)} ⊆ X × X と中置記法の例（1 R 1, 1 R 2, 2 R 3, 3 R 1、および否定の例として本文の 2 \not R 1 に合わせ R に否定の斜線を重ねて描画するか (2, 1) ∉ R と表記する）を明記。
    中央パネル「(b) 直積格子表示 X × X」: 横軸 x (1, 2, 3)、縦軸 y (1, 2, 3) の 3×3 格子を描き、対角線 y = x を薄い灰破線で示し、(1, 1), (1, 2), (2, 3), (3, 1) に濃い青丸を配置。
    右パネル「(c) 有向グラフ表示」: 正三角形の頂点配置で 1, 2, 3 を描き、1 自身への自己ループ、1→2、2→3、3→1 の青矢印を描く。
  下段「代表的な3つの二項関係（直積格子と有向グラフ）」を3パネル横並びで配置する:
    左パネル「対角集合（恒等関係）Δ_X」: 3×3 格子の対角3点 (1, 1), (2, 2), (3, 3) のみ塗った小格子と、頂点 1, 2, 3 の各点に自己ループのみが付いた小有向グラフ。
    中央パネル「空関係 ∅」: 点が1つも塗られていない 3×3 格子と、辺が1本もない孤立3頂点の有向グラフ。
    右パネル「全関係 X × X」: 全9点が塗られた 3×3 格子と、全3頂点に自己ループおよび全ペア間に双方向矢印が引かれた完全有向グラフ。
labels:
  - "(a) 順序対の集合（定義）"
  - "(b) 直積格子表示 X × X"
  - "(c) 有向グラフ表示"
  - "R = {(1, 1), (1, 2), (2, 3), (3, 1)}"
  - "対角集合 Δ_X"
  - "空関係 ∅"
  - "全関係 X × X"
  - "X = {1, 2, 3}"
style_notes: "白背景、クリーンな学術図表スタイル。青系をメインのアクセントカラーとし、対角線のガイドは薄い灰破線にする。有向グラフの矢印と自己ループ・頂点ラベルが重ならないよう十分な余白をとる。"
-->

---

### 二項関係の基本操作

二項関係は直積集合 $X \times X$ の部分集合であるから、2.2 節・2.4 節で定義した集合演算（和集合 $R \cup S$、共通部分 $R \cap S$、差集合 $R \setminus S$、補関係 $R^c$、一般の和集合 $\bigcup_{\lambda \in \Lambda} R_\lambda$・共通部分 $\bigcap_{\lambda \in \Lambda} R_\lambda$）がそのまま適用できる。これらに加えて、順序対の成分の並びを意識した二項関係固有の3つの基本操作——**逆関係**・**関係の合成**・**部分集合への制限**——を導入しよう。

::: {#def-04-01-relation-operations}
## 逆関係・関係の合成・制限
集合 $X$ 上の二項関係 $R, S \subseteq X \times X$ および部分集合 $A \subseteq X$ に対し、以下を定める。

1. **逆関係（inverse relation / converse relation）:** $R$ の各順序対の成分を入れ替えて得られる $X$ 上の二項関係を $R^{-1}$ と書き、
   $$R^{-1} = \bigl\{(x, y) \in X \times X \;\big|\; (y, x) \in R\bigr\}$$ {#eq-04-01-inverse-relation}
   と定義する。すなわち任意の $x, y \in X$ に対し、
   $$x \mathrel{R^{-1}} y \;\Leftrightarrow\; y \mathrel{R} x$$
   である。
2. **関係の合成（composition of relations）:** まず $R$ で移り、続いて $S$ で移る経路が存在する組全体からなる $X$ 上の二項関係を $S \circ R$ と書き、
   $$S \circ R = \bigl\{(x, z) \in X \times X \;\big|\; \exists y \in X,\; \bigl((x, y) \in R \land (y, z) \in S\bigr)\bigr\}$$ {#eq-04-01-composition-relation}
   と定義する。すなわち任意の $x, z \in X$ に対し、
   $$x \mathrel{(S \circ R)} z \;\Leftrightarrow\; \exists y \in X,\; (x \mathrel{R} y \land y \mathrel{S} z)$$
   である。
3. **部分集合への制限（restriction of a relation）:** $R$ の始点・終点をともに $A$ に制限して得られる $A$ 上の二項関係を $R\vert_A$ と書き、
   $$R\vert_A = R \cap (A \times A) \subseteq A \times A$$ {#eq-04-01-restriction-relation}
   と定義する。すなわち任意の $a, b \in A$ に対し、$a \mathrel{(R\vert_A)} b \Leftrightarrow a \mathrel{R} b$ である。
:::

::: {.callout-note}
## 関係の合成の順序と記号の整合性に関する注意
1. **関係の合成 $S \circ R$ の向き:** 本書では、3.3 節の合成写像 $g \circ f$（@def-03-03-composition、右側の $f$ を先に適用して $x \mapsto f(x) \mapsto g(f(x))$）と完全に整合させるため、関係の合成 $S \circ R$ でも**右側の $R$ を先にたどり、続いて左側の $S$ をたどる**定義（@eq-04-01-composition-relation）を採用する。文献によっては $R \circ S$ を「先に $R$、次に $S$」と逆に書く流儀もあるため、他書を参照する際は定義の向きを確認されたい。
2. **記号 $R^{-1}, S \circ R, R\vert_A$ と写像の記号との整合性:** 直後の @prp-04-01-relation-operation-properties の (6) で証明するとおり、自己写像 $f, g: X \to X$ をグラフ $G_f, G_g \subseteq X \times X$ とみなしたとき、関係の合成は合成写像のグラフと厳密に一致し（$G_{g \circ f} = G_g \circ G_f$）、全単射 $f$ の逆写像のグラフは逆関係と厳密に一致する（$G_{f^{-1}} = (G_f)^{-1}$）。一方、制限については注意が必要である：写像 $f: X \to X$ の $A \subseteq X$ への制限 $f\vert_A: A \to X$（@def-03-01-restriction-and-extension）のグラフは $G_{f\vert_A} = G_f \cap (A \times X)$ であり、終域は $X$ のままであるのに対し、二項関係の制限 $R\vert_A = R \cap (A \times A)$ は台集合を $A$ に狭めた $A$ 上の二項関係である（$G_f \cap (A \times A) = G_{f\vert_A}$ となるのは $f(A) \subseteq A$ のときに限る）。
3. **逆関係 $R^{-1}$ とファイバー・逆像のつながり:** 自己写像 $f: X \to X$ が全単射でないとき、逆写像 $f^{-1}: X \to X$ は存在しないが、グラフ $G_f \subseteq X \times X$ の逆関係 $(G_f)^{-1} \subseteq X \times X$ 自体は $X$ 上の二項関係としてつねに定義され、$(y, x) \in (G_f)^{-1} \Leftrightarrow f(x) = y \Leftrightarrow x \in f^{-1}(\{y\})$ としてファイバー（@def-03-02-image-and-preimage）を集約している（より一般に写像 $f: X \to Y$ に対しても、グラフ $G_f \subseteq X \times Y$ の成分を入れ替えた部分集合 $\{(y, x) \in Y \times X \mid (x, y) \in G_f\} \subseteq Y \times X$ を $Y$ から $X$ への逆関係と定義すれば同じ対応が成り立つ）。
:::

逆関係・関係の合成・制限が満たす基本的な代数法則と、写像のグラフとの整合性をまとめて確立しよう。

::: {#prp-04-01-relation-operation-properties}
## 逆関係・関係の合成・制限の基本性質
集合 $X$ 上の任意の二項関係 $R, S, T, R_1, R_2, S_1, S_2 \subseteq X \times X$ および部分集合 $B \subseteq A \subseteq X$ に対し、以下が成り立つ。

1. **逆関係の対合律と特殊関係:**
   $$(R^{-1})^{-1} = R, \qquad \Delta_X^{-1} = \Delta_X, \qquad \emptyset^{-1} = \emptyset, \qquad (X \times X)^{-1} = X \times X$$
2. **関係の合成の結合法則と単位律:**
   $$(T \circ S) \circ R = T \circ (S \circ R)$$ {#eq-04-01-rel-associativity}
   $$\Delta_X \circ R = R = R \circ \Delta_X, \qquad \emptyset \circ R = \emptyset = R \circ \emptyset$$ {#eq-04-01-rel-identity}
3. **逆関係と合成の反準同型律:**
   $$(S \circ R)^{-1} = R^{-1} \circ S^{-1}$$ {#eq-04-01-rel-comp-inverse}
4. **包含に関する単調性と逆関係の集合演算との整合性:**
   * $R_1 \subseteq R_2$ ならば $R_1^{-1} \subseteq R_2^{-1}$。さらに $R_1 \subseteq R_2$ かつ $S_1 \subseteq S_2$ ならば $S_1 \circ R_1 \subseteq S_2 \circ R_2$。
   * $(R \cup S)^{-1} = R^{-1} \cup S^{-1}$、$(R \cap S)^{-1} = R^{-1} \cap S^{-1}$、$(R^c)^{-1} = (R^{-1})^c$。
5. **制限の基本性質:**
   $$R\vert_X = R, \qquad (R\vert_A)\vert_B = R\vert_B, \qquad (R^{-1})\vert_A = (R\vert_A)^{-1}, \qquad \Delta_X\vert_A = \Delta_A$$
6. **写像のグラフとの整合性:** 任意の写像 $f, g: X \to X$ に対し、
   $$G_{\mathrm{id}_X} = \Delta_X, \qquad G_{g \circ f} = G_g \circ G_f$$
   が成り立つ。さらに $f: X \to X$ が全単射であれば、逆写像 $f^{-1}: X \to X$ のグラフについて
   $$G_{f^{-1}} = (G_f)^{-1}$$
   が成り立つ。
:::

::: {.proof}
各等式は両辺とも直積集合（$X \times X$、あるいは (5) の後ろ3式では $A \times A$・$B \times B$）の部分集合であるから、外延性の原理（@def-02-01-set-equality）および @eq-02-03-pair-membership により任意の順序対に対する帰属の同値（または双方向包含）を示せばよい。

**(1)** 任意の $(x, y) \in X \times X$ に対し、@eq-04-01-inverse-relation を2回適用すると
$$(x, y) \in (R^{-1})^{-1} \;\Leftrightarrow\; (y, x) \in R^{-1} \;\Leftrightarrow\; (x, y) \in R$$
であるから $(R^{-1})^{-1} = R$。また、$(x, y) \in \Delta_X^{-1} \Leftrightarrow (y, x) \in \Delta_X \Leftrightarrow y = x \Leftrightarrow x = y \Leftrightarrow (x, y) \in \Delta_X$ より $\Delta_X^{-1} = \Delta_X$。空集合については任意の $(x, y) \in X \times X$ で $(y, x) \notin \emptyset$ ゆえ $\emptyset^{-1} = \emptyset$（@def-02-01-empty-set）。全関係については $(x, y) \in X \times X \Leftrightarrow (y, x) \in X \times X$ ゆえ $(X \times X)^{-1} = X \times X$ である。

**(2)** 結合法則 @eq-04-01-rel-associativity を双方向包含（@prp-02-01-inclusion-properties の (2)）によって直接示す（なお $X = \emptyset$ のときは $X \times X = \emptyset$ ゆえ両辺とも $\emptyset$ となり一致する）。

* **$(T \circ S) \circ R \subseteq T \circ (S \circ R)$:** 任意の $(x, w) \in (T \circ S) \circ R$ をとる。@eq-04-01-composition-relation より、ある $y \in X$ が存在して $(x, y) \in R$ かつ $(y, w) \in T \circ S$ が成り立つ。さらに $(y, w) \in T \circ S$ に再び @eq-04-01-composition-relation を適用すると、ある $z \in X$ が存在して $(y, z) \in S$ かつ $(z, w) \in T$ が成り立つ。このとき $(x, y) \in R \land (y, z) \in S$ を満たす $y \in X$ が存在するので、@eq-04-01-composition-relation より $(x, z) \in S \circ R$ を得る。これと $(z, w) \in T$ をあわせると、$(x, z) \in S \circ R \land (z, w) \in T$ を満たす $z \in X$ が存在するので、再び @eq-04-01-composition-relation より $(x, w) \in T \circ (S \circ R)$ を得る。
* **$T \circ (S \circ R) \subseteq (T \circ S) \circ R$:** 任意の $(x, w) \in T \circ (S \circ R)$ をとる。@eq-04-01-composition-relation より、ある $z \in X$ が存在して $(x, z) \in S \circ R$ かつ $(z, w) \in T$ が成り立つ。さらに $(x, z) \in S \circ R$ より、ある $y \in X$ が存在して $(x, y) \in R$ かつ $(y, z) \in S$ が成り立つ。このとき $(y, z) \in S \land (z, w) \in T$ を満たす $z \in X$ が存在するので $(y, w) \in T \circ S$ を得、これと $(x, y) \in R$ から $y \in X$ の存在により $(x, w) \in (T \circ S) \circ R$ を得る。

以上より $(T \circ S) \circ R = T \circ (S \circ R)$ である。

次に単位律 @eq-04-01-rel-identity を示す。任意の $(x, z) \in X \times X$ に対し、
$$(x, z) \in \Delta_X \circ R \;\Leftrightarrow\; \exists y \in X,\; \bigl((x, y) \in R \land y = z\bigr)$$
である。もし $(x, y) \in R \land y = z$ なる $y \in X$ が存在すれば $(x, z) = (x, y) \in R$ であり、逆に $(x, z) \in R$ ならば $y = z \in X$ を選ぶことで $(x, y) \in R \land y = z$ が成り立つ。よって $\Delta_X \circ R = R$ である。まったく同様に、$(x, z) \in R \circ \Delta_X \Leftrightarrow \exists y \in X,\; (x = y \land (y, z) \in R) \Leftrightarrow (x, z) \in R$ より $R \circ \Delta_X = R$ を得る。空関係については、任意の $(x, z), (y, z)$ に対し $(y, z) \in \emptyset$ は偽（@def-02-01-empty-set）ゆえ、$\exists y \in X,\; ((x, y) \in R \land (y, z) \in \emptyset)$ はつねに偽となり $\emptyset \circ R = \emptyset$ である。$R \circ \emptyset = \emptyset$ も同様である。

**(3)** 任意の $(z, x) \in X \times X$ に対し、@eq-04-01-inverse-relation、@eq-04-01-composition-relation、および連言の交換法則（@thm-01-02-basic-laws の (3)）を用いると、
$$\begin{aligned}
(z, x) \in (S \circ R)^{-1}
&\;\Leftrightarrow\; (x, z) \in S \circ R \\
&\;\Leftrightarrow\; \exists y \in X,\; \bigl((x, y) \in R \land (y, z) \in S\bigr) \\
&\;\Leftrightarrow\; \exists y \in X,\; \bigl((z, y) \in S^{-1} \land (y, x) \in R^{-1}\bigr) \\
&\;\Leftrightarrow\; (z, x) \in R^{-1} \circ S^{-1}
\end{aligned}$$
を得る。よって $(S \circ R)^{-1} = R^{-1} \circ S^{-1}$ である。

**(4)**

* $R_1 \subseteq R_2$ と仮定し、任意の $(x, y) \in R_1^{-1}$ をとる。定義より $(y, x) \in R_1$ であり、$R_1 \subseteq R_2$ より $(y, x) \in R_2$、よって $(x, y) \in R_2^{-1}$ である。ゆえに $R_1^{-1} \subseteq R_2^{-1}$。
* $R_1 \subseteq R_2$ かつ $S_1 \subseteq S_2$ と仮定し、任意の $(x, z) \in S_1 \circ R_1$ をとる。定義よりある $y \in X$ が存在して $(x, y) \in R_1 \land (y, z) \in S_1$ が成り立つ。仮定より $(x, y) \in R_2 \land (y, z) \in S_2$ となるから $(x, z) \in S_2 \circ R_2$ である。ゆえに $S_1 \circ R_1 \subseteq S_2 \circ R_2$。
* 任意の $(x, y) \in X \times X$ に対し、
  $$(x, y) \in (R \cup S)^{-1} \Leftrightarrow (y, x) \in R \cup S \Leftrightarrow (y, x) \in R \lor (y, x) \in S \Leftrightarrow (x, y) \in R^{-1} \lor (x, y) \in S^{-1} \Leftrightarrow (x, y) \in R^{-1} \cup S^{-1}$$
  より $(R \cup S)^{-1} = R^{-1} \cup S^{-1}$。$\cap$ も $\lor$ を $\land$ に置き換えて同様である。補関係については、$(x, y) \in (R^c)^{-1} \Leftrightarrow (y, x) \in R^c \Leftrightarrow (y, x) \notin R \Leftrightarrow (x, y) \notin R^{-1} \Leftrightarrow (x, y) \in (R^{-1})^c$ より $(R^c)^{-1} = (R^{-1})^c$ である。

**(5)** $R \subseteq X \times X$ より $R\vert_X = R \cap (X \times X) = R$（@prp-02-02-subset-equivalences）。$B \subseteq A$ より $B \times B \subseteq A \times A$（@prp-02-03-cartesian-product-empty-and-subset の (2)）であるから、共通部分の結合法則（@thm-02-02-basic-laws の (3)）と @prp-02-02-subset-equivalences より
$$(R\vert_A)\vert_B = \bigl(R \cap (A \times A)\bigr) \cap (B \times B) = R \cap \bigl((A \times A) \cap (B \times B)\bigr) = R \cap (B \times B) = R\vert_B$$
を得る。また $(R\vert_A)^{-1}$ と $(R^{-1})\vert_A$ はともに $A \times A$ の部分集合であり、任意の $(x, y) \in A \times A$ に対して $(y, x) \in A \times A$ も成り立つから、$(x, y) \in (R\vert_A)^{-1} \Leftrightarrow (y, x) \in R\vert_A \Leftrightarrow (y, x) \in R \land (y, x) \in A \times A \Leftrightarrow (x, y) \in R^{-1} \land (x, y) \in A \times A \Leftrightarrow (x, y) \in (R^{-1})\vert_A$ となり、$(R\vert_A)^{-1} = (R^{-1})\vert_A$ である。さらに任意の $(x, y) \in A \times A$ に対し、$(x, y) \in \Delta_X\vert_A \Leftrightarrow (x, y) \in \Delta_X \land (x, y) \in A \times A \Leftrightarrow x = y \land x, y \in A \Leftrightarrow (x, y) \in \Delta_A$ ゆえ $\Delta_X\vert_A = \Delta_A$ である。

**(6)** $G_{\mathrm{id}_X} = \Delta_X$ は @def-03-01-basic-maps の (1) と @eq-04-01-diagonal の定義そのものである。次に $f, g: X \to X$ に対し、任意の $(x, z) \in X \times X$ をとる。合成写像の定義と値（@def-03-03-composition, @prp-03-03-composition-basic の (1), @eq-03-03-composition-value）、@eq-03-01-graph-value、および @eq-04-01-composition-relation より、
$$\begin{aligned}
(x, z) \in G_{g \circ f}
&\;\Leftrightarrow\; z = g(f(x)) \\
&\;\Leftrightarrow\; \exists y \in X,\; \bigl(y = f(x) \land z = g(y)\bigr) \\
&\;\Leftrightarrow\; \exists y \in X,\; \bigl((x, y) \in G_f \land (y, z) \in G_g\bigr) \\
&\;\Leftrightarrow\; (x, z) \in G_g \circ G_f
\end{aligned}$$
が成り立つ（2行目の $\Rightarrow$ は $y = f(x) \in X$ を選ぶことで成り立つ）。よって $G_{g \circ f} = G_g \circ G_f$ である。最後に $f: X \to X$ が全単射のとき、逆写像のグラフ反転（@thm-03-03-inverse-existence-uniqueness, @eq-03-03-inverse-graph）より、任意の $(y, x) \in X \times X$ に対し $(y, x) \in G_{f^{-1}} \Leftrightarrow (x, y) \in G_f \Leftrightarrow (y, x) \in (G_f)^{-1}$ であるから $G_{f^{-1}} = (G_f)^{-1}$ を得る。
:::

---

### 二項関係の4つの基本性質

ここから本節の核心である、二項関係の4つの基本性質——**反射律**・**対称律**・**反対称律**・**推移律**——を厳密に定義する。あわせて、反対称律と混同されやすい**非反射律**・**非対称律**も明確に定義して区別しておく。

::: {#def-04-01-fundamental-properties}
## 反射律・対称律・反対称律・推移律（および非反射律・非対称律）
集合 $X$ 上の二項関係 $R \subseteq X \times X$ が以下の各条件を満たすとき、それぞれ対応する名称で呼ぶ。

1. **反射律（reflexivity）:** $X$ のすべての元が自身と関係をもつこと。
   $$\forall x \in X,\; x \mathrel{R} x$$ {#eq-04-01-reflexive}
   この条件を満たすとき、$R$ は**反射的**（reflexive）であるという。
2. **対称律（symmetry）:** $x$ が $y$ と関係をもつならば、逆向きに $y$ も $x$ と関係をもつこと。
   $$\forall x, y \in X,\; \bigl(x \mathrel{R} y \Rightarrow y \mathrel{R} x\bigr)$$ {#eq-04-01-symmetric}
   この条件を満たすとき、$R$ は**対称的**（symmetric）であるという。
3. **反対称律（antisymmetry）:** $x$ から $y$ への関係と $y$ から $x$ への関係がともに成り立つならば、$x$ と $y$ が等しいこと。
   $$\forall x, y \in X,\; \bigl((x \mathrel{R} y \land y \mathrel{R} x) \Rightarrow x = y\bigr)$$ {#eq-04-01-antisymmetric}
   この条件を満たすとき、$R$ は**反対称的**（antisymmetric）であるという。
4. **推移律（transitivity）:** $x$ が $y$ と関係し、かつ $y$ が $z$ と関係するならば、$x$ が $z$ と関係すること。
   $$\forall x, y, z \in X,\; \bigl((x \mathrel{R} y \land y \mathrel{R} z) \Rightarrow x \mathrel{R} z\bigr)$$ {#eq-04-01-transitive}
   この条件を満たすとき、$R$ は**推移的**（transitive）であるという。

あわせて、次の2つの関連性質を定義する。

5. **非反射律（irreflexivity）:** $X$ のどの元も自身と関係をもたないこと。
   $$\forall x \in X,\; x \not R x$$ {#eq-04-01-irreflexive}
   この条件を満たすとき、$R$ は**非反射的**（irreflexive）であるという。
6. **非対称律（asymmetry）:** $x$ が $y$ と関係をもつならば、逆向きに $y$ は $x$ と関係をもたないこと。
   $$\forall x, y \in X,\; \bigl(x \mathrel{R} y \Rightarrow y \not R x\bigr)$$ {#eq-04-01-asymmetric}
   この条件を満たすとき、$R$ は**非対称的**（asymmetric）であるという。
:::

ある具体的な二項関係がこれらの性質を**満たさない**ことを証明するには、各定義の**否定**（反例の存在条件）を正確に書き下せることが不可欠である。1.3 節の量化子の否定法則（@thm-01-03-quantifier-negation）および含意を含む全称命題の否定（@cor-01-03-universal-implication-negation, @eq-01-03-neg-universal-implication）を適用すると、各性質の否定は次のようになる。

| 性質 | 成立条件 | 否定条件（成り立たないことの証明に挙げる反例） |
|---|---|---|
| **反射律** | $\forall x \in X,\; x \mathrel{R} x$ | $\exists x \in X,\; x \not R x$ |
| **対称律** | $\forall x, y \in X,\; (x \mathrel{R} y \Rightarrow y \mathrel{R} x)$ | $\exists x, y \in X,\; (x \mathrel{R} y \land y \not R x)$ |
| **反対称律** | $\forall x, y \in X,\; ((x \mathrel{R} y \land y \mathrel{R} x) \Rightarrow x = y)$ | $\exists x, y \in X,\; (x \mathrel{R} y \land y \mathrel{R} x \land x \neq y)$ |
| **推移律** | $\forall x, y, z \in X,\; ((x \mathrel{R} y \land y \mathrel{R} z) \Rightarrow x \mathrel{R} z)$ | $\exists x, y, z \in X,\; (x \mathrel{R} y \land y \mathrel{R} z \land x \not R z)$ |

::: {.callout-note}
## 反対称律の同値な読み替えと「非反射律・非対称律」との違い
1. **反対称律の対偶による言い換え:** 反対称律 @eq-04-01-antisymmetric は、対偶（@thm-01-02-contrapositive）およびド・モルガンの法則（@eq-01-02-demorgan）、含意の書き換え（@thm-01-02-implication-laws）を用いると、次の条件と論理的に同値である。
   $$\forall x, y \in X,\; \bigl((x \neq y \land x \mathrel{R} y) \Rightarrow y \not R x\bigr)$$
   すなわち反対称律は、**「相異なる2元 $x \neq y$ の間には双方向の矢印（$x \to y$ かつ $y \to x$）が存在しない」**ことを意味する。自己ループ（$x = y$ の場合の $x \mathrel{R} x$）の有無は一切制限しない。
2. **「非反射的」は「反射的でない」と異なる:** 「反射的でない」は $\exists x \in X,\; x \not R x$（自己ループを欠く元が**少なくとも1つ**ある）であるのに対し、「非反射的」は $\forall x \in X,\; x \not R x$（**すべての**元が自己ループをもたない）である。一部の元だけ自己ループをもつ関係は、反射的でも非反射的でもない。
3. **「反対称的」「非対称的」「対称的でない」の3者はすべて異なる:**
   * 反対称律は「$x \neq y$ のとき逆向き矢印を禁じる」（自己ループは許容する。例：$\le$）。
   * 非対称律は「$x = y$ も含めて逆向き矢印をすべて禁じる」（自己ループも禁止される。例：$<$）。
   * 「対称的でない」は「逆向き矢印を欠く組 $(x, y)$ が少なくとも1つある」にすぎない。
:::

4つの基本性質を有向グラフ上の矢印パターンと直積格子 $X \times X$ 上の配置で対比したものを @fig-04-01-four-properties に示す。

![二項関係の4つの基本性質（反射律・対称律・反対称律・推移律）の視覚的特徴](../../assets/figures/fig-04-01-four-properties.svg){#fig-04-01-four-properties}

<!-- FIGURE_SPEC
id: fig-04-01-four-properties
output: assets/figures/fig-04-01-four-properties.svg
type: svg
size: 960x540
description: |
  2×2 グリッドの4パネル構成で、反射律・対称律・反対称律・推移律のそれぞれについて「論理式」「有向グラフ上の特徴」「直積格子 X × X 上の特徴」を1枚にまとめて視覚化する。
  左上パネル「(1) 反射律: ∀x, x R x」:
    有向グラフ: 各頂点 x に必ず自己ループがある図（青実線ループ）。
    格子図: 対角線 y = x 上の全格子点が必ず塗られている図（Δ_X ⊆ R を強調）。
  右上パネル「(2) 対称律: x R y ⇒ y R x」:
    有向グラフ: x → y があれば必ず逆向きの y → x も対で存在する図（双方向矢印を強調）。
    格子図: 対角線 y = x に関して線対称に点が配置される図（(x, y) と (y, x) を点線で対称に結び R^{-1} = R と注記）。
  左下パネル「(3) 反対称律: (x R y ∧ y R x) ⇒ x = y」:
    有向グラフ: 相異なる頂点 x ≠ y の間で x → y があれば逆向き y → x は禁止（赤の × 印つき破線矢印）。一方、自己ループは許可（緑の ○ 印つきループ）。
    格子図: 対角線外の対称ペア (x, y) と (y, x) は同時には塗られない（一方が青丸なら対称位置に赤 ×）。対角線上の点は自由（R ∩ R^{-1} ⊆ Δ_X と注記）。
  右下パネル「(4) 推移律: (x R y ∧ y R z) ⇒ x R z」:
    有向グラフ: 3頂点 x, y, z で x → y と y → z の2本（青実線）があれば、近道矢印 x → z（濃い緑実線）が必ず存在する三角形の図（R ◦ R ⊆ R と注記）。
    下部に補助図として「2歩で行けるなら1歩でも行ける」と簡潔に添える。
labels:
  - "(1) 反射律"
  - "(2) 対称律"
  - "(3) 反対称律"
  - "(4) 推移律"
  - "Δ_X ⊆ R"
  - "R^{-1} = R"
  - "R ∩ R^{-1} ⊆ Δ_X"
  - "R ◦ R ⊆ R"
style_notes: "白背景、クリーンな学術図表スタイル。成立する矢印・点は青または緑、禁止される矢印・点は赤の破線と × 印で視覚的に明瞭に区別する。4パネルの枠と余白を均等に整える。"
-->

---

### 集合論的特徴づけと保存則

@fig-04-01-four-properties に書き添えた包含関係・等式は、単なる図的イメージではなく、前項で導入した対角集合 $\Delta_X$・逆関係 $R^{-1}$・関係の合成 $R \circ R$ による**厳密な必要十分条件**である。これを定理として証明しよう。

::: {#thm-04-01-set-theoretic-characterization}
## 基本性質の集合論的特徴づけ
集合 $X$ 上の任意の二項関係 $R \subseteq X \times X$ に対し、以下の同値がそれぞれ成り立つ。

1. $R$ が**反射的** $\;\Leftrightarrow\; \Delta_X \subseteq R$
2. $R$ が**対称的** $\;\Leftrightarrow\; R^{-1} \subseteq R \;\Leftrightarrow\; R^{-1} = R$
3. $R$ が**反対称的** $\;\Leftrightarrow\; R \cap R^{-1} \subseteq \Delta_X$
4. $R$ が**推移的** $\;\Leftrightarrow\; R \circ R \subseteq R$
5. $R$ が**非反射的** $\;\Leftrightarrow\; R \cap \Delta_X = \emptyset$
6. $R$ が**非対称的** $\;\Leftrightarrow\; R \cap R^{-1} = \emptyset \;\Leftrightarrow\; \bigl(R \text{ は非反射的かつ反対称的}\bigr)$
:::

::: {.proof}
各項目で集合の包含関係（@def-02-01-subset）、外延性の原理（@def-02-01-set-equality）、および直積集合の元の表現（@eq-02-03-pair-membership）を用いる。

**(1)** （$\Rightarrow$）$R$ が反射的であると仮定し、任意の $p \in \Delta_X$ をとる。@eq-04-01-diagonal よりある $x \in X$ が存在して $p = (x, x)$ と書ける。反射律（@eq-04-01-reflexive）より $(x, x) \in R$ であるから $p \in R$。よって $\Delta_X \subseteq R$ である。
（$\Leftarrow$）$\Delta_X \subseteq R$ と仮定し、任意の $x \in X$ をとる。@eq-04-01-diagonal より $(x, x) \in \Delta_X$ であるから、仮定より $(x, x) \in R$、すなわち $x \mathrel{R} x$ である。よって $R$ は反射的である。

**(2)** 「(a) $R$ が対称的」「(b) $R^{-1} \subseteq R$」「(c) $R^{-1} = R$」の3条件が互いに同値であることを、(a) $\Rightarrow$ (b) $\Rightarrow$ (c) $\Rightarrow$ (a) の循環で示す。

* **(a) $\Rightarrow$ (b):** $R$ が対称的であると仮定し、任意の $p \in R^{-1}$ をとる。$R^{-1} \subseteq X \times X$ よりある $x, y \in X$ で $p = (x, y)$ と書け、@eq-04-01-inverse-relation より $(y, x) \in R$、すなわち $y \mathrel{R} x$ である。対称律（@eq-04-01-symmetric）を $(y, x)$ に適用すると $x \mathrel{R} y$、すなわち $p = (x, y) \in R$ を得る。よって $R^{-1} \subseteq R$。
* **(b) $\Rightarrow$ (c):** $R^{-1} \subseteq R$ と仮定する。逆関係の単調性および対合律（@prp-04-01-relation-operation-properties の (4)・(1)）より、
  $$R = (R^{-1})^{-1} \subseteq R^{-1}$$
  も成り立つ。よって包含関係の反対称律（@prp-02-01-inclusion-properties の (2)）により $R^{-1} = R$ である。
* **(c) $\Rightarrow$ (a):** $R^{-1} = R$ と仮定し、任意の $x, y \in X$ に対し $x \mathrel{R} y$（すなわち $(x, y) \in R$）と仮定する。@eq-04-01-inverse-relation より $(y, x) \in R^{-1} = R$ であるから $y \mathrel{R} x$ を得る。よって $R$ は対称的である。

**(3)** （$\Rightarrow$）$R$ が反対称的であると仮定し、任意の $p \in R \cap R^{-1}$ をとる。ある $x, y \in X$ で $p = (x, y)$ と書け、共通部分の定義（@def-02-02-union-intersection）と @eq-04-01-inverse-relation より $(x, y) \in R$ かつ $(y, x) \in R$（すなわち $x \mathrel{R} y \land y \mathrel{R} x$）である。反対称律（@eq-04-01-antisymmetric）より $x = y$ を得るから、$p = (x, x) \in \Delta_X$ である。よって $R \cap R^{-1} \subseteq \Delta_X$。
（$\Leftarrow$）$R \cap R^{-1} \subseteq \Delta_X$ と仮定する。任意の $x, y \in X$ に対し $x \mathrel{R} y \land y \mathrel{R} x$ と仮定すると、$(x, y) \in R$ かつ $(x, y) \in R^{-1}$ より $(x, y) \in R \cap R^{-1}$ である。仮定より $(x, y) \in \Delta_X$ となるから、@eq-04-01-diagonal より $x = y$ を得る。よって $R$ は反対称的である。

**(4)** （$\Rightarrow$）$R$ が推移的であると仮定し、任意の $p \in R \circ R$ をとる。ある $x, z \in X$ で $p = (x, z)$ と書け、@eq-04-01-composition-relation よりある $y \in X$ が存在して $(x, y) \in R \land (y, z) \in R$（すなわち $x \mathrel{R} y \land y \mathrel{R} z$）を満たす。推移律（@eq-04-01-transitive）より $x \mathrel{R} z$、すなわち $p = (x, z) \in R$ を得る。よって $R \circ R \subseteq R$。
（$\Leftarrow$）$R \circ R \subseteq R$ と仮定する。任意の $x, y, z \in X$ に対し $x \mathrel{R} y \land y \mathrel{R} z$ と仮定すると、$(x, y) \in R \land (y, z) \in R$ となる $y \in X$ が存在するから、@eq-04-01-composition-relation より $(x, z) \in R \circ R$ である。仮定より $(x, z) \in R$、すなわち $x \mathrel{R} z$ を得る。よって $R$ は推移的である。

**(5)** 任意の $p \in X \times X$ に対し $p \in R \cap \Delta_X \Leftrightarrow \exists x \in X,\; (p = (x, x) \land (x, x) \in R)$ であるから、空集合の定義（@def-02-01-empty-set）および量化子の否定法則（@thm-01-03-quantifier-negation）より
$$R \cap \Delta_X = \emptyset \;\Leftrightarrow\; \neg\bigl(\exists x \in X,\; (x, x) \in R\bigr) \;\Leftrightarrow\; \forall x \in X,\; (x, x) \notin R$$
が成り立つ。右辺は非反射律 @eq-04-01-irreflexive そのものである。

**(6)** まず1つ目の同値「$R$ が非対称的 $\Leftrightarrow R \cap R^{-1} = \emptyset$」を示す。任意の $x, y \in X$ に対し、含意の否定（@thm-01-02-implication-laws の (2)）と @thm-01-03-quantifier-negation を用いると、
$$\begin{aligned}
R \cap R^{-1} = \emptyset
&\;\Leftrightarrow\; \neg\bigl(\exists x, y \in X,\; ((x, y) \in R \land (x, y) \in R^{-1})\bigr) \\
&\;\Leftrightarrow\; \forall x, y \in X,\; \neg\bigl(x \mathrel{R} y \land y \mathrel{R} x\bigr) \\
&\;\Leftrightarrow\; \forall x, y \in X,\; \bigl(x \mathrel{R} y \Rightarrow y \not R x\bigr)
\end{aligned}$$
となり、非対称律 @eq-04-01-asymmetric と同値である。

次に2つ目の同値「$R \cap R^{-1} = \emptyset \Leftrightarrow (R \text{ は非反射的かつ反対称的})$」を示す。(3) と (5) により右辺は「$R \cap \Delta_X = \emptyset \land R \cap R^{-1} \subseteq \Delta_X$」と同値であるから、この2条件との同値を示せばよい。

* **（$\Rightarrow$）:** $R \cap R^{-1} = \emptyset$ と仮定する。まず空集合の性質（@prp-02-01-empty-set-properties の (1)）より $R \cap R^{-1} = \emptyset \subseteq \Delta_X$ である。また、もし $p \in R \cap \Delta_X$ が存在すると仮定すると、$p = (x, x) \in R$ なる $x \in X$ がとれ、@eq-04-01-inverse-relation より $p = (x, x) \in R^{-1}$ も成り立つから $p \in R \cap R^{-1} = \emptyset$ となり矛盾する。よって背理法（@thm-01-04-inference-laws の (4)）により $R \cap \Delta_X = \emptyset$ である。
* **（$\Leftarrow$）:** $R \cap \Delta_X = \emptyset$ かつ $R \cap R^{-1} \subseteq \Delta_X$ と仮定する。@prp-02-02-subset-equivalences より $R \cap R^{-1} = (R \cap R^{-1}) \cap \Delta_X$ であり、共通部分の交換法則・結合法則・支配律（@thm-02-02-basic-laws の (2)・(3)・(7)）より
  $$R \cap R^{-1} = (R \cap \Delta_X) \cap R^{-1} = \emptyset \cap R^{-1} = \emptyset$$
  を得る。
:::

@thm-04-01-set-theoretic-characterization から直ちに、対称律と反対称律がともに成り立つ二項関係の構造と、基本性質の間の重要な論理的依存関係が導かれる。

::: {#cor-04-01-symmetric-and-antisymmetric}
## 対称律と反対称律が両立する関係
集合 $X$ 上の任意の二項関係 $R \subseteq X \times X$ に対し、以下が成り立つ。

1. $R$ が対称的かつ反対称的であるための必要十分条件は、$R \subseteq \Delta_X$ である。
2. $R$ が対称的かつ反対称的ならば、$R$ は推移的である（すなわち「対称律 $\land$ 反対称律 $\Rightarrow$ 推移律」が成り立つ）。
3. $R$ が反射的・対称的・反対称的であるための必要十分条件は、$R = \Delta_X$ である。
:::

::: {.proof}
**(1)** @thm-04-01-set-theoretic-characterization の (2)・(3) を用いる。

* **（$\Rightarrow$）:** $R$ が対称的かつ反対称的であると仮定すると、$R^{-1} = R$ かつ $R \cap R^{-1} \subseteq \Delta_X$ が成り立つ。したがって、べき等律（@thm-02-02-basic-laws の (1)）より $R = R \cap R = R \cap R^{-1} \subseteq \Delta_X$ を得る。
* **（$\Leftarrow$）:** $R \subseteq \Delta_X$ と仮定する。任意の $(x, y) \in R$ をとると $(x, y) \in \Delta_X$ ゆえ $x = y$ であり、したがって $(y, x) = (x, x) = (x, y) \in R$ が成り立つ。よって $R$ は対称的である。また、@prp-02-02-inclusion-and-operations の (1) および包含関係の推移律（@prp-02-01-inclusion-properties の (3)）より $R \cap R^{-1} \subseteq R \subseteq \Delta_X$ であるから、@thm-04-01-set-theoretic-characterization の (3) により $R$ は反対称的でもある。

**(2)** $R$ が対称的かつ反対称的であると仮定すると、(1) より $R \subseteq \Delta_X$ である。関係の合成の単調性と単位律（@prp-04-01-relation-operation-properties の (4)・(2)）より
$$R \circ R \subseteq \Delta_X \circ R = R$$
が成り立つから、@thm-04-01-set-theoretic-characterization の (4) により $R$ は推移的である（元で直接確かめても、$x \mathrel{R} y \land y \mathrel{R} z$ ならば $R \subseteq \Delta_X$ より $x = y = z$ ゆえ $(x, z) = (x, y) \in R$ となる）。

**(3)** @thm-04-01-set-theoretic-characterization の (1)（反射律 $\Leftrightarrow \Delta_X \subseteq R$）、(1)（対称律かつ反対称律 $\Leftrightarrow R \subseteq \Delta_X$）、および包含関係の反対称律（@prp-02-01-inclusion-properties の (2)）より、
$$\bigl(R \text{ が反射的・対称的・反対称的}\bigr) \;\Leftrightarrow\; \bigl(\Delta_X \subseteq R \land R \subseteq \Delta_X\bigr) \;\Leftrightarrow\; R = \Delta_X$$
を得る。
:::

@thm-04-01-set-theoretic-characterization を用いると、二項関係の操作（逆関係・制限・共通部分）のもとで4つの基本性質がどのように保存されるかを、簡潔かつ見通しよく証明できる。

::: {#prp-04-01-preservation-of-properties}
## 基本性質の保存則（逆関係・制限・共通部分）
集合 $X$ 上の二項関係について、以下が成り立つ。

1. **逆関係による保存:** $X$ 上の二項関係 $R$ が反射的・対称的・反対称的・推移的・非反射的・非対称的のいずれかの性質を満たすならば、逆関係 $R^{-1}$ も同じ性質を満たす。
2. **部分集合への制限による保存:** 部分集合 $A \subseteq X$ に対し、$X$ 上の二項関係 $R$ が反射的・対称的・反対称的・推移的・非反射的・非対称的のいずれかの性質を満たすならば、制限 $R\vert_A$ も $A$ 上の二項関係として同じ性質を満たす。
3. **共通部分による保存:** **空でない**添字集合 $\Lambda \neq \emptyset$ 上の $X$ 上の二項関係の族 $(R_\lambda)_{\lambda \in \Lambda}$ に対し、反射的・対称的・反対称的・推移的・非反射的・非対称的のいずれかの性質をすべての $\lambda \in \Lambda$ で $R_\lambda$ が満たすならば、共通部分
   $$R = \bigcap_{\lambda \in \Lambda} R_\lambda \subseteq X \times X$$
   も同じ性質を満たす。
:::

::: {.proof}
**(1)** @thm-04-01-set-theoretic-characterization と @prp-04-01-relation-operation-properties を用いる。

* **反射律:** $\Delta_X \subseteq R$ と仮定すると、@prp-04-01-relation-operation-properties の (1)・(4) より $\Delta_X = \Delta_X^{-1} \subseteq R^{-1}$ である。
* **対称律:** $R^{-1} = R$ ならば $(R^{-1})^{-1} = R = R^{-1}$ である。
* **反対称律:** $R \cap R^{-1} \subseteq \Delta_X$ と仮定すると、対合律（@prp-04-01-relation-operation-properties の (1)）と共通部分の交換法則より $R^{-1} \cap (R^{-1})^{-1} = R^{-1} \cap R = R \cap R^{-1} \subseteq \Delta_X$ である。
* **推移律:** $R \circ R \subseteq R$ と仮定すると、@prp-04-01-relation-operation-properties の (3)・(4) より
  $$R^{-1} \circ R^{-1} = (R \circ R)^{-1} \subseteq R^{-1}$$
  を得る。
* **非反射律:** $R \cap \Delta_X = \emptyset$ ならば、@prp-04-01-relation-operation-properties の (1)・(4) より $R^{-1} \cap \Delta_X = R^{-1} \cap \Delta_X^{-1} = (R \cap \Delta_X)^{-1} = \emptyset^{-1} = \emptyset$ である。
* **非対称律:** $R \cap R^{-1} = \emptyset$ ならば、上と同様に $R^{-1} \cap (R^{-1})^{-1} = R \cap R^{-1} = \emptyset$ である。

**(2)** 制限の定義（@eq-04-01-restriction-relation）と @prp-04-01-relation-operation-properties の (5) を用いる。

* **反射律:** $\Delta_X \subseteq R$ と仮定すると、$\Delta_A = \Delta_X\vert_A = \Delta_X \cap (A \times A) \subseteq R \cap (A \times A) = R\vert_A$（@prp-02-02-inclusion-and-operations の (3)）。
* **対称律:** $R^{-1} = R$ と仮定すると、$(R\vert_A)^{-1} = (R^{-1})\vert_A = R\vert_A$。
* **反対称律:** $R \cap R^{-1} \subseteq \Delta_X$ と仮定すると、$(R\vert_A) \cap (R\vert_A)^{-1} = R\vert_A \cap (R^{-1})\vert_A = (R \cap R^{-1}) \cap (A \times A) \subseteq \Delta_X \cap (A \times A) = \Delta_A$。
* **推移律:** 任意の $a, b, c \in A$ に対し $a \mathrel{(R\vert_A)} b \land b \mathrel{(R\vert_A)} c$ と仮定する。$A \subseteq X$ より $a, b, c \in X$ かつ $a \mathrel{R} b \land b \mathrel{R} c$ であるから、$R$ の推移律より $a \mathrel{R} c$、すなわち $(a, c) \in R$ を得る。さらに $a, c \in A$ より $(a, c) \in A \times A$ であるから $(a, c) \in R \cap (A \times A) = R\vert_A$、すなわち $a \mathrel{(R\vert_A)} c$ である。
* **非反射律:** $R \cap \Delta_X = \emptyset$ ならば $(R\vert_A) \cap \Delta_A = (R \cap \Delta_X) \cap (A \times A) = \emptyset \cap (A \times A) = \emptyset$。
* **非対称律:** $R \cap R^{-1} = \emptyset$ ならば $(R\vert_A) \cap (R\vert_A)^{-1} = (R \cap R^{-1}) \cap (A \times A) = \emptyset \cap (A \times A) = \emptyset$。

**(3)** $\Lambda \neq \emptyset$ ゆえ、@def-02-04-general-union-intersection により $R = \bigcap_{\lambda \in \Lambda} R_\lambda$ は外的な全体集合を固定せずに定まり、各 $\lambda \in \Lambda$ で $R_\lambda \subseteq X \times X$ かつ $\Lambda \neq \emptyset$ より $R \subseteq X \times X$ である。さらに任意の $x, y \in X$ に対し、
$$x \mathrel{R} y \;\Leftrightarrow\; \forall \lambda \in \Lambda,\; x \mathrel{R_\lambda} y$$
が成り立つ。

* **反射律:** 任意の $x \in X$ をとる。仮定よりすべての $\lambda \in \Lambda$ で $x \mathrel{R_\lambda} x$ が成り立つから、$x \mathrel{R} x$ である。
* **対称律:** 任意の $x, y \in X$ に対し $x \mathrel{R} y$ と仮定すると、すべての $\lambda \in \Lambda$ で $x \mathrel{R_\lambda} y$ である。各 $R_\lambda$ の対称律よりすべての $\lambda \in \Lambda$ で $y \mathrel{R_\lambda} x$ となるから、$y \mathrel{R} x$ である。
* **反対称律:** 任意の $x, y \in X$ に対し $x \mathrel{R} y \land y \mathrel{R} x$ と仮定する。$\Lambda \neq \emptyset$ よりある添字 $\lambda_0 \in \Lambda$ を1つ選ぶことができる（@def-02-01-empty-set）。すると $x \mathrel{R_{\lambda_0}} y \land y \mathrel{R_{\lambda_0}} x$ が成り立つから、$R_{\lambda_0}$ の反対称律により $x = y$ を得る。
* **推移律:** 任意の $x, y, z \in X$ に対し $x \mathrel{R} y \land y \mathrel{R} z$ と仮定すると、すべての $\lambda \in \Lambda$ で $x \mathrel{R_\lambda} y \land y \mathrel{R_\lambda} z$ である。各 $R_\lambda$ の推移律よりすべての $\lambda \in \Lambda$ で $x \mathrel{R_\lambda} z$ となるから、$x \mathrel{R} z$ である。
* **非反射律:** $\Lambda \neq \emptyset$ よりある $\lambda_0 \in \Lambda$ を選ぶ。任意の $x \in X$ に対し $R_{\lambda_0}$ の非反射律より $x \not R_{\lambda_0} x$ であるから、$R \subseteq R_{\lambda_0}$（@prp-02-04-basic-properties の (1)）の対偶により $x \not R x$ である。
* **非対称律:** 上の反対称律と非反射律の保存、および @thm-04-01-set-theoretic-characterization の (6) により直ちに従う。
:::

::: {.callout-note}
## 共通部分における $\Lambda \neq \emptyset$ の必要性と、和集合で保存されない性質
1. **なぜ @prp-04-01-preservation-of-properties の (3) で $\Lambda \neq \emptyset$ を仮定したのか:** 全体集合を $X \times X$ と固定して空な添字集合 $\Lambda = \emptyset$ の共通部分をとると、@prp-02-04-empty-index の (2) より $\bigcap_{\lambda \in \emptyset} R_\lambda = X \times X$（全関係）になる。全関係は反射律・対称律・推移律を常に満たすため、この3性質は $\Lambda = \emptyset$ でも保たれる。しかし $X \neq \emptyset$ のときは、任意の $a \in X$ に対して $(a, a) \in X \times X$ が成り立つため**非反射律**および**非対称律**は破れる。さらに $X$ が相異なる2元 $a \neq b$ をもつときは、$(a, b), (b, a) \in X \times X$ が成り立つため**反対称律**も破れる（証明で $\lambda_0 \in \Lambda$ を1つ選んだ箇所が本質的に使われている）。
2. **和集合 $R_1 \cup R_2$ では一般には保存されない:** 2つの二項関係の和集合 $R_1 \cup R_2$ は、反射律と対称律を保存するが、**反対称律と推移律は一般には保存しない**（演習問題 4 で具体反例を確認する）。一方、共通部分 $\bigcap_{\lambda \in \Lambda} R_\lambda$ が4性質すべてを保存する事実は、「ある関係 $R$ を含む最小の反射的・対称的・推移的関係（閉包）」を構成する際の基礎になる。
:::

---

### 具体例・反例と典型的な落とし穴

@exm-04-01-basic-relations で挙げた代表的な二項関係が、4つの基本性質のうちどれを満たしどれを満たさないかを一覧にして検証しよう。

::: {#exm-04-01-property-classification}
## 代表的な二項関係の4性質判定

| 台集合 $X$ | 二項関係 $R$ | 反射律 | 対称律 | 反対称律 | 推移律 |
|---|---|:-:|:-:|:-:|:-:|
| 任意の集合 $X$ | 対角集合（等号）$\Delta_X$ | ○ | ○ | ○ | ○ |
| $\mathbb{R}$ | 大小関係 $\le$ | ○ | × | ○ | ○ |
| $\mathbb{R}$ | 狭義の大小関係 $<$ | × | × | ○ | ○ |
| $\mathcal{P}(U)$（$U \neq \emptyset$） | 包含関係 $\subseteq$ | ○ | × | ○ | ○ |
| $\mathcal{P}(U)$（$U \neq \emptyset$） | 真部分集合 $\subsetneq$ | × | × | ○ | ○ |
| $\mathbb{N}$ | 整除関係 $a \mid b$ | ○ | × | ○ | ○ |
| $\mathbb{Z}$ | 整除関係 $a \mid b$ | ○ | × | **×** | ○ |
| $\mathbb{Z}$ | 法 $m$ 合同 $a \equiv_m b$（$m \in \mathbb{N}$） | ○ | ○ | × | ○ |
| $X$（相異なる2元以上をもつ） | 全関係 $X \times X$ | ○ | ○ | × | ○ |
| $X \neq \emptyset$ | 空関係 $\emptyset$ | × | ○ | ○ | ○ |
| $X = \emptyset$ | 空関係 $\emptyset$ | ○ | ○ | ○ | ○ |

主要な項目の検証を以下に記す（対角集合 $\Delta_X$ は @thm-04-01-set-theoretic-characterization と @prp-04-01-relation-operation-properties より4性質すべてを満たす）。

1. **実数の狭義大小関係 $<$（$\mathbb{R}$ 上）:**
   * **反射律 ×:** $0 < 0$ は偽（実は非反射的かつ非対称的である）。
   * **対称律 ×:** $0 < 1$ は真だが $1 < 0$ は偽。
   * **反対称律 ○:** 任意の $x, y \in \mathbb{R}$ に対し $x < y \land y < x$ はつねに偽であるから、含意の前件が偽（@def-01-01-implication）により $(x < y \land y < x) \Rightarrow x = y$ は空虚な真として成り立つ（@thm-04-01-set-theoretic-characterization の (6) で「非対称的 $\Rightarrow$ 反対称的」からも直ちに従う）。
   * **推移律 ○:** $x < y$ かつ $y < z$ ならば $x < z$。
2. **べき集合 $\mathcal{P}(U)$（$U \neq \emptyset$）上の包含関係 $\subseteq$:**
   * 反射律・反対称律・推移律の成立は、まさに 2.1 節の @prp-02-01-inclusion-properties の (1)・(2)・(3) そのものである。
   * **対称律 ×:** $U \neq \emptyset$ よりある $u \in U$ が存在し、$\emptyset \subseteq \{u\}$（@prp-02-01-empty-set-properties の (1)）だが $\{u\} \nsubseteq \emptyset$ である。
3. **$\mathbb{N}$ 上の整除関係 $D_{\mathbb{N}}$ と $\mathbb{Z}$ 上の整除関係 $D_{\mathbb{Z}}$ の決定的違い:**
   * **反射律 ○（双方）:** 任意の $a$ に対し $a = a \cdot 1$（$1 \in \mathbb{N} \subsetneq \mathbb{Z}$）より $a \mid a$（$\mathbb{Z}$ 上では $a = 0$ でも $0 = 0 \cdot 1$ で成立）。
   * **対称律 ×（双方）:** $2 \mid 4$（$4 = 2 \cdot 2$）だが $4 \nmid 2$。
   * **推移律 ○（双方）:** $a \mid b$ かつ $b \mid c$ ならば、ある $k, \ell$ が存在して $b = ak$ かつ $c = b\ell$ であるから $c = a(k\ell)$ となり $a \mid c$。
   * **反対称律（$\mathbb{N}$ 上は ○、$\mathbb{Z}$ 上は ×）:**
     * $\mathbb{N}$ 上では、$a \mid b$ かつ $b \mid a$ ならば $b = ak,\; a = b\ell$（$k, \ell \in \mathbb{N}$）より $a = a(k\ell)$、$a \ge 1$ で割って $k\ell = 1$ を得る。$k, \ell \in \mathbb{N}$ ゆえ $k = \ell = 1$ であり $a = b$ となる（反対称的）。
     * 一方 $\mathbb{Z}$ 上では、$-1 = 1 \cdot (-1)$ かつ $1 = (-1) \cdot (-1)$ より $1 \mid (-1)$ かつ $(-1) \mid 1$ であるが $1 \neq -1$ である（反対称的でない）。
4. **法 $m$ 合同 $R_{\equiv_m}$（$\mathbb{Z}$ 上、$m \in \mathbb{N}$）:**
   * **反射律 ○:** 任意の $a \in \mathbb{Z}$ に対し $a - a = 0 = m \cdot 0$ より $a \equiv_m a$。
   * **対称律 ○:** $a - b = mk$（$k \in \mathbb{Z}$）ならば $b - a = m(-k)$（$-k \in \mathbb{Z}$）より $b \equiv_m a$。
   * **推移律 ○:** $a - b = mk$ かつ $b - c = m\ell$（$k, \ell \in \mathbb{Z}$）ならば $a - c = (a - b) + (b - c) = m(k + \ell)$（$k + \ell \in \mathbb{Z}$）より $a \equiv_m c$。
   * **反対称律 ×:** $a = 0, b = m$ ととると $0 \equiv_m m$ かつ $m \equiv_m 0$ だが $m \in \mathbb{N}$ より $0 \neq m$ である（なお $m = 1$ のときは任意の $a, b \in \mathbb{Z}$ で $a - b = 1 \cdot (a - b)$ ゆえ $R_{\equiv_1} = \mathbb{Z} \times \mathbb{Z}$ であり、やはり $0 \neq 1$ により反対称律は破れる）。
:::

次に、二項関係の4つの基本性質を学ぶ際に最も陥りやすい**3つの落とし穴**（独立性・境界ケースと台集合依存性・古典的誤証明）を明確に整理しておこう。

::: {#exm-04-01-pitfalls-and-independence}
## 典型的な落とし穴：独立性・境界ケース・誤証明の解体

1. **「対称律」と「反対称律」は互いに否定ではない（独立な4パターン）:**
   集合 $X = \{1, 2, 3\}$ 上で次の4つの二項関係を考えると、対称律と反対称律の真偽の全4通りの組合せがすべて実現する。
   * **対称 ○・反対称 ○:** $R_1 = \Delta_X = \{(1, 1), (2, 2), (3, 3)\}$（あるいは $\emptyset$ や $\{(1, 1)\}$。@cor-04-01-symmetric-and-antisymmetric の (1) より、$R$ が対称的かつ反対称的 $\Leftrightarrow R \subseteq \Delta_X$）。
   * **対称 ○・反対称 ×:** $R_2 = \{(1, 2), (2, 1)\}$（$1 \mathrel{R_2} 2 \land 2 \mathrel{R_2} 1$ だが $1 \neq 2$）。
   * **対称 ×・反対称 ○:** $R_3 = \{(1, 2)\}$（$1 \mathrel{R_3} 2$ だが $2 \not R_3 1$。一方 $x \mathrel{R_3} y \land y \mathrel{R_3} x$ となる組は存在せず空虚な真で反対称的）。
   * **対称 ×・反対称 ×:** $R_4 = \{(1, 2), (2, 1), (1, 3)\}$（$(1, 3) \in R_4$ かつ $(3, 1) \notin R_4$ より対称律が破れ、$(1, 2), (2, 1) \in R_4$ かつ $1 \neq 2$ より反対称律も破れる）。

   なお、台集合が2元集合 $\{1, 2\}$ の場合には、対角成分以外の順序対が $(1, 2)$ と $(2, 1)$ の2個しかない。したがって反対称律が破れるためには $(1, 2), (2, 1)$ の両方が属する必要があり、その瞬間に自己ループの有無にかかわらず必ず対称的になってしまう。すなわち、2元集合上では「対称 ×・反対称 ×」は存在せず、全4通りを実現するには少なくとも3元が必要である。

2. **境界ケース（空集合 $X = \emptyset$・空関係 $R = \emptyset$）と台集合依存性:**
   * **$X = \emptyset$ のとき:** $X \times X = \emptyset$ ゆえ唯一の二項関係は $R = \emptyset$ である。@def-04-01-fundamental-properties の4つの条件はいずれも空集合上の全称命題であるため、@prp-02-01-vacuous-quantifiers の (1) により**反射律・対称律・反対称律・推移律のすべてが空虚な真として成り立つ**（さらに非反射律・非対称律も空虚な真として成り立つ）。
   * **$X \neq \emptyset$ のとき空関係 $R = \emptyset$:** $X \neq \emptyset$ よりある $x_0 \in X$ が存在し $(x_0, x_0) \notin \emptyset$ であるから、**反射律は成り立たない**。一方、**非反射律**は空集合の定義（@def-02-01-empty-set）により任意の $x \in X$ で $(x, x) \notin \emptyset$ が直接成り立つため真である。また、**対称律・反対称律・推移律・非対称律**は、いずれも含意の前件（$x \mathrel{\emptyset} y$ 等）がすべての元で偽であるため、@def-01-01-implication により**空虚な真として成り立つ**。
   * **同じグラフ $R$ でも台集合 $X$ で反射律が変わる:** $R = \{(1, 1)\}$ を考える。台集合を $X_1 = \{1\}$ とすれば $R = \Delta_{X_1}$ ゆえ反射的であるが、台集合を $X_2 = \{1, 2\}$ とすると $(2, 2) \notin R$ ゆえ反射的ではない。反射律の判定には必ず台集合 $X$ の確認が不可欠である。

3. **古典的誤証明「対称律かつ推移律 $\Rightarrow$ 反射律」の解体:**
   次の一見もっともらしい「証明」には致命的な論理の飛躍が潜んでいる。

   > **【誤った証明】** $X$ 上の二項関係 $R$ が対称律と推移律を満たすと仮定する。任意の $x \in X$ に対し、$x \mathrel{R} y$ を満たす $y \in X$ をとる。対称律より $y \mathrel{R} x$ が成り立つ。すると $x \mathrel{R} y$ かつ $y \mathrel{R} x$ であるから、推移律（$z = x$）より $x \mathrel{R} x$ を得る。よって $R$ は反射的である。

   * **誤りの核心:** 2文目の「$x \mathrel{R} y$ を満たす $y \in X$ をとる」というステップは、任意に固定した $x \in X$ に対して $\exists y \in X,\; x \mathrel{R} y$ が成り立つこと——すなわち関係全体として **$\forall x \in X,\; \exists y \in X,\; x \mathrel{R} y$（どの元 $x$ にも関係をもつ相手 $y$ が少なくとも1つ存在すること、左全域性）**——を無根拠に仮定してしまっている。
   * **反例（孤立点の存在）:** $X = \{1, 2\}$ 上で $R = \{(1, 1)\}$（あるいは空関係 $R = \emptyset$）をとる。$R = \{(1, 1)\}$ は $R^{-1} = R$ より対称的であり、$R \circ R = R \subseteq R$ より推移的でもある。しかし頂点 $2 \in X$ には $2 \mathrel{R} y$ となる $y \in X$ が1つも存在せず（孤立点）、$(2, 2) \notin R$ であるから反射的ではない。
   * **正しい定理への修正:** 誤証明の欠落条件を仮定として明示的に補えば、正しい命題が得られる：すなわち「$R$ が対称的かつ推移的であり、さらに**左全域性 $\forall x \in X,\; \exists y \in X,\; x \mathrel{R} y$** を満たすならば、$R$ は反射的である」（証明は演習問題 3 の (2)）。
:::

以上のように、対称律と反対称律の2性質だけ見れば4通りすべてが（3元以上の集合上で）実現する一方、4つの基本性質全体が互いに完全に独立なわけではない。@cor-04-01-symmetric-and-antisymmetric の (2) で証明した通り「**対称律 $\land$ 反対称律 $\Rightarrow$ 推移律**」という論理的依存関係が存在するため、4性質の真偽の組合せ $2^4 = 16$ 通りのうち「対称律 ○・反対称律 ○・推移律 ×」の2通り（反射律 ○／× の各1通り）はどの集合上でも実現不可能である（残りの14通りがいずれも3元集合 $X = \{1, 2, 3\}$ 上で実現することは、直後の補足表の具体例で直接確かめられる）。

::: {.callout-note collapse="true"}
## 補足：3元集合 $X = \{1, 2, 3\}$ 上で実現する14通りの組合せ一覧

$X = \{1, 2, 3\}$ および $\Delta_X = \{(1, 1), (2, 2), (3, 3)\}$ に対し、実現可能な全14通りの真偽パターンは、それぞれ以下の具体的な二項関係 $R \subseteq X \times X$ によって実現される（表中の反例・確認により各行の真偽を直接検証できる）。

| 反射 | 対称 | 反対称 | 推移 | $X = \{1, 2, 3\}$ 上の具体例 $R$ | 検証の要点 |
|:-:|:-:|:-:|:-:|---|---|
| ○ | ○ | ○ | ○ | $\Delta_X$ | 4性質すべて成立 |
| ○ | ○ | × | ○ | $\Delta_X \cup \{(1, 2), (2, 1)\}$ | $\{1, 2\}^2 \cup \{(3, 3)\}$ ゆえ推移的；$(1, 2), (2, 1)$ で反対称 × |
| ○ | ○ | × | × | $\Delta_X \cup \{(1, 2), (2, 1), (2, 3), (3, 2)\}$ | $(1, 2), (2, 3) \in R$ だが $(1, 3) \notin R$ で推移 × |
| ○ | × | ○ | ○ | $\Delta_X \cup \{(1, 2)\}$ | 非対角元は $(1, 2)$ のみゆえ反対称・推移 ○；$(2, 1) \notin R$ で対称 × |
| ○ | × | ○ | × | $\Delta_X \cup \{(1, 2), (2, 3)\}$ | $(1, 2), (2, 3) \in R$ だが $(1, 3) \notin R$ で推移 × |
| ○ | × | × | ○ | $\Delta_X \cup \{(1, 2), (2, 1), (1, 3), (2, 3)\}$ | $(\{1, 2\} \times X) \cup \{(3, 3)\}$ ゆえ推移的；$(3, 1) \notin R$ で対称 × |
| ○ | × | × | × | $\Delta_X \cup \{(1, 2), (2, 1), (1, 3)\}$ | $(2, 1), (1, 3) \in R$ だが $(2, 3) \notin R$ で推移 × |
| × | ○ | ○ | ○ | $\emptyset$ | $(1, 1) \notin R$ で反射 ×；他は空虚な真 |
| × | ○ | × | ○ | $\{(1, 1), (2, 2), (1, 2), (2, 1)\}$ | $\{1, 2\} \times \{1, 2\}$ ゆえ対称・推移 ○；$(3, 3) \notin R$ で反射 × |
| × | ○ | × | × | $\{(1, 2), (2, 1)\}$ | $(1, 2), (2, 1) \in R$ だが $(1, 1) \notin R$ で反射・推移 × |
| × | × | ○ | ○ | $\{(1, 2)\}$ | $R \cap R^{-1} = \emptyset$、$R \circ R = \emptyset$ ゆえ反対称・推移 ○ |
| × | × | ○ | × | $\{(1, 2), (2, 3)\}$ | $R \cap R^{-1} = \emptyset$ で反対称 ○；$(1, 3) \notin R$ で推移 × |
| × | × | × | ○ | $\{(1, 1), (2, 2), (1, 2), (2, 1), (1, 3), (2, 3)\}$ | $\{1, 2\} \times X$ ゆえ推移的；$(3, 3), (3, 1) \notin R$ で反射・対称 × |
| × | × | × | × | $\{(1, 2), (2, 1), (1, 3)\}$ | $(1, 1), (3, 1) \notin R$、$(1, 2), (2, 1) \in R$ で4性質すべて × |
:::

さらに @cor-04-01-symmetric-and-antisymmetric の (3) により、反射律・対称律・反対称律の3つをすべて同時に課すと、対角集合 $\Delta_X$（等号関係）のみに退化してしまう。したがって、等号よりも豊かな構造を捉えるには、**反射律と推移律**を共通の土台としたうえで**対称律**と**反対称律**のいずれか一方を選び取るのが自然であり、そこから数学で最も重要な2つの二項関係が立ち上がる。

* **反射律 ＋ 対称律 ＋ 推移律** $\longrightarrow$ **同値関係**（次節 4.2 節・4.3 節で厳密に定義し、同値類・商集合・集合の分割・写像の標準分解を展開する）
* **反射律 ＋ 反対称律 ＋ 推移律** $\longrightarrow$ **半順序関係（順序関係）**（4.4 節で厳密に定義し、全順序・極大／最大・上界／上限・整列集合を展開する）

対称律と反対称律の独立性、孤立点による誤証明の反例、および 4.2 節・4.4 節への見取り図を @fig-04-01-pitfalls-and-map に示す。

![対称律と反対称律の独立性・孤立点による誤証明の反例・次節以降への展開マップ](../../assets/figures/fig-04-01-pitfalls-and-map.svg){#fig-04-01-pitfalls-and-map}

<!-- FIGURE_SPEC
id: fig-04-01-pitfalls-and-map
output: assets/figures/fig-04-01-pitfalls-and-map.svg
type: svg
size: 960x480
description: |
  3パネル横並び構成で、4.1節の重要注意と次節以降への展望を視覚化する。
  左パネル「(a) 対称律と反対称律の4分類（X = {1, 2, 3} 上）」:
    台集合 X = {1, 2, 3} を固定し、2つの交差する円（左の円：対称的、右の円：反対称的）を長方形の全体枠内に描いたベン図。
    4領域それぞれに同一の台集合 X = {1, 2, 3} 上の具体例（本文の R_1〜R_4）のみを配置し、他の台集合の関係は混在させない:
      重なり（両方○）: R_1 = Δ_X, ∅（R ⊆ Δ_X ⇒ 推移的）
      左のみ（対称○・反対称×）: R_2 = {(1, 2), (2, 1)}
      右のみ（対称×・反対称○）: R_3 = {(1, 2)}
      外側（両方×）: R_4 = {(1, 2), (2, 1), (1, 3)}
    枠外下部に「2元集合では外側が空（全4通りには3元以上が必要）」と注記する。
  中央パネル「(b) 対称＋推移 ⇏ 反射（孤立点の反例）」:
    X = {1, 2} 上の R = {(1, 1)} の有向グラフを描く。頂点 1 には青の自己ループ (1, 1) があり、頂点 2 は赤破線の枠で囲んで「孤立点: ∃y, 2 R y が偽！」と明示する。下に「対称律＋推移律＋左全域性（∀x ∈ X, ∃y ∈ X, x R y）があれば反射律が従う」と補足。
  右パネル「(c) 第4章の展開マップ」:
    上段に「反射律 ＋ 推移律」を共通の土台ボックスとして置き、そこから左右2方向へ矢印を分岐させる:
      左ルート「＋ 対称律」→ 青ボックス「同値関係（4.2〜4.3 節）：同値類・商集合・分割・普遍性」
      右ルート「＋ 反対称律」→ 緑ボックス「順序関係（4.4 節）：半順序・全順序・上限・整列集合」
labels:
  - "(a) 対称律と反対称律の4分類"
  - "(b) 対称＋推移 ⇏ 反射の反例"
  - "(c) 第4章の展開マップ"
  - "対称的"
  - "反対称的"
  - "R ⊆ Δ_X"
  - "反射律 ＋ 推移律"
  - "＋ 対称律 → 同値関係（4.2〜4.3 節）"
  - "＋ 反対称律 → 順序関係（4.4 節）"
style_notes: "白背景、クリーンな学術図表スタイル。左パネルは淡い青・淡い緑のベン図、中央パネルは孤立点 2 を赤系で強調、右パネルはフローチャート風にして第4章の全体像が一目でわかるようにする。"
-->

---

### 演習問題

1. 集合 $X = \{1, 2, 3\}$ 上の2つの二項関係を
   $$R = \bigl\{(1, 1),\; (2, 2),\; (3, 3),\; (1, 2),\; (2, 3)\bigr\}, \qquad S = \bigl\{(1, 2),\; (2, 1),\; (2, 3)\bigr\}$$
   と定める。
   1. $R$ および $S$ について、反射律・対称律・反対称律・推移律のそれぞれが成り立つか判定せよ（成り立たない場合は具体的な反例を挙げること）。
   2. 逆関係 $R^{-1}, S^{-1}$、合成 $S \circ R$ および $R \circ S$、ならびに $A = \{1, 2\}$ への制限 $R\vert_A, S\vert_A$ をすべて外延的記法で求めよ。特に $S \circ R \neq R \circ S$（関係の合成の非可換性）を確認せよ。
   3. $R$ に最小限の順序対を追加して推移的になるようにした関係 $R'$ を求めよ。

2. 以下の各集合 $X$ 上の二項関係 $R$ について、反射律・対称律・反対称律・推移律のそれぞれが成り立つか判定し、証明または具体的な反例を与えよ。
   1. $X = \mathbb{Z}$、$x \mathrel{R} y \;\Leftrightarrow\; |x - y| \le 1$
   2. $X = \mathbb{R}$、$x \mathrel{R} y \;\Leftrightarrow\; x - y \in \mathbb{Q}$
   3. $X = \mathbb{R} \times \mathbb{R}$、$(x_1, y_1) \mathrel{R} (x_2, y_2) \;\Leftrightarrow\; (x_1 < x_2) \lor (x_1 = x_2 \land y_1 \le y_2)$
   4. $X = \mathcal{P}(\{1, 2, 3\})$、$A \mathrel{R} B \;\Leftrightarrow\; A \cap B \neq \emptyset$

3. 集合 $X$ 上の二項関係 $R \subseteq X \times X$ について、以下の2命題を証明せよ。
   1. $R$ が非反射的かつ推移的ならば、$R$ は非対称的である（したがって特に、推移的な関係においては「非反射的 $\Leftrightarrow$ 非対称的」が成り立つ）。
   2. $R$ が対称的かつ推移的であり、さらに $\forall x \in X,\; \exists y \in X,\; x \mathrel{R} y$（左全域性）を満たすならば、$R$ は反射的である。

4. （和集合・合成と4つの基本性質）集合 $X$ 上の2つの二項関係 $R, S \subseteq X \times X$ について、以下を示せ。
   1. $R$ と $S$ がともに反射的（あるいはともに対称的）ならば、和集合 $R \cup S$ もそれぞれ反射的（あるいは対称的）であることを証明せよ。一方、$R, S$ がともに反対称的かつ推移的であっても、$R \cup S$ は反対称的でなく推移的でもない場合があることを具体的な反例によって示せ。
   2. $R$ と $S$ がともに対称的であるとき、合成 $S \circ R$ が対称的であるための必要十分条件は $S \circ R = R \circ S$ であることを証明せよ。

5. （補関係と4つの基本性質）集合 $X$ 上の二項関係 $R \subseteq X \times X$ とその補関係 $R^c = (X \times X) \setminus R$ について、以下を示せ。
   1. $R$ が反射的 $\;\Leftrightarrow\; R^c$ が非反射的。
   2. $R$ が対称的 $\;\Leftrightarrow\; R^c$ が対称的。
   3. 反対称律および推移律は、一般には補関係 $R^c$ によって保存されないことを、それぞれ具体的な反例を挙げて示せ。

6. （写像による二項関係の引き戻し）写像 $f: X \to Y$ と、集合 $Y$ 上の二項関係 $S \subseteq Y \times Y$ が与えられているとする。このとき、$X$ 上の二項関係 $f^*(S) \subseteq X \times X$ を
   $$f^*(S) = \bigl\{(x_1, x_2) \in X \times X \;\big|\; f(x_1) \mathrel{S} f(x_2)\bigr\}$$
   によって定める（$f^*(S)$ を $f$ による $S$ の**引き戻し**という）。
   1. $S$ が反射的・対称的・推移的のいずれかの性質を満たすならば、$f^*(S)$ も同じ性質を満たすことを証明せよ。
   2. $S$ が反対称的であり、さらに $f$ が**単射**（@def-03-03-injective-surjective-bijective）ならば、$f^*(S)$ も反対称的であることを証明せよ。
   3. 特に $S = \Delta_Y$ とおいた二項関係 $R_f = f^*(\Delta_Y) = \{(x_1, x_2) \in X \times X \mid f(x_1) = f(x_2)\}$ は、反射律・対称律・推移律をすべて満たし、さらに「$R_f$ が反対称的である $\Leftrightarrow$ $f$ が単射である」が成り立つことを証明せよ。

::: {.callout-tip collapse="true"}
## ヒント・解答方針

**問1**

* **(1)**
  * $R$: **反射律 ○**（$(1, 1), (2, 2), (3, 3) \in R$）、**対称律 ×**（$(1, 2) \in R$ だが $(2, 1) \notin R$）、**反対称律 ○**（$R \cap R^{-1} = \Delta_X \subseteq \Delta_X$）、**推移律 ×**（$(1, 2) \in R$ かつ $(2, 3) \in R$ だが $(1, 3) \notin R$）。
  * $S$: **反射律 ×**（$(1, 1) \notin S$）、**対称律 ×**（$(2, 3) \in S$ だが $(3, 2) \notin S$）、**反対称律 ×**（$(1, 2), (2, 1) \in S$ かつ $1 \neq 2$）、**推移律 ×**（$(1, 2), (2, 1) \in S$ だが $(1, 1) \notin S$、あるいは $(1, 2), (2, 3) \in S$ だが $(1, 3) \notin S$）。
* **(2)**
  * $R^{-1} = \{(1, 1), (2, 2), (3, 3), (2, 1), (3, 2)\}$、$S^{-1} = \{(2, 1), (1, 2), (3, 2)\}$。
  * $S \circ R$（先に $R$、次に $S$）: $1 \xrightarrow{R} 1 \xrightarrow{S} 2$、$1 \xrightarrow{R} 2 \xrightarrow{S} 1, 3$、$2 \xrightarrow{R} 2 \xrightarrow{S} 1, 3$ より
    $$S \circ R = \bigl\{(1, 1),\; (1, 2),\; (1, 3),\; (2, 1),\; (2, 3)\bigr\}$$
  * $R \circ S$（先に $S$、次に $R$）: $1 \xrightarrow{S} 2 \xrightarrow{R} 2, 3$、$2 \xrightarrow{S} 1 \xrightarrow{R} 1, 2$、$2 \xrightarrow{S} 3 \xrightarrow{R} 3$ より
    $$R \circ S = \bigl\{(1, 2),\; (1, 3),\; (2, 1),\; (2, 2),\; (2, 3)\bigr\}$$
  * $(1, 1) \in S \circ R$ かつ $(1, 1) \notin R \circ S$ ゆえ $S \circ R \neq R \circ S$。
  * 制限: $R\vert_A = \{(1, 1), (2, 2), (1, 2)\}$、$S\vert_A = \{(1, 2), (2, 1)\}$。
* **(3)** 欠けている推移対は $(1, 3)$ のみであり、$R' = R \cup \{(1, 3)\} = \{(1, 1), (2, 2), (3, 3), (1, 2), (2, 3), (1, 3)\}$ は $X$ 上の通常の大小関係 $\le$ に一致するため推移的である。

**問2**

* **(1)** **反射律 ○**（$|x - x| = 0 \le 1$）、**対称律 ○**（$|y - x| = |x - y| \le 1$）、**反対称律 ×**（$|0 - 1| = 1 \le 1$ かつ $|1 - 0| = 1 \le 1$ だが $0 \neq 1$）、**推移律 ×**（$|0 - 1| \le 1$ かつ $|1 - 2| \le 1$ だが $|0 - 2| = 2 > 1$）。
* **(2)** **反射律 ○**（$x - x = 0 \in \mathbb{Q}$）、**対称律 ○**（$x - y \in \mathbb{Q} \Rightarrow y - x = -(x - y) \in \mathbb{Q}$）、**反対称律 ×**（$0 - 1 = -1 \in \mathbb{Q}$ かつ $1 - 0 = 1 \in \mathbb{Q}$ だが $0 \neq 1$）、**推移律 ○**（$x - y \in \mathbb{Q} \land y - z \in \mathbb{Q} \Rightarrow x - z = (x - y) + (y - z) \in \mathbb{Q}$）。
* **(3)** （4.4 節で扱う順序関係のうち、平面上の**辞書式順序**の例である。）**反射律 ○**（$x_1 = x_1 \land y_1 \le y_1$）、**対称律 ×**（$(0, 0) \mathrel{R} (1, 0)$ だが $(1, 0) \not R (0, 0)$）、**反対称律 ○**（$(x_1, y_1) \mathrel{R} (x_2, y_2)$ かつ $(x_2, y_2) \mathrel{R} (x_1, y_1)$ なら、$x_1 < x_2$ と $x_2 < x_1$ は同時に成り立たず $x_1 = x_2$ となるしかなく、続いて $y_1 \le y_2$ かつ $y_2 \le y_1$ より $y_1 = y_2$ を得る）、**推移律 ○**（$x_1 < x_2$ か $x_1 = x_2$ か、および $x_2 < x_3$ か $x_2 = x_3$ かの4通りの場合分けで直接確認できる）。
* **(4)** **反射律 ×**（$\emptyset \cap \emptyset = \emptyset$ より $\emptyset \not R \emptyset$）、**対称律 ○**（$A \cap B = B \cap A$ より $A \cap B \neq \emptyset \Rightarrow B \cap A \neq \emptyset$）、**反対称律 ×**（$A = \{1\},\; B = \{1, 2\}$ とすると $A \cap B = \{1\} \neq \emptyset$ より $A \mathrel{R} B$ かつ $B \mathrel{R} A$ だが $A \neq B$）、**推移律 ×**（$A = \{1\},\; B = \{1, 2\},\; C = \{2\}$ とすると $A \cap B = \{1\} \neq \emptyset$ かつ $B \cap C = \{2\} \neq \emptyset$ だが $A \cap C = \emptyset$）。

**問3**

* **(1)** $R$ が非反射的かつ推移的であると仮定し、任意の $x, y \in X$ に対し $x \mathrel{R} y$ と仮定する。背理法（@thm-01-04-inference-laws の (4)）のため $y \mathrel{R} x$ と仮定すると、$x \mathrel{R} y \land y \mathrel{R} x$ に推移律（$z = x$）を適用して $x \mathrel{R} x$ を得るが、これは非反射律（$x \not R x$）に矛盾する。よって $y \not R x$ であり、$R$ は非対称的である（なお、逆向きの「非対称的 $\Rightarrow$ 非反射的」は推移律なしでも @thm-04-01-set-theoretic-characterization の (6) からつねに成り立つため、推移的な関係では非反射律と非対称律が同値となる）。
* **(2)** 任意の $x \in X$ をとる。左全域性の仮定より、ある $y \in X$ が存在して $x \mathrel{R} y$ が成り立つ。$R$ の対称律より $y \mathrel{R} x$ である。よって $x \mathrel{R} y \land y \mathrel{R} x$ が成り立つから、$R$ の推移律（$z = x$）により $x \mathrel{R} x$ を得る。$x \in X$ は任意であったから $R$ は反射的である（なお $X = \emptyset$ のときは空虚な真としてそのまま成り立つ）。

**問4**

* **(1)** **反射律の保存:** $\Delta_X \subseteq R$（および $\Delta_X \subseteq S$）より $\Delta_X \subseteq R \subseteq R \cup S$ ゆえ、@thm-04-01-set-theoretic-characterization の (1) より $R \cup S$ は反射的（実は一方だけでも反射的なら和集合も反射的）。
  **対称律の保存:** $R^{-1} = R$ かつ $S^{-1} = S$ と仮定すると、@prp-04-01-relation-operation-properties の (4) より $(R \cup S)^{-1} = R^{-1} \cup S^{-1} = R \cup S$ ゆえ、@thm-04-01-set-theoretic-characterization の (2) より $R \cup S$ は対称的である。
  **反対称律・推移律の不保存の反例:** $X = \{1, 2\}$ 上で $R = \{(1, 2)\}$、$S = \{(2, 1)\}$ とおく。$R, S$ はいずれも $R \cap R^{-1} = \emptyset \subseteq \Delta_X$、$R \circ R = \emptyset \subseteq R$（$S$ も同様）より反対称的かつ推移的である。しかし $R \cup S = \{(1, 2), (2, 1)\}$ は $(1, 2), (2, 1) \in R \cup S$（$1 \neq 2$）ゆえ反対称的でなく、また $(1, 2), (2, 1) \in R \cup S$ なのに $(1, 1) \notin R \cup S$ ゆえ推移的でもない。
* **(2)** $R, S$ がともに対称的、すなわち $R^{-1} = R$ かつ $S^{-1} = S$（@thm-04-01-set-theoretic-characterization の (2)）と仮定する。反準同型律（@prp-04-01-relation-operation-properties の (3)）より、
  $$(S \circ R)^{-1} = R^{-1} \circ S^{-1} = R \circ S$$
  が成り立つ。したがって @thm-04-01-set-theoretic-characterization の (2) を $S \circ R$ に適用すると、
  $$S \circ R \text{ が対称的} \;\Leftrightarrow\; (S \circ R)^{-1} = S \circ R \;\Leftrightarrow\; R \circ S = S \circ R$$
  を得る。

**問5**

* **(1)** @thm-04-01-set-theoretic-characterization の (1)・(5) と、全体集合 $X \times X$ における包含の特徴づけ（@prp-02-02-subset-equivalences および @prp-02-02-inclusion-and-operations の (4)：$A \setminus B = A \cap B^c$）を用いると、
  $$\Delta_X \subseteq R \;\Leftrightarrow\; \Delta_X \setminus R = \emptyset \;\Leftrightarrow\; \Delta_X \cap R^c = \emptyset \;\Leftrightarrow\; R^c \cap \Delta_X = \emptyset$$
  となる。よって「$R$ が反射的 $\Leftrightarrow R^c$ が非反射的」である。
* **(2)** @prp-04-01-relation-operation-properties の (4) より $(R^c)^{-1} = (R^{-1})^c$ である。全体集合 $X \times X$ における補集合の二重補集合法則（@thm-02-02-basic-laws の (9)）より、任意の $A, B \subseteq X \times X$ に対し $A = B \Leftrightarrow A^c = B^c$ が成り立つから、
  $$R^{-1} = R \;\Leftrightarrow\; (R^{-1})^c = R^c \;\Leftrightarrow\; (R^c)^{-1} = R^c$$
  を得る。よって @thm-04-01-set-theoretic-characterization の (2) より「$R$ が対称的 $\Leftrightarrow R^c$ が対称的」である。
* **(3)**
  * **反対称律の不保存:** $X = \{1, 2\}$ 上で $R = \emptyset$（または $R = \Delta_X$）は反対称的だが、$R^c = X \times X$（または $\{(1, 2), (2, 1)\}$）は $(1, 2), (2, 1) \in R^c$ かつ $1 \neq 2$ ゆえ反対称的でない。
  * **推移律の不保存:** $X = \{1, 2, 3\}$ 上で $R = \{(1, 3)\}$ は $R \circ R = \emptyset \subseteq R$ ゆえ推移的である。しかし補関係 $R^c = (X \times X) \setminus \{(1, 3)\}$ には $(1, 2) \in R^c$ かつ $(2, 3) \in R^c$ が属するにもかかわらず $(1, 3) \notin R^c$ であるから、$R^c$ は推移的ではない。

**問6**

* **(1)**
  * **反射律:** $S$ が反射的と仮定する。任意の $x \in X$ に対し $f(x) \in Y$ であるから $f(x) \mathrel{S} f(x)$ であり、よって $x \mathrel{f^*(S)} x$ である。
  * **対称律:** $S$ が対称的と仮定する。任意の $x_1, x_2 \in X$ に対し $x_1 \mathrel{f^*(S)} x_2$ ならば $f(x_1) \mathrel{S} f(x_2)$ であり、$S$ の対称律より $f(x_2) \mathrel{S} f(x_1)$、よって $x_2 \mathrel{f^*(S)} x_1$ である。
  * **推移律:** $S$ が推移的と仮定する。任意の $x_1, x_2, x_3 \in X$ に対し $x_1 \mathrel{f^*(S)} x_2 \land x_2 \mathrel{f^*(S)} x_3$ ならば $f(x_1) \mathrel{S} f(x_2) \land f(x_2) \mathrel{S} f(x_3)$ であり、$S$ の推移律より $f(x_1) \mathrel{S} f(x_3)$、よって $x_1 \mathrel{f^*(S)} x_3$ である。
* **(2)** $S$ が反対称的かつ $f$ が単射であると仮定する。任意の $x_1, x_2 \in X$ に対し $x_1 \mathrel{f^*(S)} x_2 \land x_2 \mathrel{f^*(S)} x_1$ と仮定すると、定義より $f(x_1) \mathrel{S} f(x_2) \land f(x_2) \mathrel{S} f(x_1)$ である。$S$ の反対称律より $f(x_1) = f(x_2)$ を得、さらに $f$ の単射性（@eq-03-03-injective）により $x_1 = x_2$ を得る。よって $f^*(S)$ は反対称的である。
* **(3)** 対角集合 $\Delta_Y$ は反射的・対称的・反対称的・推移的であるから、(1) より $R_f = f^*(\Delta_Y)$ は反射的・対称的・推移的である。さらに $f$ が単射ならば (2) より $R_f$ は反対称的である。逆に $R_f$ が反対称的であると仮定し、任意の $x_1, x_2 \in X$ に対し $f(x_1) = f(x_2)$ と仮定する。すると $f(x_2) = f(x_1)$ も成り立つから $x_1 \mathrel{R_f} x_2 \land x_2 \mathrel{R_f} x_1$ であり、$R_f$ の反対称律により $x_1 = x_2$ を得る。よって $f$ は単射である。
:::
