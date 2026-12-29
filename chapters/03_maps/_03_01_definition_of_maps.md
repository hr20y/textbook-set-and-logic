## 写像の定義とグラフ

### 導入

第2章では集合そのものの構造と演算（包含、和・交・差・補、べき集合、順序対、直積集合、添字付き集合族）を学んだ。しかし、現代数学において集合を単独で調べることはむしろ少なく、**2つの集合の間の関係づけや変換**を調べることこそが中心的な主題となる。その最も基本的な道具が**写像**（map / mapping）である。

高校数学では、関数 $y = f(x)$ を「$x$ の値を1つ決めると、それに応じて $y$ の値がただ一つ決まる規則」のように直感的に理解してきた。しかし、大学数学で一般の集合（数に限らず、集合の集合や図形、命題など）の間の写像を厳密に扱うには、「規則」「決まる」といった日常語に頼ることはできない。たとえば、「数式で書き表せない対応は写像なのか」「定義域が空集合 $\emptyset$ のとき写像は存在するのか」「2つの写像が等しいとはどういうことか」といった問いは、厳密な定義なしには正確に答えられない。

そこで本節では、2.3 節までに導入した**直積集合**・**順序対**・**部分集合**・**順序 $3$ 組**と、1.3 節の**一意存在量化子**（$\exists!$）のみを用いて、**対応**と**グラフ**の概念から写像を完全に集合論の言葉だけで定義する。なお、本節の写像の定義および基本命題は 2.3 節までの概念のみを用い 2.4 節（添字付き集合族）には依存しないため論理的循環は生じず、節の後半では 2.4 節で予告した「添字付き集合族の写像としての厳密な位置づけ」を正式に回収する。

---

### 対応とグラフによる写像の定義

直感的な「規則」を集合論の対象として捉え直す鍵は、入力 $x \in X$ と出力 $y \in Y$ の組 $(x, y) \in X \times Y$ をすべて集めた**グラフ**に注目することにある。まず、出力が1つに定まらない場合や出力が存在しない場合も含む、より一般的な概念である**対応**を導入しよう。

::: {#def-03-01-correspondence}
## 対応とグラフ
2つの集合 $X, Y$ と、直積集合 $X \times Y$ の部分集合 $G \subseteq X \times Y$ からなる順序 $3$ 組（@def-02-03-finite-cartesian-product）
$$\Gamma = (X, Y, G)$$
を、$X$ から $Y$ への**対応**（correspondence）といい、$G$ をこの対応の**グラフ**（graph）という。
:::

対応 $\Gamma = (X, Y, G)$ においては、ある $x \in X$ に対して $(x, y) \in G$ となる $y \in Y$ が存在しなくてもよく、逆に複数存在してもよい。この対応に「$X$ の**すべての**元 $x$ に対して、対応する $y \in Y$ が**ただ一つ**存在する」という条件を課したものが**写像**である。

::: {#def-03-01-map}
## 写像・定義域・終域・値・値域
2つの集合 $X, Y$ の間の対応 $f = (X, Y, G)$（ここで $G \subseteq X \times Y$）が、一意存在量化子（@def-01-03-unique-existence）による条件
$$\forall x \in X,\; \exists! y \in Y,\; (x, y) \in G$$ {#eq-03-01-map-condition}
を満たすとき、$f$ を $X$ から $Y$ への**写像**（map / mapping、または**関数** function）といい、
$$f: X \to Y \qquad \text{または} \qquad X \xrightarrow{\;f\;} Y$$
と表記する。

@def-01-03-unique-existence（@eq-01-03-unique-existence）により、条件 @eq-03-01-map-condition は次の2条件の連言と同値である。

1. **存在性（全域性）:** すべての $x \in X$ に対し、ある $y \in Y$ が存在して $(x, y) \in G$ が成り立つ。
   $$\forall x \in X,\; \exists y \in Y,\; (x, y) \in G$$
2. **一意性（一価性）:** 任意の $x \in X$ と任意の $y_1, y_2 \in Y$ に対し、$(x, y_1) \in G$ かつ $(x, y_2) \in G$ ならば $y_1 = y_2$ が成り立つ。
   $$\forall x \in X,\; \forall y_1, y_2 \in Y,\; \bigl((x, y_1) \in G \land (x, y_2) \in G \Rightarrow y_1 = y_2\bigr)$$

写像 $f = (X, Y, G)$ に対し、以下の用語と記号を定める。

* **定義域（domain / 始域）:** $X$ を $f$ の**定義域**といい、$\operatorname{dom}(f) = X$ と書く。
* **終域（codomain / 値域の候補空間）:** $Y$ を $f$ の**終域**といい、$\operatorname{cod}(f) = Y$ と書く。
* **グラフ（graph）:** $G$ を $f$ の**グラフ**といい、$G_f$ と書く。
* **値（value）:** 各 $x \in X$ に対し、$(x, y) \in G_f$ を満たすただ一つの $y \in Y$ を、$x$ における $f$ の**値**（または $x$ の $f$ による像）といい、$f(x)$ と書く。また、個々の元 $x \in X$ が値 $f(x) \in Y$ へ送られる様子を矢印 $\mapsto$ を用いて $x \mapsto f(x)$ と表す。
* **値域（range / 像 image）:** 写像 $f$ が実際に取る値全体からなる $Y$ の部分集合を $f$ の**値域**（または**像**）といい、内包的記法（@eq-02-01-set-builder）により
  $$\operatorname{Im}(f) = \{y \in Y \mid \exists x \in X,\; y = f(x)\}$$ {#eq-03-01-image}
  と定義する（慣用的に $\{f(x) \mid x \in X\}$ と略記する）。
:::

@def-03-01-map における値 $f(x)$ の定義から、任意の $x \in X$ と任意の $y \in Y$ に対して、次が直ちに成り立つ。
$$(x, y) \in G_f \;\Leftrightarrow\; y = f(x)$$ {#eq-03-01-graph-value}
実際、（$\Rightarrow$）$(x, y) \in G_f$ と仮定すると、$f(x)$ の定義より $(x, f(x)) \in G_f$ でもあるから、@def-03-01-map の一意性（一価性）により $y = f(x)$ を得る。（$\Leftarrow$）$y = f(x)$ ならば $(x, y) = (x, f(x)) \in G_f$ である。また $G_f \subseteq X \times Y$ であるから、任意の対象 $p$ について $p \in G_f \Leftrightarrow \exists x \in X,\; p = (x, f(x))$ が成り立ち、$G_f = \{(x, y) \in X \times Y \mid y = f(x)\}$（略記 $\{(x, f(x)) \mid x \in X\}$）と表される。

::: {.callout-note}
## 定義の細部に関する重要な注意
1. **なぜ写像をグラフ $G$ 単独ではなく三つ組 $(X, Y, G)$ で定義するのか:** グラフ $G_f \subseteq X \times Y$ だけを見ても、定義域 $X$ は $G_f$ に現れる第1成分全体として復元できる（全域性より）が、**終域 $Y$ は復元できない**。なぜなら、値域 $\operatorname{Im}(f)$ を含む任意の集合 $Y' \supseteq \operatorname{Im}(f)$ に対して $G_f \subseteq X \times Y'$ が成り立つからである。後の 3.3 節で定義する「全射性（$\operatorname{Im}(f) = Y$ かどうか）」は終域 $Y$ の選び方に本質的に依存するため、本書では終域 $Y$ を写像自身の構成データに含める三つ組定義を採用する。なお、文献によっては $Y$ を文脈で固定したうえで写像をグラフ $G_f$ と同一視する流儀もあるが、終域の違いを意識する場面では三つ組定義が最も明快である。
2. **終域 $Y$ と値域 $\operatorname{Im}(f)$ の区別:** 定義 @eq-03-01-image より常に $\operatorname{Im}(f) \subseteq Y$ であるが、一般には $\operatorname{Im}(f) \subsetneq Y$ となり得る。終域は「値が落ちる先として指定した器」、値域は「実際に到達した値の集まり」である。なお、一般の部分集合 $A \subseteq X$ に対する像 $f(A)$ と $B \subseteq Y$ に対する逆像 $f^{-1}(B)$ は次の 3.2 節で厳密に定義する（そこで $\operatorname{Im}(f) = f(X)$ となることが確認される）。
3. **矢印 $\to$ と $\mapsto$ の使い分け:** 集合から集合への写像全体を表すときには $f: X \to Y$（普通の矢印 $\to$）、個々の元から値への対応規則を表すときには $x \mapsto f(x)$（左端に縦棒のついた矢印 $\mapsto$）と書き分ける。
4. **式・規則による写像の定義と well-defined 性:** 実際の数学では、毎回グラフ $G_f$ を陽に書き下す代わりに「写像 $f: X \to Y$ を $f(x) = \text{（式や規則）}$ により定める」と記述することが多い。これは裏側でグラフ $G = \{(x, y) \in X \times Y \mid y = \text{（規則で定まる値）}\}$ を定義していることに相当する。したがって、ある規則が本当に写像 $f: X \to Y$ を定めるかを確認するには、@eq-03-01-map-condition の2条件——すなわち **(a) すべての $x \in X$ に対して計算結果が定義され、かつ終域 $Y$ に属すること（全域性）** と、**(b) $x \in X$ の表し方（表示）によらず値がただ一つに定まること（一価性）**——を点検する必要がある。この条件が満たされていることを「その写像は **well-defined（矛盾なく定義されている）** である」という（商集合からの写像における well-defined 性は第4章 4.3 節で本格的に扱う）。
:::

具体例と反例を通じて、写像となる対応・ならない対応、および終域の違いと well-defined 性の破れを確認しよう。

::: {#exm-03-01-maps-and-non-maps}
## 写像の例・写像でない対応の反例・well-defined でない例
1. **有限集合上の写像とグラフ:** $X = \{1, 2, 3\}$、$Y = \{a, b, c\}$（$a, b, c$ は相異なる対象）とし、グラフ
   $$G = \bigl\{(1, a),\; (2, a),\; (3, c)\bigr\} \subseteq X \times Y$$
   を考える。$1 \in X$ に対応する $Y$ の元は $a$ のみ、$2 \in X$ に対応する元は $a$ のみ、$3 \in X$ に対応する元は $c$ のみであり、条件 @eq-03-01-map-condition が成り立つ。よって $f = (X, Y, G)$ は $X$ から $Y$ への写像であり、$f(1) = a$、$f(2) = a$、$f(3) = c$ である。このとき $\operatorname{dom}(f) = \{1, 2, 3\}$、$\operatorname{cod}(f) = \{a, b, c\}$、値域は $\operatorname{Im}(f) = \{a, c\} \subsetneq Y$ である。異なる入力 $1 \neq 2$ が同じ値 $a$ に移ることや、値域に入らない元 $b \in Y$ が存在することは、写像の条件に一切反しない。
2. **終域の違いによる別写像:** 2つの写像
   $$f_1: \mathbb{R} \to \mathbb{R},\; x \mapsto x^2 \qquad \text{と} \qquad f_2: \mathbb{R} \to \mathbb{R}_{\ge 0},\; x \mapsto x^2$$
   （ここで $\mathbb{R}_{\ge 0} = \{y \in \mathbb{R} \mid y \ge 0\}$）を考える。両者の定義域はともに $\mathbb{R}$ であり、グラフもともに $G = \{(x, x^2) \mid x \in \mathbb{R}\}$ で一致する。しかし $\operatorname{cod}(f_1) = \mathbb{R} \neq \mathbb{R}_{\ge 0} = \operatorname{cod}(f_2)$ であるため、@def-03-01-map の三つ組定義によれば $f_1 \neq f_2$（相異なる写像）である。実際、値域はともに $\operatorname{Im}(f_1) = \operatorname{Im}(f_2) = \mathbb{R}_{\ge 0}$ であるが、$f_2$ では値域が終域と一致する（$\operatorname{Im}(f_2) = \operatorname{cod}(f_2)$）のに対し、$f_1$ では一致しない（$-1 \in \mathbb{R} \setminus \operatorname{Im}(f_1)$）。
3. **写像でない対応1（全域性の破れ）:** $X = Y = \mathbb{R}$ とし、対応 $\Gamma_1 = (\mathbb{R}, \mathbb{R}, G_1)$ を $G_1 = \{(x, y) \in \mathbb{R} \times \mathbb{R} \mid xy = 1\}$ と定める。$x = 0 \in \mathbb{R}$ に対しては任意の $y \in \mathbb{R}$ で $0 \cdot y = 0 \neq 1$ であるから $(0, y) \in G_1$ を満たす $y \in \mathbb{R}$ が存在しない。したがって全域性が破れており、$\Gamma_1$ は $\mathbb{R}$ から $\mathbb{R}$ への写像ではない（定義域を $\mathbb{R} \setminus \{0\}$ に変更すれば、$x \mapsto \frac{1}{x}$ の写像になる）。
4. **写像でない対応2（一価性の破れ）:** $X = [-1, 1]$、$Y = \mathbb{R}$ とし、対応 $\Gamma_2 = ([-1, 1], \mathbb{R}, G_2)$ を $G_2 = \{(x, y) \in [-1, 1] \times \mathbb{R} \mid x^2 + y^2 = 1\}$（単位円周）と定める。このとき $x = 0 \in [-1, 1]$ に対し $(0, 1) \in G_2$ かつ $(0, -1) \in G_2$ であるが $1 \neq -1$ であるため、一意性（一価性）が破れている。よって $\Gamma_2$ は写像ではない。
5. **well-defined 性の破れ（表示への依存）:** 有理数 $q \in \mathbb{Q}$ を整数 $m \in \mathbb{Z}$ と自然数 $n \in \mathbb{N}$ の分数 $q = \frac{m}{n}$ で表し、「$\varphi\left(\frac{m}{n}\right) = m$」によって写像 $\varphi: \mathbb{Q} \to \mathbb{Z}$ を定義しようと試みる。しかし有理数としては $\frac{1}{2} = \frac{2}{4}$ であり、同じ元 $q = \frac{1}{2} \in \mathbb{Q}$ に対して $m = 1$ と $m = 2$ という異なる値（$1 \neq 2$）が対応してしまう。すなわちグラフ $G = \left\{\left(\frac{m}{n}, m\right) \;\middle|\; m \in \mathbb{Z},\; n \in \mathbb{N}\right\} \subseteq \mathbb{Q} \times \mathbb{Z}$ は $\left(\frac{1}{2}, 1\right) \in G$ かつ $\left(\frac{1}{2}, 2\right) \in G$ となり一価性を満たさないため、この規則は well-defined ではなく写像を定めない。
:::

対応が写像であるための2条件（全域性・一価性）を、矢印図と直積 $X \times Y$ 上のグラフ表示の双方で比較したものを @fig-03-01-correspondence-and-map に示す。グラフ表示においては、「定義域の各点 $x \in X$ を通る縦線（垂直線）がグラフ $G$ と**ちょうど1点**で交わること」が写像であるための幾何学的な特徴づけになっている。

![対応と写像の違い（矢印図とグラフ表示の対応）](../../assets/figures/fig-03-01-correspondence-and-map.svg){#fig-03-01-correspondence-and-map}

<!-- FIGURE_SPEC
id: fig-03-01-correspondence-and-map
output: assets/figures/fig-03-01-correspondence-and-map.svg
type: svg
size: 960x500
description: |
  3列×2段の比較図で、集合 X = {1, 2, 3} から Y = {a, b, c} への対応について、(a) 写像、(b) 全域性の破れ（写像でない）、(c) 一価性の破れ（写像でない）の3パターンを「上段：矢印図」「下段：直積 X × Y 上のグラフ G 表示」で上下対応させて示す。
  列1「(a) 写像（全域かつ一価）○」:
    上段（矢印図）: 楕円 X = {1, 2, 3} から楕円 Y = {a, b, c} へ、1→a, 2→a, 3→c の3本の矢印（各 x からちょうど1本出る。a へ2本入ることと b へ0本であることは許容される旨を小さく注記）。
    下段（グラフ G ⊆ X × Y）: 横軸 X（1, 2, 3）、縦軸 Y（a, b, c）の3×3格子を描き、(1, a), (2, a), (3, c) を濃い青の丸でプロット。各列 x = 1, 2, 3 に薄い緑の縦ガイド帯を敷き、「各縦線に点がちょうど1個」と表示。
  列2「(b) 全域性の破れ（写像でない）×」:
    上段（矢印図）: 1→a, 3→c のみで、2 から矢印が出ていない（2 を赤枠で強調し「行き先なし」と注記）。
    下段（グラフ）: (1, a), (3, c) のみプロット。列 x = 2 に淡い赤の縦ガイド帯を敷き、「点が0個（存在性違反）」と強調。
  列3「(c) 一価性の破れ（写像でない）×」:
    上段（矢印図）: 1→a, 2→a, 2→b, 3→c のように 2 から2本の矢印が出ている（2 からの2本を赤で強調し「行き先が2つ」と注記）。
    下段（グラフ）: (1, a), (2, a), (2, b), (3, c) をプロット。列 x = 2 に淡い赤の縦ガイド帯を敷き、「点が2個（一意性違反）」と強調。
  最下部に要約帯: 「写像の条件: ∀x ∈ X, ∃! y ∈ Y, (x, y) ∈ G ⇔ グラフ上で各 x ∈ X の縦線が G とちょうど1点で交わる」
labels:
  - "(a) 写像（全域かつ一価）"
  - "(b) 全域性の破れ（写像でない）"
  - "(c) 一価性の破れ（写像でない）"
  - "X = {1, 2, 3}"
  - "Y = {a, b, c}"
  - "グラフ G ⊆ X × Y"
  - "∀x ∈ X, ∃! y ∈ Y, (x, y) ∈ G"
style_notes: "白背景、クリーンな学術図表スタイル。写像OKの列1は青・緑系、NGの列2・列3は問題箇所を赤・橙系で明瞭にハイライトする。要素ラベルと矢印・格子点が重ならないよう十分な余白を確保する。"
-->

---

### 写像の相等条件と代表的な写像

写像を順序 $3$ 組 $f = (X, Y, G_f)$ として定義したことにより、「2つの写像が等しい」とはどういうことかが、順序 $3$ 組の相等条件（@prp-02-03-n-tuple-equality）と外延性の原理（@def-02-01-set-equality）から厳密な命題として導かれる。

::: {#prp-03-01-map-equality}
## 写像の相等条件
2つの写像 $f = (X, Y, G_f)$（すなわち $f: X \to Y$）および $g = (X', Y', G_g)$（すなわち $g: X' \to Y'$）に対し、$f = g$ が成り立つための必要十分条件は、次の3条件がすべて成り立つことである。

1. $X = X'$（定義域が一致する）
2. $Y = Y'$（終域が一致する）
3. （条件 (1) のもとで $x \in X = X'$ に対し $g(x)$ が定まり）$\forall x \in X,\; f(x) = g(x)$（すべての元で値が一致する）

特に、同じ定義域 $X$ と同じ終域 $Y$ をもつ2つの写像 $f, g: X \to Y$ に対しては、次が成り立つ。
$$f = g \;\Leftrightarrow\; \forall x \in X,\; f(x) = g(x)$$ {#eq-03-01-map-equality}
:::

::: {.proof}
@prp-01-01-biconditional-decomposition に従い、両方向の含意を示す。

* **（$\Rightarrow$）:** $f = g$、すなわち順序 $3$ 組として $(X, Y, G_f) = (X', Y', G_g)$ と仮定する。順序 $n$ 組の相等条件（@prp-02-03-n-tuple-equality）により、
  $$X = X', \qquad Y = Y', \qquad G_f = G_g$$
  が成り立つ。ここで任意の $x \in X$ をとる。@def-03-01-map より $(x, f(x)) \in G_f$ かつ $f(x) \in Y$ である。$G_f = G_g$ より $(x, f(x)) \in G_g$ であり、さらに $X = X'$ かつ $Y = Y'$ より $x \in X'$ かつ $f(x) \in Y'$ であるから、@eq-03-01-graph-value を $g$ に適用して $f(x) = g(x)$ を得る。$x \in X$ は任意であったから、$\forall x \in X,\; f(x) = g(x)$ が成り立つ。
* **（$\Leftarrow$）:** $X = X'$、$Y = Y'$、かつ $\forall x \in X,\; f(x) = g(x)$ と仮定する。@prp-02-03-n-tuple-equality により、$(X, Y, G_f) = (X', Y', G_g)$ を示すには $G_f = G_g$ を示せば十分である。これを双方向包含（@prp-02-01-inclusion-properties の (2)）によって示す。
  * **($G_f \subseteq G_g$):** 任意の $p \in G_f$ をとる。$G_f \subseteq X \times Y$ であるから、@eq-02-03-cartesian-product よりある $x \in X$ と $y \in Y$ が存在して $p = (x, y)$ と書ける。@eq-03-01-graph-value より $y = f(x)$ であり、仮定 $\forall x \in X,\; f(x) = g(x)$ から $y = g(x)$ を得る。また $X = X'$、$Y = Y'$ より $x \in X'$、$y \in Y'$ であるから、@eq-03-01-graph-value を $g$ に適用して $p = (x, y) \in G_g$ を得る。よって $G_f \subseteq G_g$ である。
  * **($G_g \subseteq G_f$):** 仮定 $X = X'$ により $\forall x \in X',\; g(x) = f(x)$ も成り立つため、$f$ と $g$ の役割を入れ替えて上とまったく同様に $G_g \subseteq G_f$ を得る。

  以上より反対称律（@prp-02-01-inclusion-properties の (2)）によって $G_f = G_g$ であり、@prp-02-03-n-tuple-equality から $f = (X, Y, G_f) = (X', Y', G_g) = g$ を得る。
:::

@prp-03-01-map-equality は、同じ定義域 $X$ と同じ終域 $Y$ をもつ2つの写像 $f, g: X \to Y$ が等しいことを示すには、**すべての $x \in X$ で値 $f(x) = g(x)$ が一致することを確認すれば十分である**ことを保証する（外延性の原理の写像版である。なお $X = \emptyset$ のときは $\forall x \in \emptyset,\; f(x) = g(x)$ は @prp-02-01-vacuous-quantifiers の (1) により空虚な真となる）。

続いて、今後の議論で繰り返し登場する5種類の基本的な写像を定義する。いずれも対応のグラフが @eq-03-01-map-condition を満たすことを直ちに確認できる。

::: {#def-03-01-basic-maps}
## 代表的な写像（恒等写像・包含写像・定値写像・射影・特性関数）
1. **恒等写像（identity map）:** 任意の集合 $X$ に対し、各元をそれ自身に対応させる写像 $\mathrm{id}_X: X \to X$ を、グラフ
   $$G_{\mathrm{id}_X} = \{(x, y) \in X \times X \mid y = x\}$$
   によって定義する（すなわち $\forall x \in X,\; \mathrm{id}_X(x) = x$）。実際、任意の $x \in X$ に対し $(x, y) \in G_{\mathrm{id}_X}$ となる $y \in X$ は $y = x$ のただ一つである。
2. **包含写像（inclusion map）:** 集合 $X$ とその部分集合 $A \subseteq X$ に対し、$A$ の各元を $X$ の元としてそのまま対応させる写像 $\iota: A \to X$（$A \hookrightarrow X$ とも記し、集合を明示するときは $\iota_{A, X}$ などと書く）を、グラフ
   $$G_\iota = \{(a, y) \in A \times X \mid y = a\}$$
   によって定義する（すなわち $\forall a \in A,\; \iota(a) = a$）。実際、任意の $a \in A$ に対し $A \subseteq X$（@def-02-01-subset）より $a \in X$ であるから、$(a, y) \in G_\iota$ を満たす $y \in X$ は $y = a$ のただ一つである。
3. **定値写像（constant map / 定数写像）:** 任意の集合 $X, Y$ と固定された元 $b \in Y$ に対し、$X$ のすべての元を $b$ に対応させる写像 $c_b: X \to Y$ を、グラフ
   $$G_{c_b} = X \times \{b\} = \{(x, y) \in X \times Y \mid y = b\}$$
   によって定義する（すなわち $\forall x \in X,\; c_b(x) = b$）。実際、$b \in Y$ より任意の $x \in X$ に対し $(x, y) \in G_{c_b}$ を満たす $y \in Y$ は $y = b$ のただ一つである。
4. **射影（projection）:** 任意の2つの集合 $X, Y$ に対し、直積集合 $X \times Y$ の各元（順序対）から第1成分・第2成分を取り出す2つの写像 $\pi_1: X \times Y \to X$（第1射影）および $\pi_2: X \times Y \to Y$（第2射影）を、それぞれグラフ
   $$\begin{aligned}
   G_{\pi_1} &= \bigl\{(p, z) \in (X \times Y) \times X \;\big|\; \exists y \in Y,\; p = (z, y)\bigr\}, \\
   G_{\pi_2} &= \bigl\{(p, w) \in (X \times Y) \times Y \;\big|\; \exists x \in X,\; p = (x, w)\bigr\}
   \end{aligned}$$
   によって定義する（すなわち任意の $(x, y) \in X \times Y$ に対し $\pi_1(x, y) = x$、$\pi_2(x, y) = y$。正確には $\pi_1((x, y))$ であるが、慣例に従い二重の括弧を省略して $\pi_1(x, y)$ と書く）。実際、任意の $p \in X \times Y$ に対し、@eq-02-03-cartesian-product よりある $x \in X, y \in Y$ が存在して $p = (x, y)$ であり、さらに順序対の相等条件（@thm-02-03-ordered-pair-equality）によりこの $x \in X$ と $y \in Y$ はただ一つに定まるため、$G_{\pi_1}$ と $G_{\pi_2}$ はともに @eq-03-01-map-condition を満たす。
5. **特性関数（characteristic function / 定義関数 indicator function）:** 集合 $X$ とその部分集合 $A \subseteq X$ に対し、写像 $\chi_A: X \to \{0, 1\}$ を、グラフ
   $$G_{\chi_A} = \bigl(A \times \{1\}\bigr) \cup \bigl((X \setminus A) \times \{0\}\bigr) \subseteq X \times \{0, 1\}$$
   によって定義する。すなわち、任意の $x \in X$ に対し
   $$\chi_A(x) = \begin{cases} 1 & (x \in A \text{ のとき}) \\ 0 & (x \notin A \text{ のとき}) \end{cases}$$ {#eq-03-01-characteristic-function}
   である。実際、任意の $x \in X$ に対し排中律と無矛盾律（@thm-01-02-basic-laws の (7)）により「$x \in A$」と「$x \notin A$（すなわち $x \in X \setminus A$）」のちょうど一方のみが成り立つため、$x \in A$ のときは $(x, y) \in G_{\chi_A}$ を満たす $y \in \{0, 1\}$ が $y = 1$ のみ、$x \notin A$ のときは $y = 0$ のみとなり、@eq-03-01-map-condition が成り立つ。
:::

::: {#exm-03-01-basic-maps}
## 代表的な写像の具体例と注意点
1. **包含写像と恒等写像の違い:** $A = \{1, 2\} \subsetneq \{1, 2, 3\} = X$ とする。恒等写像 $\mathrm{id}_A: A \to A$ と包含写像 $\iota: A \to X$ は、グラフがともに $\{(1, 1), (2, 2)\}$ で一致し、任意の $a \in A$ で $\mathrm{id}_A(a) = a = \iota(a)$ である。しかし終域が $A \neq X$ であるため、@prp-03-01-map-equality より **$\iota \neq \mathrm{id}_A$** である。包含写像が恒等写像に一致するのは $A = X$ のときに限られる（$\iota_{X, X} = \mathrm{id}_X$）。
2. **座標平面からの射影:** $X = Y = \mathbb{R}$ とすると、第1射影 $\pi_1: \mathbb{R}^2 \to \mathbb{R}$ は点 $(x, y)$ の $x$ 座標を、第2射影 $\pi_2: \mathbb{R}^2 \to \mathbb{R}$ は $y$ 座標を取り出す写像であり、幾何学的には座標平面上の点をそれぞれ $x$ 軸・$y$ 軸へ垂直に落とす操作に相当する。なお、$X \neq \emptyset$ かつ $Y = \emptyset$ のときは $X \times \emptyset = \emptyset$（@prp-02-03-cartesian-product-empty-and-subset の (1)）であるため、$\pi_1: \emptyset \to X$ および $\pi_2: \emptyset \to \emptyset$ はいずれも後述の空写像となる。
3. **特性関数の具体例:** $X = \{1, 2, 3, 4\}$、$A = \{1, 3\} \subseteq X$ とすると、$\chi_A(1) = 1$、$\chi_A(2) = 0$、$\chi_A(3) = 1$、$\chi_A(4) = 0$ である。また任意の集合 $X$ について、空集合の特性関数 $\chi_\emptyset: X \to \{0, 1\}$ は定値写像 $c_0: X \to \{0, 1\}$ に、全体の特性関数 $\chi_X: X \to \{0, 1\}$ は定値写像 $c_1: X \to \{0, 1\}$ に一致する。
:::

---

### 写像の制限・拡張と貼り合わせ

与えられた写像の定義域を部分集合に狭めて考える操作を**制限**、逆に定義域を大きな集合へ広げる操作を**拡張**という。

::: {#def-03-01-restriction-and-extension}
## 写像の制限と拡張
集合 $X, Y$ と部分集合 $A \subseteq X$ を考える。

1. **制限（restriction）:** 写像 $f = (X, Y, G_f)$（$f: X \to Y$）に対し、順序 $3$ 組
   $$f|_A = \bigl(A,\; Y,\; G_f \cap (A \times Y)\bigr)$$ {#eq-03-01-restriction}
   を $f$ の $A$ への**制限**という（直後の @prp-03-01-restriction-properties で、これが $A$ から $Y$ への写像であることを証明する）。
2. **拡張（extension）:** 写像 $g: A \to Y$ に対し、$X$ から $Y$ への写像 $f: X \to Y$ が $f|_A = g$ を満たすとき、$f$ を $g$ の $X$ への**拡張**という。
:::

まず、制限 $f|_A$ が確かに写像をなし、一意性および基本的な推移的性質をもつことを証明しよう。

::: {#prp-03-01-restriction-properties}
## 写像の制限の正当性・一意性と基本性質
任意の写像 $f: X \to Y$ と部分集合 $A \subseteq X$ に対し、以下が成り立つ。

1. $f|_A$ は $A$ から $Y$ への写像であり、すべての $x \in A$ に対して $(f|_A)(x) = f(x)$ を満たす。さらに、$\forall x \in A,\; g(x) = f(x)$ を満たす写像 $g: A \to Y$ は $f|_A$ に限る（一意性）。
2. $f|_X = f$ が成り立つ。
3. 任意の部分集合 $B \subseteq A$（したがって $B \subseteq A \subseteq X$）に対し、$(f|_A)|_B = f|_B$ が成り立つ。
:::

::: {.proof}
**(1)** $G' = G_f \cap (A \times Y)$ とおく。@prp-02-02-inclusion-and-operations の (1) より $G' \subseteq A \times Y$ であるから、$f|_A = (A, Y, G')$ は $A$ から $Y$ への対応である。これが写像の条件 @eq-03-01-map-condition を満たすことを2段階で確認する。

* **存在性:** 任意の $x \in A$ をとる。仮定 $A \subseteq X$ と肯定前件（@thm-01-04-inference-laws の (1)）より $x \in X$ であるから、$f$ が写像であることより $y = f(x) \in Y$ に対して $(x, y) \in G_f$ が成り立つ。また $x \in A$ かつ $y \in Y$ であるから @eq-02-03-pair-membership より $(x, y) \in A \times Y$ である。よって $(x, y) \in G_f \cap (A \times Y) = G'$ となる $y \in Y$ が存在する。
* **一意性:** 任意の $x \in A$ と $y_1, y_2 \in Y$ が $(x, y_1) \in G'$ かつ $(x, y_2) \in G'$ を満たすと仮定する。$G' = G_f \cap (A \times Y) \subseteq G_f$ より $(x, y_1) \in G_f$ かつ $(x, y_2) \in G_f$ であり、$x \in A \subseteq X$ であるから、$f$ の一意性（一価性）により $y_1 = y_2$ を得る。

以上より $f|_A$ は $A$ から $Y$ への写像である。さらに存在性の議論から任意の $x \in A$ に対して $(x, f(x)) \in G' = G_{f|_A}$ が成り立つため、@eq-03-01-graph-value より $(f|_A)(x) = f(x)$ である。また、写像 $g: A \to Y$ が $\forall x \in A,\; g(x) = f(x)$ を満たすならば、すべての $x \in A$ で $g(x) = f(x) = (f|_A)(x)$ となり、定義域 $A$ と終域 $Y$ も一致するから、写像の相等条件（@prp-03-01-map-equality）により $g = f|_A$ である。

**(2)** $G_f \subseteq X \times Y$ であるから、包含関係の同値な特徴づけ（@prp-02-02-subset-equivalences）より $G_f \cap (X \times Y) = G_f$ である。よって $f|_X = (X, Y, G_f \cap (X \times Y)) = (X, Y, G_f) = f$ を得る。

**(3)** $B \subseteq A \subseteq X$ とする。$(f|_A)|_B$ と $f|_B$ はともに定義域が $B$、終域が $Y$ である。任意の $x \in B$ をとると、$B \subseteq A$ より $x \in A$ でもあるから、(1) を2回適用して
$$\bigl((f|_A)|_B\bigr)(x) = (f|_A)(x) = f(x) = (f|_B)(x)$$
を得る。したがって @prp-03-01-map-equality により $(f|_A)|_B = f|_B$ である。
:::

次に、定義域 $X$ が2つの部分集合の和 $X = A \cup B$ で表されるとき、$A$ 上の写像と $B$ 上の写像を1つの写像へ統合するための基本定理——**写像の貼り合わせ（gluing）**——を証明しよう。これは「場合分けによって写像を定義する」操作（たとえば絶対値関数や区分的定義、さらには第5章での全単射の構成）の厳密な論理的根拠となる。

::: {#prp-03-01-gluing-maps}
## 写像の貼り合わせ
集合 $X, Y$ と部分集合 $A, B \subseteq X$ が $X = A \cup B$ を満たすとする。2つの写像 $g: A \to Y$ および $h: B \to Y$ が共通部分 $A \cap B$ 上で一致するとき、すなわち
$$g|_{A \cap B} = h|_{A \cap B} \qquad \bigl(\text{言い換えれば } \forall x \in A \cap B,\; g(x) = h(x)\bigr)$$ {#eq-03-01-gluing-compatibility}
が成り立つとき、
$$f|_A = g \qquad \text{かつ} \qquad f|_B = h$$
を満たす写像 $f: X \to Y$ が**ただ一つ**存在し、そのグラフは $G_f = G_g \cup G_h$ で与えられる。特に、$A$ と $B$ が互いに素（$A \cap B = \emptyset$）のときは、一致条件 @eq-03-01-gluing-compatibility は空虚な真としてつねに成り立つため、任意の $g: A \to Y$ と $h: B \to Y$ に対して共通の拡張 $f: A \cup B \to Y$ がただ一つ存在する。
:::

::: {.proof}
まず条件 @eq-03-01-gluing-compatibility の言い換えを確認しておく。$g|_{A \cap B}$ と $h|_{A \cap B}$ はともに定義域が $A \cap B$、終域が $Y$ であるから、@prp-03-01-map-equality と @prp-03-01-restriction-properties の (1) により、$g|_{A \cap B} = h|_{A \cap B}$ は $\forall x \in A \cap B,\; g(x) = h(x)$ と同値である（$A \cap B = \emptyset$ のときは @prp-02-01-vacuous-quantifiers の (1) よりつねに真である）。

一意存在命題を「存在」と「一意性」の2段階に分けて証明する。

**【存在】** $G = G_g \cup G_h$ とおく。まず $A \subseteq X$、$B \subseteq X$ と直積の単調性（@prp-02-03-cartesian-product-empty-and-subset の (2)）および包含関係の推移律（@prp-02-01-inclusion-properties の (3)）より、$G_g \subseteq A \times Y \subseteq X \times Y$ かつ $G_h \subseteq B \times Y \subseteq X \times Y$ である。よって任意の $p \in G_g \cup G_h$ に対し、@def-02-02-union-intersection と場合分けの原理（@thm-01-04-inference-laws の (3)）から $p \in G_g$ のときも $p \in G_h$ のときも $p \in X \times Y$ となるため、$G = G_g \cup G_h \subseteq X \times Y$ であり、$f = (X, Y, G)$ は $X$ から $Y$ への対応である。これが写像の条件 @eq-03-01-map-condition を満たすことを示す。

* **存在性（全域性）:** 任意の $x \in X = A \cup B$ をとる。@def-02-02-union-intersection より $x \in A \lor x \in B$ であるから、場合分けの原理（@thm-01-04-inference-laws の (3)）を用いる。
  * $x \in A$ のとき：$y = g(x) \in Y$ とおくと $(x, y) \in G_g \subseteq G$ である。
  * $x \in B$ のとき：$y = h(x) \in Y$ とおくと $(x, y) \in G_h \subseteq G$ である。
  いずれの場合も $(x, y) \in G$ を満たす $y \in Y$ が存在する。
* **一意性（一価性）:** 任意の $x \in X$ と任意の $y_1, y_2 \in Y$ に対し、$(x, y_1) \in G$ かつ $(x, y_2) \in G$ と仮定する。$G = G_g \cup G_h$ より、$(x, y_1)$ と $(x, y_2)$ の属する先について4通りの場合分けを行う。
  1. $(x, y_1) \in G_g$ かつ $(x, y_2) \in G_g$ のとき：$G_g \subseteq A \times Y$ より $x \in A$ であり、$g$ の一意性より $y_1 = y_2$ である。
  2. $(x, y_1) \in G_h$ かつ $(x, y_2) \in G_h$ のとき：$G_h \subseteq B \times Y$ より $x \in B$ であり、$h$ の一意性より $y_1 = y_2$ である。
  3. $(x, y_1) \in G_g$ かつ $(x, y_2) \in G_h$ のとき：$G_g \subseteq A \times Y$ および $G_h \subseteq B \times Y$ と @eq-02-03-pair-membership より $x \in A$ かつ $x \in B$、すなわち $x \in A \cap B$ である。さらに @eq-03-01-graph-value より $y_1 = g(x)$ かつ $y_2 = h(x)$ であるから、一致条件 @eq-03-01-gluing-compatibility により $y_1 = g(x) = h(x) = y_2$ を得る。
  4. $(x, y_1) \in G_h$ かつ $(x, y_2) \in G_g$ のとき：(3) とまったく同様に $x \in A \cap B$ かつ $y_1 = h(x) = g(x) = y_2$ を得る。
  いずれの場合も $y_1 = y_2$ が成り立つ。

以上より $f = (X, Y, G)$ は $X$ から $Y$ への写像である。次に $f|_A = g$ を確認する。任意の $x \in A$ に対し $(x, g(x)) \in G_g \subseteq G = G_f$ であるから、@eq-03-01-graph-value と @prp-03-01-restriction-properties の (1) より $(f|_A)(x) = f(x) = g(x)$ を得る。定義域 $A$ と終域 $Y$ も一致するため、@prp-03-01-map-equality より $f|_A = g$ である。まったく同様に、任意の $x \in B$ に対し $(x, h(x)) \in G_h \subseteq G_f$ より $(f|_B)(x) = f(x) = h(x)$ となり、$f|_B = h$ を得る。

**【一意性】** 写像 $\tilde{f}: X \to Y$ もまた $\tilde{f}|_A = g$ かつ $\tilde{f}|_B = h$ を満たすと仮定する。任意の $x \in X = A \cup B$ をとる。場合分けの原理より、
* $x \in A$ のときは @prp-03-01-restriction-properties の (1) より $\tilde{f}(x) = (\tilde{f}|_A)(x) = g(x) = (f|_A)(x) = f(x)$ であり、
* $x \in B$ のときは同様に $\tilde{f}(x) = (\tilde{f}|_B)(x) = h(x) = (f|_B)(x) = f(x)$ である。

よってすべての $x \in X$ について $\tilde{f}(x) = f(x)$ が成り立ち、定義域 $X$ と終域 $Y$ も一致するため、@prp-03-01-map-equality により $\tilde{f} = f$ を得る。
:::

制限は与えられた写像 $f$ と部分集合 $A$ に対して常にただ一つ定まる（@prp-03-01-restriction-properties の (1)）のに対し、**拡張は一般には一意ではなく、状況によっては存在しないことすらある**。次の例と @fig-03-01-restriction-and-extension でその対比を確認しよう。

::: {#exm-03-01-restriction-extension-gluing}
## 制限・拡張の非一意性・貼り合わせの具体例
1. **制限の具体例:** 写像 $f: \mathbb{R} \to \mathbb{R},\; x \mapsto x^2$ と部分集合 $A = \mathbb{R}_{\ge 0} = \{x \in \mathbb{R} \mid x \ge 0\} \subseteq \mathbb{R}$ に対し、制限 $f|_A: \mathbb{R}_{\ge 0} \to \mathbb{R}$ は $x \ge 0$ に対してのみ定義された写像 $x \mapsto x^2$ である。なお制限の定義（@def-03-01-restriction-and-extension）では**終域は元の $Y = \mathbb{R}$ のまま変わらない**点に注意せよ。
2. **拡張の非一意性:** $X = \{1, 2, 3\}$、$A = \{1, 2\} \subsetneq X$、$Y = \{a, b\}$（$a \neq b$）とし、写像 $g: A \to Y$ を $g(1) = a,\; g(2) = b$ で定める。$g$ の $X$ への拡張 $f: X \to Y$ を作るには、$A$ に属さない元 $3 \in X \setminus A$ の行き先 $f(3) \in Y$ を自由に選ぶことができる。すなわち
   * $f_1: X \to Y$（$f_1(1) = a,\; f_1(2) = b,\; f_1(3) = a$）
   * $f_2: X \to Y$（$f_2(1) = a,\; f_2(2) = b,\; f_2(3) = b$）
   はともに $f_1|_A = g$、$f_2|_A = g$ を満たすが、$f_1(3) = a \neq b = f_2(3)$ より $f_1 \neq f_2$ である。このように、$A \subsetneq X$ かつ $Y$ が2つ以上の元をもつとき、拡張は一意ではない。
3. **拡張が存在しない例:** $X = \{1\}$、$A = \emptyset \subsetneq X$、$Y = \emptyset$ とする。$g = (\emptyset, \emptyset, \emptyset)$ は空集合上の全称命題（空虚な真、@prp-02-01-vacuous-quantifiers の (1)）により $A = \emptyset$ から $Y = \emptyset$ への写像であるが（詳しくは直後の @prp-03-01-boundary-maps を参照）、$X = \{1\}$ から $Y = \emptyset$ への写像は元 $1 \in X$ に対応する $y \in \emptyset$ が存在しないため1つも存在せず、したがって $g$ の $X$ への拡張は存在しない（拡張が存在するための必要十分条件は本節の演習問題 3 で証明する）。
4. **貼り合わせによる絶対値関数と特性関数の構成:**
   * $X = \mathbb{R}$ を $A = \{x \in \mathbb{R} \mid x \ge 0\}$ と $B = \{x \in \mathbb{R} \mid x \le 0\}$ の和 $X = A \cup B$ で表し、$g: A \to \mathbb{R},\; x \mapsto x$ および $h: B \to \mathbb{R},\; x \mapsto -x$ を考える。共通部分 $A \cap B = \{0\}$ 上では $g(0) = 0 = -0 = h(0)$ と一致するため、@prp-03-01-gluing-maps により絶対値関数 $|\cdot|: \mathbb{R} \to \mathbb{R}$ が一意に構成される。
   * また @def-03-01-basic-maps の (5) で定義した特性関数 $\chi_A: X \to \{0, 1\}$ は、互いに素な分割 $X = A \cup (X \setminus A)$ 上の2つの定値写像 $c_1: A \to \{0, 1\}$ と $c_0: X \setminus A \to \{0, 1\}$ を @prp-03-01-gluing-maps で貼り合わせたものにほかならない。
:::

![写像の制限 f|_A、拡張の非一意性、および2つの写像の貼り合わせ](../../assets/figures/fig-03-01-restriction-and-extension.svg){#fig-03-01-restriction-and-extension}

<!-- FIGURE_SPEC
id: fig-03-01-restriction-and-extension
output: assets/figures/fig-03-01-restriction-and-extension.svg
type: svg
size: 960x440
description: |
  左右2パネル構成で、写像の制限・拡張の非一意性（左パネル）と、2つの写像の貼り合わせ（右パネル）をグラフの幾何学的イメージとして視覚化する。
  左パネル「制限 f|_A（一意）と拡張（非一意）」:
    横軸に定義域 X（その部分区間 A ⊆ X を淡い青帯でハイライト）、縦軸に終域 Y をとる。
    A 上のグラフ曲線 G_g = G_f ∩ (A × Y) を太い実線（濃青）で描く。
    X \ A の領域では、G_g から滑らかに伸びる2本の異なる破線曲線 f_1（緑破線）と f_2（橙破線）を描き、「f_1|_A = f_2|_A = g だが f_1 ≠ f_2（X \ A 上の値の選び方だけ拡張がある）」と注記する。
  右パネル「写像の貼り合わせ（X = A ∪ B）」:
    横軸に A と B が中央の区間 A ∩ B で重なり合って X = A ∪ B を覆う様子を色帯で示す（A: 淡青、B: 淡緑、重なり A ∩ B: 淡紫の重畳帯）。
    A 上に曲線 G_g（青実線）、B 上に曲線 G_h（緑実線）を描き、中央の A ∩ B 区間では両曲線が完全に重なって一致している様子を強調表示する（「A ∩ B 上で g(x) = h(x) ならば G_f = G_g ∪ G_h が一意な写像 f: X → Y を定める」と注記）。
labels:
  - "制限 f|_A と拡張の非一意性"
  - "写像の貼り合わせ (X = A ∪ B)"
  - "A ⊆ X"
  - "X \\ A"
  - "G_{f|_A} = G_f ∩ (A × Y)"
  - "拡張 f_1, f_2"
  - "A ∩ B 上で g|_{A∩B} = h|_{A∩B}"
  - "G_f = G_g ∪ G_h"
style_notes: "白背景、クリーンな学術図表スタイル。横軸 X と縦軸 Y の座標枠を明確にし、部分集合 A, B, A ∩ B を淡いパステル帯で視認しやすく示す。ラベル同士や曲線との重なりを避ける。"
-->

---

### 写像全体の集合と空写像

2つの集合 $X, Y$ が与えられたとき、$X$ から $Y$ への写像をすべて集めた対象を考えたくなる。2.3 節の直積集合の構成（@lem-02-03-ordered-pair-in-double-power-set）と同様に、内包的記法（@eq-02-01-set-builder）によって循環やパラドックスなく集合を切り出せることを、まず補題として確認しておこう。

::: {#lem-03-01-map-in-ambient-set}
## 写像の所在
任意の集合 $X, Y$ に対し、$X$ から $Y$ への任意の写像 $f = (X, Y, G)$ は、既知の集合
$$\{X\} \times \{Y\} \times \mathcal{P}(X \times Y)$$
の元である。
:::

::: {.proof}
$f = (X, Y, G)$ を $X$ から $Y$ への任意の写像とする。@def-03-01-map より $G \subseteq X \times Y$ であるから、べき集合の定義（@def-02-03-power-set、@eq-02-03-power-set）により $G \in \mathcal{P}(X \times Y)$ である。また $X \in \{X\}$ かつ $Y \in \{Y\}$ であるから、@eq-02-03-pair-membership より $(X, Y) \in \{X\} \times \{Y\}$ を得る。したがって順序 $3$ 組および有限個の直積の定義（@def-02-03-finite-cartesian-product）と @eq-02-03-pair-membership により、
$$f = (X, Y, G) = \bigl((X, Y), G\bigr) \in (\{X\} \times \{Y\}) \times \mathcal{P}(X \times Y) = \{X\} \times \{Y\} \times \mathcal{P}(X \times Y)$$
が成り立つ。
:::

@lem-03-01-map-in-ambient-set により、$X$ から $Y$ への写像はすべて既知の集合 $W = \{X\} \times \{Y\} \times \mathcal{P}(X \times Y)$ の中に収まることが保証された。これを用いて、写像全体の集合を厳密に定義する。

::: {#def-03-01-set-of-maps}
## 写像全体の集合（配置集合）
任意の2つの集合 $X, Y$ に対し、$X$ から $Y$ への写像すべてからなる集合を、内包的記法（@eq-02-01-set-builder）により
$$Y^X = \bigl\{f \in \{X\} \times \{Y\} \times \mathcal{P}(X \times Y) \;\big|\; \exists G \in \mathcal{P}(X \times Y),\; \bigl(f = (X, Y, G) \land \forall x \in X,\; \exists! y \in Y,\; (x, y) \in G\bigr)\bigr\}$$ {#eq-03-01-set-of-maps}
と定義し、**$X$ から $Y$ への写像全体の集合**（または**配置集合**）という。本書では基本表記として指数記法 **$Y^X$** を用い、定義域・終域の向きを明示したい場面では **$\operatorname{Map}(X, Y)$** も併用する（すなわち $Y^X = \operatorname{Map}(X, Y)$）。
:::

@def-03-01-set-of-maps と @lem-03-01-map-in-ambient-set により、任意の対象 $f$ に対して
$$f \in Y^X \;\Leftrightarrow\; f \text{ は } X \text{ から } Y \text{ への写像である}$$
が成り立つ。

ここで、$X$ または $Y$ が空集合 $\emptyset$ や単元集合であるような境界ケースにおいて、$Y^X$ がどのような集合になるかを厳密に確定しておこう。とりわけ $X = \emptyset$ のときに現れる**空写像**（empty map）は、集合論の厳密な定義（@def-03-01-map）と空虚な真（@prp-02-01-vacuous-quantifiers）がもたらす重要な帰結であり、第5章の濃度演算（$0^0 = 1$、$n \ge 1$ に対する $0^n = 0$）にも直結する。

::: {#prp-03-01-boundary-maps}
## 空集合・単元集合に関する写像全体の集合
任意の集合 $X, Y$ に対し、以下が成り立つ。

1. **空集合を定義域とする写像（空写像の存在と一意性）:** 任意の集合 $Y$（$Y = \emptyset$ を含む）に対し、
   $$Y^\emptyset = \bigl\{(\emptyset, Y, \emptyset)\bigr\}$$
   である。すなわち、空集合 $\emptyset$ から任意の集合 $Y$ への写像は、グラフが空集合 $\emptyset$ であるただ一つの写像 $(\emptyset, Y, \emptyset)$（**空写像** empty map）のみである。特に $\emptyset^\emptyset = \{(\emptyset, \emptyset, \emptyset)\}$ は空集合ではなく、元を1つもつ単元集合である。
2. **非空集合から空集合への写像の非存在:** $X \neq \emptyset$ のとき、
   $$\emptyset^X = \emptyset$$
   である。すなわち、空でない集合から空集合への写像は存在しない。
3. **単元集合を終域とする写像:** $Y = \{b\}$（単元集合）のとき、任意の集合 $X$ に対し
   $$\{b\}^X = \{c_b\}$$
   である。ここで $c_b = (X, \{b\}, X \times \{b\})$ は定値写像であり、特に $X = \emptyset$ のときは $\emptyset \times \{b\} = \emptyset$ より空写像 $(\emptyset, \{b\}, \emptyset)$ に一致する。
:::

::: {.proof}
**(1)** $f_0 = (\emptyset, Y, \emptyset)$ とおき、$Y^\emptyset = \{f_0\}$ を示す。

まず $f_0 \in Y^\emptyset$ を確かめる。@prp-02-03-cartesian-product-empty-and-subset の (1) より $\emptyset \times Y = \emptyset$ であるから、反射律（@prp-02-01-inclusion-properties の (1)）より $\emptyset \subseteq \emptyset \times Y$ であり、$f_0$ は $\emptyset$ から $Y$ への対応である。さらに、写像の条件 @eq-03-01-map-condition は
$$\forall x \in \emptyset,\; \exists! y \in Y,\; (x, y) \in \emptyset$$
であるが、これは空集合上の全称命題であるため @prp-02-01-vacuous-quantifiers の (1)（空虚な真）により真である。したがって $f_0$ は $\emptyset$ から $Y$ への写像であり、$f_0 \in Y^\emptyset$ を得る。

逆に、任意の $f \in Y^\emptyset$ をとると、ある部分集合 $G \subseteq \emptyset \times Y$ を用いて $f = (\emptyset, Y, G)$ と書ける。いま $\emptyset \times Y = \emptyset$ より $G \subseteq \emptyset$ であり、一方 @prp-02-01-empty-set-properties の (1) より $\emptyset \subseteq G$ である。したがって反対称律（@prp-02-01-inclusion-properties の (2)）により $G = \emptyset$ となり、$f = (\emptyset, Y, \emptyset) = f_0$ を得る。以上より外延性の原理（@def-02-01-set-equality）から $Y^\emptyset = \{f_0\} = \{(\emptyset, Y, \emptyset)\}$ である。

**(2)** 背理法（@thm-01-04-inference-laws の (4)）を用いる。$\emptyset^X \neq \emptyset$ と仮定すると、空集合の定義（@def-02-01-empty-set）より、ある写像 $f = (X, \emptyset, G) \in \emptyset^X$ が存在する。一方、仮定 $X \neq \emptyset$ よりある元 $x_0 \in X$ が存在する。$f$ は写像であるから @def-03-01-map の存在性（全域性）により、ある $y_0 \in \emptyset$ が存在して $(x_0, y_0) \in G$ が成り立つ。しかし $y_0 \in \emptyset$ は @def-02-01-empty-set に矛盾する。したがって背理法により $\emptyset^X = \emptyset$ である。

**(3)** 定値写像 $c_b = (X, \{b\}, X \times \{b\})$ は @def-03-01-basic-maps の (3) により $X$ から $\{b\}$ への写像であるから、$c_b \in \{b\}^X$ である（なお $X = \emptyset$ のときは @prp-02-03-cartesian-product-empty-and-subset の (1) より $\emptyset \times \{b\} = \emptyset$ となり $c_b = (\emptyset, \{b\}, \emptyset)$ で空写像と一致する）。逆に任意の $f \in \{b\}^X$ をとる。任意の $x \in X$ に対し、$f(x) \in \{b\}$ より $f(x) = b = c_b(x)$ が成り立つ（$X = \emptyset$ のときは空虚な真）。$f$ と $c_b$ は定義域 $X$ と終域 $\{b\}$ も一致するため、@prp-03-01-map-equality により $f = c_b$ を得る。したがって $\{b\}^X = \{c_b\}$ である。
:::

なぜ写像全体の集合を $\operatorname{Map}(X, Y)$ だけでなく **$Y^X$**（終域を底、定義域を指数とするべき乗記法）で書くのか、具体的な有限集合の例で確認しよう。

::: {#exm-03-01-finite-map-sets}
## 有限集合上の写像全体の集合と指数記法 $Y^X$ の由来
1. **有限集合の具体列挙:** $X = \{1, 2\}$、$Y = \{a, b, c\}$（$a, b, c$ は相異なる対象）とする。写像 $f \in Y^X$ は、$1$ の行き先 $f(1) \in \{a, b, c\}$（$3$ 通り）と $2$ の行き先 $f(2) \in \{a, b, c\}$（$3$ 通り）の組 $(f(1), f(2))$ によって一意に定まる（@prp-03-01-map-equality）。したがって $Y^X$ は次の $3^2 = 9$ 個の写像からなる。

   | 写像 | $f_1$ | $f_2$ | $f_3$ | $f_4$ | $f_5$ | $f_6$ | $f_7$ | $f_8$ | $f_9$ |
   |:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
   | $f(1)$ | $a$ | $a$ | $a$ | $b$ | $b$ | $b$ | $c$ | $c$ | $c$ |
   | $f(2)$ | $a$ | $b$ | $c$ | $a$ | $b$ | $c$ | $a$ | $b$ | $c$ |

   一般に、$X$ が $m$ 個の元をもち $Y$ が $n$ 個の元をもつとき（素朴な個数として）、各 $x \in X$ に $n$ 通りの行き先を独立に割り当てられるため、$Y^X$ の元の個数は $n^m$ 個となる（@prp-03-01-boundary-maps の (1)・(2)・(3) もそれぞれ $n^0 = 1$、$m \ge 1$ での $0^m = 0$、$1^m = 1$ に対応している）。これが $Y^X$ という指数記法の由来である（「有限集合の元の個数」および一般の集合の「濃度」の厳密な定義は第5章 5.1 節で扱う）。
2. **特性関数とべき集合の結びつき（2.3 節の予告の回収準備）:** 2.3 節の補足枠で触れた通り、集合 $X$ のべき集合 $\mathcal{P}(X)$ を $2^X$ と表記する慣習は、写像全体の集合 $\{0, 1\}^X$ に由来する。実際、各部分集合 $A \in \mathcal{P}(X)$ に特性関数 $\chi_A \in \{0, 1\}^X$ を割り当てると、異なる部分集合には異なる特性関数が対応し、逆に任意の写像 $\varphi \in \{0, 1\}^X$ に対して $A = \{x \in X \mid \varphi(x) = 1\}$ とおけば $\varphi = \chi_A$ となる（本節の演習問題 5 で確認し、3.3 節・第5章で「全単射」として厳密に定式化する）。
:::

::: {.callout-note}
## コラム：2.4 節の回収——添字付き集合族・数列・順序 $n$ 組の写像としての定式化
2.4 節（@def-02-04-set-family）では、添字集合 $\Lambda$ の各元 $\lambda \in \Lambda$ に集合 $A_\lambda$ がただ一つ定まる集まりを**添字付き集合族** $(A_\lambda)_{\lambda \in \Lambda}$ と導入し、「厳密な位置づけは 3.1 節で写像として回収する」と予告した。写像が 2.3 節までの概念のみから循環なく定義された今、この約束を回収しておこう。

* **添字付き集合族:** 全体集合 $U$ を固定し、すべての $\lambda \in \Lambda$ で $A_\lambda \subseteq U$（すなわち $A_\lambda \in \mathcal{P}(U)$）となる添字付き集合族 $(A_\lambda)_{\lambda \in \Lambda}$ とは、厳密には **$\Lambda$ を定義域、$\mathcal{P}(U)$ を終域とする写像**
  $$A: \Lambda \to \mathcal{P}(U), \qquad \lambda \mapsto A_\lambda$$
  のことである（一般に全体集合 $U$ を事前に固定しない場合でも、集められた集合族 $\mathcal{F}$ を終域にとった写像 $A: \Lambda \to \mathcal{F}$ として定式化される）。添字付き集合族 $(A_\lambda)_{\lambda \in \Lambda}$ が単なる集合 $\{A_\lambda \mid \lambda \in \Lambda\} = \operatorname{Im}(A)$ と異なる理由は、前者が写像 $A$ そのもの（添字と値の組を保持する対象）であるのに対し、後者がその値域にすぎないからである。
* **数列と集合列:** 高校数学や解析学で扱う実数列 $(a_n)_{n=1}^{\infty}$ は、厳密には自然数全体の集合 $\mathbb{N}$ を定義域とする写像 $a: \mathbb{N} \to \mathbb{R}$（$n \mapsto a_n$）のことである。したがって実数列全体からなる集合は $\mathbb{R}^\mathbb{N}$ と表される。
* **順序 $n$ 組から一般の直積へ:** 2.3 節では有限個の直積 $A^n$ を順序対の繰り返しで定義したが、各 $n$ 組 $(a_1, \dots, a_n) \in A^n$ は「添字集合 $\{1, 2, \dots, n\}$ から $A$ への写像 $i \mapsto a_i$」と自然に対応する。この「直積の元を添字集合上の写像とみなす」視点こそが、3.4 節で**無限個を含む一般の直積集合** $\prod_{\lambda \in \Lambda} A_\lambda$ を定義するための決定的な鍵となる。
:::

---

### 演習問題

1. 次の各対応 $\Gamma = (X, Y, G)$ が $X$ から $Y$ への写像であるかどうかを判定し、写像である場合は値域 $\operatorname{Im}(\Gamma)$ を求め、写像でない場合は全域性・一価性のいずれ（または両方）が破れているかを具体的な反例を挙げて示せ。
   1. $X = \{1, 2, 3\}$、$Y = \{0, 1, 2\}$、$G = \{(1, 2), (2, 0), (3, 2)\}$
   2. $X = \{1, 2, 3\}$、$Y = \{0, 1, 2\}$、$G = \{(1, 0), (2, 1), (2, 2), (3, 0)\}$
   3. $X = \mathbb{R}$、$Y = \mathbb{R}$、$G = \{(x, y) \in \mathbb{R} \times \mathbb{R} \mid y^3 = x\}$
   4. $X = \mathbb{R}$、$Y = \mathbb{R}$、$G = \{(x, y) \in \mathbb{R} \times \mathbb{R} \mid y^2 = x\}$

2. 次の各規則が、指定された定義域 $X$ から終域 $Y$ への写像を well-defined に定めるかどうかを判定し、理由を述べよ。
   1. $X = \mathbb{Z}$、$Y = \mathbb{N}$ に対し、$x \mapsto x^2$
   2. $X = \mathbb{Z}$、$Y = \mathbb{N}_0$ に対し、$x \mapsto x^2$
   3. $X = \mathbb{Q}$、$Y = \mathbb{Q}$ に対し、有理数 $q = \frac{m}{n}$（$m \in \mathbb{Z},\; n \in \mathbb{N}$）について $q \mapsto \frac{2m}{n}$
   4. $X = \mathbb{Q}$、$Y = \mathbb{Q}$ に対し、有理数 $q = \frac{m}{n}$（$m \in \mathbb{Z},\; n \in \mathbb{N}$）について $q \mapsto \frac{m + 1}{n + 1}$

3. （拡張の存在条件）集合 $X, Y$ と部分集合 $A \subseteq X$ に対し、写像 $g: A \to Y$ が与えられているとする。このとき、$g$ の $X$ への拡張 $f: X \to Y$（すなわち $f|_A = g$ を満たす写像）が存在するための必要十分条件は
   $$X = \emptyset \;\lor\; Y \neq \emptyset$$
   （および、これと同値な条件 $A = X \;\lor\; Y \neq \emptyset$）であることを証明せよ。

4. （写像のグラフの集合演算的性質）同じ定義域 $X$ と終域 $Y$ をもつ2つの写像 $f, g: X \to Y$ に対し、以下の3つを証明せよ。
   1. $G_f \subseteq G_g \;\Leftrightarrow\; f = g$
   2. $G_f \cap G_g$ がある写像 $h: X \to Y$ のグラフとなるための必要十分条件は $f = g$ である。
   3. $G_f \cup G_g$ がある写像 $h: X \to Y$ のグラフとなるための必要十分条件は $f = g$ である。

5. （特性関数の性質）集合 $X$（これを全体集合とする）の任意の部分集合 $A, B \subseteq X$ と特性関数 $\chi_A, \chi_B: X \to \{0, 1\}$（@def-03-01-basic-maps の (5)）に対し、以下を証明せよ。
   1. 任意の $x \in X$ に対し、次が成り立つ。
      $$\chi_{A \cap B}(x) = \chi_A(x)\chi_B(x), \qquad \chi_{A^c}(x) = 1 - \chi_A(x), \qquad \chi_{A \cup B}(x) = \chi_A(x) + \chi_B(x) - \chi_A(x)\chi_B(x)$$
   2. $A = B \;\Leftrightarrow\; \chi_A = \chi_B$
   3. 任意の写像 $\varphi \in \{0, 1\}^X$ に対し、$\varphi = \chi_A$ を満たす部分集合 $A \in \mathcal{P}(X)$ がただ一つ存在する。

6. （一般の添字付き集合族に対する貼り合わせ）2.4 節の添字付き集合族（@def-02-04-set-family）と一般の和集合（@def-02-04-general-union-intersection）を用いて @prp-03-01-gluing-maps を一般化しよう。集合 $X, Y$ と部分集合からなる添字付き集合族 $(A_\lambda)_{\lambda \in \Lambda}$（各 $\lambda \in \Lambda$ で $A_\lambda \subseteq X$）が $X = \bigcup_{\lambda \in \Lambda} A_\lambda$ を満たすとする。各 $\lambda \in \Lambda$ に対して写像 $f_\lambda: A_\lambda \to Y$ が与えられ、任意の $\lambda, \mu \in \Lambda$ に対して
   $$f_\lambda|_{A_\lambda \cap A_\mu} = f_\mu|_{A_\lambda \cap A_\mu}$$
   が成り立つとき、すべての $\lambda \in \Lambda$ に対して $f|_{A_\lambda} = f_\lambda$ を満たす写像 $f: X \to Y$ がただ一つ存在することを証明せよ（$\Lambda = \emptyset$ の場合も含めて検証すること）。

::: {.callout-tip collapse="true"}
## ヒント・解答方針

**問1**

* (1) **写像である。** $1 \mapsto 2,\; 2 \mapsto 0,\; 3 \mapsto 2$ と各 $x \in X$ に対応する $y \in Y$ がただ一つ定まる。値域は $\operatorname{Im}(\Gamma) = \{0, 2\}$。
* (2) **写像でない（一価性の破れ）。** $2 \in X$ に対し $(2, 1) \in G$ かつ $(2, 2) \in G$ だが $1 \neq 2$（なお全域性は満たしている）。
* (3) **写像である。** 任意の実数 $x \in \mathbb{R}$ に対し、3乗して $x$ になる実数 $y = \sqrt[3]{x} \in \mathbb{R}$ はただ一つ存在する（高校数学で既知の実数の3乗根）。値域は $\operatorname{Im}(\Gamma) = \mathbb{R}$。
* (4) **写像でない（全域性・一価性の双方が破れている）。** $x = -1 \in \mathbb{R}$ に対しては $y^2 = -1$ を満たす $y \in \mathbb{R}$ が存在しない（全域性の破れ）。また $x = 1 \in \mathbb{R}$ に対しては $(1, 1) \in G$ かつ $(1, -1) \in G$ で $1 \neq -1$ である（一価性の破れ）。

**問2**

* (1) **写像を定めない（全域性の破れ）。** $x = 0 \in \mathbb{Z}$ に対し $0^2 = 0$ であるが、本書では $\mathbb{N} = \{1, 2, 3, \dots\}$ ゆえ $0 \notin \mathbb{N}$ である。終域に属さないため写像にならない。
* (2) **写像を定める。** 任意の $x \in \mathbb{Z}$ に対し $x^2 \ge 0$ なる整数であるから $x^2 \in \mathbb{N}_0$ がただ一つ定まる。
* (3) **写像を定める（well-defined である）。** 任意の $q \in \mathbb{Q}$ は $q = \frac{m}{n}$（$m \in \mathbb{Z},\; n \in \mathbb{N}$）と表せ、$\frac{2m}{n} \in \mathbb{Q}$ である。さらに2通りの表示 $\frac{m}{n} = \frac{m'}{n'}$ があったとすると、$mn' = m'n$ より $(2m)n' = (2m')n$、すなわち $\frac{2m}{n} = \frac{2m'}{n'}$ となり表示によらず値が一致する（実質 $q \mapsto 2q$）。
* (4) **写像を定めない（well-defined 性の破れ／一価性の破れ）。** $\frac{1}{2} = \frac{2}{4}$ であるが、規則を当てはめると $\frac{1+1}{2+1} = \frac{2}{3}$ と $\frac{2+1}{4+1} = \frac{3}{5}$ となり $\frac{2}{3} \neq \frac{3}{5}$ である。表示の仕方に依存するため写像を定めない。

**問3**

* まず「拡張 $f \in Y^X$ が存在する $\Leftrightarrow (X = \emptyset \lor Y \neq \emptyset)$」を示す。
  * **（$\Rightarrow$）:** 対偶（@thm-01-02-contrapositive）を示す。ド・モルガンの法則（@thm-01-02-basic-laws の (10)）より後件の否定は $X \neq \emptyset \land Y = \emptyset$ である。このとき @prp-03-01-boundary-maps の (2) より $Y^X = \emptyset^X = \emptyset$ であるため、$X$ から $Y$ への写像自体が存在せず、特に $g$ の拡張も存在しない。
  * **（$\Leftarrow$）:** $X = \emptyset \lor Y \neq \emptyset$ を仮定し、場合分けの原理（@thm-01-04-inference-laws の (3)）を用いる。
    * $X = \emptyset$ のとき：$A \subseteq X = \emptyset$ より $A = \emptyset = X$（@prp-02-01-empty-set-properties の (1) と反対称律）であるから、$f = g: X \to Y$ とおけば @prp-03-01-restriction-properties の (2) より $f|_A = g|_X = g$ となり拡張が存在する。
    * $Y \neq \emptyset$ のとき：元 $b \in Y$ を1つ選ぶ。$B = X \setminus A$ とおくと、$A, B \subseteq X$ かつ任意の $x \in X$ は排中律により $x \in A$ または $x \notin A$（すなわち $x \in B$）を満たすため $A \cup B = X$ であり、さらに $A \cap B = \emptyset$ である。$B$ 上の定値写像 $c_b: B \to Y$（@def-03-01-basic-maps の (3)）と $g: A \to Y$ は $A \cap B = \emptyset$ 上で空虚に一致するため、@prp-03-01-gluing-maps により $f|_A = g$（かつ $f|_B = c_b$）を満たす写像 $f: X \to Y$ が存在する。
* 次に、前提「$g \in Y^A$ が存在する」のもとで $(X = \emptyset \lor Y \neq \emptyset) \Leftrightarrow (A = X \lor Y \neq \emptyset)$ を確認する。
  * $X = \emptyset$ ならば $A \subseteq \emptyset$ より $A = \emptyset = X$ であるから、左辺 $\Rightarrow$ 右辺は直ちに従う。
  * 逆に $A = X \lor Y \neq \emptyset$ と仮定する。$Y \neq \emptyset$ なら左辺が成り立つ。$A = X$ かつ $Y = \emptyset$ のときは $g \in Y^A = \emptyset^X$ が存在することになるため、@prp-03-01-boundary-maps の (2) の対偶により $X = \emptyset$ を得る。よっていずれの場合も $X = \emptyset \lor Y \neq \emptyset$ が成り立つ。

**問4**

* (1) **（$\Leftarrow$）:** $f = g$ ならば $G_f = G_g$ ゆえ反射律（@prp-02-01-inclusion-properties の (1)）より $G_f \subseteq G_g$。
  **（$\Rightarrow$）:** $G_f \subseteq G_g$ と仮定する。任意の $x \in X$ をとると $(x, f(x)) \in G_f \subseteq G_g$ であり、@eq-03-01-graph-value を $g$ に適用して $f(x) = g(x)$ を得る。定義域 $X$・終域 $Y$ も一致するため @prp-03-01-map-equality より $f = g$。
* (2) **（$\Leftarrow$）:** $f = g$ ならば $G_f \cap G_g = G_f$（べき等律）であり、$h = f$ のグラフとなる。
  **（$\Rightarrow$）:** $G_f \cap G_g = G_h$ を満たす写像 $h: X \to Y$ が存在すると仮定する。@prp-02-02-inclusion-and-operations の (1) より $G_h = G_f \cap G_g \subseteq G_f$ かつ $G_h = G_f \cap G_g \subseteq G_g$ であるから、(1) を2回適用して $h = f$ かつ $h = g$、よって $f = g$ を得る。
* (3) **（$\Leftarrow$）:** $f = g$ ならば $G_f \cup G_g = G_f$ であり、$h = f$ のグラフとなる。
  **（$\Rightarrow$）:** $G_f \cup G_g = G_h$ を満たす写像 $h: X \to Y$ が存在すると仮定する。@prp-02-02-inclusion-and-operations の (1) より $G_f \subseteq G_f \cup G_g = G_h$ かつ $G_g \subseteq G_f \cup G_g = G_h$ であるから、(1) より $f = h$ かつ $g = h$、よって $f = g$ を得る。

**問5**

* (1) 任意の $x \in X$ を固定し、排中律と場合分けの原理により $x \in A, x \notin A$ と $x \in B, x \notin B$ の全4通り（あるいは各等式に必要な2〜4通り）を直接確認すればよい。
  * **$\chi_{A \cap B}(x) = \chi_A(x)\chi_B(x)$:** $x \in A \land x \in B$ のとき左辺は $1$、右辺は $1 \cdot 1 = 1$。それ以外の3通り（少なくとも一方に属さないとき）は $x \notin A \cap B$ ゆえ左辺は $0$、右辺は少なくとも一方の因子が $0$ ゆえ $0$。
  * **$\chi_{A^c}(x) = 1 - \chi_A(x)$:** $x \in A$ のとき $x \notin A^c$ ゆえ左辺は $0$、右辺は $1 - 1 = 0$。$x \notin A$ のとき $x \in A^c$ ゆえ左辺は $1$、右辺は $1 - 0 = 1$。
  * **$\chi_{A \cup B}(x) = \chi_A(x) + \chi_B(x) - \chi_A(x)\chi_B(x)$:** 4通りを直接計算する（あるいはド・モルガンの法則 $(A \cup B)^c = A^c \cap B^c$ と前2式を用いて $\chi_{A \cup B}(x) = 1 - \chi_{(A \cup B)^c}(x) = 1 - (1 - \chi_A(x))(1 - \chi_B(x)) = \chi_A(x) + \chi_B(x) - \chi_A(x)\chi_B(x)$ としても簡潔に導ける）。
* (2) **（$\Rightarrow$）:** $A = B$ ならば $\chi_A$ と $\chi_B$ は同じグラフ・同じ定義域 $X$・同じ終域 $\{0, 1\}$ をもつため $\chi_A = \chi_B$。
  **（$\Leftarrow$）:** $\chi_A = \chi_B$ と仮定する。まず $A, B \subseteq X$ であるから、$x \notin X$ のときは $x \notin A$ かつ $x \notin B$ であり帰属の真偽が一致する。そこで任意の $x \in X$ をとると、@eq-03-01-characteristic-function および仮定 $\chi_A = \chi_B$（@prp-03-01-map-equality）より $x \in A \Leftrightarrow \chi_A(x) = 1 \Leftrightarrow \chi_B(x) = 1 \Leftrightarrow x \in B$ である。したがって任意の対象 $x$ に対し $x \in A \Leftrightarrow x \in B$ となり、外延性の原理（@def-02-01-set-equality）より $A = B$ を得る。
* (3) **存在:** 任意の $\varphi \in \{0, 1\}^X$ に対し、$A = \{x \in X \mid \varphi(x) = 1\} \in \mathcal{P}(X)$ とおく。任意の $x \in X$ に対し、$\varphi(x) \in \{0, 1\}$ であるから、$x \in A$ のときは $\varphi(x) = 1 = \chi_A(x)$、$x \notin A$ のときは $\varphi(x) \neq 1$ ゆえ $\varphi(x) = 0 = \chi_A(x)$ である。よって @prp-03-01-map-equality より $\varphi = \chi_A$ である。
  **一意性:** $A, B \in \mathcal{P}(X)$ がともに $\chi_A = \varphi$、$\chi_B = \varphi$ を満たすならば $\chi_A = \chi_B$ であり、(2) により $A = B$ を得る。

**問6**

* まず $\Lambda = \emptyset$ の場合：@prp-02-04-empty-index の (1) より $X = \bigcup_{\lambda \in \emptyset} A_\lambda = \emptyset$ である。条件 $\forall \lambda \in \emptyset,\; f|_{A_\lambda} = f_\lambda$ は空虚な真となるため、@prp-03-01-boundary-maps の (1) により空写像 $f = (\emptyset, Y, \emptyset)$ が求める唯一の写像である。
* 一般の $\Lambda$（$\Lambda = \emptyset$ も含めて統一的に証明できる）：$G = \bigcup_{\lambda \in \Lambda} G_{f_\lambda}$ とおく。
  * **存在性（グラフの正当性）:** 各 $\lambda \in \Lambda$ で $G_{f_\lambda} \subseteq A_\lambda \times Y \subseteq X \times Y$ ゆえ @prp-02-04-basic-properties の (2) より $G \subseteq X \times Y$。
  * **全域性:** 任意の $x \in X = \bigcup_{\lambda \in \Lambda} A_\lambda$ に対し、@eq-02-04-general-union よりある $\lambda_0 \in \Lambda$ が存在して $x \in A_{\lambda_0}$ である。よって $y = f_{\lambda_0}(x) \in Y$ とおくと $(x, y) \in G_{f_{\lambda_0}} \subseteq G$。
  * **一価性:** $(x, y_1) \in G$ かつ $(x, y_2) \in G$ と仮定すると、ある $\lambda_1, \lambda_2 \in \Lambda$ が存在して $(x, y_1) \in G_{f_{\lambda_1}}$ かつ $(x, y_2) \in G_{f_{\lambda_2}}$ である。すると $x \in A_{\lambda_1} \cap A_{\lambda_2}$ であり、@eq-03-01-graph-value と一致条件 $f_{\lambda_1}|_{A_{\lambda_1} \cap A_{\lambda_2}} = f_{\lambda_2}|_{A_{\lambda_1} \cap A_{\lambda_2}}$ より $y_1 = f_{\lambda_1}(x) = f_{\lambda_2}(x) = y_2$ を得る。
  * **制限の一致:** 任意の $\lambda \in \Lambda$ と任意の $x \in A_\lambda$ に対し $(x, f_\lambda(x)) \in G_{f_\lambda} \subseteq G = G_f$ より $(f|_{A_\lambda})(x) = f(x) = f_\lambda(x)$、よって @prp-03-01-map-equality より $f|_{A_\lambda} = f_\lambda$。
  * **一意性:** 別の写像 $\tilde{f}: X \to Y$ も $\forall \lambda \in \Lambda,\; \tilde{f}|_{A_\lambda} = f_\lambda$ を満たすとする。任意の $x \in X = \bigcup_{\lambda \in \Lambda} A_\lambda$ をとるとある $\lambda_0 \in \Lambda$ で $x \in A_{\lambda_0}$ であるから、$\tilde{f}(x) = (\tilde{f}|_{A_{\lambda_0}})(x) = f_{\lambda_0}(x) = (f|_{A_{\lambda_0}})(x) = f(x)$ を得る。よって @prp-03-01-map-equality より $\tilde{f} = f$。
:::
