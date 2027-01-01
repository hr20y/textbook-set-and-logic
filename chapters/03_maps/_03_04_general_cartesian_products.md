## 一般の直積集合と選択関数

### 導入

2.3 節では、2つの[集合](@def-02-01-set-and-membership)の[直積集合](@def-02-03-cartesian-product) $A \times B$ を[順序対](@def-02-03-ordered-pair) $(a, b)$ の集まりとして定義し、さらに自然数 $n \in \mathbb{N}$ に関する帰納的定義によって[有限個の直積集合](@def-02-03-finite-cartesian-product) $A_1 \times \dots \times A_n$（[順序 $n$ 組](@def-02-03-finite-cartesian-product)の[集合](@def-02-01-set-and-membership)）を導入した。しかし、[順序対](@def-02-03-ordered-pair)を1つずつ入れ子にしていくこの構成法は、**有限個**の[集合](@def-02-01-set-and-membership)の直積にしか適用できない。たとえば、実数列全体 $(a_n)_{n=1}^{\infty}$ の[集合](@def-02-01-set-and-membership)や、各実数 $t \in \mathbb{R}$ に実数 $f(t) \in \mathbb{R}$ を割り当てる関数全体の[集合](@def-02-01-set-and-membership)のように、**自然数 $\mathbb{N}$ や実数 $\mathbb{R}$ のような無限集合を添字とする直積**を扱うには、[順序対](@def-02-03-ordered-pair)の繰り返しとは異なる枠組みが必要になる。

その鍵は、3.1 節のコラムで予告した**発想の転換**にある。[有限個の直積集合](@def-02-03-finite-cartesian-product) $A_1 \times \dots \times A_n$ の元である[順序 $n$ 組](@def-02-03-finite-cartesian-product) $(a_1, \dots, a_n)$ を、「$n$ 個の座標を並べたもの」と見る代わりに、

$$\text{「添字 } i \in \{1, \dots, n\} \text{ を入力すると、集合 } A_i \text{ の元 } a_i \text{ を出力する写像 } x: \{1, \dots, n\} \to \bigcup_{i=1}^{n} A_i\text{」}$$

と捉え直すのである。この見方に立てば、添字集合 $\{1, \dots, n\}$ を 2.4 節で学んだ**任意の添字集合 $\Lambda$**（無限集合や[空集合](@def-02-01-empty-set) $\emptyset$ を含む）へそのまま置き換えるだけで、任意の[添字付き集合族](@def-02-04-set-family) $(A_\lambda)_{\lambda \in \Lambda}$ の直積集合を定義できる。

本節では、第3章の締めくくりとして次の3つの柱を展開する。

1. **一般の直積集合の定義と基本性質:** [写像全体の集合（配置集合）](@def-03-01-set-of-maps)を用いて一般の直積集合 $\prod_{\lambda \in \Lambda} A_\lambda$ を厳密に定義し、空積や空因子を含む境界ケース、定数族と[配置集合](@def-03-01-set-of-maps) $Y^\Lambda$ の関係、そして 2.3 節の[有限個の直積集合](@def-02-03-finite-cartesian-product)との自然な[全単射](@def-03-03-injective-surjective-bijective)を証明する。
2. **射影と直積集合の普遍性:** 各成分を取り出す**射影** $\pi_\mu$ の[全射](@def-03-03-injective-surjective-bijective)性と直積の非空性の関係を調べ、さらに一般の直積集合を完全に特徴づける**普遍性**、およびその帰結である写像空間の分解と写像族の直積を確立する。
3. **選択関数と選択公理への橋渡し:** [空集合](@def-02-01-empty-set)を元にもたない[集合族](@def-02-04-set-family)（あるいは空でない[集合](@def-02-01-set-and-membership)からなる[添字付き集合族](@def-02-04-set-family)）から各[集合](@def-02-01-set-and-membership)の元を1つずつ選び出す**選択関数**を定義し、[集合族](@def-02-04-set-family)の選択関数・一般の直積・3.3 節で扱った[全射](@def-03-03-injective-surjective-bijective)の[右逆写像](@def-03-03-inverses)（[ファイバー](@def-03-02-image-and-preimage)族の直積）の厳密な対応を示す。あわせて、有限個の直積では容易に証明できた「空でない[集合](@def-02-01-set-and-membership)の直積は空でない」という主張が、無限個の直積では自明でなくなる構造を確認し、第6章「選択公理とその同値命題」への明確な道筋を開く。

---

### 一般の直積集合の定義と基本性質

[添字付き集合族](@def-02-04-set-family) $(A_\lambda)_{\lambda \in \Lambda}$ が与えられたとき、その[一般の和集合](@def-02-04-general-union-intersection) $U = \bigcup_{\lambda \in \Lambda} A_\lambda$ と、$\Lambda$ から $U$ への[写像全体の集合](@def-03-01-set-of-maps) $U^\Lambda = \operatorname{Map}(\Lambda, U)$ は、いずれも既知の[集合](@def-02-01-set-and-membership)である。この[配置集合](@def-03-01-set-of-maps) $U^\Lambda$ から[内包的記法](@eq-02-01-set-builder)によって切り出すことで、一般の直積集合を循環やパラドックスなく定義できる。

::: {#def-03-04-general-cartesian-product}
## 一般の直積集合
添字集合 $\Lambda$ 上の[添字付き集合族](@def-02-04-set-family) $(A_\lambda)_{\lambda \in \Lambda}$ に対し、[和集合](@def-02-04-general-union-intersection) $U = \bigcup_{\lambda \in \Lambda} A_\lambda$ を考える。$\Lambda$ から $U$ への[写像](@def-03-01-map) $x \in U^\Lambda$ のうち、すべての $\lambda \in \Lambda$ に対して $x(\lambda) \in A_\lambda$ を満たすもの全体の[集合](@def-02-01-set-and-membership)を、[集合族](@def-02-04-set-family) $(A_\lambda)_{\lambda \in \Lambda}$ の**一般の直積集合**（general Cartesian product / direct product）といい、
$$\prod_{\lambda \in \Lambda} A_\lambda = \left\{x \in \left(\bigcup_{\lambda \in \Lambda} A_\lambda\right)^{\Lambda} \;\middle|\; \forall \lambda \in \Lambda,\; x(\lambda) \in A_\lambda\right\}$$ {#eq-03-04-general-product}
と定義する。

直積集合 $\prod_{\lambda \in \Lambda} A_\lambda$ の各元 $x$ に対し、各 $\lambda \in \Lambda$ における[値](@def-03-01-map) $x(\lambda) \in A_\lambda$ を $x$ の**第 $\lambda$ 成分**（または**第 $\lambda$ 座標**）という。慣用的に $x_\lambda = x(\lambda)$ と書いて、元 $x$ を**成分記法 $(x_\lambda)_{\lambda \in \Lambda}$** で表すこともある。
:::

::: {.callout-note}
## 定義の細部に関する3つの注意
1. **なぜ[終域](@def-03-01-map)を $\bigcup_{\lambda \in \Lambda} A_\lambda$ と選ぶのか:** 本書では 3.1 節（[写像の定義](@def-03-01-map)）において[写像](@def-03-01-map)を三つ組 $(\operatorname{dom}(x), \operatorname{cod}(x), G_x)$ として定義しているため、[写像](@def-03-01-map) $x$ の[終域](@def-03-01-map)を明確に指定する必要がある。各 $x(\lambda)$ は $A_\lambda$ に属するので、すべての値を過不足なく収める最小の器は $U = \bigcup_{\lambda \in \Lambda} A_\lambda$ である。このように[終域](@def-03-01-map)を[集合族](@def-02-04-set-family) $(A_\lambda)_{\lambda \in \Lambda}$ のみから定まる $\bigcup_{\lambda \in \Lambda} A_\lambda$ に固定することで、[一般の直積集合](@def-03-04-general-cartesian-product) $\prod_{\lambda \in \Lambda} A_\lambda$ が外的な[全体集合](@def-02-02-universal-and-complement)の選び方に依存せず一意に定まる。
2. **成分記法 $(x_\lambda)_{\lambda \in \Lambda}$ の文脈による区別:** 2.4 節で導入した[添字付き集合族](@def-02-04-set-family) $(A_\lambda)_{\lambda \in \Lambda}$ も、直積の元の成分記法 $(x_\lambda)_{\lambda \in \Lambda}$ も、厳密には同じ「添字集合 $\Lambda$ を[定義域](@def-03-01-map)とする[写像](@def-03-01-map)」の別表現である。したがって記号の衝突ではなく統一的な記法であるが、各 $\lambda$ に対する値が[集合](@def-02-01-set-and-membership)なのか元なのかは文脈から明確に区別する。
3. **2.3 節の記法 $\prod_{i=1}^{n} A_i$ との整合性:** 2.3 節（[有限個の直積集合の定義](@def-02-03-finite-cartesian-product)）では有限個の直積 $A_1 \times \dots \times A_n$ を $\prod_{i=1}^{n} A_i$ と表記した。これは[順序 $n$ 組](@def-02-03-finite-cartesian-product)からなる[集合](@def-02-01-set-and-membership)であるのに対し、[一般の直積集合の定義](@def-03-04-general-cartesian-product)における $\prod_{i \in \{1, \dots, n\}} A_i$ は[写像](@def-03-01-map)からなる[集合](@def-02-01-set-and-membership)であり、[集合](@def-02-01-set-and-membership)の元としての形式的な正体は異なる。しかし直後の命題で証明する通り、両者の間には標準的な[全単射](@def-03-03-injective-surjective-bijective)が存在するため、実用上は自然に同一視される。
:::

まず、[一般の直積集合](@def-03-04-general-cartesian-product)の最も基本的な5つの性質——相等条件、空積、空因子を含む場合、定数族と[配置集合](@def-03-01-set-of-maps)の関係、および 2.3 節の[有限個の直積集合](@def-02-03-finite-cartesian-product)との[全単射](@def-03-03-injective-surjective-bijective)——をまとめて確立しよう。

::: {#prp-03-04-basic-properties}
## 一般の直積集合の基本性質
[添字付き集合族](@def-02-04-set-family) $(A_\lambda)_{\lambda \in \Lambda}$ に対し、以下が成り立つ。

1. **成分による相等条件:** 任意の $x, y \in \prod_{\lambda \in \Lambda} A_\lambda$ に対し、
   $$x = y \;\Leftrightarrow\; \forall \lambda \in \Lambda,\; x(\lambda) = y(\lambda)$$ {#eq-03-04-product-equality}
   （成分記法では $(x_\lambda)_{\lambda \in \Lambda} = (y_\lambda)_{\lambda \in \Lambda} \Leftrightarrow \forall \lambda \in \Lambda,\; x_\lambda = y_\lambda$）が成り立つ。
2. **空な添字集合（空積）:** $\Lambda = \emptyset$ のとき、
   $$\prod_{\lambda \in \emptyset} A_\lambda = \bigl\{(\emptyset, \emptyset, \emptyset)\bigr\}$$
   である。すなわち[空集合](@def-02-01-empty-set)を添字集合とする直積は、[空写像](@prp-03-01-boundary-maps) $(\emptyset, \emptyset, \emptyset)$ ただ1つを元にもつ**単元集合**（特に[空集合](@def-02-01-empty-set)ではない）である。
3. **空因子を含む場合:** ある $\lambda_0 \in \Lambda$ に対して $A_{\lambda_0} = \emptyset$ ならば、
   $$\prod_{\lambda \in \Lambda} A_\lambda = \emptyset$$
   が成り立つ。[対偶](@thm-01-02-contrapositive)をとれば、$\prod_{\lambda \in \Lambda} A_\lambda \neq \emptyset \Rightarrow \forall \lambda \in \Lambda,\; A_\lambda \neq \emptyset$ である。
4. **定数族と[配置集合](@def-03-01-set-of-maps) $Y^\Lambda$ の関係:** ある[集合](@def-02-01-set-and-membership) $Y$ に対し、すべての $\lambda \in \Lambda$ で $A_\lambda = Y$ が成り立つとする。
   * $\Lambda \neq \emptyset$ ならば、[集合](@def-02-01-set-and-membership)として厳密に
     $$\prod_{\lambda \in \Lambda} A_\lambda = Y^\Lambda$$
     が成り立つ。
   * $\Lambda = \emptyset$ のときは、$\prod_{\lambda \in \emptyset} A_\lambda = \{(\emptyset, \emptyset, \emptyset)\}$ と $Y^\emptyset = \{(\emptyset, Y, \emptyset)\}$ はともに単元集合であり、両者の間にただ一つの[全単射](@def-03-03-injective-surjective-bijective)が存在する（特に $Y = \emptyset$ ならば[集合](@def-02-01-set-and-membership)としても一致する）。
5. **[有限個の直積集合](@def-02-03-finite-cartesian-product)（2.3 節）との自然な[全単射](@def-03-03-injective-surjective-bijective):** 任意の自然数 $n \in \mathbb{N}$ と任意の[集合](@def-02-01-set-and-membership) $A_1, \dots, A_n$ に対し、$\Lambda = \{1, \dots, n\}$ 上の[一般の直積集合](@def-03-04-general-cartesian-product)から 2.3 節の[有限個の直積集合](@def-02-03-finite-cartesian-product) $A_1 \times \dots \times A_n$ への[写像](@def-03-01-map)
   $$\Phi: \prod_{i \in \{1, \dots, n\}} A_i \to A_1 \times \dots \times A_n, \qquad x \mapsto \bigl(x(1), \dots, x(n)\bigr)$$ {#eq-03-04-finite-product-bijection}
   は**[全単射](@def-03-03-injective-surjective-bijective)**である。
:::

::: {.proof}
$U = \bigcup_{\lambda \in \Lambda} A_\lambda$ とおく。

**(1)** 任意の $x, y \in \prod_{\lambda \in \Lambda} A_\lambda$ は、定義 @eq-03-04-general-product よりいずれも $U^\Lambda$ の元、すなわち[定義域](@def-03-01-map)がともに $\Lambda$、[終域](@def-03-01-map)がともに $U$ の[写像](@def-03-01-map)である。したがって[写像の相等条件](@prp-03-01-map-equality)をそのまま適用することで、$x = y \Leftrightarrow \forall \lambda \in \Lambda,\; x(\lambda) = y(\lambda)$ を得る。

**(2)** $\Lambda = \emptyset$ のとき、[空な添字集合に対する和集合](@prp-02-04-empty-index)より $U = \bigcup_{\lambda \in \emptyset} A_\lambda = \emptyset$ である。したがって[空写像の存在と一意性](@prp-03-01-boundary-maps)より
$$U^\Lambda = \emptyset^\emptyset = \bigl\{(\emptyset, \emptyset, \emptyset)\bigr\}$$
となる。ここで唯一の元 $x_0 = (\emptyset, \emptyset, \emptyset) \in \emptyset^\emptyset$ に対し、条件 $\forall \lambda \in \emptyset,\; x_0(\lambda) \in A_\lambda$ は[空集合](@def-02-01-empty-set)上の[全称命題](@def-01-03-quantifiers)であるため[空虚な真](@prp-02-01-vacuous-quantifiers)として成り立つ。ゆえに @eq-03-04-general-product より $\prod_{\lambda \in \emptyset} A_\lambda = \{(\emptyset, \emptyset, \emptyset)\}$ である。

**(3)** ある $\lambda_0 \in \Lambda$ に対し $A_{\lambda_0} = \emptyset$ と仮定する。[背理法](@thm-01-04-inference-laws)のため $\prod_{\lambda \in \Lambda} A_\lambda \neq \emptyset$ と仮定すると、[空集合の定義](@def-02-01-empty-set)よりある元 $x \in \prod_{\lambda \in \Lambda} A_\lambda$ が存在する。すると @eq-03-04-general-product より $\forall \lambda \in \Lambda,\; x(\lambda) \in A_\lambda$ であるから、特に $\lambda = \lambda_0$ に対して $x(\lambda_0) \in A_{\lambda_0} = \emptyset$ を得る。これは[空集合の定義](@def-02-01-empty-set)に[矛盾](@def-01-02-tautology-contradiction)する。したがって[背理法](@thm-01-04-inference-laws)により $\prod_{\lambda \in \Lambda} A_\lambda = \emptyset$ である。後半の主張は、[対偶の同値性](@thm-01-02-contrapositive)および[量化子の否定](@thm-01-03-quantifier-negation)により前半と[同値](@def-01-01-biconditional)である。

**(4)** すべての $\lambda \in \Lambda$ で $A_\lambda = Y$ とする。

* **$\Lambda \neq \emptyset$ のとき:** [空集合の定義](@def-02-01-empty-set)よりある添字 $\lambda_0 \in \Lambda$ が存在する。まず[和集合](@def-02-04-general-union-intersection) $U = \bigcup_{\lambda \in \Lambda} A_\lambda = Y$ を確認する。任意の対象 $y$ に対し、[一般の和集合の定義](@def-02-04-general-union-intersection)より $y \in U \Leftrightarrow \exists \lambda \in \Lambda,\; y \in A_\lambda \Leftrightarrow \exists \lambda \in \Lambda,\; y \in Y$ である。もし $y \in U$ なら $y \in Y$ であり、逆に $y \in Y$ なら $\lambda = \lambda_0 \in \Lambda$ を選べば $y \in A_{\lambda_0}$ ゆえ $y \in U$ である。よって[外延性の原理](@def-02-01-set-equality)より $U = Y$ である。すると任意の $x \in U^\Lambda = Y^\Lambda$ は[終域](@def-03-01-map)が $Y$ の[写像](@def-03-01-map)であるため、[写像の定義](@def-03-01-map)より自動的に $\forall \lambda \in \Lambda,\; x(\lambda) \in Y = A_\lambda$ を満たす。したがって @eq-03-04-general-product より $\prod_{\lambda \in \Lambda} A_\lambda = \{x \in Y^\Lambda \mid \forall \lambda \in \Lambda,\; x(\lambda) \in Y\} = Y^\Lambda$ である。
* **$\Lambda = \emptyset$ のとき:** (2) より $\prod_{\lambda \in \emptyset} A_\lambda = \{(\emptyset, \emptyset, \emptyset)\}$ であり、[空写像の存在と一意性](@prp-03-01-boundary-maps)より $Y^\emptyset = \{(\emptyset, Y, \emptyset)\}$ である。いずれも単元集合であるから、$(\emptyset, \emptyset, \emptyset) \mapsto (\emptyset, Y, \emptyset)$ で定まる[写像](@def-03-01-map)が両者の間の唯一の[全単射](@def-03-03-injective-surjective-bijective)である（$Y = \emptyset$ のときは両辺ともに $\{(\emptyset, \emptyset, \emptyset)\}$ で[集合](@def-02-01-set-and-membership)として一致する）。

**(5)** $\Lambda = \{1, \dots, n\}$、$U = \bigcup_{i \in \Lambda} A_i$、$P = \prod_{i \in \Lambda} A_i$、$Q = A_1 \times \dots \times A_n$ とおく。

まず[写像](@def-03-01-map) $\Phi: P \to Q$ の正当性を確認する。任意の $x \in P$ に対し、定義 @eq-03-04-general-product よりすべての $i \in \{1, \dots, n\}$ で $x(i) \in A_i$ がただ一つ定まるため、[順序 $n$ 組](@def-02-03-finite-cartesian-product) $(x(1), \dots, x(n)) \in Q$ がただ一つ定まる。よって[グラフ](@def-03-01-correspondence) $G_\Phi = \{(x, q) \in P \times Q \mid q = (x(1), \dots, x(n))\}$ により $\Phi: P \to Q$ は well-defined な[写像](@def-03-01-map)を定める。

次に[逆写像](@def-03-03-inverses)の候補 $\Psi: Q \to P$ を構成する。任意の $a \in Q = A_1 \times \dots \times A_n$ をとると、[有限個の直積集合の定義](@def-02-03-finite-cartesian-product)よりある $a_1 \in A_1, \dots, a_n \in A_n$ が存在して $a = (a_1, \dots, a_n)$ と表され、さらに[順序 $n$ 組の相等条件](@prp-02-03-n-tuple-equality)により各成分 $a_1, \dots, a_n$ は $a$ に対してただ一つに定まる。この各 $i \in \Lambda$ に対し $a_i \in A_i \subseteq U$（[一般の和集合の包含](@prp-02-04-basic-properties)）であるから、[部分集合](@def-02-01-subset)
$$G_a = \bigl\{(i, y) \in \Lambda \times U \;\big|\; y = a_i\bigr\} \subseteq \Lambda \times U$$
を[グラフ](@def-03-01-correspondence)にもつ[対応](@def-03-01-correspondence) $x_a = (\Lambda, U, G_a)$ を考える。任意の $i \in \Lambda$ に対し $(i, y) \in G_a$ を満たす $y \in U$ は $y = a_i$ のただ一つであるから、[写像の定義](@def-03-01-map)より $x_a \in U^\Lambda$ かつ $\forall i \in \Lambda,\; x_a(i) = a_i \in A_i$ である。よって $x_a \in P$ が $a \in Q$ に対してただ一つ定まり、$\Psi(a) = x_a$ によって[写像](@def-03-01-map) $\Psi: Q \to P$ が well-defined に定まる。

ここで $\Psi \circ \Phi = \mathrm{id}_P$ および $\Phi \circ \Psi = \mathrm{id}_Q$ を確認する（なお、ある $i$ で $A_i = \emptyset$ のときは (3) と[有限個の直積の空集合条件](@cor-02-03-finite-product-empty)より $P = \emptyset$ かつ $Q = \emptyset$ となり、以下の[全称命題](@def-01-03-quantifiers)はすべて[空虚な真](@prp-02-01-vacuous-quantifiers)としてそのまま成り立つ）。

* **$\Psi \circ \Phi = \mathrm{id}_P$:** 任意の $x \in P$ をとり、$a = \Phi(x) = (x(1), \dots, x(n)) \in Q$ とおく。すると $(\Psi \circ \Phi)(x) = \Psi(a) = x_a \in P$ であり、任意の $i \in \Lambda$ に対し $x_a(i) = x(i)$ が成り立つ。よって (1)（@eq-03-04-product-equality）より $(\Psi \circ \Phi)(x) = x = \mathrm{id}_P(x)$ である。したがって[写像の相等条件](@prp-03-01-map-equality)により $\Psi \circ \Phi = \mathrm{id}_P$ を得る。
* **$\Phi \circ \Psi = \mathrm{id}_Q$:** 任意の $a = (a_1, \dots, a_n) \in Q$ をとると、$(\Phi \circ \Psi)(a) = \Phi(x_a) = (x_a(1), \dots, x_a(n)) = (a_1, \dots, a_n) = a = \mathrm{id}_Q(a)$ である。したがって[写像の相等条件](@prp-03-01-map-equality)により $\Phi \circ \Psi = \mathrm{id}_Q$ を得る。

以上より $\Psi$ は $\Phi$ の[逆写像](@def-03-03-inverses)であるから、[逆写像の存在と一意性](@thm-03-03-inverse-existence-uniqueness)により $\Phi$ は[全単射](@def-03-03-injective-surjective-bijective)である（かつ $\Phi^{-1} = \Psi$）。
:::

[空因子を含む場合の性質](@prp-03-04-basic-properties)と、2.3 節の[有限個の直積の空集合条件](@cor-02-03-finite-product-empty)との決定的な違いに注目しておこう。2.3 節では[有限個の直積集合](@def-02-03-finite-cartesian-product)に対して**[同値](@def-01-01-biconditional)** $A_1 \times \dots \times A_n = \emptyset \Leftrightarrow \exists i \in \{1, \dots, n\},\; A_i = \emptyset$ を証明した。これに対し、[一般の直積集合](@def-03-04-general-cartesian-product)に関する[基本性質](@prp-03-04-basic-properties)の (3) では**一方向の[含意](@def-01-01-implication)**「$\exists \lambda_0 \in \Lambda,\; A_{\lambda_0} = \emptyset \Rightarrow \prod_{\lambda \in \Lambda} A_\lambda = \emptyset$」しか述べていない。逆向きの[含意](@def-01-01-implication)（[対偶](@thm-01-02-contrapositive)で言えば「$\forall \lambda \in \Lambda,\; A_\lambda \neq \emptyset \Rightarrow \prod_{\lambda \in \Lambda} A_\lambda \neq \emptyset$」）が無限個の添字集合に対してなぜここで証明できないのかは、本節の後半（選択関数）で詳しく扱う。

まずは具体的な有限の添字集合・無限の添字集合（$\mathbb{N}$ や $\mathbb{R}$ など）・境界ケースを通じて、[一般の直積集合](@def-03-04-general-cartesian-product)の姿を確かめよう。

::: {#exm-03-04-general-product-examples}
## 一般の直積集合の具体例と境界ケース
1. **有限添字集合 $\Lambda = \{1, 2\}$ と 2.3 節の直積の対比:** $A_1 = \{a, b\}$（$a \neq b$）、$A_2 = \{0, 1\}$ とすると、$U = A_1 \cup A_2 = \{a, b, 0, 1\}$ であり、$\prod_{i \in \{1, 2\}} A_i$ の元は、$x(1) \in \{a, b\}$ かつ $x(2) \in \{0, 1\}$ を満たす[写像](@def-03-01-map) $x: \{1, 2\} \to U$ である。具体的には次の4つの[写像](@def-03-01-map)からなる。
   * $x_1$: $1 \mapsto a,\; 2 \mapsto 0$（[全単射](@def-03-03-injective-surjective-bijective) $\Phi$ で[順序対](@def-02-03-ordered-pair) $(a, 0) \in A_1 \times A_2$ に対応）
   * $x_2$: $1 \mapsto a,\; 2 \mapsto 1$（$(a, 1)$ に対応）
   * $x_3$: $1 \mapsto b,\; 2 \mapsto 0$（$(b, 0)$ に対応）
   * $x_4$: $1 \mapsto b,\; 2 \mapsto 1$（$(b, 1)$ に対応）
2. **自然数 $\mathbb{N}$ を添字集合とする直積（実数列全体の[集合](@def-02-01-set-and-membership)など）:**
   * 添字集合を $\Lambda = \mathbb{N}$、すべての $n \in \mathbb{N}$ で $A_n = \mathbb{R}$ とすると、[定数族の直積の性質](@prp-03-04-basic-properties)より $\prod_{n \in \mathbb{N}} \mathbb{R} = \mathbb{R}^\mathbb{N}$ であり、これは 3.1 節で定式化した実数列 $(x_n)_{n=1}^{\infty}$ 全体の[集合](@def-02-01-set-and-membership)にほかならない。
   * 座標ごとに[集合](@def-02-01-set-and-membership)が異なる例として、各 $n \in \mathbb{N}$ に対し閉区間 $A_n = \left[-\frac{1}{n}, \frac{1}{n}\right] \subseteq \mathbb{R}$ をとった[一般の直積集合](@def-03-04-general-cartesian-product) $\prod_{n \in \mathbb{N}} \left[-\frac{1}{n}, \frac{1}{n}\right]$ を考える。[和集合](@def-02-04-general-union-intersection)は $U = \bigcup_{n \in \mathbb{N}} \left[-\frac{1}{n}, \frac{1}{n}\right] = [-1, 1]$ であるため、この直積集合の元は厳密には $\mathbb{N}$ から $[-1, 1]$ への[写像](@def-03-01-map) $x: \mathbb{N} \to [-1, 1]$ であってすべての $n \in \mathbb{N}$ で $-\frac{1}{n} \le x(n) \le \frac{1}{n}$ を満たすものである。なお、3.1 節で定式化した実数列の[終域](@def-03-01-map)は $\mathbb{R}$ であり $[-1, 1] \neq \mathbb{R}$ であるため、[写像の相等条件](@prp-03-01-map-equality)のもとでは[集合](@def-02-01-set-and-membership)そのものとしては区別されるが、[包含写像](@def-03-01-basic-maps) $\iota: [-1, 1] \to \mathbb{R}$ との合成 $x \mapsto \iota \circ x$ によって「すべての $n \in \mathbb{N}$ で $-\frac{1}{n} \le a_n \le \frac{1}{n}$ を満たす実数列 $(a_n)_{n=1}^{\infty} \in \mathbb{R}^\mathbb{N}$ 全体の[集合](@def-02-01-set-and-membership)」と自然に[全単射](@def-03-03-injective-surjective-bijective)で対応する。たとえば $x, y: \mathbb{N} \to [-1, 1]$ を $x(n) = 0$（[定値写像](@def-03-01-basic-maps)）および $y(n) = \frac{(-1)^n}{n}$ で定めれば、すべての $n \in \mathbb{N}$ で $x(n), y(n) \in \left[-\frac{1}{n}, \frac{1}{n}\right]$ を満たすため、これらはこの直積集合の元である（特にこの直積は空でない）。
3. **実数 $\mathbb{R}$ を添字集合とする直積の例:** $\Lambda = \mathbb{R}$、各 $t \in \mathbb{R}$ に対し $A_t = \mathbb{R}$ とすれば、[定数族の直積の性質](@prp-03-04-basic-properties)より $\prod_{t \in \mathbb{R}} \mathbb{R} = \mathbb{R}^\mathbb{R}$（実数上の実数値関数全体の[集合](@def-02-01-set-and-membership)）となる。また各 $t \in \mathbb{R}$ に対し $A_t = [t, t + 1]$ とすれば、[和集合](@def-02-04-general-union-intersection)が $\bigcup_{t \in \mathbb{R}} [t, t + 1] = \mathbb{R}$ に一致するため（任意の $y \in \mathbb{R}$ に対し $y \in [y, y + 1]$）、こちらは[終域](@def-03-01-map)も $\mathbb{R}$ となり、$\prod_{t \in \mathbb{R}} [t, t + 1]$ は[集合](@def-02-01-set-and-membership)として厳密に「すべての実数 $t$ に対して $t \le f(t) \le t + 1$ を満たす関数 $f: \mathbb{R} \to \mathbb{R}$」全体の[集合](@def-02-01-set-and-membership)を表す（たとえば $f(t) = t + \frac{1}{2}$ はその1つの元である）。
4. **境界ケース（空積と空因子）:**
   * $\Lambda = \emptyset$ のとき、[空積の性質](@prp-03-04-basic-properties)より $\prod_{\lambda \in \emptyset} A_\lambda = \{(\emptyset, \emptyset, \emptyset)\}$ であり、ちょうど1つの元（[空写像](@prp-03-01-boundary-maps)）をもつ。数の積において「0個の数の積（空積）を $1$ と定める」慣習と完全に整合している。
   * 一方、$\Lambda = \mathbb{N}$ に対して $A_1 = \emptyset$ かつ $n \ge 2$ で $A_n = \mathbb{R}$ とおくと、他の無限個の因子がすべて空でなくても、ただ1つの因子 $A_1 = \emptyset$ が混じっているために[空因子を含む場合の性質](@prp-03-04-basic-properties)より $\prod_{n \in \mathbb{N}} A_n = \emptyset$ である。
:::

[有限個の直積集合](@def-02-03-finite-cartesian-product)（[順序 $n$ 組](@def-02-03-finite-cartesian-product)）から[一般の直積集合](@def-03-04-general-cartesian-product)（添字集合 $\Lambda$ からの[写像](@def-03-01-map) $x: \Lambda \to \bigcup_{\lambda \in \Lambda} A_\lambda$）への発想の転換を @fig-03-04-general-cartesian-product に示す。

![有限直積の順序組から一般の直積の写像表示への発想の転換](../../assets/figures/fig-03-04-general-cartesian-product.svg){#fig-03-04-general-cartesian-product}

<!-- FIGURE_SPEC
id: fig-03-04-general-cartesian-product
output: assets/figures/fig-03-04-general-cartesian-product.svg
type: svg
size: 960x440
description: |
  左右2パネル構成で、2.3節の有限直積（順序組）から3.4節の一般の直積（写像表示）への構造的な拡張を視覚化する。
  左パネル「(a) 有限個の直積：順序 n 組 ⇔ {1, ..., n} 上の写像」:
    上段に順序 3 組 (a_1, a_2, a_3) ∈ A_1 × A_2 × A_3 を3つの箱（a_1 ∈ A_1, a_2 ∈ A_2, a_3 ∈ A_3）として横並びに描く。
    中央に両向き太矢印「自然な全単射 Φ」を配置する。
    下段に添字集合 {1, 2, 3} から A_1, A_2, A_3（全体が和集合 U = A_1 ∪ A_2 ∪ A_3 に含まれる枠）へ伸びる写像 x の矢印（1 ↦ x(1) = a_1 ∈ A_1, 2 ↦ x(2) = a_2 ∈ A_2, 3 ↦ x(3) = a_3 ∈ A_3）を描く。
  右パネル「(b) 一般の直積 ∏_{λ∈Λ} A_λ：任意の添字集合 Λ 上の写像」:
    左側に任意の添字集合 Λ（点 λ_1, λ_2, λ_3, ... を含む大きな楕円）を描き、右側に大きな枠 U = ⋃_{λ∈Λ} A_λ の中に各部分集合 A_{λ_1}, A_{λ_2}, A_{λ_3}, ... を縦に並べて描く（一部は重なっていてもよいことを示す淡い楕円）。
    各 λ ∈ Λ から対応する A_λ 内の点 x(λ) へ青色の矢印を引き、「∀λ ∈ Λ, x(λ) ∈ A_λ」という条件を明記する。
    下部に要約「x ∈ ∏_{λ∈Λ} A_λ ⇔ x: Λ → ⋃_{λ∈Λ} A_λ かつ ∀λ ∈ Λ, x(λ) ∈ A_λ」。
labels:
  - "(a) 有限直積と写像表示の対応（全単射 Φ）"
  - "(b) 一般の直積集合 ∏_{λ∈Λ} A_λ"
  - "(a_1, a_2, a_3) ∈ A_1 × A_2 × A_3"
  - "{1, 2, 3}"
  - "Λ"
  - "U = ⋃_{λ∈Λ} A_λ"
  - "A_{λ_1}"
  - "A_{λ_2}"
  - "A_{λ_3}"
  - "x(λ_1)"
  - "x(λ_2)"
  - "x(λ_3)"
  - "∀λ ∈ Λ, x(λ) ∈ A_λ"
style_notes: "白背景、クリーンな学術図表スタイル。左パネルは有限から写像への書き換えを明快に対比し、右パネルでは各集合 A_λ を淡いパステル楕円、写像 x の矢印を濃い青で描き、ラベル同士が重ならないよう十分な余白を確保する。"
-->

---

### 射影と直積集合の普遍性

3.1 節（[射影の定義](@def-03-01-basic-maps)）では、2つの[集合](@def-02-01-set-and-membership)の[直積集合](@def-02-03-cartesian-product) $X \times Y$ から第1成分・第2成分を取り出す[第1射影](@def-03-01-basic-maps) $\pi_1$ と[第2射影](@def-03-01-basic-maps) $\pi_2$ を定義した。これを[一般の直積集合](@def-03-04-general-cartesian-product) $\prod_{\lambda \in \Lambda} A_\lambda$ へと拡張しよう。

::: {#def-03-04-projection}
## 一般の直積集合の射影
[添字付き集合族](@def-02-04-set-family) $(A_\lambda)_{\lambda \in \Lambda}$ の[一般の直積集合](@def-03-04-general-cartesian-product) $P = \prod_{\lambda \in \Lambda} A_\lambda$ と、固定された任意の添字 $\mu \in \Lambda$ を考える。$P$ の各元 $x$ にその第 $\mu$ 成分 $x(\mu) \in A_\mu$ を対応させる[写像](@def-03-01-map) $\pi_\mu: P \to A_\mu$ を、[グラフ](@def-03-01-correspondence)
$$G_{\pi_\mu} = \bigl\{(x, a) \in P \times A_\mu \;\big|\; a = x(\mu)\bigr\}$$
によって定義し、**第 $\mu$ 射影**（$\mu$-th projection / 座標射影）という。すなわち、任意の $x \in \prod_{\lambda \in \Lambda} A_\lambda$ に対し、
$$\pi_\mu(x) = x(\mu)$$ {#eq-03-04-projection}
である（成分記法では $\pi_\mu\bigl((x_\lambda)_{\lambda \in \Lambda}\bigr) = x_\mu$）。実際、任意の $x \in P$ に対し @eq-03-04-general-product より $x(\mu) \in A_\mu$ がただ一つ定まるため、$G_{\pi_\mu}$ は[写像の条件](@eq-03-01-map-condition)を満たす。
:::

::: {.callout-note}
## 3.1 節の第1・第2射影との整合性
$\Lambda = \{1, 2\}$ のとき、2つの[集合](@def-02-01-set-and-membership) $A_1, A_2$ に対して 3.1 節で定義した[射影](@def-03-01-basic-maps)を仮に $p_1: A_1 \times A_2 \to A_1,\; p_2: A_1 \times A_2 \to A_2$ と書き、[一般の直積集合の射影](@def-03-04-projection)を $\pi_1: \prod_{i \in \{1, 2\}} A_i \to A_1,\; \pi_2: \prod_{i \in \{1, 2\}} A_i \to A_2$ と書く。このとき、[有限個の直積との自然な全単射](@prp-03-04-basic-properties) $\Phi: \prod_{i \in \{1, 2\}} A_i \to A_1 \times A_2,\; x \mapsto (x(1), x(2))$ に対し、任意の $x \in \prod_{i \in \{1, 2\}} A_i$ で
$$(p_1 \circ \Phi)(x) = p_1\bigl(x(1), x(2)\bigr) = x(1) = \pi_1(x), \qquad (p_2 \circ \Phi)(x) = p_2\bigl(x(1), x(2)\bigr) = x(2) = \pi_2(x)$$
が成り立つ（すなわち $p_1 \circ \Phi = \pi_1$ かつ $p_2 \circ \Phi = \pi_2$）。したがって一般の[射影](@def-03-04-projection) $\pi_\mu$ は、[全単射](@def-03-03-injective-surjective-bijective) $\Phi$ を介して 3.1 節の[射影](@def-03-01-basic-maps)と完全に一致する。
:::

3.3 節の @exm-03-03-inj-surj-bij-examples の (3) で見た通り、2つの[集合](@def-02-01-set-and-membership)の[直積集合](@def-02-03-cartesian-product) $X \times Y$ では $Y = \emptyset$ のときに $X \times \emptyset = \emptyset$ となるため、$X \neq \emptyset$ に対する[第1射影](@def-03-01-basic-maps) $\pi_1: \emptyset \to X$ は[全射](@def-03-03-injective-surjective-bijective)ではなかった。[一般の直積集合](@def-03-04-general-cartesian-product)では、[射影](@def-03-04-projection) $\pi_\mu$ の[全射](@def-03-03-injective-surjective-bijective)性は**[一般の直積集合](@def-03-04-general-cartesian-product)そのものの非空性**と次のように結びつく。注目すべきは、直積集合 $P$ が空でないことを仮定すれば、**選択公理を一切使わずに**すべての[射影](@def-03-04-projection) $\pi_\mu$ の[全射](@def-03-03-injective-surjective-bijective)性を証明できる点である。

::: {#prp-03-04-projection-surjectivity}
## 射影の全射性と直積の非空性
[添字付き集合族](@def-02-04-set-family) $(A_\lambda)_{\lambda \in \Lambda}$ とその[一般の直積集合](@def-03-04-general-cartesian-product) $P = \prod_{\lambda \in \Lambda} A_\lambda$ に対し、以下が成り立つ。

1. $P \neq \emptyset$ ならば、すべての $\mu \in \Lambda$ に対し[第 $\mu$ 射影](@def-03-04-projection) $\pi_\mu: P \to A_\mu$ は**[全射](@def-03-03-injective-surjective-bijective)**である。
2. 逆に、ある $\mu_0 \in \Lambda$ が存在して $A_{\mu_0} \neq \emptyset$ かつ[第 $\mu_0$ 射影](@def-03-04-projection) $\pi_{\mu_0}: P \to A_{\mu_0}$ が[全射](@def-03-03-injective-surjective-bijective)であるならば、$P \neq \emptyset$ である。
:::

::: {.proof}
$U = \bigcup_{\lambda \in \Lambda} A_\lambda$ とおく。

**(1)** $P \neq \emptyset$ と仮定する（なお $\Lambda = \emptyset$ のときは[全称命題](@def-01-03-quantifiers)「すべての $\mu \in \emptyset$ に対し $\pi_\mu$ は[全射](@def-03-03-injective-surjective-bijective)」は[空集合上の全称命題の性質](@prp-02-01-vacuous-quantifiers)により[空虚な真](@prp-02-01-vacuous-quantifiers)となる）。[空集合の定義](@def-02-01-empty-set)より、元 $x_0 \in P$ を1つ固定する（$x_0: \Lambda \to U$ であり、$\forall \lambda \in \Lambda,\; x_0(\lambda) \in A_\lambda$ を満たす）。

任意の $\mu \in \Lambda$ と任意の $a \in A_\mu$ をとる。$\pi_\mu(x) = a$ を満たす $x \in P$ を構成するため、$\Lambda$ を[互いに素](@def-02-02-union-intersection)な2つの[部分集合](@def-02-01-subset)
$$\Lambda_1 = \{\mu\}, \qquad \Lambda_2 = \Lambda \setminus \{\mu\}$$
に分ける。[全体集合](@def-02-02-universal-and-complement) $\Lambda$ における[補元律](@thm-02-02-basic-laws)より、$\Lambda = \Lambda_1 \cup \Lambda_2$ かつ $\Lambda_1 \cap \Lambda_2 = \emptyset$ である。いま $a \in A_\mu \subseteq U$（[一般の和集合の包含](@prp-02-04-basic-properties)）であるから、$\Lambda_1$ 上の[定値写像](@def-03-01-basic-maps) $c_a: \Lambda_1 \to U$ と、$x_0$ の $\Lambda_2$ への[制限](@def-03-01-restriction-and-extension) $x_0|_{\Lambda_2}: \Lambda_2 \to U$ をとることができる。$\Lambda_1 \cap \Lambda_2 = \emptyset$ であるため、[写像の貼り合わせ](@prp-03-01-gluing-maps)により、
$$x|_{\Lambda_1} = c_a \qquad \text{かつ} \qquad x|_{\Lambda_2} = x_0|_{\Lambda_2}$$
を満たす[写像](@def-03-01-map) $x: \Lambda \to U$（すなわち $x \in U^\Lambda$）がただ一つ存在する。

この $x$ が $P$ に属することを確認する。任意の $\lambda \in \Lambda$ をとり、[排中律](@thm-01-02-basic-laws)と[場合分けの原理](@thm-01-04-inference-laws)を用いる。

* $\lambda = \mu$ のとき：$\lambda \in \Lambda_1$ であるから、[制限の基本性質](@prp-03-01-restriction-properties)より $x(\mu) = (x|_{\Lambda_1})(\mu) = c_a(\mu) = a \in A_\mu$ である。
* $\lambda \neq \mu$ のとき：$\lambda \in \Lambda \setminus \{\mu\} = \Lambda_2$ であるから、[制限の基本性質](@prp-03-01-restriction-properties)より $x(\lambda) = (x|_{\Lambda_2})(\lambda) = (x_0|_{\Lambda_2})(\lambda) = x_0(\lambda) \in A_\lambda$ である。

いずれの場合も $x(\lambda) \in A_\lambda$ が成り立つため、@eq-03-04-general-product より $x \in P$ である。さらに $\pi_\mu(x) = x(\mu) = a$ である。$a \in A_\mu$ は任意であったから、[全射の定義](@def-03-03-injective-surjective-bijective)より $\pi_\mu: P \to A_\mu$ は[全射](@def-03-03-injective-surjective-bijective)である。

**(2)** ある $\mu_0 \in \Lambda$ に対し $A_{\mu_0} \neq \emptyset$ かつ $\pi_{\mu_0}: P \to A_{\mu_0}$ が[全射](@def-03-03-injective-surjective-bijective)であると仮定する。$A_{\mu_0} \neq \emptyset$ よりある元 $a_0 \in A_{\mu_0}$ が存在し、$\pi_{\mu_0}$ の[全射性](@eq-03-03-surjective)よりある元 $x \in P$ が存在して $\pi_{\mu_0}(x) = a_0$ を満たす。よって $P$ は少なくとも1つの元 $x$ をもつから、$P \neq \emptyset$ である。
:::

なお、$P = \emptyset$ のとき、$A_\mu \neq \emptyset$ であるような添字 $\mu \in \Lambda$ に対しては $\pi_\mu: \emptyset \to A_\mu$ は[空写像](@prp-03-01-boundary-maps)であり[全射](@def-03-03-injective-surjective-bijective)ではない（@exm-03-03-inj-surj-bij-examples の (5)）。一方、$A_\mu = \emptyset$ であるような添字 $\mu$ に対しては $\pi_\mu = \mathrm{id}_\emptyset: \emptyset \to \emptyset$ が[全単射](@def-03-03-injective-surjective-bijective)となるため、[射影の全射性と直積の非空性](@prp-03-04-projection-surjectivity)の (2) において仮定 $A_{\mu_0} \neq \emptyset$ は外すことができない。

続いて、[一般の直積集合](@def-03-04-general-cartesian-product) $\prod_{\lambda \in \Lambda} A_\lambda$ と[射影](@def-03-04-projection)族 $(\pi_\lambda)_{\lambda \in \Lambda}$ が満たす最も本質的な性質——**直積集合の普遍性**——を証明しよう。直感的には、「ある[集合](@def-02-01-set-and-membership) $W$ から直積 $\prod_{\lambda \in \Lambda} A_\lambda$ への[写像](@def-03-01-map) $f$ を1つ与えること」は、「各成分 $A_\lambda$ への[写像](@def-03-01-map) $f_\lambda: W \to A_\lambda$ をすべての $\lambda \in \Lambda$ について1組与えること」と完全に等価である、という定理である。

::: {#thm-03-04-universal-property}
## 一般の直積集合の普遍性
[添字付き集合族](@def-02-04-set-family) $(A_\lambda)_{\lambda \in \Lambda}$、その[一般の直積集合](@def-03-04-general-cartesian-product) $P = \prod_{\lambda \in \Lambda} A_\lambda$、および[射影](@def-03-04-projection)族 $(\pi_\lambda: P \to A_\lambda)_{\lambda \in \Lambda}$ を考える。任意の[集合](@def-02-01-set-and-membership) $W$ と、各 $\lambda \in \Lambda$ に対する[写像](@def-03-01-map)の族 $(f_\lambda: W \to A_\lambda)_{\lambda \in \Lambda}$ が与えられたとき、すべての $\lambda \in \Lambda$ に対して
$$\pi_\lambda \circ f = f_\lambda$$ {#eq-03-04-universal-property}
を満たす[写像](@def-03-01-map) $f: W \to P$ が**ただ一つ**存在する。具体的には、この唯一の[写像](@def-03-01-map) $f$ は各 $w \in W$ に対して、すべての $\lambda \in \Lambda$ で $\bigl(f(w)\bigr)(\lambda) = f_\lambda(w)$ を満たす元 $f(w) \in P$ を対応させる[写像](@def-03-01-map)である。
:::

::: {.proof}
$U = \bigcup_{\lambda \in \Lambda} A_\lambda$ とおく。[一意存在](@def-01-03-unique-existence)を「存在」と「一意性」の2段階に分けて証明する。

**【存在】** 任意の $w \in W$ を固定し、[直積集合](@def-02-03-cartesian-product) $\Lambda \times U$ の[部分集合](@def-02-01-subset)
$$G_w = \bigl\{(\lambda, y) \in \Lambda \times U \;\big|\; y = f_\lambda(w)\bigr\}$$
を[グラフ](@def-03-01-correspondence)にもつ[対応](@def-03-01-correspondence) $x_w = (\Lambda, U, G_w)$ を考える。任意の $\lambda \in \Lambda$ に対し、$f_\lambda: W \to A_\lambda$ は[写像](@def-03-01-map)であるから値 $f_\lambda(w) \in A_\lambda$ がただ一つ定まり、さらに $A_\lambda \subseteq U$（[一般の和集合の包含](@prp-02-04-basic-properties)）より $f_\lambda(w) \in U$ である。したがって $(\lambda, y) \in G_w$ を満たす $y \in U$ は $y = f_\lambda(w)$ のただ一つに限られる（$\Lambda = \emptyset$ のときは[空虚な真](@prp-02-01-vacuous-quantifiers)となり、$x_w = (\emptyset, \emptyset, \emptyset)$ となる）。よって[写像の定義](@def-03-01-map)より $x_w$ は $\Lambda$ から $U$ への[写像](@def-03-01-map)（$x_w \in U^\Lambda$）であり、任意の $\lambda \in \Lambda$ に対し $x_w(\lambda) = f_\lambda(w) \in A_\lambda$ を満たすため、@eq-03-04-general-product より $x_w \in P$ である。

各 $w \in W$ に対して $x_w \in P$ はただ一つ定まるから、[グラフ](@def-03-01-correspondence) $G_f = \{(w, x) \in W \times P \mid x = x_w\}$ により[写像](@def-03-01-map) $f: W \to P$（$\forall w \in W,\; f(w) = x_w$）が well-defined に定まる。

ここで任意の $\lambda \in \Lambda$ をとる。$\pi_\lambda \circ f$ と $f_\lambda$ はいずれも[定義域](@def-03-01-map)が $W$、[終域](@def-03-01-map)が $A_\lambda$ の[写像](@def-03-01-map)である。任意の $w \in W$ に対し、[合成写像の値](@eq-03-03-composition-value)、[射影の定義](@def-03-04-projection)（@eq-03-04-projection）、および $x_w$ の構成より、
$$(\pi_\lambda \circ f)(w) = \pi_\lambda\bigl(f(w)\bigr) = \pi_\lambda(x_w) = x_w(\lambda) = f_\lambda(w)$$
が成り立つ（なお $W = \emptyset$ のときは[空虚な真](@prp-02-01-vacuous-quantifiers)として成り立つ）。したがって[写像の相等条件](@prp-03-01-map-equality)により $\pi_\lambda \circ f = f_\lambda$ を得る（$\Lambda = \emptyset$ のときは[全称命題](@def-01-03-quantifiers) @eq-03-04-universal-property 自体が[空虚な真](@prp-02-01-vacuous-quantifiers)であり、$P = \{(\emptyset, \emptyset, \emptyset)\}$ への唯一の[定値写像](@def-03-01-basic-maps) $f$ が条件を満たす）。

**【一意性】** [写像](@def-03-01-map) $\tilde{f}: W \to P$ もまた $\forall \lambda \in \Lambda,\; \pi_\lambda \circ \tilde{f} = f_\lambda$ を満たすと仮定する。任意の $w \in W$ をとると、$\tilde{f}(w)$ と $f(w)$ はともに $P$ の元であり、任意の $\lambda \in \Lambda$ に対し[合成写像の値](@eq-03-03-composition-value)および @eq-03-04-projection より、
$$\bigl(\tilde{f}(w)\bigr)(\lambda) = \pi_\lambda\bigl(\tilde{f}(w)\bigr) = (\pi_\lambda \circ \tilde{f})(w) = f_\lambda(w) = (\pi_\lambda \circ f)(w) = \pi_\lambda\bigl(f(w)\bigr) = \bigl(f(w)\bigr)(\lambda)$$
が成り立つ。したがって[成分による相等条件](@prp-03-04-basic-properties)により $\tilde{f}(w) = f(w)$ を得る。$w \in W$ は任意であり、$\tilde{f}$ と $f$ は[定義域](@def-03-01-map) $W$・[終域](@def-03-01-map) $P$ も一致するため、[写像の相等条件](@prp-03-01-map-equality)により $\tilde{f} = f$ である。
:::

[一般の直積集合の普遍性](@thm-03-04-universal-property)から、直積集合に関する2つの重要な応用——**写像空間の分解**と**写像族の直積**——がただちに系として導かれる。特に (2) の (a) は、[写像](@def-03-01-map)の三つ組定義のもとでの「一般の直積の単調性」を厳密な形で与えるものである。

::: {#cor-03-04-product-maps-and-decomposition}
## 写像空間の分解と写像族の直積
以下が成り立つ。

1. **直積への写像空間の分解:** 任意の[集合](@def-02-01-set-and-membership) $W$ と[添字付き集合族](@def-02-04-set-family) $(A_\lambda)_{\lambda \in \Lambda}$（$P = \prod_{\lambda \in \Lambda} A_\lambda$、[射影](@def-03-04-projection)族を $(\pi_\lambda)_{\lambda \in \Lambda}$ とする）に対し、各[写像](@def-03-01-map) $f \in P^W$ に[写像](@def-03-01-map)の族 $(\pi_\lambda \circ f)_{\lambda \in \Lambda} \in \prod_{\lambda \in \Lambda} A_\lambda^W$ を対応させる[写像](@def-03-01-map)
   $$\Psi: \left(\prod_{\lambda \in \Lambda} A_\lambda\right)^W \to \prod_{\lambda \in \Lambda} A_\lambda^W, \qquad f \mapsto (\pi_\lambda \circ f)_{\lambda \in \Lambda}$$ {#eq-03-04-map-space-decomposition}
   は**[全単射](@def-03-03-injective-surjective-bijective)**である。
2. **写像族の直積:** 同じ添字集合 $\Lambda$ 上の2つの[添字付き集合族](@def-02-04-set-family) $(A_\lambda)_{\lambda \in \Lambda}$、$(B_\lambda)_{\lambda \in \Lambda}$（直積をそれぞれ $P_A = \prod_{\lambda \in \Lambda} A_\lambda$、$P_B = \prod_{\lambda \in \Lambda} B_\lambda$、[射影](@def-03-04-projection)を $\pi_\lambda^A, \pi_\lambda^B$ とする）と、各 $\lambda \in \Lambda$ に対する[写像](@def-03-01-map)の族 $(g_\lambda: A_\lambda \to B_\lambda)_{\lambda \in \Lambda}$ が与えられたとき、すべての $\lambda \in \Lambda$ に対して
   $$\pi_\lambda^B \circ g = g_\lambda \circ \pi_\lambda^A \qquad \Bigl(\text{すなわち } \forall x \in P_A,\; \forall \lambda \in \Lambda,\; \bigl(g(x)\bigr)(\lambda) = g_\lambda\bigl(x(\lambda)\bigr)\Bigr)$$ {#eq-03-04-product-map}
   を満たす[写像](@def-03-01-map) $g: P_A \to P_B$ が**ただ一つ**存在する。この[写像](@def-03-01-map)を **$\prod_{\lambda \in \Lambda} g_\lambda$** と表記する。さらに次が成り立つ。
   * **(a) [単射](@def-03-03-injective-surjective-bijective)の保存と単調性:** すべての $\lambda \in \Lambda$ で $g_\lambda$ が[単射](@def-03-03-injective-surjective-bijective)ならば、$\prod_{\lambda \in \Lambda} g_\lambda$ も[単射](@def-03-03-injective-surjective-bijective)である。特に $\forall \lambda \in \Lambda,\; A_\lambda \subseteq B_\lambda$ のとき、[包含写像](@def-03-01-basic-maps)族 $(\iota_\lambda: A_\lambda \to B_\lambda)_{\lambda \in \Lambda}$ の直積 $\prod_{\lambda \in \Lambda} \iota_\lambda: P_A \to P_B$ は自然な[単射](@def-03-03-injective-surjective-bijective)を定める（さらに $\bigcup_{\lambda \in \Lambda} A_\lambda = \bigcup_{\lambda \in \Lambda} B_\lambda$ が成り立てば、[集合](@def-02-01-set-and-membership)としての包含 $P_A \subseteq P_B$ が成り立つ）。
   * **(b) [全単射](@def-03-03-injective-surjective-bijective)の保存:** すべての $\lambda \in \Lambda$ で $g_\lambda$ が[全単射](@def-03-03-injective-surjective-bijective)ならば、$\prod_{\lambda \in \Lambda} g_\lambda$ も[全単射](@def-03-03-injective-surjective-bijective)であり、その[逆写像](@def-03-03-inverses)は
     $$\left(\prod_{\lambda \in \Lambda} g_\lambda\right)^{-1} = \prod_{\lambda \in \Lambda} g_\lambda^{-1}$$
     で与えられる。
:::

::: {.proof}
**(1)** $V = \bigcup_{\lambda \in \Lambda} A_\lambda^W$ とおく。任意の $f \in P^W$ と任意の $\lambda \in \Lambda$ に対し、[合成写像](@def-03-03-composition) $\pi_\lambda \circ f: W \to A_\lambda$ は $A_\lambda^W \subseteq V$ の元としてただ一つ定まるため、$\lambda \mapsto \pi_\lambda \circ f$ は $\prod_{\lambda \in \Lambda} A_\lambda^W$ のただ一つの元 $\Psi(f)$ を定める。よって $\Psi: P^W \to \prod_{\lambda \in \Lambda} A_\lambda^W$ は well-defined な[写像](@def-03-01-map)である。

ここで任意の $\varphi \in \prod_{\lambda \in \Lambda} A_\lambda^W$ をとる。各 $\lambda \in \Lambda$ に対し $f_\lambda = \varphi(\lambda) \in A_\lambda^W$ は $W$ から $A_\lambda$ への[写像](@def-03-01-map)である。任意の $f \in P^W$ に対し、[成分による相等条件](@prp-03-04-basic-properties)より、
$$\Psi(f) = \varphi \;\Leftrightarrow\; \forall \lambda \in \Lambda,\; \bigl(\Psi(f)\bigr)(\lambda) = \varphi(\lambda) \;\Leftrightarrow\; \forall \lambda \in \Lambda,\; \pi_\lambda \circ f = f_\lambda$$
が成り立つ。[一般の直積集合の普遍性](@thm-03-04-universal-property)により右辺を満たす $f \in P^W$ はただ一つ存在するから、
$$\forall \varphi \in \prod_{\lambda \in \Lambda} A_\lambda^W,\; \exists! f \in P^W,\; \Psi(f) = \varphi$$
を得る。したがって[全単射の特徴づけ](@prp-03-03-fiber-characterization)により、$\Psi$ は[全単射](@def-03-03-injective-surjective-bijective)である。

**(2)** まず[一意存在](@def-01-03-unique-existence)を示す。[一般の直積集合の普遍性](@thm-03-04-universal-property)を、$W = P_A$、[終域](@def-03-01-map)側の[集合族](@def-02-04-set-family) $(B_\lambda)_{\lambda \in \Lambda}$、および[写像](@def-03-01-map)の族 $(g_\lambda \circ \pi_\lambda^A: P_A \to B_\lambda)_{\lambda \in \Lambda}$ に適用すれば、すべての $\lambda \in \Lambda$ で $\pi_\lambda^B \circ g = g_\lambda \circ \pi_\lambda^A$ を満たす[写像](@def-03-01-map) $g: P_A \to P_B$ がただ一つ存在することが直ちに従う（また任意の $x \in P_A$ と $\lambda \in \Lambda$ に対し $(g(x))(\lambda) = (\pi_\lambda^B \circ g)(x) = (g_\lambda \circ \pi_\lambda^A)(x) = g_\lambda(x(\lambda))$ である）。

* **(a) の証明:** すべての $\lambda \in \Lambda$ で $g_\lambda$ が[単射](@def-03-03-injective-surjective-bijective)であると仮定し、$g = \prod_{\lambda \in \Lambda} g_\lambda$ とおく。任意の $x, y \in P_A$ が $g(x) = g(y)$ を満たすと仮定する。すると任意の $\lambda \in \Lambda$ に対し、@eq-03-04-product-map より
  $$g_\lambda\bigl(x(\lambda)\bigr) = \bigl(g(x)\bigr)(\lambda) = \bigl(g(y)\bigr)(\lambda) = g_\lambda\bigl(y(\lambda)\bigr)$$
  であるから、$g_\lambda$ の[単射性](@eq-03-03-injective)により $x(\lambda) = y(\lambda)$ を得る。これがすべての $\lambda \in \Lambda$ で成り立つため、[成分による相等条件](@prp-03-04-basic-properties)により $x = y$ である。よって $g$ は[単射](@def-03-03-injective-surjective-bijective)である。
  特に $\forall \lambda \in \Lambda,\; A_\lambda \subseteq B_\lambda$ のとき、各[包含写像](@def-03-01-basic-maps) $\iota_\lambda: A_\lambda \to B_\lambda$ は任意の $a_1, a_2 \in A_\lambda$ に対し $\iota_\lambda(a_1) = \iota_\lambda(a_2) \Rightarrow a_1 = a_2$ を満たすため[単射](@def-03-03-injective-surjective-bijective)であり、したがって $\prod_{\lambda \in \Lambda} \iota_\lambda: P_A \to P_B$ は[単射](@def-03-03-injective-surjective-bijective)である。さらに $U_A = \bigcup_{\lambda \in \Lambda} A_\lambda = \bigcup_{\lambda \in \Lambda} B_\lambda = U_B$ であれば、任意の $x \in P_A$ は $x \in U_A^\Lambda = U_B^\Lambda$ かつ $\forall \lambda \in \Lambda,\; x(\lambda) \in A_\lambda \subseteq B_\lambda$ を満たすから $x \in P_B$ となり、[集合](@def-02-01-set-and-membership)としての包含 $P_A \subseteq P_B$ が成り立つ。
* **(b) の証明:** すべての $\lambda \in \Lambda$ で $g_\lambda: A_\lambda \to B_\lambda$ が[全単射](@def-03-03-injective-surjective-bijective)であると仮定する。[逆写像の存在と一意性](@thm-03-03-inverse-existence-uniqueness)により各 $\lambda \in \Lambda$ に唯一の[逆写像](@def-03-03-inverses) $g_\lambda^{-1}: B_\lambda \to A_\lambda$ が存在するから、$g = \prod_{\lambda \in \Lambda} g_\lambda: P_A \to P_B$ および $h = \prod_{\lambda \in \Lambda} g_\lambda^{-1}: P_B \to P_A$ を考える。任意の $\lambda \in \Lambda$ に対し、[合成写像の結合法則と単位律](@prp-03-03-composition-basic)、@eq-03-04-product-map、および[逆写像の条件](@eq-03-03-inverse-condition)を用いると、
  $$\begin{aligned}
  \pi_\lambda^A \circ (h \circ g)
  &= (\pi_\lambda^A \circ h) \circ g
  = (g_\lambda^{-1} \circ \pi_\lambda^B) \circ g
  = g_\lambda^{-1} \circ (\pi_\lambda^B \circ g) \\
  &= g_\lambda^{-1} \circ (g_\lambda \circ \pi_\lambda^A)
  = (g_\lambda^{-1} \circ g_\lambda) \circ \pi_\lambda^A
  = \mathrm{id}_{A_\lambda} \circ \pi_\lambda^A
  = \pi_\lambda^A
  = \pi_\lambda^A \circ \mathrm{id}_{P_A}
  \end{aligned}$$
  が成り立つ。すなわち $h \circ g$ と $\mathrm{id}_{P_A}$ はともに $P_A \to P_A$ の[写像](@def-03-01-map)であって、すべての $\lambda \in \Lambda$ に対し $\pi_\lambda^A \circ k = \pi_\lambda^A$ を満たす。よって[一般の直積集合の普遍性](@thm-03-04-universal-property)の一意性により $h \circ g = \mathrm{id}_{P_A}$ を得る。まったく同様に、任意の $\lambda \in \Lambda$ に対し
  $$\pi_\lambda^B \circ (g \circ h) = (g_\lambda \circ g_\lambda^{-1}) \circ \pi_\lambda^B = \mathrm{id}_{B_\lambda} \circ \pi_\lambda^B = \pi_\lambda^B = \pi_\lambda^B \circ \mathrm{id}_{P_B}$$
  となるから、[普遍性](@thm-03-04-universal-property)の一意性により $g \circ h = \mathrm{id}_{P_B}$ を得る。したがって $h$ は $g$ の[逆写像](@def-03-03-inverses)であり、[逆写像の存在と一意性](@thm-03-03-inverse-existence-uniqueness)により $g = \prod_{\lambda \in \Lambda} g_\lambda$ は[全単射](@def-03-03-injective-surjective-bijective)かつ $g^{-1} = h = \prod_{\lambda \in \Lambda} g_\lambda^{-1}$ である。
:::

[射影](@def-03-04-projection) $\pi_\mu$ の働きと[一般の直積集合の普遍性](@thm-03-04-universal-property)（可換図式）を @fig-03-04-projection-and-universal-property に示す。

![一般の直積集合の射影と普遍性の可換図式](../../assets/figures/fig-03-04-projection-and-universal-property.svg){#fig-03-04-projection-and-universal-property}

<!-- FIGURE_SPEC
id: fig-03-04-projection-and-universal-property
output: assets/figures/fig-03-04-projection-and-universal-property.svg
type: svg
size: 960x440
description: |
  左右2パネル構成で、一般の直積集合の射影と普遍性を視覚化する。
  左パネル「(a) 第 μ 射影 π_μ: ∏_{λ∈Λ} A_λ → A_μ」:
    左側に直積集合 P = ∏_{λ∈Λ} A_λ の元 x = (x_λ)_{λ∈Λ} を縦リストまたは関数対応表（λ_1 ↦ x(λ_1), ..., μ ↦ x(μ), ...）として表示し、μ 行を淡い青でハイライトする。
    そこから右側の集合 A_μ 内の元 x(μ) へ青色の太矢印 π_μ を引き、「π_μ(x) = x(μ)（第 μ 成分を取り出す）」と注記する。
    下部に「P ≠ ∅ ならばすべての μ ∈ Λ で π_μ は全射」と付記する。
  右パネル「(b) 一般の直積集合の普遍性（可換図式）」:
    中央上部に集合 W、中央中段に一般の直積 ∏_{λ∈Λ} A_λ、下段に複数の因子集合 A_{λ_1}, A_{λ_2}, ..., A_λ, ... を横並びに配置する。
    W から ∏_{λ∈Λ} A_λ へ中央垂直の破線強調矢印「∃! f」を描く（濃い紫または赤紫で一意存在を強調）。
    ∏_{λ∈Λ} A_λ から各 A_{λ_1}, A_{λ_2}, A_λ へ青実線矢印 π_{λ_1}, π_{λ_2}, π_λ を伸ばす。
    W から各 A_{λ_1}, A_{λ_2}, A_λ へ外側の曲線または斜めの緑実線矢印 f_{λ_1}, f_{λ_2}, f_λ を伸ばす。
    下部に等式「∀λ ∈ Λ, π_λ ◦ f = f_λ（すなわち (f(w))(λ) = f_λ(w)）」と明記する。
labels:
  - "(a) 第 μ 射影 π_μ"
  - "(b) 一般の直積集合の普遍性"
  - "∏_{λ∈Λ} A_λ"
  - "W"
  - "∃! f"
  - "A_{λ_1}"
  - "A_{λ_2}"
  - "A_λ"
  - "A_μ"
  - "π_{λ_1}"
  - "π_{λ_2}"
  - "π_λ"
  - "π_μ"
  - "f_{λ_1}"
  - "f_{λ_2}"
  - "f_λ"
  - "∀λ ∈ Λ, π_λ ◦ f = f_λ"
style_notes: "白背景、クリーンな学術図表スタイル。可換図式は矢印の交差を避けて対称性よく配置し、一意存在の矢印 ∃! f は破線かつ色分け（紫系）で際立たせる。"
-->

---

### 選択関数と選択公理への導入

[一般の直積集合](@def-03-04-general-cartesian-product) $\prod_{\lambda \in \Lambda} A_\lambda$ の元 $x$ とは、各添字 $\lambda \in \Lambda$ に対して[集合](@def-02-01-set-and-membership) $A_\lambda$ の中から元 $x(\lambda) \in A_\lambda$ を**同時に1つずつ選び出す[写像](@def-03-01-map)**にほかならない。この「各[集合](@def-02-01-set-and-membership)から代表となる元を1つずつ選び出す[写像](@def-03-01-map)」を、**選択関数**という。集合論の文献では「[集合族](@def-02-04-set-family) $\mathcal{F}$ に対する定義」と「[添字付き集合族](@def-02-04-set-family) $(A_\lambda)_{\lambda \in \Lambda}$ に対する定義」の2通りの表現がともに広く使われるため、両者を明確に定義してその関係を整理しておこう。

::: {#def-03-04-choice-function}
## 選択関数
1. **[集合族](@def-02-04-set-family)に対する選択関数:** [空集合](@def-02-01-empty-set)を元にもたない[集合族](@def-02-04-set-family) $\mathcal{F}$（すなわち $\emptyset \notin \mathcal{F}$、言い換えれば $\forall A \in \mathcal{F},\; A \neq \emptyset$）に対し、[写像](@def-03-01-map)
   $$c: \mathcal{F} \to \bigcup \mathcal{F}$$
   がすべての $A \in \mathcal{F}$ に対して
   $$c(A) \in A$$ {#eq-03-04-choice-function-family}
   を満たすとき、$c$ を[集合族](@def-02-04-set-family) $\mathcal{F}$ の**選択関数**（choice function）という。特に、任意の[集合](@def-02-01-set-and-membership) $X$ に対し空でない[部分集合](@def-02-01-subset)全体 $\mathcal{F} = \mathcal{P}(X) \setminus \{\emptyset\}$ をとると $\bigcup \mathcal{F} = X$ であるから（実際 $X = \emptyset$ なら $\mathcal{F} = \emptyset$ より $\bigcup \mathcal{F} = \emptyset = X$、$X \neq \emptyset$ なら各 $x \in X$ に対し $\{x\} \in \mathcal{F}$ ゆえ $X \subseteq \bigcup \mathcal{F} \subseteq X$）、$\mathcal{P}(X) \setminus \{\emptyset\}$ の選択関数は $c: \mathcal{P}(X) \setminus \{\emptyset\} \to X$（$\forall A \in \mathcal{P}(X) \setminus \{\emptyset\},\; c(A) \in A$）となり、これを **$X$ 上の選択関数**と呼ぶこともある。
2. **[添字付き集合族](@def-02-04-set-family)に対する選択関数:** 空でない[集合](@def-02-01-set-and-membership)からなる[添字付き集合族](@def-02-04-set-family) $(A_\lambda)_{\lambda \in \Lambda}$（すなわち $\forall \lambda \in \Lambda,\; A_\lambda \neq \emptyset$）に対し、[写像](@def-03-01-map)
   $$x: \Lambda \to \bigcup_{\lambda \in \Lambda} A_\lambda$$
   がすべての $\lambda \in \Lambda$ に対して $x(\lambda) \in A_\lambda$ を満たすとき、$x$ を $(A_\lambda)_{\lambda \in \Lambda}$ の**選択関数**という。[一般の直積集合の定義](@def-03-04-general-cartesian-product)（@eq-03-04-general-product）より、これは $x \in \prod_{\lambda \in \Lambda} A_\lambda$ であることと完全に同じである。
:::

選択公理を仮定せずに成り立つ「[選択関数](@def-03-04-choice-function)」「[一般の直積集合](@def-03-04-general-cartesian-product)」「3.3 節で導入した[全射](@def-03-03-injective-surjective-bijective)の[右逆写像](@def-03-03-inverses)」の3者の厳密な関係を、次の[命題](@def-01-01-proposition)として確立しておこう。これらは第6章 6.1 節で選択公理の同値な表現を証明する際の直接の土台となる。

::: {#prp-03-04-choice-function-and-sections}
## 選択関数・一般の直積・全射の右逆写像の対応
以下が成り立つ。

1. **[集合族](@def-02-04-set-family)の[選択関数](@def-03-04-choice-function)と[一般の直積集合](@def-03-04-general-cartesian-product):** $\emptyset \notin \mathcal{F}$ を満たす任意の[集合族](@def-02-04-set-family) $\mathcal{F}$ に対し、$\mathcal{F}$ 自身を添字集合とする[添字付き集合族](@def-02-04-set-family) $(A)_{A \in \mathcal{F}}$ を考えると、$\mathcal{F}$ の[選択関数](@def-03-04-choice-function)全体の[集合](@def-02-01-set-and-membership)は一般の直積 $\prod_{A \in \mathcal{F}} A$ と[集合](@def-02-01-set-and-membership)として一致する。逆に、空でない[集合](@def-02-01-set-and-membership)からなる任意の[添字付き集合族](@def-02-04-set-family) $(A_\lambda)_{\lambda \in \Lambda}$ に対し、その[値域](@def-03-01-map)の[集合族](@def-02-04-set-family) $\mathcal{F} = \{A_\lambda \mid \lambda \in \Lambda\}$（$\emptyset \notin \mathcal{F}$）に[選択関数](@def-03-04-choice-function) $c: \mathcal{F} \to \bigcup \mathcal{F}$ が存在すれば、一般の直積 $\prod_{\lambda \in \Lambda} A_\lambda$ は空でない。
2. **有限族における[選択関数](@def-03-04-choice-function)の存在:** 任意の自然数 $n \in \mathbb{N}$ と空でない有限個の[集合](@def-02-01-set-and-membership) $A_1, \dots, A_n$ に対し、一般の直積 $\prod_{i \in \{1, \dots, n\}} A_i$ は空でない（すなわち[選択関数](@def-03-04-choice-function)が必ず存在する）。
3. **[右逆写像](@def-03-03-inverses)と[ファイバー](@def-03-02-image-and-preimage)の直積の厳密な一致:** 任意の[写像](@def-03-01-map) $f: X \to Y$ に対し、各 $y \in Y$ 上の[ファイバー](@def-03-02-image-and-preimage)からなる[添字付き集合族](@def-02-04-set-family) $\bigl(f^{-1}(\{y\})\bigr)_{y \in Y}$ を考えると、[集合](@def-02-01-set-and-membership)として厳密に
   $$\prod_{y \in Y} f^{-1}(\{y\}) = \bigl\{h \in X^Y \;\big|\; f \circ h = \mathrm{id}_Y\bigr\}$$ {#eq-03-04-right-inverses-as-product}
   が成り立つ。すなわち、$f$ の[右逆写像](@def-03-03-inverses)全体の[集合](@def-02-01-set-and-membership)は[ファイバー](@def-03-02-image-and-preimage)族の一般の直積にほかならず、特に $f$ が[右逆写像](@def-03-03-inverses)をもつための[必要十分条件](@def-01-02-necessary-sufficient)は $\prod_{y \in Y} f^{-1}(\{y\}) \neq \emptyset$ である。
:::

::: {.proof}
**(1)** まず前半を示す。$\mathcal{F}$ を添字集合自身で添字づけた族 $(A)_{A \in \mathcal{F}}$ の[和集合](@def-02-04-general-union-intersection)は $\bigcup_{A \in \mathcal{F}} A = \bigcup \mathcal{F}$（[一般の和集合の定義](@def-02-04-general-union-intersection)）であるから、[一般の直積集合の定義](@def-03-04-general-cartesian-product)（@eq-03-04-general-product）より
$$\prod_{A \in \mathcal{F}} A = \left\{c \in \left(\bigcup \mathcal{F}\right)^{\mathcal{F}} \;\middle|\; \forall A \in \mathcal{F},\; c(A) \in A\right\}$$
となり、これは[集合族に対する選択関数の定義](@def-03-04-choice-function)による[選択関数](@def-03-04-choice-function)全体の[集合](@def-02-01-set-and-membership)と定義そのものが完全に一致する。

次に後半を示す。$(A_\lambda)_{\lambda \in \Lambda}$ を空でない[集合](@def-02-01-set-and-membership)からなる[添字付き集合族](@def-02-04-set-family)とし、$\mathcal{F} = \{A_\lambda \mid \lambda \in \Lambda\}$ とおく。まず $\bigcup \mathcal{F} = \bigcup_{\lambda \in \Lambda} A_\lambda$ を確認する。任意の対象 $u$ に対し、[一般の和集合の定義](@def-02-04-general-union-intersection)より
$$u \in \bigcup \mathcal{F} \;\Leftrightarrow\; \exists A \in \mathcal{F},\; u \in A \;\Leftrightarrow\; \exists \lambda \in \Lambda,\; u \in A_\lambda \;\Leftrightarrow\; u \in \bigcup_{\lambda \in \Lambda} A_\lambda$$
であるから、[外延性の原理](@def-02-01-set-equality)より $U = \bigcup \mathcal{F} = \bigcup_{\lambda \in \Lambda} A_\lambda$ を得る。いま $\mathcal{F}$ の[選択関数](@def-03-04-choice-function) $c: \mathcal{F} \to U$ が存在すると仮定し、[添字付き集合族](@def-02-04-set-family)を定める[写像](@def-03-01-map) $\alpha: \Lambda \to \mathcal{F},\; \lambda \mapsto A_\lambda$（3.1 節コラム）との[合成写像](@def-03-03-composition) $x = c \circ \alpha: \Lambda \to U$（すなわち $\forall \lambda \in \Lambda,\; x(\lambda) = c(A_\lambda)$）を考える。任意の $\lambda \in \Lambda$ に対し $A_\lambda \in \mathcal{F}$ であるから、[選択関数](@def-03-04-choice-function)の条件 @eq-03-04-choice-function-family より $x(\lambda) = c(A_\lambda) \in A_\lambda$ である。したがって $x \in \prod_{\lambda \in \Lambda} A_\lambda$ であり、$\prod_{\lambda \in \Lambda} A_\lambda \neq \emptyset$ を得る。

**(2)** すべての $i \in \{1, \dots, n\}$ で $A_i \neq \emptyset$ であるから、[有限個の直積の空集合条件](@cor-02-03-finite-product-empty)の[対偶](@thm-01-02-contrapositive)により $A_1 \times \dots \times A_n \neq \emptyset$ である。また[有限個の直積との自然な全単射](@prp-03-04-basic-properties)により[全単射](@def-03-03-injective-surjective-bijective) $\Phi: \prod_{i \in \{1, \dots, n\}} A_i \to A_1 \times \dots \times A_n$ が存在する。ここで[背理法](@thm-01-04-inference-laws)のため $\prod_{i \in \{1, \dots, n\}} A_i = \emptyset$ と仮定すると、$\Phi$ は[空写像](@prp-03-01-boundary-maps)となり $\operatorname{Im}(\Phi) = \Phi(\emptyset) = \emptyset \neq A_1 \times \dots \times A_n$ となって $\Phi$ の[全射性](@prp-03-03-fiber-characterization)に[矛盾](@def-01-02-tautology-contradiction)する。したがって[背理法](@thm-01-04-inference-laws)により $\prod_{i \in \{1, \dots, n\}} A_i \neq \emptyset$ である。

**(3)** まず、[ファイバー](@def-03-02-image-and-preimage)族の[和集合](@def-02-04-general-union-intersection) $U_f = \bigcup_{y \in Y} f^{-1}(\{y\})$ が $X$ に一致することを[双方向包含](@prp-02-01-inclusion-properties)で示す。

* **($U_f \subseteq X$):** すべての $y \in Y$ に対し $f^{-1}(\{y\}) \subseteq X$（[ファイバーの定義](@def-03-02-image-and-preimage)）であるから、[一般の和集合の最小性](@prp-02-04-basic-properties)により $U_f \subseteq X$ である（$Y = \emptyset$ のときも[空な添字集合に対する和集合](@prp-02-04-empty-index)と[空集合の最小性](@prp-02-01-empty-set-properties)より $U_f = \emptyset \subseteq X$）。
* **($X \subseteq U_f$):** 任意の $x \in X$ をとり、$y = f(x) \in Y$ とおく。すると[ファイバーの定義](@eq-03-02-fiber)より $x \in f^{-1}(\{y\})$ であり、[一般の和集合の包含](@prp-02-04-basic-properties)より $f^{-1}(\{y\}) \subseteq U_f$ であるから $x \in U_f$ を得る（$X = \emptyset$ のときは空虚に成り立つ）。

以上より $U_f = X$ である。したがって定義 @eq-03-04-general-product により
$$\prod_{y \in Y} f^{-1}(\{y\}) = \left\{h \in X^Y \;\middle|\; \forall y \in Y,\; h(y) \in f^{-1}(\{y\})\right\}$$
となる。ここで両辺はいずれも $X^Y$ の[部分集合](@def-02-01-subset)であるから、任意の $h \in X^Y$ をとる。[ファイバーの定義](@eq-03-02-fiber)、[合成写像の値](@eq-03-03-composition-value)、[恒等写像の定義](@def-03-01-basic-maps)、および[写像の相等条件](@prp-03-01-map-equality)を順に用いると、
$$\begin{aligned}
h \in \prod_{y \in Y} f^{-1}(\{y\})
&\;\Leftrightarrow\; \forall y \in Y,\; h(y) \in f^{-1}(\{y\}) \\
&\;\Leftrightarrow\; \forall y \in Y,\; f\bigl(h(y)\bigr) = y \\
&\;\Leftrightarrow\; \forall y \in Y,\; (f \circ h)(y) = \mathrm{id}_Y(y) \\
&\;\Leftrightarrow\; f \circ h = \mathrm{id}_Y
\end{aligned}$$
が成り立つ。よって[外延性の原理](@def-02-01-set-equality)により @eq-03-04-right-inverses-as-product を得る。後半の[必要十分条件](@def-01-02-necessary-sufficient)は、[右逆写像の定義](@def-03-03-inverses)と @eq-03-04-right-inverses-as-product から直ちに従う。
:::

[右逆写像とファイバーの直積の一致](@prp-03-04-choice-function-and-sections)において、もし $f: X \to Y$ が[全射](@def-03-03-injective-surjective-bijective)でないならばある $y_0 \in Y$ で $f^{-1}(\{y_0\}) = \emptyset$ となるため、[空因子を含む場合の性質](@prp-03-04-basic-properties)より $\prod_{y \in Y} f^{-1}(\{y\}) = \emptyset$、すなわち $f$ には[右逆写像](@def-03-03-inverses)が存在しないことが直ちに再現される（3.3 節の[右逆写像と全射性の関係](@prp-03-03-one-sided-inverses)の別証にもなっている）。一方、$f$ が[全射](@def-03-03-injective-surjective-bijective)のときはすべての $y \in Y$ で $f^{-1}(\{y\}) \neq \emptyset$ となるから、「$f$ が[右逆写像](@def-03-03-inverses)をもつこと」は「空でない[集合](@def-02-01-set-and-membership)からなる[ファイバー](@def-03-02-image-and-preimage)族 $(f^{-1}(\{y\}))_{y \in Y}$ に[選択関数](@def-03-04-choice-function)が存在すること」と完全に[同値](@def-01-01-biconditional)である。

具体的に[選択関数](@def-03-04-choice-function)を構成できる例と、初等的な規則による構成が困難になる例を比較してみよう。

::: {#exm-03-04-choice-function-examples}
## 選択関数を構成できる例と構成が非自明になる例
1. **自然数 $\mathbb{N}$ の空でない[部分集合](@def-02-01-subset)からなる[集合族](@def-02-04-set-family) $\mathcal{F} = \mathcal{P}(\mathbb{N}) \setminus \{\emptyset\}$:**
   自然数全体の[集合](@def-02-01-set-and-membership) $\mathbb{N} = \{1, 2, 3, \dots\}$ には「空でない任意の[部分集合](@def-02-01-subset) $A \subseteq \mathbb{N}$ が最小元 $\min A \in A$ をただ一つもつ」という基本性質がある（※この性質の順序論的な厳密定式化——**整列集合**——は第4章 4.4 節で改めて扱う）。これを用いると、
   $$c: \mathcal{P}(\mathbb{N}) \setminus \{\emptyset\} \to \mathbb{N}, \qquad A \mapsto \min A$$
   は各 $A \in \mathcal{P}(\mathbb{N}) \setminus \{\emptyset\}$ に対し $c(A) = \min A \in A$ をただ一つ定めるため、$\mathbb{N}$ 上の[選択関数](@def-03-04-choice-function)である。
2. **有界閉区間からなる任意の[添字付き集合族](@def-02-04-set-family):**
   任意の添字集合 $\Lambda$ の各元 $\lambda \in \Lambda$ に対し実数 $a_\lambda, b_\lambda \in \mathbb{R}$（$a_\lambda \le b_\lambda$）が与えられ、有界閉区間 $A_\lambda = [a_\lambda, b_\lambda]$ からなる族 $(A_\lambda)_{\lambda \in \Lambda}$ を考える（[和集合](@def-02-04-general-union-intersection)を $U = \bigcup_{\lambda \in \Lambda} [a_\lambda, b_\lambda]$ とおく）。このとき、たとえば左端点を選ぶ[写像](@def-03-01-map) $x: \Lambda \to U,\; \lambda \mapsto a_\lambda$ や中点を選ぶ[写像](@def-03-01-map) $y: \Lambda \to U,\; \lambda \mapsto \frac{a_\lambda + b_\lambda}{2}$ は、$\Lambda$ がどのような無限集合（たとえば $\Lambda = \mathbb{R}$）であってもすべての $\lambda \in \Lambda$ で $x(\lambda), y(\lambda) \in [a_\lambda, b_\lambda]$ を満たす明確な[選択関数](@def-03-04-choice-function)（$\prod_{\lambda \in \Lambda} [a_\lambda, b_\lambda]$ の元）を与える。
3. **具体的な[全射](@def-03-03-injective-surjective-bijective)の[右逆写像](@def-03-03-inverses)（[ファイバー](@def-03-02-image-and-preimage)族の[選択関数](@def-03-04-choice-function)）:**
   [全射](@def-03-03-injective-surjective-bijective) $f: \mathbb{R} \to \mathbb{R}_{\ge 0},\; x \mapsto x^2$ に対し、各 $y \in \mathbb{R}_{\ge 0}$ の[ファイバー](@def-03-02-image-and-preimage)は $f^{-1}(\{y\}) = \{-\sqrt{y}, \sqrt{y}\}$ である。各[ファイバー](@def-03-02-image-and-preimage)から非負の方を選ぶ[写像](@def-03-01-map) $h_+: \mathbb{R}_{\ge 0} \to \mathbb{R},\; y \mapsto \sqrt{y}$ や、非正の方を選ぶ[写像](@def-03-01-map) $h_-: \mathbb{R}_{\ge 0} \to \mathbb{R},\; y \mapsto -\sqrt{y}$ は、いずれも @eq-03-04-right-inverses-as-product における $\prod_{y \in \mathbb{R}_{\ge 0}} f^{-1}(\{y\})$ の元（[右逆写像](@def-03-03-inverses)）である。
4. **実数 $\mathbb{R}$ の空でない[部分集合](@def-02-01-subset)からなる[集合族](@def-02-04-set-family) $\mathcal{F} = \mathcal{P}(\mathbb{R}) \setminus \{\emptyset\}$（具体的な構成の困難さ）:**
   (1) の $\mathbb{N}$ を $\mathbb{R}$ に置き換えて、空でない任意の[部分集合](@def-02-01-subset) $A \subseteq \mathbb{R}$ から1点を選ぶ[選択関数](@def-03-04-choice-function) $c: \mathcal{P}(\mathbb{R}) \setminus \{\emptyset\} \to \mathbb{R}$ を (1)・(2) と同様の初等的な方法で与えようとすると直ちに行き詰まる。実際、開区間 $(0, 1)$ や $\mathbb{R}$ 全体には最小元も最大元もなく、有界でない[集合](@def-02-01-set-and-membership)には中点も定義できないため、最小元・最大元・中点といった標準的な手順ではすべての $A \in \mathcal{P}(\mathbb{R}) \setminus \{\emptyset\}$ を覆う具体的な構成法を与えられない（ただし、これらの手順が失敗すること自体は[選択関数](@def-03-04-choice-function)が存在しないことを意味しない。選択公理を仮定すれば $\mathbb{R}$ 上の[選択関数](@def-03-04-choice-function)の存在が導かれる一方、ZF が無矛盾であるという仮定のもとでは、選択公理を含まない公理系 ZF のみから $\mathbb{R}$ 上の[選択関数](@def-03-04-choice-function)の存在を証明することはできないことが知られている。このように「具体的な構成法が与えられているか」と「[選択関数](@def-03-04-choice-function)が存在するか（あるいは公理系から証明できるか）」は区別して捉える必要がある）。
:::

::: {.callout-note}
## コラム：「無限個の非空集合の直積は空でないか？」——選択公理と第6章への橋渡し
[有限族における選択関数の存在](@prp-03-04-choice-function-and-sections)で証明した通り、**有限個**の空でない[集合](@def-02-01-set-and-membership) $A_1, \dots, A_n$ の直積 $\prod_{i=1}^{n} A_i$ は必ず空でない（[数学的帰納法](@prp-01-04-mathematical-induction)によって、$A_1$ から1つ、$A_2$ から1つ、……、$A_n$ から1つと有限回の選択を行えば証明できる）。

では、**無限個**の空でない[集合](@def-02-01-set-and-membership)からなる一般の[添字付き集合族](@def-02-04-set-family) $(A_\lambda)_{\lambda \in \Lambda}$（$\forall \lambda \in \Lambda,\; A_\lambda \neq \emptyset$）について、
$$\prod_{\lambda \in \Lambda} A_\lambda \neq \emptyset$$
すなわち「[選択関数](@def-03-04-choice-function)が必ず存在する」と言えるだろうか。

哲学者・数学者のバートランド・ラッセル（Bertrand Russell）は、この問題の微妙さを次の有名な比喩で説明した。**無限足の靴**の集まりがあるとき、各足から1つずつ靴を選ぶには「左の靴を選ぶ」という統一的な規則を与えられる（@exm-03-04-choice-function-examples の (1)〜(3) に相当する）。これに対し、左右の区別がない**無限足の靴下**の集まりでは、「左を選ぶ」のような一様な識別基準を適用できず、どの靴下を選ぶかを指定する具体的な選択規則が見当たらない（@exm-03-04-choice-function-examples の (4) に相当する状況の直感的な比喩である。もっとも、比喩によって分かるのは左右の区別に基づく素朴な手順が使えないことにとどまり、[選択関数](@def-03-04-choice-function)や選択規則の存否そのものを数学的に証明するものではない点に注意したい）。

実は、3.3 節の補足でも触れた通り、**ZF が無矛盾であるという仮定のもとでは**、通常の集合論の基本公理（選択公理を含まない公理系 **ZF**）のみからは、「空でない[集合](@def-02-01-set-and-membership)からなる**任意の**[添字付き集合族](@def-02-04-set-family)の[一般の直積集合](@def-03-04-general-cartesian-product)は空でない」という[命題](@def-01-01-proposition)は証明も反証もできない（すなわち ZF から独立である）ことが知られている（なお、この独立性の証明は公理的集合論の専門領域に属するため本書の対象外とする）。そこで現代数学の標準的な枠組み（ZFC）では、この[命題](@def-01-01-proposition)を独立した公理——**選択公理（Axiom of Choice, AC）**——として採用する。

また、[写像族の直積](@cor-03-04-product-maps-and-decomposition)で「すべての $g_\lambda$ が[単射](@def-03-03-injective-surjective-bijective)（あるいは[全単射](@def-03-03-injective-surjective-bijective)）ならば $\prod_{\lambda \in \Lambda} g_\lambda$ も[単射](@def-03-03-injective-surjective-bijective)（あるいは[全単射](@def-03-03-injective-surjective-bijective)）である」と証明したが、そこに「すべての $g_\lambda$ が**[全射](@def-03-03-injective-surjective-bijective)**ならば $\prod_{\lambda \in \Lambda} g_\lambda$ も[全射](@def-03-03-injective-surjective-bijective)である」を含めなかった理由もここにある。実際、与えられた $y \in \prod_{\lambda \in \Lambda} B_\lambda$ に対して $\bigl(\prod g_\lambda\bigr)(x) = y$ を満たす $x \in \prod_{\lambda \in \Lambda} A_\lambda$ を得るには、各 $\lambda \in \Lambda$ の空でない[ファイバー](@def-03-02-image-and-preimage) $g_\lambda^{-1}(\{y(\lambda)\})$ から同時に元 $x(\lambda)$ を選び出す必要があり、この[全射](@def-03-03-injective-surjective-bijective)の保存則自体も選択公理と本質的に結びついている。

第6章では、この**選択公理**を正式に定式化し、本節で準備した3つの表現——(1) [空集合](@def-02-01-empty-set)を元にもたない任意の[集合族](@def-02-04-set-family)（$\emptyset \notin \mathcal{F}$）に対する[選択関数](@def-03-04-choice-function)の存在、(2) 空でない[集合](@def-02-01-set-and-membership)からなる任意の[添字付き集合族](@def-02-04-set-family)（$\forall \lambda \in \Lambda,\; A_\lambda \neq \emptyset$）の[一般の直積集合](@def-03-04-general-cartesian-product)の非空性、(3) 任意の[全射](@def-03-03-injective-surjective-bijective)に対する[右逆写像](@def-03-03-inverses)の存在——が互いに[同値](@def-01-01-biconditional)であることを 6.1 節で証明したうえで、さらに**ツォルンの補題**（6.2 節）および**整列可能定理**（6.3 節）との[同値](@def-01-01-biconditional)性へと進む。
:::

[選択関数](@def-03-04-choice-function)の構造と、[全射](@def-03-03-injective-surjective-bijective)の[ファイバー](@def-03-02-image-and-preimage)分解・[右逆写像](@def-03-03-inverses)（切断）との完全な対応を @fig-03-04-choice-function-and-right-inverse に示す。

![選択関数の働きと、全射のファイバー分解・右逆写像との対応](../../assets/figures/fig-03-04-choice-function-and-right-inverse.svg){#fig-03-04-choice-function-and-right-inverse}

<!-- FIGURE_SPEC
id: fig-03-04-choice-function-and-right-inverse
output: assets/figures/fig-03-04-choice-function-and-right-inverse.svg
type: svg
size: 960x460
description: |
  左右2パネル構成で、選択関数の直感的意味と全射の右逆写像（切断）との同値な構造を視覚化する。
  左パネル「(a) 集合族の選択関数 c: F → ⋃F」:
    空でない複数の集合 A_1, A_2, A_3, A_4, ... を縦長または円形の袋（淡い青・緑・黄・紫の楕円、それぞれ複数の点を含む）として横に並べ、各袋の中からちょうど1つの点 c(A_1) ∈ A_1, c(A_2) ∈ A_2, c(A_3) ∈ A_3, c(A_4) ∈ A_4 を濃い赤丸で選び出し、それらを結ぶ破線カーブ（選択関数 c）を描く。
    下部に「∀A ∈ F, c(A) ∈ A（c ∈ ∏_{A∈F} A）」と注記する。
  右パネル「(b) 全射 f: X → Y のファイバー分解と右逆写像 h」:
    上段に定義域 X を縦長のファイバーの束（y_1 上のファイバー f^{-1}({y_1}), y_2 上のファイバー f^{-1}({y_2}), y_3 上のファイバー f^{-1}({y_3}), ... の縦帯が並んだ長方形）として描き、下段に底空間 Y（点 y_1, y_2, y_3, ... が並ぶ水平帯）を配置する。
    各ファイバー全体から下の点 y_i へ下向きの灰矢印 f を描き、逆に下の各点 y_i から各ファイバー内の選ばれた1点 h(y_i) ∈ f^{-1}({y_i}) へ上向きの緑矢印 h を描いて、選ばれた点を横切る曲線（切断 section）を緑実線で強調する。
    下部に等式「∏_{y∈Y} f^{-1}({y}) = {h ∈ X^Y | f ◦ h = id_Y}」と明記する。
labels:
  - "(a) 集合族の選択関数 c ∈ ∏_{A∈F} A"
  - "(b) 全射のファイバー族と右逆写像 h（切断）"
  - "A_1"
  - "A_2"
  - "A_3"
  - "A_4"
  - "c(A_1)"
  - "c(A_2)"
  - "c(A_3)"
  - "c(A_4)"
  - "X"
  - "Y"
  - "f"
  - "h"
  - "f^{-1}({y_1})"
  - "f^{-1}({y_2})"
  - "f^{-1}({y_3})"
  - "y_1"
  - "y_2"
  - "y_3"
  - "∏_{y∈Y} f^{-1}({y}) = {h ∈ X^Y | f ◦ h = id_Y}"
style_notes: "白背景、クリーンな学術図表スタイル。左パネルは各袋から1点を選ぶ選択のイメージを鮮明に、右パネルはファイバーの束を横に貫く切断（右逆写像 h）の幾何学的イメージを緑線で強調し、文字と矢印が重ならない十分な余白を確保する。"
-->

---

### 演習問題

1. 添字集合 $\Lambda = \{1, 2, 3\}$ 上の[添字付き集合族](@def-02-04-set-family)を $A_1 = \{0, 1\}$、$A_2 = \{a\}$、$A_3 = \{x, y\}$（$0, 1, a, x, y$ は互いに相異なる対象とする）で定める。
   1. [一般の直積集合](@def-03-04-general-cartesian-product) $P = \prod_{i \in \{1, 2, 3\}} A_i$ のすべての元を、[写像](@def-03-01-map) $f: \{1, 2, 3\} \to U$（$U = A_1 \cup A_2 \cup A_3$）の対応表として列挙せよ。
   2. 各元 $f \in P$ に対し、[第1射影](@def-03-04-projection) $\pi_1(f)$、[第2射影](@def-03-04-projection) $\pi_2(f)$、[第3射影](@def-03-04-projection) $\pi_3(f)$ の値、および[有限個の直積との自然な全単射](@prp-03-04-basic-properties) $\Phi: P \to A_1 \times A_2 \times A_3$ による像 $\Phi(f)$ を求めよ。
   3. [射影](@def-03-04-projection) $\pi_1, \pi_2, \pi_3$ のうち[単射](@def-03-03-injective-surjective-bijective)であるもの・[全射](@def-03-03-injective-surjective-bijective)であるものをそれぞれ判定せよ。

2. （添字集合の付け替え）[添字付き集合族](@def-02-04-set-family) $(A_\lambda)_{\lambda \in \Lambda}$ と、別の添字集合 $M$ からの**[全単射](@def-03-03-injective-surjective-bijective)** $\sigma: M \to \Lambda$ が与えられているとする。このとき、新しい[添字付き集合族](@def-02-04-set-family) $(A_{\sigma(\mu)})_{\mu \in M}$ に対し、
   $$\Theta: \prod_{\lambda \in \Lambda} A_\lambda \to \prod_{\mu \in M} A_{\sigma(\mu)}, \qquad x \mapsto x \circ \sigma$$
   が well-defined な[写像](@def-03-01-map)であり、さらに**[全単射](@def-03-03-injective-surjective-bijective)**であることを証明せよ（なお $\Lambda = \emptyset$ の場合も含めて成り立つことを確認すること）。

3. （添字集合の分割と一般の直積の結合法則）[添字付き集合族](@def-02-04-set-family) $(A_\lambda)_{\lambda \in \Lambda}$ に対し、添字集合 $\Lambda$ が[互いに素](@def-02-02-union-intersection)な2つの[部分集合](@def-02-01-subset)の和 $\Lambda = \Lambda_1 \cup \Lambda_2$（$\Lambda_1 \cap \Lambda_2 = \emptyset$）に分けられているとする。このとき、[一般の直積集合](@def-03-04-general-cartesian-product) $\prod_{\lambda \in \Lambda} A_\lambda$ と、2つの直積の[直積集合](@def-02-03-cartesian-product) $\left(\prod_{\lambda \in \Lambda_1} A_\lambda\right) \times \left(\prod_{\lambda \in \Lambda_2} A_\lambda\right)$ の間に[全単射](@def-03-03-injective-surjective-bijective)が存在することを、[写像の制限](@def-03-01-restriction-and-extension)と[写像の貼り合わせ](@prp-03-01-gluing-maps)を用いて証明せよ（$\Lambda_1 = \emptyset$ や $\Lambda_2 = \emptyset$ の場合も含めて確認すること）。

4. （[普遍性](@thm-03-04-universal-property)による直積集合の一意性）[添字付き集合族](@def-02-04-set-family) $(A_\lambda)_{\lambda \in \Lambda}$ に対し、ある[集合](@def-02-01-set-and-membership) $Q$ と[写像](@def-03-01-map)の族 $(q_\lambda: Q \to A_\lambda)_{\lambda \in \Lambda}$ が[一般の直積集合の普遍性](@thm-03-04-universal-property)と同じ普遍性——すなわち「任意の[集合](@def-02-01-set-and-membership) $W$ と任意の[写像](@def-03-01-map)族 $(f_\lambda: W \to A_\lambda)_{\lambda \in \Lambda}$ に対し、$\forall \lambda \in \Lambda,\; q_\lambda \circ g = f_\lambda$ を満たす[写像](@def-03-01-map) $g: W \to Q$ がただ一つ存在する」——を満たすと仮定する。このとき、すべての $\lambda \in \Lambda$ に対して $\pi_\lambda \circ \varphi = q_\lambda$ を満たす**[全単射](@def-03-03-injective-surjective-bijective)** $\varphi: Q \to \prod_{\lambda \in \Lambda} A_\lambda$ がただ一つ存在することを証明せよ。

5. （共通の[全体集合](@def-02-02-universal-and-complement)における直積と集合演算）[全体集合](@def-02-02-universal-and-complement) $U$ を固定し、すべての $\lambda \in \Lambda$ で $A_\lambda \subseteq U$ かつ $B_\lambda \subseteq U$ を満たす2つの[添字付き集合族](@def-02-04-set-family) $(A_\lambda)_{\lambda \in \Lambda}$、$(B_\lambda)_{\lambda \in \Lambda}$ に対し、共通の[終域](@def-03-01-map) $U$ の中での直積を
   $$\widetilde{\prod_{\lambda \in \Lambda}} A_\lambda = \bigl\{x \in U^\Lambda \;\big|\; \forall \lambda \in \Lambda,\; x(\lambda) \in A_\lambda\bigr\}$$
   と定める（$\widetilde{\prod}_{\lambda \in \Lambda} B_\lambda$ 等も同様とする）。このとき以下を示せ。
   1. $\bigl(\forall \lambda \in \Lambda,\; A_\lambda \subseteq B_\lambda\bigr) \;\Rightarrow\; \widetilde{\prod}_{\lambda \in \Lambda} A_\lambda \subseteq \widetilde{\prod}_{\lambda \in \Lambda} B_\lambda$
   2. $\widetilde{\prod}_{\lambda \in \Lambda} (A_\lambda \cap B_\lambda) = \left(\widetilde{\prod}_{\lambda \in \Lambda} A_\lambda\right) \cap \left(\widetilde{\prod}_{\lambda \in \Lambda} B_\lambda\right)$
   3. $\left(\widetilde{\prod}_{\lambda \in \Lambda} A_\lambda\right) \cup \left(\widetilde{\prod}_{\lambda \in \Lambda} B_\lambda\right) \subseteq \widetilde{\prod}_{\lambda \in \Lambda} (A_\lambda \cup B_\lambda)$ はつねに成り立つが、逆の包含は一般には成り立たないことを具体的な反例によって示せ。

6. （具体的な無限集合族の[選択関数](@def-03-04-choice-function)）以下の各[集合族](@def-02-04-set-family)に対し、[選択関数](@def-03-04-choice-function)を具体的に1つ構成し、それが well-defined であり[選択関数](@def-03-04-choice-function)の条件を満たすことを証明せよ。
   1. 整数全体の[集合](@def-02-01-set-and-membership) $\mathbb{Z}$ の空でない[部分集合](@def-02-01-subset)全体からなる[集合族](@def-02-04-set-family) $\mathcal{F} = \mathcal{P}(\mathbb{Z}) \setminus \{\emptyset\}$（※@exm-03-04-choice-function-examples の (1) と同様に、非負整数集合 $\mathbb{N}_0$ の空でない任意の[部分集合](@def-02-01-subset)が最小元をもつことを用いてよい）。
   2. 任意の添字集合 $\Lambda$ と実数の組 $(a_\lambda, b_\lambda)$（$\forall \lambda \in \Lambda,\; a_\lambda < b_\lambda$）で定まる有界開区間からなる[添字付き集合族](@def-02-04-set-family) $\bigl((a_\lambda, b_\lambda)\bigr)_{\lambda \in \Lambda}$。

::: {.callout-tip collapse="true"}
## ヒント・解答方針

**問1**

* (1) $P$ の元は $2 \times 1 \times 2 = 4$ 個の[写像](@def-03-01-map) $f_1, f_2, f_3, f_4: \{1, 2, 3\} \to \{0, 1, a, x, y\}$ である：
  * $f_1$: $1 \mapsto 0,\; 2 \mapsto a,\; 3 \mapsto x$
  * $f_2$: $1 \mapsto 0,\; 2 \mapsto a,\; 3 \mapsto y$
  * $f_3$: $1 \mapsto 1,\; 2 \mapsto a,\; 3 \mapsto x$
  * $f_4$: $1 \mapsto 1,\; 2 \mapsto a,\; 3 \mapsto y$
* (2) たとえば $f_1$ については $\pi_1(f_1) = 0,\; \pi_2(f_1) = a,\; \pi_3(f_1) = x$ であり $\Phi(f_1) = (0, a, x)$。他も同様に $\Phi(f_2) = (0, a, y)$、$\Phi(f_3) = (1, a, x)$、$\Phi(f_4) = (1, a, y)$ となる。
* (3) $P \neq \emptyset$ であるから、[射影の全射性](@prp-03-04-projection-surjectivity)により **$\pi_1, \pi_2, \pi_3$ はいずれも[全射](@def-03-03-injective-surjective-bijective)**である。一方、[単射](@def-03-03-injective-surjective-bijective)性については、$\pi_1(f_1) = 0 = \pi_1(f_2)$（$f_1 \neq f_2$）、$\pi_2(f_1) = a = \pi_2(f_2)$、$\pi_3(f_1) = x = \pi_3(f_3)$（$f_1 \neq f_3$）であるから、**いずれも[単射](@def-03-03-injective-surjective-bijective)ではない**。

**問2**

* まず2つの[和集合](@def-02-04-general-union-intersection)が一致することを示す：$U_1 = \bigcup_{\lambda \in \Lambda} A_\lambda$、$U_2 = \bigcup_{\mu \in M} A_{\sigma(\mu)}$ とおく。$\sigma: M \to \Lambda$ が[全単射](@def-03-03-injective-surjective-bijective)（特に[全射](@def-03-03-injective-surjective-bijective)）であることから、任意の $u$ に対し
  $$u \in U_2 \;\Leftrightarrow\; \exists \mu \in M,\; u \in A_{\sigma(\mu)} \;\Leftrightarrow\; \exists \lambda \in \Lambda,\; u \in A_\lambda \;\Leftrightarrow\; u \in U_1$$
  が成り立つ（$\Lambda = \emptyset$ なら[全単射](@def-03-03-injective-surjective-bijective)ゆえ $M = \emptyset$ となり $U_1 = \emptyset = U_2$）。よって $U_1 = U_2 = U$ である。
* **$\Theta$ の正当性:** 任意の $x \in \prod_{\lambda \in \Lambda} A_\lambda \subseteq U^\Lambda$ に対し、[合成写像](@def-03-03-composition) $x \circ \sigma: M \to U$ は $U^M$ の元であり、任意の $\mu \in M$ に対し $(x \circ \sigma)(\mu) = x(\sigma(\mu)) \in A_{\sigma(\mu)}$ を満たす。よって $x \circ \sigma \in \prod_{\mu \in M} A_{\sigma(\mu)}$ であり、$\Theta$ は well-defined な[写像](@def-03-01-map)である。
* **[逆写像](@def-03-03-inverses)の構成:** $\sigma$ は[全単射](@def-03-03-injective-surjective-bijective)ゆえ[逆写像](@def-03-03-inverses) $\sigma^{-1}: \Lambda \to M$ が存在する（[逆写像の存在と一意性](@thm-03-03-inverse-existence-uniqueness)）。同様に $\Xi: \prod_{\mu \in M} A_{\sigma(\mu)} \to \prod_{\lambda \in \Lambda} A_\lambda$ を $\Xi(y) = y \circ \sigma^{-1}$ で定めると、任意の $\lambda \in \Lambda$ で $(y \circ \sigma^{-1})(\lambda) = y(\sigma^{-1}(\lambda)) \in A_{\sigma(\sigma^{-1}(\lambda))} = A_\lambda$ ゆえ well-defined である。
* [合成写像の結合法則と単位律](@prp-03-03-composition-basic)より、任意の $x \in \prod_{\lambda \in \Lambda} A_\lambda$ で $(\Xi \circ \Theta)(x) = (x \circ \sigma) \circ \sigma^{-1} = x \circ (\sigma \circ \sigma^{-1}) = x \circ \mathrm{id}_\Lambda = x$、同様に任意の $y \in \prod_{\mu \in M} A_{\sigma(\mu)}$ で $(\Theta \circ \Xi)(y) = (y \circ \sigma^{-1}) \circ \sigma = y \circ \mathrm{id}_M = y$ を得る。よって[逆写像の存在と一意性](@thm-03-03-inverse-existence-uniqueness)により $\Theta$ は[全単射](@def-03-03-injective-surjective-bijective)であり $\Theta^{-1} = \Xi$ である。

**問3**

* $U = \bigcup_{\lambda \in \Lambda} A_\lambda$、$U_1 = \bigcup_{\lambda \in \Lambda_1} A_\lambda$、$U_2 = \bigcup_{\lambda \in \Lambda_2} A_\lambda$ とおき、$P = \prod_{\lambda \in \Lambda} A_\lambda$、$P_1 = \prod_{\lambda \in \Lambda_1} A_\lambda$、$P_2 = \prod_{\lambda \in \Lambda_2} A_\lambda$ とする。なお $U_1 \subseteq U$、$U_2 \subseteq U$ であるから、[終域](@def-03-01-map)の変換に注意して[写像](@def-03-01-map)を構成する（[包含写像](@def-03-01-basic-maps)を $\iota_1: U_1 \to U$、$\iota_2: U_2 \to U$ とおく）。
* **[写像](@def-03-01-map) $\Phi: P \to P_1 \times P_2$ の構成:** 任意の $x \in P$ に対し、[制限](@def-03-01-restriction-and-extension) $x|_{\Lambda_1}: \Lambda_1 \to U$ のすべての値は $U_1$ に属するため、[終域](@def-03-01-map)を $U_1$ に狭めた[写像](@def-03-01-map) $x_1 = (\Lambda_1, U_1, G_{x|_{\Lambda_1}}) \in P_1$ がただ一つ定まる（3.3 節演習問題 4 の (3) と同様に well-defined）。同様に $x_2 = (\Lambda_2, U_2, G_{x|_{\Lambda_2}}) \in P_2$ もただ一つ定まる。そこで $\Phi(x) = (x_1, x_2)$ と定める（なお $\Lambda_1 = \emptyset$ のときは $U_1 = \emptyset$、$x_1 = (\emptyset, \emptyset, \emptyset) \in P_1$ となる）。
* **[逆写像](@def-03-03-inverses) $\Psi: P_1 \times P_2 \to P$ の構成:** 任意の $(y_1, y_2) \in P_1 \times P_2$ に対し、[包含写像](@def-03-01-basic-maps)と合成した $\iota_1 \circ y_1: \Lambda_1 \to U$ と $\iota_2 \circ y_2: \Lambda_2 \to U$ を考える。$\Lambda = \Lambda_1 \cup \Lambda_2$ かつ $\Lambda_1 \cap \Lambda_2 = \emptyset$ であるから、[写像の貼り合わせ](@prp-03-01-gluing-maps)により $x|_{\Lambda_1} = \iota_1 \circ y_1$ かつ $x|_{\Lambda_2} = \iota_2 \circ y_2$ を満たす[写像](@def-03-01-map) $x: \Lambda \to U$ がただ一つ存在する。任意の $\lambda \in \Lambda$ に対し、$\lambda \in \Lambda_1$ なら $x(\lambda) = y_1(\lambda) \in A_\lambda$、$\lambda \in \Lambda_2$ なら $x(\lambda) = y_2(\lambda) \in A_\lambda$ ゆえ $x \in P$ である。そこで $\Psi(y_1, y_2) = x$ と定める。
* **$\Psi \circ \Phi = \mathrm{id}_P$ と $\Phi \circ \Psi = \mathrm{id}_{P_1 \times P_2}$ の確認:**
  * 任意の $x \in P$ に対し $x' = \Psi(\Phi(x))$ とおくと、$\lambda \in \Lambda_1$ なら $x'(\lambda) = x_1(\lambda) = x(\lambda)$、$\lambda \in \Lambda_2$ なら $x'(\lambda) = x_2(\lambda) = x(\lambda)$ ゆえ、[成分による相等条件](@prp-03-04-basic-properties)より $x' = x$。
  * 任意の $(y_1, y_2) \in P_1 \times P_2$ に対し $x = \Psi(y_1, y_2)$、$(z_1, z_2) = \Phi(x)$ とおくと、任意の $\lambda \in \Lambda_1$ で $z_1(\lambda) = x(\lambda) = y_1(\lambda)$ ゆえ $z_1 = y_1$、同様に $z_2 = y_2$、よって[順序対の相等条件](@thm-02-03-ordered-pair-equality)より $(z_1, z_2) = (y_1, y_2)$。
* 以上より[逆写像の存在と一意性](@thm-03-03-inverse-existence-uniqueness)から $\Phi$ は[全単射](@def-03-03-injective-surjective-bijective)である。

**問4**

* $P = \prod_{\lambda \in \Lambda} A_\lambda$ とおく。
* まず $P$ の[普遍性](@thm-03-04-universal-property)を $W = Q$、[写像](@def-03-01-map)族 $(q_\lambda: Q \to A_\lambda)_{\lambda \in \Lambda}$ に適用すると、$\forall \lambda \in \Lambda,\; \pi_\lambda \circ \varphi = q_\lambda$ を満たす[写像](@def-03-01-map) $\varphi: Q \to P$ が**ただ一つ**存在する（この時点で一意性はすでに確保された）。
* 次に $Q$ の普遍性（仮定）を $W = P$、[写像](@def-03-01-map)族 $(\pi_\lambda: P \to A_\lambda)_{\lambda \in \Lambda}$ に適用すると、$\forall \lambda \in \Lambda,\; q_\lambda \circ \psi = \pi_\lambda$ を満たす[写像](@def-03-01-map) $\psi: P \to Q$ がただ一つ存在する。
* ここで[合成写像](@def-03-03-composition) $\varphi \circ \psi: P \to P$ について、任意の $\lambda \in \Lambda$ で
  $$\pi_\lambda \circ (\varphi \circ \psi) = (\pi_\lambda \circ \varphi) \circ \psi = q_\lambda \circ \psi = \pi_\lambda = \pi_\lambda \circ \mathrm{id}_P$$
  が成り立つ。$P$ の[普遍性](@thm-03-04-universal-property)における一意性（$W = P$、[写像](@def-03-01-map)族 $(\pi_\lambda)$ に適用）より、$\varphi \circ \psi = \mathrm{id}_P$ を得る。
* まったく同様に、[合成写像](@def-03-03-composition) $\psi \circ \varphi: Q \to Q$ について、任意の $\lambda \in \Lambda$ で
  $$q_\lambda \circ (\psi \circ \varphi) = (q_\lambda \circ \psi) \circ \varphi = \pi_\lambda \circ \varphi = q_\lambda = q_\lambda \circ \mathrm{id}_Q$$
  が成り立つ。$Q$ の普遍性における一意性（$W = Q$、[写像](@def-03-01-map)族 $(q_\lambda)$ に適用）より、$\psi \circ \varphi = \mathrm{id}_Q$ を得る。
* したがって $\psi$ は $\varphi$ の[逆写像](@def-03-03-inverses)であるから、[逆写像の存在と一意性](@thm-03-03-inverse-existence-uniqueness)により $\varphi$ は[全単射](@def-03-03-injective-surjective-bijective)である。

**問5**

* (1) $\forall \lambda \in \Lambda,\; A_\lambda \subseteq B_\lambda$ と仮定する。任意の $x \in \widetilde{\prod}_{\lambda \in \Lambda} A_\lambda$ をとると $x \in U^\Lambda$ かつ $\forall \lambda \in \Lambda,\; x(\lambda) \in A_\lambda$ である。仮定より各 $\lambda \in \Lambda$ で $x(\lambda) \in B_\lambda$ を得るから $x \in \widetilde{\prod}_{\lambda \in \Lambda} B_\lambda$ である。
* (2) 両辺とも $U^\Lambda$ の[部分集合](@def-02-01-subset)であるから、任意の $x \in U^\Lambda$ に対し[全称量化子と連言の分配](@thm-01-03-quantifier-distribution)（なお $\Lambda = \emptyset$ のときは両辺の[全称命題](@def-01-03-quantifiers)がいずれも[空虚な真](@prp-02-01-vacuous-quantifiers)となって[同値](@def-01-01-biconditional)）を用いると、
  $$\begin{aligned}
  x \in \widetilde{\prod_{\lambda \in \Lambda}} (A_\lambda \cap B_\lambda)
  &\;\Leftrightarrow\; \forall \lambda \in \Lambda,\; \bigl(x(\lambda) \in A_\lambda \land x(\lambda) \in B_\lambda\bigr) \\
  &\;\Leftrightarrow\; \bigl(\forall \lambda \in \Lambda,\; x(\lambda) \in A_\lambda\bigr) \land \bigl(\forall \lambda \in \Lambda,\; x(\lambda) \in B_\lambda\bigr) \\
  &\;\Leftrightarrow\; x \in \left(\widetilde{\prod_{\lambda \in \Lambda}} A_\lambda\right) \cap \left(\widetilde{\prod_{\lambda \in \Lambda}} B_\lambda\right)
  \end{aligned}$$
  が成り立つ。よって[外延性の原理](@def-02-01-set-equality)より等号が成り立つ。
* (3) **包含の証明:** すべての $\lambda \in \Lambda$ で $A_\lambda \subseteq A_\lambda \cup B_\lambda$ かつ $B_\lambda \subseteq A_\lambda \cup B_\lambda$ であるから、(1) より $\widetilde{\prod}_{\lambda \in \Lambda} A_\lambda \subseteq \widetilde{\prod}_{\lambda \in \Lambda} (A_\lambda \cup B_\lambda)$ かつ $\widetilde{\prod}_{\lambda \in \Lambda} B_\lambda \subseteq \widetilde{\prod}_{\lambda \in \Lambda} (A_\lambda \cup B_\lambda)$ であり、[和集合の最小性](@prp-02-02-inclusion-and-operations)から所望の包含を得る。
  **逆の包含の反例:** $U = \{1, 2\}$、$\Lambda = \{1, 2\}$、$A_1 = \{1\},\; A_2 = \{1\},\; B_1 = \{2\},\; B_2 = \{2\}$ とする（2.3 節 @exm-02-03-cartesian-product-counterexamples の (2) の一般化）。このとき $A_1 \cup B_1 = \{1, 2\}$、$A_2 \cup B_2 = \{1, 2\}$ であるから、$x(1) = 1,\; x(2) = 2$ で定まる[写像](@def-03-01-map) $x \in U^\Lambda$ は $\widetilde{\prod}_{i \in \{1, 2\}} (A_i \cup B_i)$ に属するが、$x(2) = 2 \notin A_2$ より $x \notin \widetilde{\prod} A_i$ であり、$x(1) = 1 \notin B_1$ より $x \notin \widetilde{\prod} B_i$ である。よって $x$ は左辺に属さない。

**問6**

* (1) 任意の $A \in \mathcal{F} = \mathcal{P}(\mathbb{Z}) \setminus \{\emptyset\}$ をとる。絶対値写像 $|\cdot|: \mathbb{Z} \to \mathbb{N}_0$ による $A$ の[像](@def-03-02-image-and-preimage) $M_A = \{|n| \mid n \in A\} \subseteq \mathbb{N}_0$ は、$A \neq \emptyset$ より空でない（[像の空集合判定](@prp-03-02-basic-properties)）。したがって既知とした $\mathbb{N}_0$ の最小元の存在により、$m_A = \min M_A \in \mathbb{N}_0$ がただ一つ定まる。そこで $c: \mathcal{F} \to \mathbb{Z}$ を
  $$c(A) = \begin{cases} m_A & (m_A \in A \text{ のとき}) \\ -m_A & (m_A \notin A \text{ のとき}) \end{cases}$$
  と定める。各 $A \in \mathcal{F}$ に対し $m_A$ はただ一つ定まり、[排中律と矛盾律](@thm-01-02-basic-laws)により「$m_A \in A$」と「$m_A \notin A$」のちょうど一方のみが成り立つため、$c(A) \in \mathbb{Z}$ はただ一つ定まり well-defined である。さらに $m_A \in M_A$ であるからある $n_0 \in A$ が存在して $|n_0| = m_A$、すなわち $n_0 = m_A$ または $n_0 = -m_A$ である。よって $m_A \in A$ ならば $c(A) = m_A \in A$ であり、$m_A \notin A$ ならば $n_0 \neq m_A$ ゆえ $n_0 = -m_A \in A$ となり $c(A) = -m_A \in A$ である。したがってすべての $A \in \mathcal{F}$ で $c(A) \in A$ が成り立ち、$c$ は $\mathcal{F}$ の[選択関数](@def-03-04-choice-function)である。
* (2) $U = \bigcup_{\lambda \in \Lambda} (a_\lambda, b_\lambda) \subseteq \mathbb{R}$ とおき、[写像](@def-03-01-map) $x: \Lambda \to U$ を各 $\lambda \in \Lambda$ に対し中点
  $$x(\lambda) = \frac{a_\lambda + b_\lambda}{2}$$
  で定める。任意の $\lambda \in \Lambda$ に対し仮定 $a_\lambda < b_\lambda$ より $2a_\lambda < a_\lambda + b_\lambda < 2b_\lambda$、すなわち $a_\lambda < \frac{a_\lambda + b_\lambda}{2} < b_\lambda$ が成り立つため、$x(\lambda) \in (a_\lambda, b_\lambda) \subseteq U$ がただ一つ定まる。よって $x$ は well-defined であり、すべての $\lambda \in \Lambda$ で $x(\lambda) \in (a_\lambda, b_\lambda)$ を満たす[選択関数](@def-03-04-choice-function)（$\prod_{\lambda \in \Lambda} (a_\lambda, b_\lambda)$ の元）である。
:::
