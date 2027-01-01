## 添字付き集合族

### 導入

2.2 節では2つの[集合](@def-02-01-set-and-membership)に対する基本演算（$\cup, \cap, \setminus, (\cdot)^c$）とその基本法則を、2.3 節では[べき集合](@def-02-03-power-set)と有限個の[直積集合](@def-02-03-cartesian-product)を学んだ。[和集合と共通部分の結合法則](@thm-02-02-basic-laws)により、3個や4個といった有限個の[集合](@def-02-01-set-and-membership)の[和集合](@def-02-02-union-intersection)・[共通部分](@def-02-02-union-intersection)は括弧を省略して表すことができた。

しかし、大学数学では「すべての自然数 $n \in \mathbb{N}$ に対する開区間 $\left(-\frac{1}{n}, \frac{1}{n}\right)$ の[共通部分](@def-02-02-union-intersection)」や「すべての正の実数 $r > 0$ に対する同心円の[和集合](@def-02-02-union-intersection)」、あるいは「特定の条件を満たすすべての[集合](@def-02-01-set-and-membership)の[共通部分](@def-02-02-union-intersection)」のように、**無限個を含む任意の個数の[集合](@def-02-01-set-and-membership)を一括して扱う**場面が頻繁に現れる。こうした操作には2項演算の繰り返しやベン図を直接用いることができず、第1章で学んだ量化子（$\exists, \forall$）を用いた厳密な定式化が不可欠となる。

本節では、**集合族**と**添字付き集合族**を導入し、**一般の[和集合](@def-02-02-union-intersection)・[共通部分](@def-02-02-union-intersection)**、**基本性質（包含・単調性）**、**一般の分配法則**、および**一般のド・モルガンの法則**を証明する。あわせて 1.4 節の補足で予告した「継承的集合の[共通部分](@def-02-02-union-intersection)による自然数 $\mathbb{N}$ の特徴づけ」をコラムとして回収する。

---

### 集合族と添字付き集合族

まず、[集合](@def-02-01-set-and-membership)を集めた対象と、それらを添字によって整理する枠組みを定義する。

::: {#def-02-04-set-family}
## 集合族と添字付き集合族
1. **集合族（family of sets / collection of sets）:** 元がすべて[集合](@def-02-01-set-and-membership)であるような[集合](@def-02-01-set-and-membership)を**集合族**といい、$\mathcal{F}, \mathcal{A}$ などの花文字で表すことが多い。特に[全体集合](@def-02-02-universal-and-complement) $U$ を固定するとき、$U$ の[部分集合](@def-02-01-subset)のみからなる集合族 $\mathcal{F}$ は $\mathcal{F} \subseteq \mathcal{P}(U)$ を満たす。
2. **添字付き集合族（indexed family of sets）:** [集合](@def-02-01-set-and-membership) $\Lambda$ の各元 $\lambda \in \Lambda$ に対して、それぞれ1つの[集合](@def-02-01-set-and-membership) $A_\lambda$ がただ一つ定まっているとき、この集まりを $\Lambda$ を**添字集合**（index set）とする**添字付き集合族**といい、
   $$(A_\lambda)_{\lambda \in \Lambda}$$
   と書く。また、各元 $\lambda \in \Lambda$ を**添字**（index）という。

特に、$\Lambda = \{1, 2, \dots, n\}$（$n \in \mathbb{N}$）のときは $(A_i)_{i=1}^{n}$、$\Lambda = \mathbb{N}$ のときは $(A_n)_{n \in \mathbb{N}}$ または $(A_n)_{n=1}^{\infty}$ と書く（後者を**集合列**ということもある）。
:::

::: {.callout-note}
## 表記と写像としての位置づけ
* 文献によっては[添字付き集合族](@def-02-04-set-family)を $\{A_\lambda\}_{\lambda \in \Lambda}$ と書くこともあるが、本書では[外延性の原理](@def-02-01-set-equality)により重複を区別しない単なる[集合](@def-02-01-set-and-membership) $\{A_\lambda \mid \lambda \in \Lambda\}$ との混同を避けるため、**$(A_\lambda)_{\lambda \in \Lambda}$** で統一する。[添字付き集合族](@def-02-04-set-family)では、異なる添字 $\lambda_1 \neq \lambda_2$ に対して同じ[集合](@def-02-01-set-and-membership) $A_{\lambda_1} = A_{\lambda_2}$ が割り当てられることを許す（たとえば $\Lambda = \{1, 2\}$ で $A_1 = A_2 = \{0\}$ のとき、[集合](@def-02-01-set-and-membership) $\{A_1, A_2\} = \{\{0\}\}$ は1元[集合](@def-02-01-set-and-membership)だが、[添字付き集合族](@def-02-04-set-family) $(A_i)_{i=1}^{2}$ は添字 $1, 2$ のそれぞれに $\{0\}$ が対応している）。
* 厳密には、[添字付き集合族](@def-02-04-set-family) $(A_\lambda)_{\lambda \in \Lambda}$ は第3章（3.1 節）で定義する「$\Lambda$ を定義域とする写像 $\lambda \mapsto A_\lambda$」として定式化される。3.1 節の写像の定義は 2.3 節までの概念のみを用い本節には依存しないため論理的循環は生じず、3.1 節で正式に位置づけを回収する。
:::

::: {#exm-02-04-indexed-families}
## 添字付き集合族の具体例
1. **有限添字:** $\Lambda = \{1, 2, 3\}$ とし、各 $i \in \Lambda$ に対し $A_i = \{1, \dots, i\}$ とおくと、$(A_i)_{i=1}^{3}$ は $A_1 = \{1\}$、$A_2 = \{1, 2\}$、$A_3 = \{1, 2, 3\}$ からなる[添字付き集合族](@def-02-04-set-family)である。
2. **自然数添字（集合列）:** $\Lambda = \mathbb{N}$ とし、各 $n \in \mathbb{N}$ に対し実数の開区間 $I_n = \left(-\frac{1}{n}, \frac{1}{n}\right) = \left\{x \in \mathbb{R} \;\middle|\; -\frac{1}{n} < x < \frac{1}{n}\right\}$ を対応づけると、集合列 $(I_n)_{n=1}^{\infty}$ が得られる。
3. **実数添字:** $\Lambda = \{r \in \mathbb{R} \mid r > 0\}$ とし、各 $r \in \Lambda$ に対し座標平面 $\mathbb{R}^2$ 上の半径 $r$ の円周 $C_r = \{(x, y) \in \mathbb{R}^2 \mid x^2 + y^2 = r^2\}$ を対応づけると、$(C_r)_{r \in \Lambda}$ は正の実数全体で添字づけられた[集合族](@def-02-04-set-family)となる。このように添字集合 $\Lambda$ は有限集合や $\mathbb{N}$ に限らず、任意の[集合](@def-02-01-set-and-membership)であってよい。
4. **異なる添字に同じ[集合](@def-02-01-set-and-membership)が対応する例:** $\Lambda = \mathbb{Z}$ とし、各 $n \in \mathbb{Z}$ に対し $A_n = \{-n^2, n^2\}$ とおくと、任意の $n \in \mathbb{N}$ について $n \neq -n$ であるにもかかわらず $A_n = A_{-n}$ である。
:::

::: {.callout-note}
## 開区間 $(a, b)$ と順序対 $(a, b)$ の記法の区別
@exm-02-04-indexed-families の (2) に現れた実数の開区間 $(a, b) = \{x \in \mathbb{R} \mid a < x < b\}$（同様に閉区間 $[a, b]$、半開区間 $[a, b)$）と、2.3 節の[順序対の定義](@def-02-03-ordered-pair)で定義した[順序対](@def-02-03-ordered-pair) $(a, b)$（(3) の $(x, y) \in \mathbb{R}^2$ など）は、数学の標準慣習として同じ丸括弧の記号を用いる。両者はまったく異なる対象（実数の[部分集合](@def-02-01-subset)と2つの対象の組）であり、文脈によって明確に区別する。
:::

---

### 一般の和集合と共通部分

2.2 節の[和集合](@def-02-02-union-intersection)（$x \in A \lor x \in B$）と[共通部分](@def-02-02-union-intersection)（$x \in A \land x \in B$）を、[存在量化子](@def-01-03-quantifiers) $\exists$ と[全称量化子](@def-01-03-quantifiers) $\forall$ によって任意の添字集合 $\Lambda$ へと一般化する。

::: {#def-02-04-general-union-intersection}
## 一般の和集合と共通部分
[添字付き集合族](@def-02-04-set-family) $(A_\lambda)_{\lambda \in \Lambda}$ に対し、以下を定義する。

1. **[和集合](@def-02-02-union-intersection)（union）:** 少なくとも1つの添字 $\lambda \in \Lambda$ に対して $A_\lambda$ に属する元全体からなる[集合](@def-02-01-set-and-membership)を $(A_\lambda)_{\lambda \in \Lambda}$ の**[和集合](@def-02-02-union-intersection)**といい、$\displaystyle \bigcup_{\lambda \in \Lambda} A_\lambda$ と書く。すなわち、任意の対象 $x$ に対して
   $$x \in \bigcup_{\lambda \in \Lambda} A_\lambda \;\Leftrightarrow\; \exists \lambda \in \Lambda,\; x \in A_\lambda$$ {#eq-02-04-general-union}
   が成り立つ[集合](@def-02-01-set-and-membership)である。
2. **[共通部分](@def-02-02-union-intersection)（intersection）:** **$\Lambda \neq \emptyset$** とする。すべての添字 $\lambda \in \Lambda$ に対して $A_\lambda$ に属する元全体からなる[集合](@def-02-01-set-and-membership)を $(A_\lambda)_{\lambda \in \Lambda}$ の**[共通部分](@def-02-02-union-intersection)**といい、$\displaystyle \bigcap_{\lambda \in \Lambda} A_\lambda$ と書く。すなわち、任意の対象 $x$ に対して
   $$x \in \bigcap_{\lambda \in \Lambda} A_\lambda \;\Leftrightarrow\; \forall \lambda \in \Lambda,\; x \in A_\lambda$$ {#eq-02-04-general-intersection}
   が成り立つ[集合](@def-02-01-set-and-membership)である（$\Lambda \neq \emptyset$ より元 $\lambda_0 \in \Lambda$ を1つ選べば、内包的記法 @eq-02-01-set-builder で $\{x \in A_{\lambda_0} \mid \forall \lambda \in \Lambda,\; x \in A_\lambda\}$ と切り出すことができる）。
3. **[全体集合](@def-02-02-universal-and-complement)を固定した場合:** [全体集合](@def-02-02-universal-and-complement) $U$ を固定し、すべての $\lambda \in \Lambda$ に対して $A_\lambda \subseteq U$ であるときは、$\Lambda = \emptyset$ の場合も含めて
   $$\bigcup_{\lambda \in \Lambda} A_\lambda = \{x \in U \mid \exists \lambda \in \Lambda,\; x \in A_\lambda\}, \qquad \bigcap_{\lambda \in \Lambda} A_\lambda = \{x \in U \mid \forall \lambda \in \Lambda,\; x \in A_\lambda\}$$ {#eq-02-04-general-ops-in-u}
   と定義する（$\Lambda \neq \emptyset$ のとき、これは (1)・(2) と一致する）。
4. **添字なしの[集合族](@def-02-04-set-family)の[和集合](@def-02-02-union-intersection)・[共通部分](@def-02-02-union-intersection):** [集合族](@def-02-04-set-family) $\mathcal{F}$ に対しては、$\mathcal{F}$ 自身を添字集合とみなして
   $$\bigcup \mathcal{F} = \bigcup_{A \in \mathcal{F}} A \quad \bigl(x \in \bigcup \mathcal{F} \Leftrightarrow \exists A \in \mathcal{F},\; x \in A\bigr), \qquad \bigcap \mathcal{F} = \bigcap_{A \in \mathcal{F}} A$$
   と書く。ここで[共通部分](@def-02-02-union-intersection) $\bigcap \mathcal{F}$ については、$\mathcal{F} \neq \emptyset$ のときに $x \in \bigcap \mathcal{F} \Leftrightarrow \forall A \in \mathcal{F},\; x \in A$ と定め、[全体集合](@def-02-02-universal-and-complement) $U$ を固定し $\mathcal{F} \subseteq \mathcal{P}(U)$ とするときは (3) と同様に $\mathcal{F} = \emptyset$ の場合も含めて $\bigcap \mathcal{F} = \{x \in U \mid \forall A \in \mathcal{F},\; x \in A\}$ と定める。
:::

添字集合が $\Lambda = \{1, 2, \dots, n\}$ のときは $\displaystyle \bigcup_{i=1}^{n} A_i, \bigcap_{i=1}^{n} A_i$、$\Lambda = \mathbb{N}$ のときは $\displaystyle \bigcup_{n=1}^{\infty} A_n, \bigcap_{n=1}^{\infty} A_n$ と略記する。特に $\Lambda = \{1, 2\}$ のときは $\bigcup_{i=1}^{2} A_i = A_1 \cup A_2$ および $\bigcap_{i=1}^{2} A_i = A_1 \cap A_2$ となり、2.2 節の[和集合・共通部分の定義](@def-02-02-union-intersection)をそのまま含んでいる。また $\Lambda = \{\lambda_0\}$（単元集合）のときは $\bigcup_{\lambda \in \{\lambda_0\}} A_\lambda = \bigcap_{\lambda \in \{\lambda_0\}} A_\lambda = A_{\lambda_0}$ である。

ここで、空な添字集合 $\Lambda = \emptyset$ に対する挙動を[空集合上の量化子](@prp-02-01-vacuous-quantifiers)から確定しておこう。

::: {#prp-02-04-empty-index}
## 空な添字集合に対する和集合と共通部分
1. 空な添字集合 $\Lambda = \emptyset$ に対する任意の[集合族](@def-02-04-set-family) $(A_\lambda)_{\lambda \in \emptyset}$ について、
   $$\bigcup_{\lambda \in \emptyset} A_\lambda = \emptyset$$
   が成り立つ（特に $\bigcup \emptyset = \emptyset$ である）。
2. [全体集合](@def-02-02-universal-and-complement) $U$ を固定し @eq-02-04-general-ops-in-u により定義するとき、$\Lambda = \emptyset$ について
   $$\bigcap_{\lambda \in \emptyset} A_\lambda = U$$
   が成り立つ（特に $U$ 内で $\bigcap \emptyset = U$ である）。
:::

::: {.proof}
**(1)** 任意の対象 $x$ に対し、@eq-02-04-general-union より $x \in \bigcup_{\lambda \in \emptyset} A_\lambda \Leftrightarrow \exists \lambda \in \emptyset,\; x \in A_\lambda$ である。[空集合上の存在命題の偽](@prp-02-01-vacuous-quantifiers)により右辺の[命題](@def-01-01-proposition)は任意の対象 $x$ に対してつねに偽であるから、$\forall x,\; x \notin \bigcup_{\lambda \in \emptyset} A_\lambda$ が成り立つ。よって[空集合の定義](@def-02-01-empty-set)および[空集合の一意性](@prp-02-01-empty-set-properties)により $\bigcup_{\lambda \in \emptyset} A_\lambda = \emptyset$ である。

**(2)** 任意の対象 $x$ に対し、@eq-02-04-general-ops-in-u および内包的記法（@eq-02-01-set-builder）より
$$x \in \bigcap_{\lambda \in \emptyset} A_\lambda \;\Leftrightarrow\; \bigl(x \in U \land (\forall \lambda \in \emptyset,\; x \in A_\lambda)\bigr)$$
が成り立つ。[空虚な真](@prp-02-01-vacuous-quantifiers)により $\forall \lambda \in \emptyset,\; x \in A_\lambda$ はつねに真（$\top$）であるから、[同一律](@thm-01-02-basic-laws)によって右辺は $x \in U$ と[同値](@def-01-01-biconditional)である。したがって[外延性の原理](@def-02-01-set-equality)により $\bigcap_{\lambda \in \emptyset} A_\lambda = U$ である。
:::

::: {.callout-note}
## $\bigcap_{\lambda \in \emptyset} A_\lambda$ で全体集合が必要な理由と和集合の存在
[全体集合](@def-02-02-universal-and-complement) $U$ を固定しないまま $\Lambda = \emptyset$ で @eq-02-04-general-intersection を適用すると、任意の対象 $x$ に対して $\forall \lambda \in \emptyset,\; x \in A_\lambda$ が[空虚な真](@prp-02-01-vacuous-quantifiers)となり、「すべての対象（すべての[集合](@def-02-01-set-and-membership)）を元として含む[集合](@def-02-01-set-and-membership)」を要求することになってラッセルのパラドックス（2.1 節コラム・演習問題 6）に抵触する。そのため、[全体集合](@def-02-02-universal-and-complement)を固定しない場合は[共通部分](@def-02-02-union-intersection)に $\Lambda \neq \emptyset$ を課す。なお、一般の[集合族](@def-02-04-set-family)に対する[和集合](@def-02-02-union-intersection) $\bigcup_{\lambda \in \Lambda} A_\lambda$ が常に1つの[集合](@def-02-01-set-and-membership)をなすことは、[べき集合](@def-02-03-power-set)と同様、集合論の基本原理として認められる（ZFC 公理系の**和集合公理**）。
:::

次に、2.2 節の「[互いに素](@def-02-02-union-intersection)（$A \cap B = \emptyset$）」を一般の[添字付き集合族](@def-02-04-set-family)へ拡張する。

::: {#def-02-04-pairwise-disjoint}
## 対ごとに互いに素な集合族
[添字付き集合族](@def-02-04-set-family) $(A_\lambda)_{\lambda \in \Lambda}$ が、任意の $\lambda, \mu \in \Lambda$ に対して
$$\lambda \neq \mu \;\Rightarrow\; A_\lambda \cap A_\mu = \emptyset$$ {#eq-02-04-pairwise-disjoint}
を満たすとき、$(A_\lambda)_{\lambda \in \Lambda}$ は**対ごとに互いに素**（pairwise disjoint、または単に**[互いに素](@def-02-02-union-intersection)**）であるという。
:::

「[対ごとに互いに素](@def-02-04-pairwise-disjoint)であること」と「全体の[共通部分](@def-02-02-union-intersection)が空であること（$\bigcap_{\lambda \in \Lambda} A_\lambda = \emptyset$）」の関係は、添字集合 $\Lambda$ の元の個数によって正確に異なる。次の[命題](@def-01-01-proposition)と表でその違いを厳密に整理しておこう。

::: {#prp-02-04-pairwise-disjoint-and-intersection}
## 対ごとに互いに素であることと全体の共通部分
[添字付き集合族](@def-02-04-set-family) $(A_\lambda)_{\lambda \in \Lambda}$ に対し、次の2条件を考える。

* **（P）** $(A_\lambda)_{\lambda \in \Lambda}$ は[対ごとに互いに素](@def-02-04-pairwise-disjoint)である（@eq-02-04-pairwise-disjoint）。
* **（Q）** $\displaystyle \bigcap_{\lambda \in \Lambda} A_\lambda = \emptyset$ である（$\Lambda = \emptyset$ の場合は[全体集合](@def-02-02-universal-and-complement) $U$ を固定した @eq-02-04-general-ops-in-u による）。

このとき、以下が成り立つ。

1. $\Lambda$ が相異なる2つ以上の元をもつ（すなわち $\exists \lambda_1, \lambda_2 \in \Lambda,\; \lambda_1 \neq \lambda_2$）ならば、（P）$\Rightarrow$（Q）が成り立つ。
2. $\Lambda$ がちょうど2つの元からなる（すなわち $\Lambda = \{\lambda_1, \lambda_2\}$ かつ $\lambda_1 \neq \lambda_2$）とき、（P）$\Leftrightarrow$（Q）が成り立つ。
:::

::: {.proof}
**(1)** $\Lambda$ に属する相異なる2つの元 $\lambda_1, \lambda_2 \in \Lambda$（$\lambda_1 \neq \lambda_2$）を1組選ぶ（特に $\Lambda \neq \emptyset$ であるため $\bigcap_{\lambda \in \Lambda} A_\lambda$ が定義される）。条件（P）を仮定すると、$\lambda_1 \neq \lambda_2$ と @eq-02-04-pairwise-disjoint より $A_{\lambda_1} \cap A_{\lambda_2} = \emptyset$ である。ここで任意の対象 $x$ をとり、[背理法](@thm-01-04-inference-laws)のため $x \in \bigcap_{\lambda \in \Lambda} A_\lambda$ と仮定する。@eq-02-04-general-intersection よりすべての $\lambda \in \Lambda$ に対して $x \in A_\lambda$、特に $x \in A_{\lambda_1}$ かつ $x \in A_{\lambda_2}$ であるから $x \in A_{\lambda_1} \cap A_{\lambda_2} = \emptyset$ となり、[空集合の定義](@def-02-01-empty-set)に[矛盾](@def-01-02-tautology-contradiction)する。したがって[背理法](@eq-01-04-reductio)により $x \notin \bigcap_{\lambda \in \Lambda} A_\lambda$ である。$x$ は任意であったから、[空集合の定義](@def-02-01-empty-set)および[空集合の一意性](@prp-02-01-empty-set-properties)より $\bigcap_{\lambda \in \Lambda} A_\lambda = \emptyset$ を得る。

**(2)** $\Lambda = \{\lambda_1, \lambda_2\}$（$\lambda_1 \neq \lambda_2$）とする。このとき（Q）は $\bigcap_{\lambda \in \{\lambda_1, \lambda_2\}} A_\lambda = A_{\lambda_1} \cap A_{\lambda_2} = \emptyset$ である。一方、（P）の条件 $\forall \lambda, \mu \in \Lambda,\; (\lambda \neq \mu \Rightarrow A_\lambda \cap A_\mu = \emptyset)$ において前件 $\lambda \neq \mu$ が真となる組 $(\lambda, \mu)$ は $(\lambda_1, \lambda_2)$ と $(\lambda_2, \lambda_1)$ の2通りのみであり、[集合演算の交換法則](@thm-02-02-basic-laws)により $A_{\lambda_1} \cap A_{\lambda_2} = A_{\lambda_2} \cap A_{\lambda_1}$ であるから、（P）もまた $A_{\lambda_1} \cap A_{\lambda_2} = \emptyset$ と[同値](@def-01-01-biconditional)である。よって（P）$\Leftrightarrow$（Q）が成り立つ。
:::

添字集合 $\Lambda$ の元の個数ごとの（P）と（Q）の振る舞いをすべてまとめると @tbl-02-04-pairwise-disjoint-cases のようになる。

| 添字集合 $\Lambda$ の元の個数 | （P）[対ごとに互いに素](@def-02-04-pairwise-disjoint) | （Q）$\bigcap_{\lambda \in \Lambda} A_\lambda = \emptyset$ | （P）と（Q）の論理関係 |
|:---|:---|:---|:---|
| $0$ 個（$\Lambda = \emptyset$） | つねに真（[空虚な真](@prp-02-01-vacuous-quantifiers)） | $U$ 固定時のみ定義され、$U = \emptyset$ なら真、$U \neq \emptyset$ なら偽 | $U \neq \emptyset$ のとき（P）$\Rightarrow$（Q）は不成立 |
| $1$ 個（$\Lambda = \{\lambda_0\}$） | つねに真（[空虚な真](@prp-02-01-vacuous-quantifiers)） | $A_{\lambda_0} = \emptyset$ のときに限り真 | （P）$\Rightarrow$（Q）は一般には不成立（例：$A_{\lambda_0} = \{1\}$） |
| $2$ 個（$\Lambda = \{\lambda_1, \lambda_2\},\; \lambda_1 \neq \lambda_2$） | $A_{\lambda_1} \cap A_{\lambda_2} = \emptyset$ | $A_{\lambda_1} \cap A_{\lambda_2} = \emptyset$ | **[同値](@def-01-01-biconditional)**（（P）$\Leftrightarrow$（Q）） |
| $3$ 個以上（相異なる $\lambda_1, \lambda_2, \lambda_3 \in \Lambda$ が存在） | すべての $\lambda \neq \mu$ で $A_\lambda \cap A_\mu = \emptyset$ | 全[集合](@def-02-01-set-and-membership)に共通する元がない | **（P）が真に強い**（（P）$\Rightarrow$（Q）はつねに真、逆は一般には偽） |

: 添字の個数による「対ごとに互いに素（P）」と「全体の共通部分が空（Q）」の関係 {#tbl-02-04-pairwise-disjoint-cases}

@tbl-02-04-pairwise-disjoint-cases が示すように、添字が $0$ 個または $1$ 個の場合は $\lambda \neq \mu$ を満たす $\lambda, \mu \in \Lambda$ が存在しないため、（P）は @eq-02-04-pairwise-disjoint の前件が偽となる[空虚な真](@prp-02-01-vacuous-quantifiers)としてつねに成り立つ一方、（Q）は必ずしも成り立たない。添字が $2$ 個の場合は[2集合における対ごとに互いに素との同値性](@prp-02-04-pairwise-disjoint-and-intersection)より両条件は完全に[同値](@def-01-01-biconditional)であり、添字の個数を固定したときに（P）が（Q）より**真に強い**条件となるのは、**添字が $3$ 個以上の場合**である（反例は直後の @exm-02-04-infinite-unions-intersections の (3) で構成する）。なお、添字が $2$ 個以上の[集合族](@def-02-04-set-family)全体を対象として比較すれば、（P）$\Rightarrow$（Q）はつねに成り立ち、かつ $3$ 個以上の場合に逆が成り立たない例が存在するため、[集合族](@def-02-04-set-family)全体の上での条件としては（P）の方が真に強いが、添字がちょうど $2$ 個の場合には[同値](@def-01-01-biconditional)となる点に注意が必要である。

2.2 節の @tbl-02-02-logic-set-correspondence（命題論理と2項集合演算の対応）は、一般の[集合族](@def-02-04-set-family)ではそのまま述語論理の量化子と集合演算の対応へ拡張される（@tbl-02-04-quantifier-set-correspondence）。

| 述語論理（1.3 節） | 一般の集合演算（2.4 節） | 対応する帰属条件・法則 |
|:---:|:---:|:---|
| [存在量化子](@def-01-03-quantifiers) $\exists \lambda \in \Lambda$ | [和集合](@def-02-02-union-intersection) $\displaystyle \bigcup_{\lambda \in \Lambda} A_\lambda$ | $x \in \bigcup_{\lambda \in \Lambda} A_\lambda \Leftrightarrow \exists \lambda \in \Lambda,\; x \in A_\lambda$ |
| [全称量化子](@def-01-03-quantifiers) $\forall \lambda \in \Lambda$ | [共通部分](@def-02-02-union-intersection) $\displaystyle \bigcap_{\lambda \in \Lambda} A_\lambda$ | $x \in \bigcap_{\lambda \in \Lambda} A_\lambda \Leftrightarrow \forall \lambda \in \Lambda,\; x \in A_\lambda$ |
| [量化子の否定](@thm-01-03-quantifier-negation) | [一般のド・モルガンの法則](@thm-02-04-general-demorgan) | $\neg \exists \equiv \forall \neg$、$\neg \forall \equiv \exists \neg$ |
| [量化子の分配](@thm-01-03-quantifier-distribution) | [同一添字族の演算](@prp-02-04-same-index-operations) | $\exists$ と $\lor$・$\forall$ と $\land$ は等号、他は一方向包含 |

: 述語論理（量化子）と一般の集合演算の対応表 {#tbl-02-04-quantifier-set-correspondence}

添字集合 $\Lambda$ から各[部分集合](@def-02-01-subset) $A_\lambda \subseteq U$ への対応、一般の[和集合](@def-02-02-union-intersection)・[共通部分](@def-02-02-union-intersection)の構造、および[補集合](@def-02-02-universal-and-complement)による双対性の見取り図を @fig-02-04-indexed-family-overview に示す。

![添字付き集合族の構造と一般の和集合・共通部分・補集合の対応](../../assets/figures/fig-02-04-indexed-family-overview.svg){#fig-02-04-indexed-family-overview}

<!-- FIGURE_SPEC
id: fig-02-04-indexed-family-overview
output: assets/figures/fig-02-04-indexed-family-overview.svg
type: svg
size: 900x440
description: |
  左から右へ2段階のレイアウトで、添字付き集合族 (A_λ)_{λ ∈ Λ} の構造と一般の和集合・共通部分・補集合の関係を視覚化する。
  左側パネル「添字集合 Λ と対応づけ」:
    縦長の楕円 Λ の中に代表元 λ_1, λ_2, λ_3, ... を配置し、それぞれから中央の全体集合 U（大きな長方形）内にある3つの重なり合う代表集合 A_{λ_1}, A_{λ_2}, A_{λ_3} へ矢印を引く（矢印に「λ ↦ A_λ」のラベル）。
  右側パネル（上下2段）「全体集合 U 内での一般の和集合と共通部分（概念図：Λ = {λ_1, λ_2, λ_3} の3集合で代表図示）」:
    上段「和集合 ⋃_{λ∈Λ} A_λ（∃λ ∈ Λ, x ∈ A_λ）」:
      U 内に重なり合う A_{λ_1}, A_{λ_2}, A_{λ_3} を描き、いずれか1つ以上に覆われた領域全体を淡い青で塗りつぶす。その外側の白抜き領域を指して「外側は (⋃ A_λ)^c = ⋂ A_λ^c」と注記する。
    下段「共通部分 ⋂_{λ∈Λ} A_λ（∀λ ∈ Λ, x ∈ A_λ）」:
      同じく U 内に A_{λ_1}, A_{λ_2}, A_{λ_3} を描き、すべてに共通して重なる中心領域のみを淡い緑で塗りつぶす。その外側を指して「外側は (⋂ A_λ)^c = ⋃ A_λ^c」と注記する。
  下部に1行の要約帯: 「※ 右図は3集合の代表例による概念図。有限個のベン図が描けない無限集合族でも、∃λ（和集合）と ∀λ（共通部分）で厳密に定義できる」
labels:
  - "添字集合 Λ"
  - "λ_1, λ_2, λ_3, ..."
  - "λ ↦ A_λ"
  - "全体集合 U"
  - "A_{λ_1}, A_{λ_2}, A_{λ_3}"
  - "和集合 ⋃_{λ∈Λ} A_λ  (∃λ ∈ Λ, x ∈ A_λ)"
  - "共通部分 ⋂_{λ∈Λ} A_λ  (∀λ ∈ Λ, x ∈ A_λ)"
  - "(⋃ A_λ)^c = ⋂ A_λ^c"
  - "(⋂ A_λ)^c = ⋃ A_λ^c"
style_notes: "白背景、クリーンな学術図表スタイル。添字集合 Λ は淡い紫、和集合領域は淡い青、共通部分領域は淡い緑で色分けし、ラベルと図形が重ならない十分な余白を確保する。"
-->

無限個の[集合族](@def-02-04-set-family)では、有限個の場合とは異なる現象（たとえば空でない[集合](@def-02-01-set-and-membership)の無限個の[共通部分](@def-02-02-union-intersection)が空になる、開区間の無限個の[共通部分](@def-02-02-union-intersection)が1点になる、閉区間の無限個の[和集合](@def-02-02-union-intersection)が半開区間になる等）が生じる。次の具体例と @fig-02-04-infinite-intervals で確かめよう。

::: {#exm-02-04-infinite-unions-intersections}
## 無限個の集合族の和集合・共通部分と反例
以下の (1) では、実数の基本性質である**アルキメデスの性質**（「任意の正の実数 $r > 0$ に対し、$n > r$ を満たす自然数 $n \in \mathbb{N}$ が存在する」）を適宜用いる。

1. **実数区間列の[和集合](@def-02-02-union-intersection)と[共通部分](@def-02-02-union-intersection):** 各 $n \in \mathbb{N}$ に対し、実数の区間を
   $$A_n = \left(-\frac{1}{n},\; \frac{1}{n}\right), \qquad B_n = \left(0,\; \frac{1}{n}\right), \qquad C_n = \left[0,\; 1 - \frac{1}{n}\right]$$
   とおく（$C_1 = [0, 0] = \{0\}$ である）。このとき次が成り立つ。
   * **$\displaystyle \bigcup_{n=1}^{\infty} A_n = (-1, 1)$ かつ $\displaystyle \bigcap_{n=1}^{\infty} A_n = \{0\}$:**
     任意の $n \in \mathbb{N}$ に対し $\frac{1}{n} \le 1$ ゆえ $A_n \subseteq A_1 = (-1, 1)$ であり、$n = 1$ のとき等号が成り立つため $\bigcup_{n=1}^{\infty} A_n = (-1, 1)$ である。
     [共通部分](@def-02-02-union-intersection) $\bigcap_{n=1}^{\infty} A_n = \{0\}$ は[双方向包含](@prp-02-01-inclusion-properties)で示す。まず任意の $n \in \mathbb{N}$ で $-\frac{1}{n} < 0 < \frac{1}{n}$ ゆえ $0 \in A_n$ であり、$\{0\} \subseteq \bigcap_{n=1}^{\infty} A_n$ を得る。逆に、任意の $x \in \bigcap_{n=1}^{\infty} A_n$ は特に $x \in A_1 \subseteq \mathbb{R}$ を満たすから、$x \in \mathbb{R}$ に対して[対偶](@thm-01-02-contrapositive) $x \neq 0 \Rightarrow x \notin \bigcap_{n=1}^{\infty} A_n$ を示せば十分である。任意の実数 $x \neq 0$ をとると $|x| > 0$ であるから、アルキメデスの性質により $n_0 > \frac{1}{|x|}$ すなわち $\frac{1}{n_0} < |x|$ を満たす $n_0 \in \mathbb{N}$ が存在する。このとき $x \notin \left(-\frac{1}{n_0}, \frac{1}{n_0}\right) = A_{n_0}$ であるから、[量化子の否定法則](@thm-01-03-quantifier-negation)より $x \notin \bigcap_{n=1}^{\infty} A_n$ である。よって $\bigcap_{n=1}^{\infty} A_n \subseteq \{0\}$ となり、$\bigcap_{n=1}^{\infty} A_n = \{0\}$ を得る。
   * **$\displaystyle \bigcup_{n=1}^{\infty} B_n = (0, 1)$ かつ $\displaystyle \bigcap_{n=1}^{\infty} B_n = \emptyset$:**
     $\bigcup_{n=1}^{\infty} B_n = (0, 1)$ は $B_n \subseteq B_1 = (0, 1)$ より従う。また任意の対象 $x$ に対し、$x \notin \mathbb{R}$ または $x \le 0$ ならば $x \notin B_1$ である。$x \in \mathbb{R}$ かつ $x > 0$ ならばアルキメデスの性質により $n_0 > \frac{1}{x}$ すなわち $\frac{1}{n_0} < x$ となる $n_0 \in \mathbb{N}$ が存在し $x \notin B_{n_0}$ である。したがってどの対象 $x$ も $\bigcap_{n=1}^{\infty} B_n$ には属さず、$\bigcap_{n=1}^{\infty} B_n = \emptyset$ である（すべての $n$ で $B_n \neq \emptyset$ かつ $B_1 \supseteq B_2 \supseteq \dots$ であるにもかかわらず、無限個の[共通部分](@def-02-02-union-intersection)は空になり得る）。
   * **$\displaystyle \bigcup_{n=1}^{\infty} C_n = [0, 1)$ かつ $\displaystyle \bigcap_{n=1}^{\infty} C_n = \{0\}$:**
     [共通部分](@def-02-02-union-intersection)は $C_1 = \{0\}$ かつ任意の $n \in \mathbb{N}$ で $0 \in C_n$ より $\bigcap_{n=1}^{\infty} C_n = \{0\}$ である。[和集合](@def-02-02-union-intersection)については、任意の $n \in \mathbb{N}$ で $1 - \frac{1}{n} < 1$ ゆえ $C_n \subseteq [0, 1)$ であるから $\bigcup_{n=1}^{\infty} C_n \subseteq [0, 1)$ を得る。逆に任意の $x \in [0, 1)$ をとると $1 - x > 0$ であるから、アルキメデスの性質により $n_0 > \frac{1}{1 - x}$ すなわち $x < 1 - \frac{1}{n_0}$ を満たす $n_0 \in \mathbb{N}$ が存在する。よって $0 \le x \le 1 - \frac{1}{n_0}$ すなわち $x \in C_{n_0}$ であり、$[0, 1) \subseteq \bigcup_{n=1}^{\infty} C_n$ を得る。したがって $\bigcup_{n=1}^{\infty} C_n = [0, 1)$ である。
2. **実数添字の例（同心円の[和集合](@def-02-02-union-intersection)）:** @exm-02-04-indexed-families の (3) の $\Lambda = \{r \in \mathbb{R} \mid r > 0\}$ と $C_r = \{(x, y) \in \mathbb{R}^2 \mid x^2 + y^2 = r^2\}$ を考える。相異なる $r_1, r_2 \in \Lambda$ に対し $r_1^2 \neq r_2^2$ であるから $C_{r_1} \cap C_{r_2} = \emptyset$ であり、$(C_r)_{r \in \Lambda}$ は**[対ごとに互いに素](@def-02-04-pairwise-disjoint)**である。さらに $(x, y) \in \mathbb{R}^2 \setminus \{(0, 0)\}$ ならば $r_0 = \sqrt{x^2 + y^2} > 0$ とおけば $(x, y) \in C_{r_0}$ であり、逆に $(0, 0)$ はどの $C_r$（$r > 0$）にも属さない。よって $\displaystyle \bigcup_{r \in \Lambda} C_r = \mathbb{R}^2 \setminus \{(0, 0)\}$ である。
3. **「全体の[共通部分](@def-02-02-union-intersection)が空」と「[対ごとに互いに素](@def-02-04-pairwise-disjoint)」の違い（添字が3個以上の場合の反例）:** $\Lambda = \{1, 2, 3\}$ とし、$A_1 = \{1, 2\}$、$A_2 = \{2, 3\}$、$A_3 = \{3, 1\}$ とおく。すると $A_1 \cap A_2 \cap A_3 = \emptyset$ であるが、$A_1 \cap A_2 = \{2\} \neq \emptyset$（また $A_2 \cap A_3 = \{3\}, A_3 \cap A_1 = \{1\}$）であるため、$(A_i)_{i=1}^{3}$ は[対ごとに互いに素](@def-02-04-pairwise-disjoint)ではない。一般に、相異なる3つ以上の元 $\lambda_1, \lambda_2, \lambda_3 \in \Lambda$ をもつ任意の添字集合 $\Lambda$ に対しても、$A_{\lambda_1} = \{1, 2\}$、$A_{\lambda_2} = \{2, 3\}$、$A_{\lambda_3} = \{3, 1\}$ とし、残りの $\lambda \in \Lambda \setminus \{\lambda_1, \lambda_2, \lambda_3\}$ に対しては $A_\lambda = \{1, 2, 3\}$（あるいは $A_\lambda = \emptyset$）と定めれば、任意の $x$ に対し $x \in \bigcap_{\lambda \in \Lambda} A_\lambda$ と仮定すると @eq-02-04-general-intersection より $x \in A_{\lambda_1} \cap A_{\lambda_2} \cap A_{\lambda_3} = \emptyset$ となり[矛盾](@def-01-02-tautology-contradiction)するため $\bigcap_{\lambda \in \Lambda} A_\lambda = \emptyset$ である一方、$A_{\lambda_1} \cap A_{\lambda_2} = \{2\} \neq \emptyset$ であるため[対ごとに互いに素](@def-02-04-pairwise-disjoint)ではない。したがって[対ごとに互いに素であることと全体の共通部分](@prp-02-04-pairwise-disjoint-and-intersection)および @tbl-02-04-pairwise-disjoint-cases で整理した通り、添字が $3$ 個以上の場合には「[対ごとに互いに素](@def-02-04-pairwise-disjoint)」は「$\bigcap_{\lambda \in \Lambda} A_\lambda = \emptyset$」より真に強い条件である。
:::

![無限個の実数区間列における和集合・共通部分の挙動](../../assets/figures/fig-02-04-infinite-intervals.svg){#fig-02-04-infinite-intervals}

<!-- FIGURE_SPEC
id: fig-02-04-infinite-intervals
output: assets/figures/fig-02-04-infinite-intervals.svg
type: svg
size: 900x520
description: |
  上下3段の数直線図で、無限個の実数区間列に対する共通部分・和集合の3つの代表的な挙動を比較する。
  上段「1. 開区間の縮小列 A_n = (-1/n, 1/n) の共通部分」:
    n = 1: (-1, 1)、n = 2: (-1/2, 1/2)、n = 3: (-1/3, 1/3)、n = 4: (-1/4, 1/4) の4本の開区間（両端白丸）を縦に並べて 0 を中心に縮小していく様子を描き、最下に太字の結果「⋂_{n=1}^∞ A_n = {0}（黒丸の1点だけが残る）」を強調表示する。
  中段「2. 開区間の縮小列 B_n = (0, 1/n) の共通部分」:
    n = 1: (0, 1)、n = 2: (0, 1/2)、n = 3: (0, 1/3)、n = 4: (0, 1/4) の4本の開区間（左端 0 は白丸、右端 1/n も白丸）を縦に並べ、左端 0 が常に含まれないことを縦の破線ガイドで示し、最下に結果「⋂_{n=1}^∞ B_n = ∅（空でない縮小列でも共通部分は空）」を表示する。
  下段「3. 閉区間の拡大列 C_n = [0, 1 - 1/n] の和集合」:
    n = 1: {0}（黒丸）、n = 2: [0, 1/2]、n = 3: [0, 2/3]、n = 4: [0, 3/4] の4本の閉区間（両端黒丸）を縦に並べて右端が 1 に近づく様子を描き、最下に結果「⋃_{n=1}^∞ C_n = [0, 1)（左端 0 は黒丸、右端 1 は白丸）」を表示する。
labels:
  - "A_n = (-1/n, 1/n)   ⇒   ⋂_{n=1}^∞ A_n = {0}"
  - "B_n = (0, 1/n)   ⇒   ⋂_{n=1}^∞ B_n = ∅"
  - "C_n = [0, 1 - 1/n]   ⇒   ⋃_{n=1}^∞ C_n = [0, 1)"
  - "n = 1, 2, 3, 4, ..."
  - "-1, 0, 1"
style_notes: "白背景、クリーンな学術図表スタイル。開区間端点は白抜き円、閉区間端点は塗りつぶし円で明確に区別する。上段は青系、中段は橙系、下段は緑系の線色で統一し、0 や 1 の基準位置に薄い縦破線ガイドを敷いて整列させる。"
-->

---

### 一般の和集合・共通部分の基本性質

2.2 節の[集合演算と包含関係の基本性質](@prp-02-02-inclusion-and-operations)で示した[包含関係](@def-02-01-subset)と単調性は、一般の[添字付き集合族](@def-02-04-set-family)に対して次の形に一般化される。特に (2)・(3) は「[和集合](@def-02-02-union-intersection)はすべての $A_\lambda$ を含む**最小の**[集合](@def-02-01-set-and-membership)であり、[共通部分](@def-02-02-union-intersection)はすべての $A_\lambda$ に含まれる**最大の**[集合](@def-02-01-set-and-membership)である」という極めて重要な特徴づけを与える。

::: {#prp-02-04-basic-properties}
## 一般の和集合・共通部分の基本性質
[添字付き集合族](@def-02-04-set-family) $(A_\lambda)_{\lambda \in \Lambda}$ および任意の[集合](@def-02-01-set-and-membership) $B$ に対し、以下が成り立つ。

1. **各元との包含:** 任意の $\mu \in \Lambda$ に対し、
   $$A_\mu \subseteq \bigcup_{\lambda \in \Lambda} A_\lambda$$
   が成り立つ。また $\Lambda \neq \emptyset$ のとき、任意の $\mu \in \Lambda$ に対し、
   $$\bigcap_{\lambda \in \Lambda} A_\lambda \subseteq A_\mu$$
   が成り立つ。
2. **[和集合](@def-02-02-union-intersection)の最小性（包含の特徴づけ）:**
   $$\bigcup_{\lambda \in \Lambda} A_\lambda \subseteq B \;\Leftrightarrow\; \forall \lambda \in \Lambda,\; A_\lambda \subseteq B$$ {#eq-02-04-union-bound}
3. **[共通部分](@def-02-02-union-intersection)の最大性（包含の特徴づけ）:** $\Lambda \neq \emptyset$ のとき、
   $$B \subseteq \bigcap_{\lambda \in \Lambda} A_\lambda \;\Leftrightarrow\; \forall \lambda \in \Lambda,\; B \subseteq A_\lambda$$ {#eq-02-04-intersection-bound}
   が成り立つ（[全体集合](@def-02-02-universal-and-complement) $U$ を固定し $B \subseteq U$ かつ $\forall \lambda \in \Lambda,\; A_\lambda \subseteq U$ であるときは、$\Lambda = \emptyset$ でも成り立つ）。
4. **単調性:**
   * 同じ添字集合 $\Lambda$ 上の2つの[集合族](@def-02-04-set-family) $(A_\lambda)_{\lambda \in \Lambda}, (B_\lambda)_{\lambda \in \Lambda}$ が $\forall \lambda \in \Lambda,\; A_\lambda \subseteq B_\lambda$ を満たすならば、
     $$\bigcup_{\lambda \in \Lambda} A_\lambda \subseteq \bigcup_{\lambda \in \Lambda} B_\lambda, \qquad \bigcap_{\lambda \in \Lambda} A_\lambda \subseteq \bigcap_{\lambda \in \Lambda} B_\lambda \quad (\Lambda \neq \emptyset)$$
     が成り立つ（[全体集合](@def-02-02-universal-and-complement) $U$ を固定しすべての $\lambda \in \Lambda$ で $A_\lambda, B_\lambda \subseteq U$ であるときは、後半は $\Lambda = \emptyset$ でも両辺が $U$ となり成り立つ）。
   * 添字集合の[部分集合](@def-02-01-subset) $\Lambda_1 \subseteq \Lambda_2$ に対し、[添字付き集合族](@def-02-04-set-family) $(A_\lambda)_{\lambda \in \Lambda_2}$ について
     $$\bigcup_{\lambda \in \Lambda_1} A_\lambda \subseteq \bigcup_{\lambda \in \Lambda_2} A_\lambda, \qquad \bigcap_{\lambda \in \Lambda_2} A_\lambda \subseteq \bigcap_{\lambda \in \Lambda_1} A_\lambda \quad (\Lambda_1 \neq \emptyset)$$
     が成り立つ（[全体集合](@def-02-02-universal-and-complement) $U$ を固定し $\forall \lambda \in \Lambda_2,\; A_\lambda \subseteq U$ であるときは、後半は $\Lambda_1 = \emptyset$ でも成り立つ）。
:::

::: {.proof}
**(1)** 任意の $\mu \in \Lambda$ を固定する。任意の $x \in A_\mu$ をとると、$\lambda = \mu \in \Lambda$ が存在して $x \in A_\lambda$ を満たすため、@eq-02-04-general-union より $x \in \bigcup_{\lambda \in \Lambda} A_\lambda$ である。よって $A_\mu \subseteq \bigcup_{\lambda \in \Lambda} A_\lambda$ を得る。また $\Lambda \neq \emptyset$ とし任意の $x \in \bigcap_{\lambda \in \Lambda} A_\lambda$ をとると、@eq-02-04-general-intersection よりすべての $\lambda \in \Lambda$ で $x \in A_\lambda$、特に $\lambda = \mu$ に対して $x \in A_\mu$ である。よって $\bigcap_{\lambda \in \Lambda} A_\lambda \subseteq A_\mu$ を得る。

**(2)** [同値と双方向の含意の一致](@prp-01-01-biconditional-decomposition)に従い両方向を示す。

* （$\Rightarrow$）$\bigcup_{\lambda \in \Lambda} A_\lambda \subseteq B$ と仮定する。任意の $\mu \in \Lambda$ に対し、(1) より $A_\mu \subseteq \bigcup_{\lambda \in \Lambda} A_\lambda$ であるから、[包含関係の推移律](@prp-02-01-inclusion-properties)より $A_\mu \subseteq B$ を得る。
* （$\Leftarrow$）$\forall \lambda \in \Lambda,\; A_\lambda \subseteq B$ と仮定する。任意の $x \in \bigcup_{\lambda \in \Lambda} A_\lambda$ をとると、@eq-02-04-general-union よりある $\lambda_0 \in \Lambda$ が存在して $x \in A_{\lambda_0}$ である。仮定より $A_{\lambda_0} \subseteq B$ であるから、[肯定前件](@thm-01-04-inference-laws)より $x \in B$ を得る。よって $\bigcup_{\lambda \in \Lambda} A_\lambda \subseteq B$ である。

**(3)** まず $\Lambda \neq \emptyset$ の場合を示す。

* （$\Rightarrow$）$B \subseteq \bigcap_{\lambda \in \Lambda} A_\lambda$ と仮定する。任意の $\mu \in \Lambda$ に対し、(1) より $\bigcap_{\lambda \in \Lambda} A_\lambda \subseteq A_\mu$ であるから、[包含関係の推移律](@prp-02-01-inclusion-properties)より $B \subseteq A_\mu$ を得る。
* （$\Leftarrow$）$\forall \lambda \in \Lambda,\; B \subseteq A_\lambda$ と仮定する。任意の $x \in B$ をとる。任意の $\lambda \in \Lambda$ に対し $B \subseteq A_\lambda$ より $x \in A_\lambda$ が成り立つため、@eq-02-04-general-intersection より $x \in \bigcap_{\lambda \in \Lambda} A_\lambda$ を得る。よって $B \subseteq \bigcap_{\lambda \in \Lambda} A_\lambda$ である。

[全体集合](@def-02-02-universal-and-complement) $U$ を固定し $B \subseteq U$ かつ $\Lambda = \emptyset$ のときは、[空族の共通部分](@prp-02-04-empty-index)より左辺は $B \subseteq U$ で真、右辺は[空虚な真](@prp-02-01-vacuous-quantifiers)より[空虚な真](@prp-02-01-vacuous-quantifiers)となるため、両辺はともに真で[同値](@def-01-01-biconditional)である。

**(4)**
* **各[集合](@def-02-01-set-and-membership)に関する単調性:** $\forall \lambda \in \Lambda,\; A_\lambda \subseteq B_\lambda$ と仮定する。任意の $\lambda \in \Lambda$ に対し、(1) より $B_\lambda \subseteq \bigcup_{\mu \in \Lambda} B_\mu$ であるから推移律により $A_\lambda \subseteq \bigcup_{\mu \in \Lambda} B_\mu$ を得る。よって (2)（@eq-02-04-union-bound）を適用して $\bigcup_{\lambda \in \Lambda} A_\lambda \subseteq \bigcup_{\lambda \in \Lambda} B_\lambda$ を得る。[共通部分](@def-02-02-union-intersection)についても $\Lambda \neq \emptyset$ のとき、任意の $\lambda \in \Lambda$ に対し (1) より $\bigcap_{\mu \in \Lambda} A_\mu \subseteq A_\lambda \subseteq B_\lambda$ であるから、(3)（@eq-02-04-intersection-bound）より $\bigcap_{\lambda \in \Lambda} A_\lambda \subseteq \bigcap_{\lambda \in \Lambda} B_\lambda$ を得る（[全体集合](@def-02-02-universal-and-complement) $U$ を固定し $\Lambda = \emptyset$ のときは[空族の共通部分](@prp-02-04-empty-index)より両辺とも $U$ となり成り立つ）。
* **添字集合に関する単調性:** $\Lambda_1 \subseteq \Lambda_2$ と仮定する。[和集合](@def-02-02-union-intersection)については、任意の $x \in \bigcup_{\lambda \in \Lambda_1} A_\lambda$ をとるとある $\lambda_0 \in \Lambda_1$ が存在して $x \in A_{\lambda_0}$ であり、$\Lambda_1 \subseteq \Lambda_2$ より $\lambda_0 \in \Lambda_2$ であるから $x \in \bigcup_{\lambda \in \Lambda_2} A_\lambda$ を得る。よって $\bigcup_{\lambda \in \Lambda_1} A_\lambda \subseteq \bigcup_{\lambda \in \Lambda_2} A_\lambda$ である。[共通部分](@def-02-02-union-intersection)については、$\Lambda_1 \neq \emptyset$ のとき $\Lambda_1 \subseteq \Lambda_2$ より $\Lambda_2 \neq \emptyset$ でもある。任意の $x \in \bigcap_{\lambda \in \Lambda_2} A_\lambda$ と任意の $\lambda \in \Lambda_1$ をとると、$\Lambda_1 \subseteq \Lambda_2$ より $\lambda \in \Lambda_2$ であるから $x \in A_\lambda$ を得る。よって $x \in \bigcap_{\lambda \in \Lambda_1} A_\lambda$ となり、$\bigcap_{\lambda \in \Lambda_2} A_\lambda \subseteq \bigcap_{\lambda \in \Lambda_1} A_\lambda$ である（[全体集合](@def-02-02-universal-and-complement) $U$ を固定し $\Lambda_1 = \emptyset$ のときも、右辺は $U$ となるため $\bigcap_{\lambda \in \Lambda_2} A_\lambda \subseteq U$ は成り立つ）。
:::

[一般の和・交の単調性](@prp-02-04-basic-properties)後半において、**添字集合を $\Lambda_1 \subseteq \Lambda_2$ と大きくすると、[和集合](@def-02-02-union-intersection)は大きくなるのに対し[共通部分](@def-02-02-union-intersection)は逆に小さくなる（包含の向きが逆転する）**点に注意しよう。[共通部分](@def-02-02-union-intersection)は「すべての添字の条件を同時に満たす」元だけを残すため、添字が増えるほど条件が厳しくなるからである。

---

### 一般の分配法則と一般のド・モルガンの法則

次に、2.2 節で証明した[分配法則](@thm-02-02-basic-laws)と[ド・モルガンの法則](@thm-02-02-demorgan)を、任意の[添字付き集合族](@def-02-04-set-family)へと一般化する。

::: {#thm-02-04-general-distributive}
## 一般の分配法則
任意の[集合](@def-02-01-set-and-membership) $B$ と任意の[添字付き集合族](@def-02-04-set-family) $(A_\lambda)_{\lambda \in \Lambda}$ に対し、以下が成り立つ。

1. 任意の添字集合 $\Lambda$ に対し、
   $$B \cap \left(\bigcup_{\lambda \in \Lambda} A_\lambda\right) = \bigcup_{\lambda \in \Lambda} (B \cap A_\lambda)$$ {#eq-02-04-general-distributive-cap}
2. $\Lambda \neq \emptyset$ のとき、
   $$B \cup \left(\bigcap_{\lambda \in \Lambda} A_\lambda\right) = \bigcap_{\lambda \in \Lambda} (B \cup A_\lambda)$$ {#eq-02-04-general-distributive-cup}
   が成り立つ（[全体集合](@def-02-02-universal-and-complement) $U$ を固定し $B \subseteq U$ かつ $\forall \lambda \in \Lambda,\; A_\lambda \subseteq U$ のときは、$\Lambda = \emptyset$ でも成り立つ）。
:::

::: {.proof}
いずれも[双方向包含](@prp-02-01-inclusion-properties)によって証明する。

**(1)**
* **（$\subseteq$）:** 任意の $x \in B \cap \left(\bigcup_{\lambda \in \Lambda} A_\lambda\right)$ をとる。[和集合・共通部分の定義](@def-02-02-union-intersection)より $x \in B$ かつ $x \in \bigcup_{\lambda \in \Lambda} A_\lambda$ である。後者より @eq-02-04-general-union からある $\lambda_0 \in \Lambda$ が存在して $x \in A_{\lambda_0}$ である。$x \in B$ とあわせて $x \in B \cap A_{\lambda_0}$ を得るため、@eq-02-04-general-union より $x \in \bigcup_{\lambda \in \Lambda} (B \cap A_\lambda)$ である。
* **（$\supseteq$）:** 任意の $x \in \bigcup_{\lambda \in \Lambda} (B \cap A_\lambda)$ をとる。@eq-02-04-general-union よりある $\lambda_0 \in \Lambda$ が存在して $x \in B \cap A_{\lambda_0}$、すなわち $x \in B$ かつ $x \in A_{\lambda_0}$ である。$x \in A_{\lambda_0}$ より $x \in \bigcup_{\lambda \in \Lambda} A_\lambda$ であるから、$x \in B$ とあわせて $x \in B \cap \left(\bigcup_{\lambda \in \Lambda} A_\lambda\right)$ を得る。

**(2)** まず $\Lambda \neq \emptyset$ とする。

* **（$\subseteq$）:** 任意の $x \in B \cup \left(\bigcap_{\lambda \in \Lambda} A_\lambda\right)$ をとると、$x \in B \lor x \in \bigcap_{\lambda \in \Lambda} A_\lambda$ である。[場合分けの原理](@thm-01-04-inference-laws)を用いる。
  * $x \in B$ のとき：任意の $\lambda \in \Lambda$ に対し[選言の定義](@def-01-01-disjunction)より $x \in B \cup A_\lambda$ であるから、@eq-02-04-general-intersection より $x \in \bigcap_{\lambda \in \Lambda} (B \cup A_\lambda)$ である。
  * $x \in \bigcap_{\lambda \in \Lambda} A_\lambda$ のとき：任意の $\lambda \in \Lambda$ に対し $x \in A_\lambda$ ゆえ $x \in B \cup A_\lambda$ であるから、やはり $x \in \bigcap_{\lambda \in \Lambda} (B \cup A_\lambda)$ である。
* **（$\supseteq$）:** 任意の $x \in \bigcap_{\lambda \in \Lambda} (B \cup A_\lambda)$ をとる。[排中律](@thm-01-02-basic-laws)と[場合分けの原理](@thm-01-04-inference-laws)により、$x \in B$ の場合と $x \notin B$ の場合に分ける。
  * $x \in B$ のとき：直ちに $x \in B \cup \left(\bigcap_{\lambda \in \Lambda} A_\lambda\right)$ である。
  * $x \notin B$ のとき：任意の $\lambda \in \Lambda$ をとる。仮定より $x \in B \cup A_\lambda$、すなわち $x \in B \lor x \in A_\lambda$ である。いま $x \in B$ は偽であるから、[選言の定義](@def-01-01-disjunction)より $x \in A_\lambda$ を得る。$\lambda \in \Lambda$ は任意であったから $x \in \bigcap_{\lambda \in \Lambda} A_\lambda$ であり、したがって $x \in B \cup \left(\bigcap_{\lambda \in \Lambda} A_\lambda\right)$ である。

最後に、[全体集合](@def-02-02-universal-and-complement) $U$ を固定し $B \subseteq U$ かつ $\Lambda = \emptyset$ のときは、[空族の共通部分](@prp-02-04-empty-index)と[集合演算の支配律](@thm-02-02-basic-laws)より左辺は $B \cup U = U$、右辺も $U$ となり等式が成り立つ。
:::

[一般の分配法則](@thm-02-04-general-distributive)を2回適用し、2.3 節の[直積集合](@def-02-03-cartesian-product) $\Lambda \times M$ を添字集合として用いると、2つの[添字付き集合族](@def-02-04-set-family)の間の分配法則が直ちに得られる。

::: {#cor-02-04-double-distributive}
## 2つの添字集合にわたる分配法則
任意の[添字付き集合族](@def-02-04-set-family) $(A_\lambda)_{\lambda \in \Lambda}$ および $(B_\mu)_{\mu \in M}$ に対し、以下が成り立つ。

1. $\displaystyle \left(\bigcup_{\lambda \in \Lambda} A_\lambda\right) \cap \left(\bigcup_{\mu \in M} B_\mu\right) = \bigcup_{(\lambda, \mu) \in \Lambda \times M} (A_\lambda \cap B_\mu)$
2. $\Lambda \neq \emptyset$ かつ $M \neq \emptyset$ のとき、
   $$\left(\bigcap_{\lambda \in \Lambda} A_\lambda\right) \cup \left(\bigcap_{\mu \in M} B_\mu\right) = \bigcap_{(\lambda, \mu) \in \Lambda \times M} (A_\lambda \cup B_\mu)$$
:::

::: {.proof}
**(1)** まず、任意の $p \in \Lambda \times M$ に対して $p = (\lambda, \mu)$ を満たす $\lambda \in \Lambda$ と $\mu \in M$ は[順序対の相等条件](@thm-02-03-ordered-pair-equality)によりただ一つ定まるため、各 $p = (\lambda, \mu) \in \Lambda \times M$ に[集合](@def-02-01-set-and-membership) $A_\lambda \cap B_\mu$ を対応づけたものは $\Lambda \times M$ を添字集合とする[添字付き集合族](@def-02-04-set-family)をなす（(2) の $A_\lambda \cup B_\mu$ についても同様である）。

[集合演算の交換法則](@thm-02-02-basic-laws)と[一般の分配法則（共通部分と和集合）](@thm-02-04-general-distributive)を2回適用すると、
$$\left(\bigcup_{\lambda \in \Lambda} A_\lambda\right) \cap \left(\bigcup_{\mu \in M} B_\mu\right) = \bigcup_{\lambda \in \Lambda} \left(A_\lambda \cap \bigcup_{\mu \in M} B_\mu\right) = \bigcup_{\lambda \in \Lambda} \left(\bigcup_{\mu \in M} (A_\lambda \cap B_\mu)\right)$$
を得る。ここで任意の対象 $x$ に対し、@eq-02-04-general-union と[直積集合](@def-02-03-cartesian-product)の定義（@eq-02-03-cartesian-product、@eq-02-03-pair-membership）を用いると、
$$\begin{aligned}
x \in \bigcup_{\lambda \in \Lambda} \left(\bigcup_{\mu \in M} (A_\lambda \cap B_\mu)\right)
&\Leftrightarrow \exists \lambda \in \Lambda,\; \exists \mu \in M,\; x \in A_\lambda \cap B_\mu \\
&\Leftrightarrow \exists p \in \Lambda \times M,\; \exists \lambda \in \Lambda,\; \exists \mu \in M,\; \bigl(p = (\lambda, \mu) \land x \in A_\lambda \cap B_\mu\bigr) \\
&\Leftrightarrow x \in \bigcup_{(\lambda, \mu) \in \Lambda \times M} (A_\lambda \cap B_\mu)
\end{aligned}$$
が成り立つ（$\Lambda = \emptyset$ または $M = \emptyset$ のときも[直積の空集合条件](@prp-02-03-cartesian-product-empty-and-subset)より $\Lambda \times M = \emptyset$ であり両辺とも $\emptyset$ となる）。よって[外延性の原理](@def-02-01-set-equality)より (1) を得る。

**(2)** $\Lambda \neq \emptyset$ かつ $M \neq \emptyset$ のとき、[直積の空集合条件](@prp-02-03-cartesian-product-empty-and-subset)より $\Lambda \times M \neq \emptyset$ である。[集合演算の交換法則](@thm-02-02-basic-laws)と[一般の分配法則（和集合と共通部分）](@thm-02-04-general-distributive)を2回適用して
$$\left(\bigcap_{\lambda \in \Lambda} A_\lambda\right) \cup \left(\bigcap_{\mu \in M} B_\mu\right) = \bigcap_{\lambda \in \Lambda} \left(A_\lambda \cup \bigcap_{\mu \in M} B_\mu\right) = \bigcap_{\lambda \in \Lambda} \left(\bigcap_{\mu \in M} (A_\lambda \cup B_\mu)\right)$$
とし、任意の対象 $x$ に対し @eq-02-04-general-intersection および @eq-02-03-cartesian-product・@eq-02-03-pair-membership より
$$x \in \bigcap_{\lambda \in \Lambda} \left(\bigcap_{\mu \in M} (A_\lambda \cup B_\mu)\right) \;\Leftrightarrow\; \forall \lambda \in \Lambda,\; \forall \mu \in M,\; x \in A_\lambda \cup B_\mu \;\Leftrightarrow\; x \in \bigcap_{(\lambda, \mu) \in \Lambda \times M} (A_\lambda \cup B_\mu)$$
となることから、(2) を得る。
:::

続いて、一般のド・モルガンの法則を証明する。これは 1.3 節で学んだ[量化子の否定法則](@thm-01-03-quantifier-negation)の集合論版にほかならない。

::: {#thm-02-04-general-demorgan}
## 一般のド・モルガンの法則
1. **[差集合](@def-02-02-difference)形:** 任意の[集合](@def-02-01-set-and-membership) $X$ と空でない添字集合 $\Lambda \neq \emptyset$ をもつ任意の[添字付き集合族](@def-02-04-set-family) $(A_\lambda)_{\lambda \in \Lambda}$ に対し、以下が成り立つ。
   $$X \setminus \left(\bigcup_{\lambda \in \Lambda} A_\lambda\right) = \bigcap_{\lambda \in \Lambda} (X \setminus A_\lambda), \qquad X \setminus \left(\bigcap_{\lambda \in \Lambda} A_\lambda\right) = \bigcup_{\lambda \in \Lambda} (X \setminus A_\lambda)$$ {#eq-02-04-general-demorgan-diff}
2. **[補集合](@def-02-02-universal-and-complement)形:** [全体集合](@def-02-02-universal-and-complement) $U$ を固定し、すべての $\lambda \in \Lambda$ に対して $A_\lambda \subseteq U$ とする（$\Lambda = \emptyset$ の場合も含む）。このとき、以下が成り立つ。
   $$\left(\bigcup_{\lambda \in \Lambda} A_\lambda\right)^c = \bigcap_{\lambda \in \Lambda} A_\lambda^c, \qquad \left(\bigcap_{\lambda \in \Lambda} A_\lambda\right)^c = \bigcup_{\lambda \in \Lambda} A_\lambda^c$$ {#eq-02-04-general-demorgan-comp}
:::

::: {.proof}
**(1)** $\Lambda \neq \emptyset$ とし、[双方向包含](@prp-02-01-inclusion-properties)を用いる。

* **前半 $X \setminus \left(\bigcup_{\lambda \in \Lambda} A_\lambda\right) = \bigcap_{\lambda \in \Lambda} (X \setminus A_\lambda)$:**
  * （$\subseteq$）任意の $x \in X \setminus \left(\bigcup_{\lambda \in \Lambda} A_\lambda\right)$ をとる。[差集合の定義](@def-02-02-difference)と @eq-02-04-general-union、および[存在命題の否定](@thm-01-03-quantifier-negation)より、
    $$x \in X \;\land\; \neg\bigl(\exists \lambda \in \Lambda,\; x \in A_\lambda\bigr) \;\Leftrightarrow\; x \in X \;\land\; \bigl(\forall \lambda \in \Lambda,\; x \notin A_\lambda\bigr)$$
    が成り立つ。よって任意の $\lambda \in \Lambda$ に対して $x \in X \land x \notin A_\lambda$、すなわち $x \in X \setminus A_\lambda$ であるから、@eq-02-04-general-intersection より $x \in \bigcap_{\lambda \in \Lambda} (X \setminus A_\lambda)$ を得る。
  * （$\supseteq$）任意の $x \in \bigcap_{\lambda \in \Lambda} (X \setminus A_\lambda)$ をとる。@eq-02-04-general-intersection と[差集合の定義](@def-02-02-difference)より $\forall \lambda \in \Lambda,\; (x \in X \land x \notin A_\lambda)$ である。仮定 $\Lambda \neq \emptyset$ より元 $\lambda_0 \in \Lambda$ を1つ選ぶことができるから、$\lambda = \lambda_0$ を適用して $x \in X$ を得る。さらに任意の $\lambda \in \Lambda$ に対して $x \notin A_\lambda$ が成り立つから、[存在命題の否定](@thm-01-03-quantifier-negation)より $\neg(\exists \lambda \in \Lambda,\; x \in A_\lambda)$、すなわち $x \notin \bigcup_{\lambda \in \Lambda} A_\lambda$ である。以上より $x \in X \setminus \left(\bigcup_{\lambda \in \Lambda} A_\lambda\right)$ を得る。
* **後半 $X \setminus \left(\bigcap_{\lambda \in \Lambda} A_\lambda\right) = \bigcup_{\lambda \in \Lambda} (X \setminus A_\lambda)$:**
  * （$\subseteq$）任意の $x \in X \setminus \left(\bigcap_{\lambda \in \Lambda} A_\lambda\right)$ をとる。[差集合の定義](@def-02-02-difference)、@eq-02-04-general-intersection、および[全称命題の否定](@thm-01-03-quantifier-negation)より、
    $$x \in X \;\land\; \neg\bigl(\forall \lambda \in \Lambda,\; x \in A_\lambda\bigr) \;\Leftrightarrow\; x \in X \;\land\; \bigl(\exists \lambda \in \Lambda,\; x \notin A_\lambda\bigr)$$
    が成り立つ。したがってある $\lambda_0 \in \Lambda$ が存在して $x \notin A_{\lambda_0}$ である。$x \in X$ とあわせて $x \in X \setminus A_{\lambda_0}$ を得るため、@eq-02-04-general-union より $x \in \bigcup_{\lambda \in \Lambda} (X \setminus A_\lambda)$ である。
  * （$\supseteq$）任意の $x \in \bigcup_{\lambda \in \Lambda} (X \setminus A_\lambda)$ をとる。@eq-02-04-general-union と[差集合の定義](@def-02-02-difference)より、ある $\lambda_0 \in \Lambda$ が存在して $x \in X$ かつ $x \notin A_{\lambda_0}$ である。特に $x \in X$ であり、また $\exists \lambda \in \Lambda,\; x \notin A_\lambda$ が真であるから[全称命題の否定](@thm-01-03-quantifier-negation)より $\neg(\forall \lambda \in \Lambda,\; x \in A_\lambda)$、すなわち $x \notin \bigcap_{\lambda \in \Lambda} A_\lambda$ である。よって $x \in X \setminus \left(\bigcap_{\lambda \in \Lambda} A_\lambda\right)$ を得る。

**(2)** $\Lambda = \emptyset$ の場合と $\Lambda \neq \emptyset$ の場合に分ける。

* **$\Lambda = \emptyset$ のとき:** [空な添字集合に対する和集合と共通部分](@prp-02-04-empty-index)と[補元法則](@thm-02-02-basic-laws)より、
  $$\left(\bigcup_{\lambda \in \emptyset} A_\lambda\right)^c = \emptyset^c = U = \bigcap_{\lambda \in \emptyset} A_\lambda^c, \qquad \left(\bigcap_{\lambda \in \emptyset} A_\lambda\right)^c = U^c = \emptyset = \bigcup_{\lambda \in \emptyset} A_\lambda^c$$
  となり、@eq-02-04-general-demorgan-comp の2式はともに成り立つ。
* **$\Lambda \neq \emptyset$ のとき:** すべての $\lambda \in \Lambda$ で $A_\lambda \subseteq U$ であるから、[一般の和集合の最小性](@prp-02-04-basic-properties)より $\bigcup_{\lambda \in \Lambda} A_\lambda \subseteq U$ である。また元 $\lambda_0 \in \Lambda$ を1つとれば[一般の和・交と各元の包含](@prp-02-04-basic-properties)と推移律より $\bigcap_{\lambda \in \Lambda} A_\lambda \subseteq A_{\lambda_0} \subseteq U$ である。よって両辺の[補集合](@def-02-02-universal-and-complement)はすべて[補集合の定義](@def-02-02-universal-and-complement)により定義され、(1) の @eq-02-04-general-demorgan-diff において $X = U$ とおけば、
  $$\begin{aligned}
  \left(\bigcup_{\lambda \in \Lambda} A_\lambda\right)^c &= U \setminus \left(\bigcup_{\lambda \in \Lambda} A_\lambda\right) = \bigcap_{\lambda \in \Lambda} (U \setminus A_\lambda) = \bigcap_{\lambda \in \Lambda} A_\lambda^c, \\
  \left(\bigcap_{\lambda \in \Lambda} A_\lambda\right)^c &= U \setminus \left(\bigcap_{\lambda \in \Lambda} A_\lambda\right) = \bigcup_{\lambda \in \Lambda} (U \setminus A_\lambda) = \bigcup_{\lambda \in \Lambda} A_\lambda^c
  \end{aligned}$$
  を得る。
:::

さらに、同じ添字集合 $\Lambda$ をもつ2つの[集合族](@def-02-04-set-family) $(A_\lambda)_{\lambda \in \Lambda}, (B_\lambda)_{\lambda \in \Lambda}$ の間では、1.3 節の[量化子と $\lor, \land$ の分配関係](@thm-01-03-quantifier-distribution)に完全対応する次の[命題](@def-01-01-proposition)が成り立つ。

::: {#prp-02-04-same-index-operations}
## 同一添字集合上の2つの集合族の演算
同じ添字集合 $\Lambda$ をもつ任意の2つの[添字付き集合族](@def-02-04-set-family) $(A_\lambda)_{\lambda \in \Lambda}, (B_\lambda)_{\lambda \in \Lambda}$ に対し、以下が成り立つ。

1. $\displaystyle \bigcup_{\lambda \in \Lambda} (A_\lambda \cup B_\lambda) = \left(\bigcup_{\lambda \in \Lambda} A_\lambda\right) \cup \left(\bigcup_{\lambda \in \Lambda} B_\lambda\right)$
2. $\Lambda \neq \emptyset$ のとき、$\displaystyle \bigcap_{\lambda \in \Lambda} (A_\lambda \cap B_\lambda) = \left(\bigcap_{\lambda \in \Lambda} A_\lambda\right) \cap \left(\bigcap_{\lambda \in \Lambda} B_\lambda\right)$
3. $\displaystyle \bigcup_{\lambda \in \Lambda} (A_\lambda \cap B_\lambda) \subseteq \left(\bigcup_{\lambda \in \Lambda} A_\lambda\right) \cap \left(\bigcup_{\lambda \in \Lambda} B_\lambda\right)$
4. $\Lambda \neq \emptyset$ のとき、$\displaystyle \left(\bigcap_{\lambda \in \Lambda} A_\lambda\right) \cup \left(\bigcap_{\lambda \in \Lambda} B_\lambda\right) \subseteq \bigcap_{\lambda \in \Lambda} (A_\lambda \cup B_\lambda)$

（なお、[全体集合](@def-02-02-universal-and-complement) $U$ を固定しすべての $\lambda \in \Lambda$ で $A_\lambda, B_\lambda \subseteq U$ であるときは、(2)・(4) は $\Lambda = \emptyset$ でも両辺が $U$ となり成り立つ。）
:::

::: {.proof}
**(1)** 任意の対象 $x$ に対し、@eq-02-04-general-union、[和集合・共通部分の定義](@def-02-02-union-intersection)、および[存在量化子と選言の分配法則](@thm-01-03-quantifier-distribution)（$\Lambda = \emptyset$ のときは[空集合上の存在命題の偽](@prp-02-01-vacuous-quantifiers)により両辺とも偽で一致）により、
$$\begin{aligned}
x \in \bigcup_{\lambda \in \Lambda} (A_\lambda \cup B_\lambda)
&\Leftrightarrow \exists \lambda \in \Lambda,\; (x \in A_\lambda \lor x \in B_\lambda) \\
&\Leftrightarrow (\exists \lambda \in \Lambda,\; x \in A_\lambda) \lor (\exists \lambda \in \Lambda,\; x \in B_\lambda) \\
&\Leftrightarrow x \in \left(\bigcup_{\lambda \in \Lambda} A_\lambda\right) \cup \left(\bigcup_{\lambda \in \Lambda} B_\lambda\right)
\end{aligned}$$
を得る。よって[外延性の原理](@def-02-01-set-equality)より (1) が成り立つ。

**(2)** $\Lambda \neq \emptyset$ とし、任意の対象 $x$ に対し @eq-02-04-general-intersection、[和集合・共通部分の定義](@def-02-02-union-intersection)、および[全称量化子と連言の分配](@thm-01-03-quantifier-distribution)により、
$$\begin{aligned}
x \in \bigcap_{\lambda \in \Lambda} (A_\lambda \cap B_\lambda)
&\Leftrightarrow \forall \lambda \in \Lambda,\; (x \in A_\lambda \land x \in B_\lambda) \\
&\Leftrightarrow (\forall \lambda \in \Lambda,\; x \in A_\lambda) \land (\forall \lambda \in \Lambda,\; x \in B_\lambda) \\
&\Leftrightarrow x \in \left(\bigcap_{\lambda \in \Lambda} A_\lambda\right) \cap \left(\bigcap_{\lambda \in \Lambda} B_\lambda\right)
\end{aligned}$$
を得る。よって[外延性の原理](@def-02-01-set-equality)より (2) が成り立つ。

**(3)** 任意の $x \in \bigcup_{\lambda \in \Lambda} (A_\lambda \cap B_\lambda)$ をとると、ある $\lambda_0 \in \Lambda$ が存在して $x \in A_{\lambda_0} \cap B_{\lambda_0}$、すなわち $x \in A_{\lambda_0}$ かつ $x \in B_{\lambda_0}$ である。よって同じ $\lambda_0$ により $x \in \bigcup_{\lambda \in \Lambda} A_\lambda$ かつ $x \in \bigcup_{\lambda \in \Lambda} B_\lambda$ が成り立つため、$x \in \left(\bigcup_{\lambda \in \Lambda} A_\lambda\right) \cap \left(\bigcup_{\lambda \in \Lambda} B_\lambda\right)$ を得る。

**(4)** $\Lambda \neq \emptyset$ とし、任意の $x \in \left(\bigcap_{\lambda \in \Lambda} A_\lambda\right) \cup \left(\bigcap_{\lambda \in \Lambda} B_\lambda\right)$ をとる。[場合分けの原理](@thm-01-04-inference-laws)を用いる。$x \in \bigcap_{\lambda \in \Lambda} A_\lambda$ のときは任意の $\lambda \in \Lambda$ で $x \in A_\lambda \subseteq A_\lambda \cup B_\lambda$ であり、$x \in \bigcap_{\lambda \in \Lambda} B_\lambda$ のときは任意の $\lambda \in \Lambda$ で $x \in B_\lambda \subseteq A_\lambda \cup B_\lambda$ である。いずれの場合も $\forall \lambda \in \Lambda,\; x \in A_\lambda \cup B_\lambda$ すなわち $x \in \bigcap_{\lambda \in \Lambda} (A_\lambda \cup B_\lambda)$ を得る。

（[全体集合](@def-02-02-universal-and-complement) $U$ を固定しすべての $\lambda \in \Lambda$ で $A_\lambda, B_\lambda \subseteq U$ かつ $\Lambda = \emptyset$ のときは、[空族の共通部分](@prp-02-04-empty-index)と[集合演算のべき等律](@thm-02-02-basic-laws)より、(2)・(4) ともに両辺が $U$ となり成り立つ。）
:::

[同一添字族の混合演算](@prp-02-04-same-index-operations)では、[量化子と連言・選言の一方向含意](@thm-01-03-quantifier-distribution)に対応して**一般には等号は成り立たない**。次の反例で確認しよう。

::: {#exm-02-04-same-index-counterexample}
## 同一添字の集合族で等号が成り立たない反例
$\Lambda = \{1, 2\}$ とし、
$$A_1 = \{1\},\quad A_2 = \{2\}, \qquad B_1 = \{2\},\quad B_2 = \{1\}$$
とおく。このとき各 $\lambda \in \{1, 2\}$ について $A_\lambda \cap B_\lambda = \emptyset$ かつ $A_\lambda \cup B_\lambda = \{1, 2\}$ である。一方、$\bigcup_{\lambda} A_\lambda = \bigcup_{\lambda} B_\lambda = \{1, 2\}$、$\bigcap_{\lambda} A_\lambda = \bigcap_{\lambda} B_\lambda = \emptyset$ であるから、

1. $\displaystyle \bigcup_{\lambda \in \Lambda} (A_\lambda \cap B_\lambda) = \emptyset \subsetneq \{1, 2\} = \left(\bigcup_{\lambda \in \Lambda} A_\lambda\right) \cap \left(\bigcup_{\lambda \in \Lambda} B_\lambda\right)$
2. $\displaystyle \left(\bigcap_{\lambda \in \Lambda} A_\lambda\right) \cup \left(\bigcap_{\lambda \in \Lambda} B_\lambda\right) = \emptyset \subsetneq \{1, 2\} = \bigcap_{\lambda \in \Lambda} (A_\lambda \cup B_\lambda)$

となり、いずれも逆の包含は成り立たない。
:::

::: {.callout-note}
## コラム：継承的集合と自然数 $\mathbb{N}$ の特徴づけ
1.4 節では、[数学的帰納法の原理](@prp-01-04-mathematical-induction)を自然数 $\mathbb{N} = \{1, 2, 3, \dots\}$ の基本原理として受け入れ、その補足枠で「**継承的集合**（帰納的集合）全体の[共通部分](@def-02-02-union-intersection)として $\mathbb{N}$ を特徴づける視点」を予告した。一般の[共通部分](@def-02-02-union-intersection)が定義された今、その仕組みを確かめてみよう。

実数全体の[集合](@def-02-01-set-and-membership) $\mathbb{R}$ の[部分集合](@def-02-01-subset) $H \subseteq \mathbb{R}$ が次の2条件をともに満たすとき、$H$ を**継承的集合**（inductive set / hereditary set、または**帰納的集合**）という。

1. $1 \in H$
2. $\forall x \in \mathbb{R},\; (x \in H \Rightarrow x + 1 \in H)$

たとえば $\mathbb{R}$、正の実数全体 $\mathbb{R}_{>0} = \{x \in \mathbb{R} \mid x > 0\}$、$\{1, \frac{3}{2}, 2, \frac{5}{2}, 3, \dots\}$、そして $\mathbb{N}$ 自身はいずれも継承的集合である。そこで、継承的集合全体からなる[集合族](@def-02-04-set-family)を
$$\mathcal{H} = \bigl\{H \in \mathcal{P}(\mathbb{R}) \;\big|\; 1 \in H \land \forall x \in \mathbb{R},\; (x \in H \Rightarrow x + 1 \in H)\bigr\}$$
とおく。$\mathbb{R} \in \mathcal{H}$ より $\mathcal{H} \neq \emptyset$ であるから、一般の[共通部分](@def-02-02-union-intersection)
$$H_0 = \bigcap \mathcal{H} = \bigcap_{H \in \mathcal{H}} H$$
が[集合族の共通部分の定義](@def-02-04-general-union-intersection)により定まる。この $H_0$ について次の3事実が直ちに証明できる。

1. **$H_0$ 自身が継承的集合である（$H_0 \in \mathcal{H}$）:** まず $\mathbb{R} \in \mathcal{H}$ と[一般の和・交と各元の包含](@prp-02-04-basic-properties)より $H_0 = \bigcap \mathcal{H} \subseteq \mathbb{R}$、すなわち $H_0 \in \mathcal{P}(\mathbb{R})$ である。また、すべての $H \in \mathcal{H}$ で $1 \in H$ だから $1 \in \bigcap \mathcal{H} = H_0$ である。さらに任意の $x \in \mathbb{R}$ に対し $x \in H_0$ と仮定すると、任意の $H \in \mathcal{H}$ に対し $x \in H$ であり、$H$ の継承性から $x + 1 \in H$ となる。$H \in \mathcal{H}$ は任意ゆえ $x + 1 \in \bigcap \mathcal{H} = H_0$ である。
2. **$H_0$ は最小の継承的集合である:** 任意の継承的集合 $H \in \mathcal{H}$ に対し、[一般の和・交と各元の包含](@prp-02-04-basic-properties)より $H_0 = \bigcap \mathcal{H} \subseteq H$ が成り立つ。
3. **[数学的帰納法の原理](@prp-01-04-mathematical-induction)の導出:** $H_0$ 上の[述語](@def-01-03-predicate) $P(n)$ が「$P(1)$ が真」かつ「$\forall k \in H_0,\; (P(k) \Rightarrow P(k + 1))$」を満たすとする。$H_P = \{n \in H_0 \mid P(n)\}$ とおくと、$H_P \subseteq H_0 \subseteq \mathbb{R}$ かつ $1 \in H_P$ であり、任意の $x \in \mathbb{R}$ に対し $x \in H_P$ と仮定すれば $x \in H_0 \land P(x)$ を満たすため $x + 1 \in H_0$ かつ $P(x + 1)$、すなわち $x + 1 \in H_P$ となる。よって $H_P \in \mathcal{H}$ である。最小性 (2) より $H_0 \subseteq H_P$ であり、一方 $H_P \subseteq H_0$ だから $H_P = H_0$、すなわち $\forall n \in H_0,\; P(n)$ が従う。

さらに、1.4 節の $\mathbb{N}$ は継承的集合ゆえ $\mathbb{N} \in \mathcal{H}$ より $H_0 \subseteq \mathbb{N}$ であり、逆に $H_0$ が継承的であることから $\mathbb{N}$ 上の[数学的帰納法](@prp-01-04-mathematical-induction)によって $\mathbb{N} \subseteq H_0$ が従うため、$H_0 = \mathbb{N}$ が完全に一致する。

このように**「ある閉性条件を満たすすべての[集合](@def-02-01-set-and-membership)の[共通部分](@def-02-02-union-intersection)をとって最小の構造を切り出す」**という手法は、一般の[共通部分](@def-02-02-union-intersection) $\bigcap \mathcal{F}$ の最も強力な応用の1つであり、代数学の生成部分群・線形代数の張る部分空間・位相空間論の閉包など、現代数学のあらゆる分野で繰り返し用いられる（なお、$\mathbb{R}$ を前提とせず集合論だけで $0 = \emptyset$、$x^+ = x \cup \{x\}$ に関する最小の継承的集合として非負整数 $\mathbb{N}_0$ を構成する手法はフォン・ノイマンの構成として知られている）。
:::

---

### 演習問題

1. 次の2つの集合列 $(A_n)_{n=1}^{\infty}$、$(B_n)_{n=1}^{\infty}$ に対し、[和集合](@def-02-02-union-intersection)と[共通部分](@def-02-02-union-intersection)をそれぞれ求め、[双方向包含](@prp-02-01-inclusion-properties)によって証明せよ（必要なら実数のアルキメデスの性質を用いてよい）。
   1. $A_n = \left[-\dfrac{1}{n},\; 1 + \dfrac{1}{n}\right] = \left\{x \in \mathbb{R} \;\middle|\; -\dfrac{1}{n} \le x \le 1 + \dfrac{1}{n}\right\}$（$n \in \mathbb{N}$）
   2. $B_n = \{k \in \mathbb{Z} \mid k \ge n\}$（$n \in \mathbb{N}$）

2. 任意の[集合](@def-02-01-set-and-membership) $B$ と任意の[添字付き集合族](@def-02-04-set-family) $(A_\lambda)_{\lambda \in \Lambda}$ に対し、[差集合](@def-02-02-difference)に関する次の2つの等式を証明せよ。
   1. $\displaystyle \left(\bigcup_{\lambda \in \Lambda} A_\lambda\right) \setminus B = \bigcup_{\lambda \in \Lambda} (A_\lambda \setminus B)$
   2. $\Lambda \neq \emptyset$ のとき、$\displaystyle \left(\bigcap_{\lambda \in \Lambda} A_\lambda\right) \setminus B = \bigcap_{\lambda \in \Lambda} (A_\lambda \setminus B)$

3. 空でない添字集合 $\Lambda \neq \emptyset$ をもつ任意の[添字付き集合族](@def-02-04-set-family) $(A_\lambda)_{\lambda \in \Lambda}$ に対し、[べき集合](@def-02-03-power-set)と一般の[共通部分](@def-02-02-union-intersection)・[和集合](@def-02-02-union-intersection)に関する次の2つの問いに答えよ。
   1. $\displaystyle \mathcal{P}\left(\bigcap_{\lambda \in \Lambda} A_\lambda\right) = \bigcap_{\lambda \in \Lambda} \mathcal{P}(A_\lambda)$ が成り立つことを証明せよ。
   2. $\displaystyle \bigcup_{\lambda \in \Lambda} \mathcal{P}(A_\lambda) \subseteq \mathcal{P}\left(\bigcup_{\lambda \in \Lambda} A_\lambda\right)$ が成り立つことを証明し、逆の包含が一般には成り立たないことを具体的な反例で示せ。

4. 任意の[集合](@def-02-01-set-and-membership) $B$ と任意の[添字付き集合族](@def-02-04-set-family) $(A_\lambda)_{\lambda \in \Lambda}$ に対し、[直積集合](@def-02-03-cartesian-product)と一般の[和集合](@def-02-02-union-intersection)・[共通部分](@def-02-02-union-intersection)に関する次の2つの等式を証明せよ。
   1. $\displaystyle B \times \left(\bigcup_{\lambda \in \Lambda} A_\lambda\right) = \bigcup_{\lambda \in \Lambda} (B \times A_\lambda)$
   2. $\Lambda \neq \emptyset$ のとき、$\displaystyle B \times \left(\bigcap_{\lambda \in \Lambda} A_\lambda\right) = \bigcap_{\lambda \in \Lambda} (B \times A_\lambda)$

5. （和と交の順序）空でない2つの添字集合 $\Lambda, M$ の[直積](@def-02-03-cartesian-product) $\Lambda \times M$ で添字づけられた[集合族](@def-02-04-set-family) $(A_{\lambda, \mu})_{(\lambda, \mu) \in \Lambda \times M}$ に対し、[包含関係](@def-02-01-subset)
   $$\bigcup_{\lambda \in \Lambda} \left(\bigcap_{\mu \in M} A_{\lambda, \mu}\right) \;\subseteq\; \bigcap_{\mu \in M} \left(\bigcup_{\lambda \in \Lambda} A_{\lambda, \mu}\right)$$
   が成り立つことを証明せよ。また、逆の包含が一般には成り立たないことを具体的な反例によって示せ。

6. （集合列の[互いに素](@def-02-02-union-intersection)化）任意の集合列 $(A_n)_{n=1}^{\infty}$ に対し、新たな集合列 $(B_n)_{n=1}^{\infty}$ を
   $$B_1 = A_1, \qquad B_n = A_n \setminus \left(\bigcup_{k=1}^{n-1} A_k\right) \quad (n \ge 2)$$
   と定める。このとき、以下の2つを証明せよ。
   1. $(B_n)_{n=1}^{\infty}$ は[対ごとに互いに素](@def-02-04-pairwise-disjoint)である。
   2. $\displaystyle \bigcup_{n=1}^{\infty} B_n = \bigcup_{n=1}^{\infty} A_n$ である。（ヒント：$\supseteq$ の証明には、任意の $x$ を固定し $n \in \mathbb{N}$ に関する[述語](@def-01-03-predicate)「$x \in A_n \Rightarrow x \in \bigcup_{m=1}^{n} B_m$」に[累積帰納法](@thm-01-04-strong-induction)を適用するとよい。）

::: {.callout-tip collapse="true"}
## ヒント・解答方針

**問1**

* (1) **答:** $\displaystyle \bigcup_{n=1}^{\infty} A_n = [-1, 2]$、$\displaystyle \bigcap_{n=1}^{\infty} A_n = [0, 1]$。
  * **[和集合](@def-02-02-union-intersection):** 任意の $n \in \mathbb{N}$ で $-1 \le -\frac{1}{n}$ かつ $1 + \frac{1}{n} \le 2$ より $A_n \subseteq [-1, 2] = A_1$。よって[一般の和集合の包含と最小性](@prp-02-04-basic-properties)より $\bigcup_{n=1}^{\infty} A_n = [-1, 2]$。
  * **[共通部分](@def-02-02-union-intersection):** 任意の $x \in [0, 1]$ と任意の $n \in \mathbb{N}$ に対し $-\frac{1}{n} < 0 \le x \le 1 < 1 + \frac{1}{n}$ より $x \in A_n$ だから $[0, 1] \subseteq \bigcap_{n=1}^{\infty} A_n$。逆に、$x \in \bigcap_{n=1}^{\infty} A_n$ ならば特に $x \in A_1 \subseteq \mathbb{R}$ であるから、$x \in \mathbb{R}$ に対し[対偶](@thm-01-02-contrapositive)を示すため $x \notin [0, 1]$（すなわち $x < 0$ または $x > 1$）をとる。$x < 0$ のときは $-x > 0$ よりアルキメデスの性質で $n_0 > \frac{1}{-x}$ すなわち $x < -\frac{1}{n_0}$ なる $n_0 \in \mathbb{N}$ が存在し $x \notin A_{n_0}$。$x > 1$ のときも $x - 1 > 0$ より $n_0 > \frac{1}{x - 1}$ すなわち $1 + \frac{1}{n_0} < x$ なる $n_0 \in \mathbb{N}$ が存在し $x \notin A_{n_0}$。よって $\bigcap_{n=1}^{\infty} A_n \subseteq [0, 1]$ であり、$\bigcap_{n=1}^{\infty} A_n = [0, 1]$。
* (2) **答:** $\displaystyle \bigcup_{n=1}^{\infty} B_n = \mathbb{N}$、$\displaystyle \bigcap_{n=1}^{\infty} B_n = \emptyset$。
  * **[和集合](@def-02-02-union-intersection):** 任意の $n \in \mathbb{N}$ で $B_n \subseteq B_1 = \{k \in \mathbb{Z} \mid k \ge 1\} = \mathbb{N}$ であり、$B_1 = \mathbb{N} \subseteq \bigcup_{n=1}^{\infty} B_n$ より $\bigcup_{n=1}^{\infty} B_n = \mathbb{N}$。
  * **[共通部分](@def-02-02-union-intersection):** 任意の対象 $x$ をとる。$x \notin \mathbb{Z}$ ならば $x \notin B_1$。$x \in \mathbb{Z}$ のとき、$x \le 0$ ならば $x \notin B_1$、$x \ge 1$ ならば $n_0 = x + 1 \in \mathbb{N}$ とおくと $x < n_0$ より $x \notin B_{n_0}$ である。よってどの対象も $\bigcap_{n=1}^{\infty} B_n$ に属さず、$\bigcap_{n=1}^{\infty} B_n = \emptyset$。

**問2**

* (1) 任意の対象 $x$ に対し、[差集合の定義](@def-02-02-difference)と @eq-02-04-general-union より、
  * （$\subseteq$）$x \in \left(\bigcup_{\lambda \in \Lambda} A_\lambda\right) \setminus B$ ならば、ある $\lambda_0 \in \Lambda$ で $x \in A_{\lambda_0}$ かつ $x \notin B$、すなわち $x \in A_{\lambda_0} \setminus B$ ゆえ $x \in \bigcup_{\lambda \in \Lambda} (A_\lambda \setminus B)$。
  * （$\supseteq$）$x \in \bigcup_{\lambda \in \Lambda} (A_\lambda \setminus B)$ ならば、ある $\lambda_0 \in \Lambda$ で $x \in A_{\lambda_0}$ かつ $x \notin B$ ゆえ $x \in \bigcup_{\lambda \in \Lambda} A_\lambda$ かつ $x \notin B$、すなわち $x \in \left(\bigcup_{\lambda \in \Lambda} A_\lambda\right) \setminus B$。
* (2) $\Lambda \neq \emptyset$ とする。
  * （$\subseteq$）$x \in \left(\bigcap_{\lambda \in \Lambda} A_\lambda\right) \setminus B$ ならば、すべての $\lambda \in \Lambda$ で $x \in A_\lambda$ かつ $x \notin B$、すなわち $x \in A_\lambda \setminus B$ であるから $x \in \bigcap_{\lambda \in \Lambda} (A_\lambda \setminus B)$。
  * （$\supseteq$）$x \in \bigcap_{\lambda \in \Lambda} (A_\lambda \setminus B)$ ならば、$\forall \lambda \in \Lambda,\; (x \in A_\lambda \land x \notin B)$。特に任意の $\lambda \in \Lambda$ で $x \in A_\lambda$ より $x \in \bigcap_{\lambda \in \Lambda} A_\lambda$ であり、さらに $\Lambda \neq \emptyset$ より元 $\lambda_0 \in \Lambda$ を1つ選べば $x \notin B$ も従う。よって $x \in \left(\bigcap_{\lambda \in \Lambda} A_\lambda\right) \setminus B$。

**問3**

* (1) 任意の対象 $X$ に対し、[べき集合の定義](@def-02-03-power-set)、[一般の共通部分の最大性](@prp-02-04-basic-properties)（@eq-02-04-intersection-bound）、および @eq-02-04-general-intersection を順に適用すると、
  $$\begin{aligned}
  X \in \mathcal{P}\left(\bigcap_{\lambda \in \Lambda} A_\lambda\right)
  &\Leftrightarrow X \subseteq \bigcap_{\lambda \in \Lambda} A_\lambda \\
  &\Leftrightarrow \forall \lambda \in \Lambda,\; X \subseteq A_\lambda \\
  &\Leftrightarrow \forall \lambda \in \Lambda,\; X \in \mathcal{P}(A_\lambda) \\
  &\Leftrightarrow X \in \bigcap_{\lambda \in \Lambda} \mathcal{P}(A_\lambda)
  \end{aligned}$$
  を得る。よって[外延性の原理](@def-02-01-set-equality)より等式が成り立つ。
* (2) 任意の $\mu \in \Lambda$ に対し[一般の和・交と各元の包含](@prp-02-04-basic-properties)より $A_\mu \subseteq \bigcup_{\lambda \in \Lambda} A_\lambda$ であり、[べき集合の単調性](@prp-02-03-power-set-basic)より $\mathcal{P}(A_\mu) \subseteq \mathcal{P}\left(\bigcup_{\lambda \in \Lambda} A_\lambda\right)$ を得る。これがすべての $\mu \in \Lambda$ で成り立つため、[一般の和集合の最小性](@prp-02-04-basic-properties)（@eq-02-04-union-bound）より $\bigcup_{\lambda \in \Lambda} \mathcal{P}(A_\lambda) \subseteq \mathcal{P}\left(\bigcup_{\lambda \in \Lambda} A_\lambda\right)$ である。
  * **反例:** $\Lambda = \{1, 2\}$、$A_1 = \{1\}$、$A_2 = \{2\}$ とすると、$X = \{1, 2\} \in \mathcal{P}(A_1 \cup A_2)$ だが $X \notin \mathcal{P}(A_1)$ かつ $X \notin \mathcal{P}(A_2)$ である（@exm-02-03-power-set-union-counterexample と同じ構造。無限族の例として $\Lambda = \mathbb{N}$、$A_n = \{n\}$ とすれば $\mathbb{N} \in \mathcal{P}\left(\bigcup_{n=1}^{\infty} A_n\right)$ だが $\mathbb{N} \notin \bigcup_{n=1}^{\infty} \mathcal{P}(A_n)$ となる）。

**問4**

* (1) [双方向包含](@prp-02-01-inclusion-properties)で示す。
  * （$\subseteq$）任意の $p \in B \times \left(\bigcup_{\lambda \in \Lambda} A_\lambda\right)$ をとると、@eq-02-03-cartesian-product よりある $b \in B$ と $a \in \bigcup_{\lambda \in \Lambda} A_\lambda$ が存在して $p = (b, a)$ である。$a \in \bigcup_{\lambda \in \Lambda} A_\lambda$ よりある $\lambda_0 \in \Lambda$ で $a \in A_{\lambda_0}$ となるから、@eq-02-03-pair-membership より $p = (b, a) \in B \times A_{\lambda_0} \subseteq \bigcup_{\lambda \in \Lambda} (B \times A_\lambda)$。
  * （$\supseteq$）任意の $p \in \bigcup_{\lambda \in \Lambda} (B \times A_\lambda)$ をとると、ある $\lambda_0 \in \Lambda$ で $p \in B \times A_{\lambda_0}$ であり、ある $b \in B, a \in A_{\lambda_0}$ に対し $p = (b, a)$ と書ける。$a \in A_{\lambda_0} \subseteq \bigcup_{\lambda \in \Lambda} A_\lambda$ より $p = (b, a) \in B \times \left(\bigcup_{\lambda \in \Lambda} A_\lambda\right)$。
* (2) $\Lambda \neq \emptyset$ とし、[双方向包含](@prp-02-01-inclusion-properties)で示す。
  * （$\subseteq$）任意の $p \in B \times \left(\bigcap_{\lambda \in \Lambda} A_\lambda\right)$ をとると、ある $b \in B$ と $a \in \bigcap_{\lambda \in \Lambda} A_\lambda$ で $p = (b, a)$ である。任意の $\lambda \in \Lambda$ で $a \in A_\lambda$ ゆえ $p = (b, a) \in B \times A_\lambda$ となり、$p \in \bigcap_{\lambda \in \Lambda} (B \times A_\lambda)$。
  * （$\supseteq$）任意の $p \in \bigcap_{\lambda \in \Lambda} (B \times A_\lambda)$ をとる。仮定 $\Lambda \neq \emptyset$ より元 $\lambda_0 \in \Lambda$ を1つ選ぶと $p \in B \times A_{\lambda_0}$ であるから、ある $b \in B$ と $a \in A_{\lambda_0}$ が存在して $p = (b, a)$ と書ける。ここで任意の $\lambda \in \Lambda$ をとると $p = (b, a) \in B \times A_\lambda$ であるから、@eq-02-03-pair-membership より $a \in A_\lambda$ を得る。$\lambda \in \Lambda$ は任意であったから $a \in \bigcap_{\lambda \in \Lambda} A_\lambda$ であり、$b \in B$ とあわせて $p = (b, a) \in B \times \left(\bigcap_{\lambda \in \Lambda} A_\lambda\right)$ を得る。

**問5**

* **証明:** 任意の $x \in \bigcup_{\lambda \in \Lambda} \left(\bigcap_{\mu \in M} A_{\lambda, \mu}\right)$ をとる。@eq-02-04-general-union よりある $\lambda_0 \in \Lambda$ が存在して $x \in \bigcap_{\mu \in M} A_{\lambda_0, \mu}$ である。ここで任意の $\mu \in M$ をとると、@eq-02-04-general-intersection より $x \in A_{\lambda_0, \mu}$ である。したがってこの同じ $\lambda_0 \in \Lambda$ を用いて @eq-02-04-general-union より $x \in \bigcup_{\lambda \in \Lambda} A_{\lambda, \mu}$ を得る。$\mu \in M$ は任意であったから、@eq-02-04-general-intersection より $x \in \bigcap_{\mu \in M} \left(\bigcup_{\lambda \in \Lambda} A_{\lambda, \mu}\right)$ である（これは 1.3 節の[異なる量化子の順序関係](@thm-01-03-quantifier-order)に対応している）。
* **反例:** $\Lambda = \{1, 2\}$、$M = \{1, 2\}$ とし、$A_{1, 1} = \{0\}$、$A_{1, 2} = \emptyset$、$A_{2, 1} = \emptyset$、$A_{2, 2} = \{0\}$ とおく。すると
  $$\bigcap_{\mu \in M} A_{1, \mu} = \{0\} \cap \emptyset = \emptyset, \qquad \bigcap_{\mu \in M} A_{2, \mu} = \emptyset \cap \{0\} = \emptyset$$
  ゆえ左辺は $\emptyset$ である。一方、
  $$\bigcup_{\lambda \in \Lambda} A_{\lambda, 1} = \{0\} \cup \emptyset = \{0\}, \qquad \bigcup_{\lambda \in \Lambda} A_{\lambda, 2} = \emptyset \cup \{0\} = \{0\}$$
  ゆえ右辺は $\{0\} \cap \{0\} = \{0\}$ である。したがって右辺 $\nsubseteq$ 左辺である。

**問6**

* (1) 任意の $m, n \in \mathbb{N}$ をとり $m \neq n$ と仮定する。対称性により $m < n$ と仮定して一般性を失わない（$n < m$ の場合は $m, n$ を入れ替えて交換法則 $B_m \cap B_n = B_n \cap B_m$ を用いればよい）。$m < n$ より $m \le n - 1$ であるから $m \in \{1, \dots, n - 1\}$ であり、$n \ge 2$ である。まず定義より $B_m \subseteq A_m$（$m = 1$ のときは $B_1 = A_1$、$m \ge 2$ のときは[差集合の包含関係](@prp-02-02-inclusion-and-operations)）であり、さらに[一般の和・交と各元の包含](@prp-02-04-basic-properties)より $A_m \subseteq \bigcup_{k=1}^{n-1} A_k$ である。よって任意の $x \in B_m$ は $x \in \bigcup_{k=1}^{n-1} A_k$ を満たすため、$B_n = A_n \setminus \left(\bigcup_{k=1}^{n-1} A_k\right)$ の定義より $x \notin B_n$ である。したがって $B_m \cap B_n$ に属する元は存在せず、$B_m \cap B_n = \emptyset$ を得る。よって $(B_n)_{n=1}^{\infty}$ は[対ごとに互いに素](@def-02-04-pairwise-disjoint)である。
* (2) [双方向包含](@prp-02-01-inclusion-properties)で示す。
  * **$\bigcup_{n=1}^{\infty} B_n \subseteq \bigcup_{n=1}^{\infty} A_n$:** 任意の $n \in \mathbb{N}$ で $B_n \subseteq A_n$（$n = 1$ では $B_1 = A_1$、$n \ge 2$ では[差集合の包含関係](@prp-02-02-inclusion-and-operations)）が成り立つため、[一般の和・交の単調性](@prp-02-04-basic-properties)より直ちに成り立つ。
  * **$\bigcup_{n=1}^{\infty} A_n \subseteq \bigcup_{n=1}^{\infty} B_n$:** 任意の対象 $x$ を1つ固定し、$n \in \mathbb{N}$ に関する[述語](@def-01-03-predicate) $P(n)$ を「$x \in A_n \Rightarrow x \in \bigcup_{m=1}^{n} B_m$」とおき、[累積帰納法](@thm-01-04-strong-induction)で $\forall n \in \mathbb{N},\; P(n)$ を示す。
    * **基底段階（$n = 1$）:** $B_1 = A_1$ であるから、$x \in A_1$ ならば $x \in B_1 = \bigcup_{m=1}^{1} B_m$ であり、$P(1)$ は真である。
    * **累積帰納段階:** $k \in \mathbb{N}$ を固定し、$1 \le j \le k$ なるすべての $j$ で $P(j)$ が真であると仮定する。$x \in A_{k+1}$ と仮定し、[排中律](@thm-01-02-basic-laws)と[場合分けの原理](@thm-01-04-inference-laws)により $x \in \bigcup_{j=1}^{k} A_j$ か $x \notin \bigcup_{j=1}^{k} A_j$ かで分ける。
      * $x \in \bigcup_{j=1}^{k} A_j$ のとき：ある $j_0 \in \{1, \dots, k\}$ が存在して $x \in A_{j_0}$ である。累積帰納法の仮定 $P(j_0)$ より $x \in \bigcup_{m=1}^{j_0} B_m$ を得て、$j_0 \le k < k + 1$ と[一般の和・交の単調性](@prp-02-04-basic-properties)より $x \in \bigcup_{m=1}^{k+1} B_m$ である。
      * $x \notin \bigcup_{j=1}^{k} A_j$ のとき：$x \in A_{k+1}$ とあわせて $x \in A_{k+1} \setminus \left(\bigcup_{j=1}^{k} A_j\right) = B_{k+1}$ であるから、[一般の和・交と各元の包含](@prp-02-04-basic-properties)より $x \in \bigcup_{m=1}^{k+1} B_m$ である。
      いずれの場合も $x \in \bigcup_{m=1}^{k+1} B_m$ となるため $P(k + 1)$ が真である。
    * よって[累積帰納法](@thm-01-04-strong-induction)によりすべての $n \in \mathbb{N}$ で $P(n)$ が成り立つ。

    ここで任意の $x \in \bigcup_{n=1}^{\infty} A_n$ をとると、ある $n_0 \in \mathbb{N}$ が存在して $x \in A_{n_0}$ である。$P(n_0)$ より $x \in \bigcup_{m=1}^{n_0} B_m$ であり、$\{1, \dots, n_0\} \subseteq \mathbb{N}$ と[一般の和・交の単調性](@prp-02-04-basic-properties)より $x \in \bigcup_{m=1}^{\infty} B_m$ を得る。よって $\bigcup_{n=1}^{\infty} A_n \subseteq \bigcup_{n=1}^{\infty} B_n$ が成り立ち、等式が証明された。
:::
