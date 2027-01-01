## 順序関係と順序集合

### 導入

4.1 節では、集合 $X$ 上の[二項関係](@def-04-01-binary-relation)の基本性質（[反射律](@def-04-01-fundamental-properties)・[対称律](@def-04-01-fundamental-properties)・[反対称律](@def-04-01-fundamental-properties)・[推移律](@def-04-01-fundamental-properties)）を確立し、[反射律](@def-04-01-fundamental-properties)と[推移律](@def-04-01-fundamental-properties)を共通の土台としたうえで[対称律](@def-04-01-fundamental-properties)を加える道（**[同値関係](@def-04-02-equivalence-relation)**）と、[反対称律](@def-04-01-fundamental-properties)を加える道（**順序関係**）の2大潮流へ分岐する見取り図を示した（@fig-04-01-pitfalls-and-map）。続く 4.2〜4.3 節で[同値関係](@def-04-02-equivalence-relation)・[商集合](@def-04-02-quotient-set)・[写像の標準分解](@thm-04-03-canonical-decomposition)の理論を完成させた今、本節ではもう一方の大きな柱である**順序関係と順序集合**の理論を展開する。

実数の大小関係 $\le$、[べき集合](@def-02-03-power-set)上の[包含関係](@def-02-01-subset) $\subseteq$（2.1 節の[包含関係の基本性質](@prp-02-01-inclusion-properties)で[反射律](@def-04-01-fundamental-properties)・[反対称律](@def-04-01-fundamental-properties)・[推移律](@def-04-01-fundamental-properties)を確認済み）、自然数上の整除関係 $a \mid b$（4.1 節 @exm-04-01-property-classification）などは、いずれも対象どうしの「大小・包含・階層」を統一的に捉える順序関係の代表例である。本節では、以下の4つの柱に沿って順序構造を厳密に構築する。

1. **半順序と全順序:** [反射律](@def-04-01-fundamental-properties)・[反対称律](@def-04-01-fundamental-properties)・[推移律](@def-04-01-fundamental-properties)を満たす**半順序**と、[非反射律](@def-04-01-fundamental-properties)・[推移律](@def-04-01-fundamental-properties)を満たす**狭義半順序**の一対一対応を証明し、任意の2元が比較可能な**全順序**および[部分集合](@def-02-01-subset)としての**鎖**、ならびに部分順序・逆順序・直積順序・辞書式順序の基本構成を確立する。
2. **最大元・最小元と極大元・極小元:** 順序集合における「いちばん大きい（小さい）」の2つの意味——すべての元以上である**最大元**と、自分より真に大きい元がない**極大元**——を厳密に区別し、一意性・両者の関係・全順序での一致・有限集合での存在・双対原理を証明する。
3. **上界・下界と上限・下限:** [部分集合](@def-02-01-subset)を上から（下から）抑える**上界（下界）**と、そのうち最もタイトな**上限 $\sup$（下限 $\inf$）**を定義し、最大元との関係・[空集合](@def-02-01-empty-set)での境界挙動・[べき集合](@def-02-03-power-set) $(\mathcal{P}(U), \subseteq)$ における $\sup = \bigcup, \inf = \bigcap$ の特徴づけ（2.4 節の回収）を証明する。
4. **整列集合:** 任意の空でない[部分集合](@def-02-01-subset)が最小元をもつ**整列集合**を定義し、全順序性・[部分集合](@def-02-01-subset)への遺伝・**超限帰納法の原理**、および自然数 $(\mathbb{N}, \le)$ の整列性と[数学的帰納法](@prp-01-04-mathematical-induction)・[累積帰納法](@thm-01-04-strong-induction)（1.4 節・3.4 節の回収）の同値性を証明する。

本節で整備する「鎖」「上界」「極大元」「整列集合」の概念は、第6章における**ツォルンの補題**（6.2 節）および**整列可能定理**（6.3 節）の直接の土台となる。

---

### 半順序と全順序

まず、[反射律](@def-04-01-fundamental-properties)・[反対称律](@def-04-01-fundamental-properties)・[推移律](@def-04-01-fundamental-properties)の3公理によって、最も一般的な順序関係——**半順序**——を定義しよう。

::: {#def-04-04-partial-order}
## 半順序と半順序集合
集合 $X$ 上の[二項関係](@def-04-01-binary-relation) $R \subseteq X \times X$ が、次の3つの[基本性質](@def-04-01-fundamental-properties)をすべて満たすとき、$R$ を $X$ 上の**半順序**（partial order、あるいは**半順序関係**・単に**順序関係** order relation）という。

1. **[反射律](@def-04-01-fundamental-properties):** $\forall x \in X,\; x \mathrel{R} x$
2. **[反対称律](@def-04-01-fundamental-properties):** $\forall x, y \in X,\; \bigl((x \mathrel{R} y \land y \mathrel{R} x) \Rightarrow x = y\bigr)$
3. **[推移律](@def-04-01-fundamental-properties):** $\forall x, y, z \in X,\; \bigl((x \mathrel{R} y \land y \mathrel{R} z) \Rightarrow x \mathrel{R} z\bigr)$

半順序を中置記号 $\le$（あるいは $\preceq$ 等）で表し、台集合 $X$ と半順序 $\le$ の[順序対](@def-02-03-ordered-pair) $(X, \le)$ を**半順序集合**（partially ordered set, poset、あるいは単に**順序集合** ordered set）という。集合 $X$ 上の半順序全体の集合を $\operatorname{PO}(X) \subseteq \mathcal{P}(X \times X)$ と書く。

半順序集合 $(X, \le)$ の任意の元 $x, y \in X$ に対し、以下の補助記法を定める。

* **逆向き記法:** $y \ge x \;\overset{\text{def}}{\Longleftrightarrow}\; x \le y$
* **付随する狭義の記法:**
  $$x < y \;\overset{\text{def}}{\Longleftrightarrow}\; (x \le y \land x \neq y), \qquad y > x \;\overset{\text{def}}{\Longleftrightarrow}\; x < y$$ {#eq-04-04-strict-from-weak}
* **否定記法:** $x \not\le y \;\overset{\text{def}}{\Longleftrightarrow}\; \neg(x \le y)$、$x \not< y \;\overset{\text{def}}{\Longleftrightarrow}\; \neg(x < y)$
:::

::: {.callout-note}
## 記号 $\le, <$ の使い分けと用語の注意
1. **一般的な順序記号としての $\le$:** 本節では、実数上の通常の大小関係だけでなく、[包含関係](@def-02-01-subset) $\subseteq$ や整除関係 $\mid$ を含む**抽象的な[半順序](@def-04-04-partial-order)**に対しても中置記号 $\le$ を標準として用いる。複数の[半順序](@def-04-04-partial-order)を同時に扱う場面では $\le_X, \le_Y$ のように添字を付けて区別し、通常の大小関係との混同を避けたい場合は $\preceq$ を併用する。また、文脈から順序関係 $\le$ が明らかなときは、[半順序集合](@def-04-04-partial-order) $(X, \le)$ を単に台集合の記号 $X$ で表すことがある。
2. **「順序関係」の流儀:** 文献によっては、反射・反対称・推移の3公理を満たす関係を単に「順序（関係）」と呼ぶ流儀と、全順序と明確に区別するために「[半順序](@def-04-04-partial-order)」と呼ぶ流儀がある。本書では曖昧さを避けるため、原則として**[半順序](@def-04-04-partial-order)**と**全順序**を明示して区別し、両者を総称するときに「順序関係」「順序集合」を用いる。
3. **[空集合](@def-02-01-empty-set) $X = \emptyset$:** 4.1 節（@exm-04-01-pitfalls-and-independence の (2)）で確認したとおり、$X = \emptyset$ 上の唯一の[二項関係](@def-04-01-binary-relation) $\emptyset$ は[反射律](@def-04-01-fundamental-properties)・[反対称律](@def-04-01-fundamental-properties)・[推移律](@def-04-01-fundamental-properties)をすべて[空虚な真](@prp-02-01-vacuous-quantifiers)として満たすため、$(\emptyset, \emptyset)$ は半順序集合である。
:::

実数の世界では「$\le$（以下）」と「$<$（より小さい）」を自在に行き来できる。抽象的な[半順序](@def-04-04-partial-order)でも、等号を含まない「真に小さい」関係だけを公理化して**狭義半順序**を定義すると、広義の[半順序](@def-04-04-partial-order) $\le$ と完全に一対一に対応する。

::: {#def-04-04-strict-partial-order}
## 狭義半順序
集合 $X$ 上の[二項関係](@def-04-01-binary-relation) $S \subseteq X \times X$ が次の2条件（[非反射律と推移律](@def-04-01-fundamental-properties)）をともに満たすとき、$S$ を $X$ 上の**狭義半順序**（strict partial order）という。

1. **[非反射律](@def-04-01-fundamental-properties):** $\forall x \in X,\; x \not S x$
2. **[推移律](@def-04-01-fundamental-properties):** $\forall x, y, z \in X,\; \bigl((x \mathrel{S} y \land y \mathrel{S} z) \Rightarrow x \mathrel{S} z\bigr)$

集合 $X$ 上の狭義半順序全体の集合を $\operatorname{SPO}(X) \subseteq \mathcal{P}(X \times X)$ と書く。
:::

::: {#prp-04-04-weak-strict-correspondence}
## 広義半順序と狭義半順序の一対一対応
任意の集合 $X$ に対し、以下が成り立つ。

1. 任意の[狭義半順序](@def-04-04-strict-partial-order) $S \in \operatorname{SPO}(X)$ は**非対称的**（$\forall x, y \in X,\; (x \mathrel{S} y \Rightarrow y \not S x)$）である。
2. [対角集合](@def-04-01-special-relations) $\Delta_X$ を用いて定める2つの規則
   $$\Phi: \operatorname{PO}(X) \to \operatorname{SPO}(X), \qquad \Phi(R) = R \setminus \Delta_X$$ {#eq-04-04-po-to-spo}
   $$\Psi: \operatorname{SPO}(X) \to \operatorname{PO}(X), \qquad \Psi(S) = S \cup \Delta_X$$ {#eq-04-04-spo-to-po}
   はともに well-defined な[写像](@def-03-01-map)であり、互いに[逆写像](@def-03-03-inverses)をなす**[全単射](@def-03-03-injective-surjective-bijective)**である。すなわち、任意の $R \in \operatorname{PO}(X)$ に対し $R = (R \setminus \Delta_X) \cup \Delta_X$、任意の $S \in \operatorname{SPO}(X)$ に対し $S = (S \cup \Delta_X) \setminus \Delta_X$ が成り立つ。
:::

::: {.proof}
**(1)** $S \in \operatorname{SPO}(X)$ とし、任意の $x, y \in X$ に対し $x \mathrel{S} y$ と仮定する。[背理法](@thm-01-04-inference-laws)のため $y \mathrel{S} x$ と仮定すると、$x \mathrel{S} y \land y \mathrel{S} x$ に $S$ の[推移律](@def-04-01-fundamental-properties)を適用して $x \mathrel{S} x$ を得るが、これは $S$ の[非反射律](@def-04-01-fundamental-properties)（$x \not S x$）に矛盾する。よって $y \not S x$ であり、$S$ は非対称的である。

**(2)** まず $\Phi$ と $\Psi$ がそれぞれ[終域](@def-03-01-map)に入る（well-defined である）ことを示す。

* **$\Phi(R) = R \setminus \Delta_X \in \operatorname{SPO}(X)$ の検証:** 任意の $R \in \operatorname{PO}(X)$ をとる。
  * **[非反射律](@def-04-01-fundamental-properties):** [差集合の定義](@def-02-02-difference)より $(R \setminus \Delta_X) \cap \Delta_X = \emptyset$ であるから、[二項関係の集合論的特徴づけ](@thm-04-01-set-theoretic-characterization) (5) により $R \setminus \Delta_X$ は[非反射的](@def-04-01-fundamental-properties)である。
  * **[推移律](@def-04-01-fundamental-properties):** 任意の $x, y, z \in X$ に対し $(x, y) \in R \setminus \Delta_X$ かつ $(y, z) \in R \setminus \Delta_X$ と仮定する。すなわち $x \mathrel{R} y \land x \neq y$ かつ $y \mathrel{R} z \land y \neq z$ である。$R$ の[推移律](@def-04-01-fundamental-properties)より $x \mathrel{R} z$ が成り立つ。ここで[背理法](@thm-01-04-inference-laws)のため $x = z$ と仮定すると、$y \mathrel{R} z$ は $y \mathrel{R} x$ となるから、$x \mathrel{R} y \land y \mathrel{R} x$ に $R$ の[反対称律](@def-04-01-fundamental-properties)を適用して $x = y$ を得るが、これは $x \neq y$ に矛盾する。よって $x \neq z$、すなわち $(x, z) \notin \Delta_X$ であり、$(x, z) \in R \setminus \Delta_X$ を得る。したがって $R \setminus \Delta_X$ は[推移的](@def-04-01-fundamental-properties)である。
  以上より $\Phi(R) \in \operatorname{SPO}(X)$ である。
* **$\Psi(S) = S \cup \Delta_X \in \operatorname{PO}(X)$ の検証:** 任意の $S \in \operatorname{SPO}(X)$ をとり、$R' = S \cup \Delta_X$ とおく。
  * **[反射律](@def-04-01-fundamental-properties):** $\Delta_X \subseteq S \cup \Delta_X = R'$（[和集合と包含関係](@prp-02-02-inclusion-and-operations)）であるから、[二項関係の集合論的特徴づけ](@thm-04-01-set-theoretic-characterization) (1) より $R'$ は[反射的](@def-04-01-fundamental-properties)である。
  * **[反対称律](@def-04-01-fundamental-properties):** 任意の $x, y \in X$ に対し $(x, y) \in R'$ かつ $(y, x) \in R'$ と仮定する。[背理法](@thm-01-04-inference-laws)のため $x \neq y$ と仮定すると $(x, y) \notin \Delta_X$ かつ $(y, x) \notin \Delta_X$ であるから、$R' = S \cup \Delta_X$ より $(x, y) \in S$ かつ $(y, x) \in S$ を得る。しかし (1) より $S$ は非対称的（$x \mathrel{S} y \Rightarrow y \not S x$）であるから矛盾する。よって $x = y$ であり、$R'$ は[反対称的](@def-04-01-fundamental-properties)である。
  * **[推移律](@def-04-01-fundamental-properties):** 任意の $x, y, z \in X$ に対し $(x, y) \in S \cup \Delta_X$ かつ $(y, z) \in S \cup \Delta_X$ と仮定する。[場合分けの推論規則](@thm-01-04-inference-laws)により3つの場合に分ける。
    * $x = y$ のとき：$(x, z) = (y, z) \in S \cup \Delta_X$。
    * $y = z$ のとき：$(x, z) = (x, y) \in S \cup \Delta_X$。
    * $x \neq y$ かつ $y \neq z$ のとき：$(x, y) \in S$ かつ $(y, z) \in S$ となるから、$S$ の[推移律](@def-04-01-fundamental-properties)より $(x, z) \in S \subseteq S \cup \Delta_X$。
    いずれの場合も $(x, z) \in R'$ であるから、$R'$ は[推移的](@def-04-01-fundamental-properties)である。
  以上より $\Psi(S) \in \operatorname{PO}(X)$ である。

次に $\Psi \circ \Phi = \mathrm{id}_{\operatorname{PO}(X)}$ および $\Phi \circ \Psi = \mathrm{id}_{\operatorname{SPO}(X)}$ を示す。

* 任意の $R \in \operatorname{PO}(X)$ に対し、[反射律](@def-04-01-fundamental-properties)より $\Delta_X \subseteq R$（[二項関係の集合論的特徴づけ](@thm-04-01-set-theoretic-characterization) (1)）であるから、[集合演算の基本法則](@thm-02-02-basic-laws)と[部分集合の同値条件](@prp-02-02-subset-equivalences)より、
  $$(\Psi \circ \Phi)(R) = (R \setminus \Delta_X) \cup \Delta_X = R \cup \Delta_X = R$$
  が成り立つ（実際、任意の $p \in X \times X$ について $p \in (R \setminus \Delta_X) \cup \Delta_X \Leftrightarrow (p \in R \land p \notin \Delta_X) \lor p \in \Delta_X \Leftrightarrow (p \in R \lor p \in \Delta_X) \land (p \notin \Delta_X \lor p \in \Delta_X) \Leftrightarrow p \in R \cup \Delta_X = R$ である）。
* 任意の $S \in \operatorname{SPO}(X)$ に対し、[非反射律](@def-04-01-fundamental-properties)より $S \cap \Delta_X = \emptyset$（[二項関係の集合論的特徴づけ](@thm-04-01-set-theoretic-characterization) (5)）であるから、任意の $p \in X \times X$ について
  $$p \in (\Phi \circ \Psi)(S) \;\Leftrightarrow\; (p \in S \lor p \in \Delta_X) \land p \notin \Delta_X \;\Leftrightarrow\; p \in S \land p \notin \Delta_X \;\Leftrightarrow\; p \in S$$
  が成り立ち（最後の同値の $\Leftarrow$ は $S \cap \Delta_X = \emptyset$ による）、[外延性の原理](@def-02-01-set-equality)より $(\Phi \circ \Psi)(S) = S$ である。

よって[写像の相等判定](@prp-03-01-map-equality)より $\Psi \circ \Phi = \mathrm{id}_{\operatorname{PO}(X)}$ かつ $\Phi \circ \Psi = \mathrm{id}_{\operatorname{SPO}(X)}$ であり、[逆写像の存在と一意性](@thm-03-03-inverse-existence-uniqueness)により $\Phi, \Psi$ は互いに[逆写像](@def-03-03-inverses)をなす[全単射](@def-03-03-injective-surjective-bijective)である。
:::

[広義半順序と狭義半順序の一対一対応](@prp-04-04-weak-strict-correspondence)により、半順序集合 $(X, \le)$ において @eq-04-04-strict-from-weak で定まる関係 $<$ はつねに[狭義半順序](@def-04-04-strict-partial-order)であり、逆に任意の[狭義半順序](@def-04-04-strict-partial-order) $<$ から $x \le y \Leftrightarrow (x < y \lor x = y)$ によって元の[半順序](@def-04-04-partial-order)が一意に復元される。さらに、半順序集合 $(X, \le)$ の任意の元 $x, y, z \in X$ に対し、次の混合推移律が直ちに成り立つ（[背理法](@thm-01-04-inference-laws)と[反対称律](@def-04-01-fundamental-properties)による確認は容易である）：
$$(x \le y \land y < z) \Rightarrow x < z, \qquad (x < y \land y \le z) \Rightarrow x < z$$ {#eq-04-04-mixed-transitivity}
（実際、$x \le y \land y < z$ のとき[推移律](@def-04-01-fundamental-properties)より $x \le z$ であり、もし $x = z$ なら $y \le z = x \le y$ となり[反対称律](@def-04-01-fundamental-properties)より $y = z$ となって $y < z$ に矛盾する。後半も同様である。）

次に、[べき集合](@def-02-03-power-set)の[包含関係](@def-02-01-subset) $\subseteq$ や整除関係 $\mid$ のように「どちらが大きいとも言えない2元」が存在し得る一般の[半順序](@def-04-04-partial-order)と、実数の大小関係 $\le$ のように「任意の2元を比較できる」**全順序**を区別しよう。

::: {#def-04-04-total-order-and-chain}
## 比較可能性・全順序・部分順序集合・鎖
[半順序集合](@def-04-04-partial-order) $(X, \le)$ について、以下を定める。

1. **比較可能性（comparability）:** 2つの元 $x, y \in X$ が
   $$x \le y \;\lor\; y \le x$$ {#eq-04-04-comparable}
   を満たすとき、$x$ と $y$ は**比較可能**（comparable）であるという。逆に $x \not\le y \land y \not\le x$ のとき、$x$ と $y$ は**比較不能**（incomparable）であるという。
2. **全順序（total order / linear order）:** [半順序](@def-04-04-partial-order) $\le$ がさらに**全順序律（比較可能性の公理）**
   $$\forall x, y \in X,\; (x \le y \lor y \le x)$$ {#eq-04-04-total-order}
   を満たすとき、$\le$ を $X$ 上の**全順序**（あるいは**線形順序**）といい、$(X, \le)$ を**全順序集合**（totally ordered set / linearly ordered set）という。
3. **部分順序集合と誘導順序（induced order）:** 任意の[部分集合](@def-02-01-subset) $A \subseteq X$ に対し、[二項関係の制限](@def-04-01-relation-operations)によって定まる $A$ 上の[二項関係](@def-04-01-binary-relation) $\le\vert_A\; = (\le) \cap (A \times A)$ を、$\le$ から $A$ 上に**誘導される順序**という。直後の命題で示すとおり $(A, \le\vert_A)$ は再び半順序集合となり、これを $(X, \le)$ の**部分順序集合**（subposet）という。
4. **鎖（chain）:** $(X, \le)$ の[部分集合](@def-02-01-subset) $C \subseteq X$ が、誘導順序 $\le\vert_C$ に関して全順序集合になるとき——すなわち
   $$\forall x, y \in C,\; (x \le y \lor y \le x)$$ {#eq-04-04-chain}
   が成り立つとき、$C$ を $(X, \le)$ の**鎖**（chain、あるいは**全順序部分集合**）という。
:::

::: {.callout-note}
## 全順序における三分律と空な鎖
1. **[全順序](@def-04-04-total-order-and-chain)における三分律（trichotomy）:** $(X, \le)$ が[全順序集合](@def-04-04-total-order-and-chain)ならば、任意の $x, y \in X$ に対して、次の3条件のうち**ちょうど1つ**が成り立つ。
   $$x < y, \qquad x = y, \qquad y < x$$
   （実際、全順序律と $x = y$ か $x \neq y$ かの場合分けから少なくとも1つが成り立ち、[狭義半順序の非対称性](@prp-04-04-weak-strict-correspondence)と定義 $x < y \Rightarrow x \neq y$ から2つ以上が同時に成り立つことはない。）したがって全順序集合では、$x \not\le y \Leftrightarrow y < x$ が成り立つ（一般の半順序集合では $x \not\le y$ から $y < x$ は導けず、$x$ と $y$ が[比較不能](@def-04-04-total-order-and-chain)の場合がある点に注意せよ）。
2. **[空集合](@def-02-01-empty-set) $\emptyset$ と単元集合 $\{a\}$ はつねに[鎖](@def-04-04-total-order-and-chain):** 任意の半順序集合 $(X, \le)$ において、[空集合](@def-02-01-empty-set) $\emptyset$ 上の全称命題 @eq-04-04-chain は[空虚な真](@prp-02-01-vacuous-quantifiers)であり、単元集合 $\{a\}$ では $a \le a$（[反射律](@def-04-01-fundamental-properties)）が成り立つため、$\emptyset$ と $\{a\}$ はつねに $(X, \le)$ の[鎖](@def-04-04-total-order-and-chain)である。この事実は第6章 6.2 節（ツォルンの補題）で「空でない[鎖](@def-04-04-total-order-and-chain)」と「任意の[鎖](@def-04-04-total-order-and-chain)」の定式化を精査する際に重要になる。
:::

与えられた順序集合から新しい順序集合を作り出す4つの基本構成（[誘導順序](@def-04-04-total-order-and-chain)・逆順序・直積順序・辞書式順序）を、次の命題でまとめて確立しておこう。

::: {#prp-04-04-induced-dual-product-orders}
## 順序の基本構成と保存則（部分順序・逆順序・直積順序・辞書式順序）
$(X, \le_X)$ および $(Y, \le_Y)$ を[半順序集合](@def-04-04-partial-order)、$A \subseteq X$ を[部分集合](@def-02-01-subset)とする。このとき、以下が成り立つ。

1. **部分順序集合（[誘導順序](@def-04-04-total-order-and-chain)）:** $(A, \le_X\vert_A)$ は半順序集合である。さらに $(X, \le_X)$ が[全順序集合](@def-04-04-total-order-and-chain)ならば、$(A, \le_X\vert_A)$ も全順序集合である。
2. **逆順序（双対順序、dual order）:** $\le_X$ の[逆関係](@def-04-01-relation-operations)を $\ge_X \;:= (\le_X)^{-1}$ とおくと、$(X, \ge_X)$ は半順序集合である（これを $(X, \le_X)$ の**双対順序集合**または**逆順序集合**という）。さらに $(X, \le_X)$ が全順序集合ならば、$(X, \ge_X)$ も全順序集合である。
3. **直積順序（成分ごとの順序、product order）:** [直積集合](@def-02-03-cartesian-product) $X \times Y$ 上の[二項関係](@def-04-01-binary-relation) $\le_{\mathrm{prod}}$ を
   $$(x_1, y_1) \le_{\mathrm{prod}} (x_2, y_2) \;\overset{\text{def}}{\Longleftrightarrow}\; (x_1 \le_X x_2 \land y_1 \le_Y y_2)$$ {#eq-04-04-product-order}
   と定めると、$(X \times Y, \le_{\mathrm{prod}})$ は半順序集合である。
4. **辞書式順序（lexicographic order）:** [直積集合](@def-02-03-cartesian-product) $X \times Y$ 上の[二項関係](@def-04-01-binary-relation) $\le_{\mathrm{lex}}$ を
   $$(x_1, y_1) \le_{\mathrm{lex}} (x_2, y_2) \;\overset{\text{def}}{\Longleftrightarrow}\; \bigl(x_1 <_X x_2 \lor (x_1 = x_2 \land y_1 \le_Y y_2)\bigr)$$ {#eq-04-04-lex-order}
   と定めると、$(X \times Y, \le_{\mathrm{lex}})$ は半順序集合である。さらに $(X, \le_X)$ と $(Y, \le_Y)$ がともに全順序集合ならば、$(X \times Y, \le_{\mathrm{lex}})$ も**全順序集合**である（一方、$X, Y$ がともに2元以上をもつ全順序集合のとき、直積順序 $\le_{\mathrm{prod}}$ は[全順序](@def-04-04-total-order-and-chain)にならない）。
:::

::: {.proof}
**(1)** [反射律](@def-04-01-fundamental-properties)・[反対称律](@def-04-01-fundamental-properties)・[推移律](@def-04-01-fundamental-properties)が制限 $\le_X\vert_A$ によって保存されることは、[二項関係の性質の保存則](@prp-04-01-preservation-of-properties) (2) より直ちに従う。さらに $(X, \le_X)$ が全順序集合ならば、任意の $a, b \in A$ は $A \subseteq X$ より $a, b \in X$ であるから $a \le_X b \lor b \le_X a$ を満たし、制限の定義より $a \mathrel{(\le_X\vert_A)} b \lor b \mathrel{(\le_X\vert_A)} a$ が成り立つ。よって $(A, \le_X\vert_A)$ も全順序集合である。

**(2)** [反射律](@def-04-01-fundamental-properties)・[反対称律](@def-04-01-fundamental-properties)・[推移律](@def-04-01-fundamental-properties)が[逆関係](@def-04-01-relation-operations) $\ge_X = (\le_X)^{-1}$ によって保存されることは、[二項関係の性質の保存則](@prp-04-01-preservation-of-properties) (1) より直ちに従う。さらに $(X, \le_X)$ が全順序集合のとき、任意の $x, y \in X$ に対し $x \le_X y \lor y \le_X x$ すなわち $y \ge_X x \lor x \ge_X y$（[論理和の交換律](@thm-01-02-basic-laws)より $x \ge_X y \lor y \ge_X x$）が成り立つため、$(X, \ge_X)$ も全順序集合である。

**(3)** $\le_{\mathrm{prod}}$ が[反射律](@def-04-01-fundamental-properties)・[反対称律](@def-04-01-fundamental-properties)・[推移律](@def-04-01-fundamental-properties)を満たすことを直接検証する。

* **[反射律](@def-04-01-fundamental-properties):** 任意の $(x, y) \in X \times Y$ に対し、$\le_X, \le_Y$ の[反射律](@def-04-01-fundamental-properties)より $x \le_X x \land y \le_Y y$ であるから $(x, y) \le_{\mathrm{prod}} (x, y)$。
* **[反対称律](@def-04-01-fundamental-properties):** $(x_1, y_1) \le_{\mathrm{prod}} (x_2, y_2)$ かつ $(x_2, y_2) \le_{\mathrm{prod}} (x_1, y_1)$ と仮定すると、$x_1 \le_X x_2 \land x_2 \le_X x_1$ および $y_1 \le_Y y_2 \land y_2 \le_Y y_1$ を得る。$\le_X, \le_Y$ の[反対称律](@def-04-01-fundamental-properties)より $x_1 = x_2$ かつ $y_1 = y_2$ であり、[順序対の相等条件](@thm-02-03-ordered-pair-equality)より $(x_1, y_1) = (x_2, y_2)$ である。
* **[推移律](@def-04-01-fundamental-properties):** $(x_1, y_1) \le_{\mathrm{prod}} (x_2, y_2)$ かつ $(x_2, y_2) \le_{\mathrm{prod}} (x_3, y_3)$ と仮定すると、$x_1 \le_X x_2 \land x_2 \le_X x_3$ および $y_1 \le_Y y_2 \land y_2 \le_Y y_3$ となるから、$\le_X, \le_Y$ の[推移律](@def-04-01-fundamental-properties)より $x_1 \le_X x_3 \land y_1 \le_Y y_3$、すなわち $(x_1, y_1) \le_{\mathrm{prod}} (x_3, y_3)$ を得る。

**(4)** まず $\le_{\mathrm{lex}}$ が[半順序](@def-04-04-partial-order)であることを示す。

* **[反射律](@def-04-01-fundamental-properties):** 任意の $(x, y) \in X \times Y$ に対し、$x = x \land y \le_Y y$（$\le_Y$ の[反射律](@def-04-01-fundamental-properties)）が成り立つため $(x, y) \le_{\mathrm{lex}} (x, y)$。
* **[反対称律](@def-04-01-fundamental-properties):** $(x_1, y_1) \le_{\mathrm{lex}} (x_2, y_2)$ かつ $(x_2, y_2) \le_{\mathrm{lex}} (x_1, y_1)$ と仮定する。前者より $x_1 \le_X x_2$（$x_1 <_X x_2$ でも $x_1 = x_2$ でも $x_1 \le_X x_2$ が成り立つ）、後者より $x_2 \le_X x_1$ であるから、$\le_X$ の[反対称律](@def-04-01-fundamental-properties)より $x_1 = x_2$ を得る。すると $x_1 <_X x_2$ および $x_2 <_X x_1$ はともに偽であるから、定義 @eq-04-04-lex-order より $y_1 \le_Y y_2$ かつ $y_2 \le_Y y_1$ が従い、$\le_Y$ の[反対称律](@def-04-01-fundamental-properties)より $y_1 = y_2$ を得る。よって $(x_1, y_1) = (x_2, y_2)$ である。
* **[推移律](@def-04-01-fundamental-properties):** $(x_1, y_1) \le_{\mathrm{lex}} (x_2, y_2)$ かつ $(x_2, y_2) \le_{\mathrm{lex}} (x_3, y_3)$ と仮定する。仮定より $x_1 \le_X x_2$ かつ $x_2 \le_X x_3$ であり、4通りの場合分けを行う。
  * $x_1 <_X x_2$ かつ $x_2 <_X x_3$ のとき：[狭義半順序の推移律](@prp-04-04-weak-strict-correspondence)より $x_1 <_X x_3$ ゆえ $(x_1, y_1) \le_{\mathrm{lex}} (x_3, y_3)$。
  * $x_1 <_X x_2$ かつ $x_2 = x_3$ のとき：$x_1 <_X x_3$ ゆえ $(x_1, y_1) \le_{\mathrm{lex}} (x_3, y_3)$。
  * $x_1 = x_2$ かつ $x_2 <_X x_3$ のとき：$x_1 <_X x_3$ ゆえ $(x_1, y_1) \le_{\mathrm{lex}} (x_3, y_3)$。
  * $x_1 = x_2$ かつ $x_2 = x_3$ のとき：$x_1 = x_3$ かつ $y_1 \le_Y y_2 \land y_2 \le_Y y_3$ となるから、$\le_Y$ の[推移律](@def-04-01-fundamental-properties)より $y_1 \le_Y y_3$ を得、よって $(x_1, y_1) \le_{\mathrm{lex}} (x_3, y_3)$。

次に $(X, \le_X)$ と $(Y, \le_Y)$ がともに全順序集合であると仮定し、任意の $(x_1, y_1), (x_2, y_2) \in X \times Y$ をとる。$(X, \le_X)$ の三分律より $x_1 <_X x_2$、$x_2 <_X x_1$、$x_1 = x_2$ のいずれかが成り立つ。

* $x_1 <_X x_2$ ならば $(x_1, y_1) \le_{\mathrm{lex}} (x_2, y_2)$。
* $x_2 <_X x_1$ ならば $(x_2, y_2) \le_{\mathrm{lex}} (x_1, y_1)$。
* $x_1 = x_2$ ならば $(Y, \le_Y)$ の全順序律より $y_1 \le_Y y_2 \lor y_2 \le_Y y_1$ であるから、前者なら $(x_1, y_1) \le_{\mathrm{lex}} (x_2, y_2)$、後者なら $(x_2, y_2) \le_{\mathrm{lex}} (x_1, y_1)$ を得る。

よって $(X \times Y, \le_{\mathrm{lex}})$ は全順序集合である。

最後に括弧内の主張を確認する。$X$ が相異なる2元 $x_1 \neq x_2$ をもち、$Y$ が相異なる2元 $y_1 \neq y_2$ をもつ全順序集合とすれば、三分律より一般性を失わず $x_1 <_X x_2$ かつ $y_1 <_Y y_2$ としてよい。このとき2点 $(x_1, y_2), (x_2, y_1) \in X \times Y$ について、$y_2 \not\le_Y y_1$ ゆえ $(x_1, y_2) \not\le_{\mathrm{prod}} (x_2, y_1)$、かつ $x_2 \not\le_X x_1$ ゆえ $(x_2, y_1) \not\le_{\mathrm{prod}} (x_1, y_2)$ となり、[比較不能](@def-04-04-total-order-and-chain)なペアが存在するため $\le_{\mathrm{prod}}$ は[全順序](@def-04-04-total-order-and-chain)ではない。
:::

::: {.callout-note}
## 補足：被覆関係とハッセ図（有限半順序集合の視覚化）
有限な半順序集合 $(X, \le)$ を 4.1 節の有向グラフそのままに描くと、すべての頂点に自己ループが付き、さらに[推移律](@def-04-01-fundamental-properties)による近道矢印が大量に重なって見通しが悪くなる。そこで半順序集合の視覚化には、[反射律](@def-04-01-fundamental-properties)と[推移律](@def-04-01-fundamental-properties)から復元できる冗長な辺をすべて省いた**ハッセ図**（Hasse diagram）を用いる。

半順序集合 $(X, \le)$ の2元 $x, y \in X$ が、
$$x < y \quad\text{かつ}\quad \neg\bigl(\exists z \in X,\; (x < z \land z < y)\bigr)$$
を満たすとき、「$y$ は $x$ を**被覆する**（$y$ covers $x$）」という（すなわち $x$ と $y$ の間に厳密に挟まる元が存在しない直上の関係である）。有限半順序集合のハッセ図は、次の規則で描く。

1. $y$ が $x$ を被覆するときに限り、$y$ を $x$ より**上側**に配置して線分（矢印なし）で結ぶ。
2. 自己ループ（[反射律](@def-04-01-fundamental-properties)）および2段階以上を経由する辺（[推移律](@def-04-01-fundamental-properties)）は描かない。

有限半順序集合では、任意の $x < y$ に対して $x$ から $y$ へ上向きにたどる有限の被覆鎖が存在するため、ハッセ図の「下から上へ線分を0回以上たどって到達できるか」によって元の[半順序](@def-04-04-partial-order) $\le$ が完全に復元される（なお、実数 $\mathbb{R}$ や有理数 $\mathbb{Q}$ のような稠密な無限順序集合では、どの2元の間にも別の元が存在して被覆関係が空になるため、ハッセ図は原則として有限または離散的な半順序集合の理解補助として用いる）。
:::

代表的な半順序集合のハッセ図（[べき集合](@def-02-03-power-set)・整除関係・[鎖](@def-04-04-total-order-and-chain)の例）と、[直積順序](@prp-04-04-induced-dual-product-orders)・[辞書式順序](@prp-04-04-induced-dual-product-orders)の違いを @fig-04-04-hasse-and-orders に示す。

![代表的な半順序集合のハッセ図と鎖、および直積順序と辞書式順序の比較](../../assets/figures/fig-04-04-hasse-and-orders.svg){#fig-04-04-hasse-and-orders}

<!-- FIGURE_SPEC
id: fig-04-04-hasse-and-orders
output: assets/figures/fig-04-04-hasse-and-orders.svg
type: svg
size: 960x480
description: |
  3パネル横並び構成で、半順序集合のハッセ図・鎖、および直積上の2つの順序の違いを視覚化する。
  左パネル「(a) べき集合 (P({1, 2, 3}), ⊆) のハッセ図と鎖」:
    下から上へ4段の立方体状ハッセ図:
      最下段: ∅
      2段目: {1}, {2}, {3}
      3段目: {1, 2}, {1, 3}, {2, 3}
      最上段: {1, 2, 3}
    通常の被覆辺は濃い灰色の線分。1本の鎖 C = {∅, {1}, {1, 2}, {1, 2, 3}} の頂点と辺を青い太線＋青枠で強調し、「鎖 C（全順序な部分集合）」と注記。
    また {1} と {2} の間に「比較不能（{1} ⊈ {2} かつ {2} ⊈ {1}）」と小さく注記。
  中央パネル「(b) 整除関係 (D_{12}, |) のハッセ図」:
    D_{12} = {1, 2, 3, 4, 6, 12} を格子状に配置（2のべきを右斜め上、3のべきを左斜め上へ）:
      最下段: 1
      2段目: 2（右）, 3（左）
      3段目: 4（右）, 6（中央）
      最上段: 12
    被覆辺: 1-2, 1-3, 2-4, 2-6, 3-6, 4-12, 6-12。
    「2 | 12 は 2 → 6 → 12（または 2 → 4 → 12）の上向き経路で復元」と注記。
  右パネル「(c) 直積順序 vs 辞書式順序（{1, 2} × {1, 2}）」:
    上下2段に比較表示:
      上段「直積順序 ≤_{prod}（半順序・非全順序）」: ひし形ハッセ図で最下 (1, 1)、中段左 (1, 2)・中段右 (2, 1)（比較不能と赤点線で示す）、最上 (2, 2)。
      下段「辞書式順序 ≤_{lex}（全順序）」: 縦一列の鎖ハッセ図で下から上へ (1, 1) - (1, 2) - (2, 1) - (2, 2) を緑太線で結ぶ。
labels:
  - "(a) (P({1, 2, 3}), ⊆) と鎖"
  - "(b) 整除順序 (D_12, |)"
  - "(c) 直積順序 vs 辞書式順序"
  - "鎖 C"
  - "比較不能"
  - "直積順序 ≤_prod"
  - "辞書式順序 ≤_lex"
style_notes: "白背景、クリーンな学術図表スタイル。ハッセ図のノードは角丸ボックスまたは円で揃えてラベルが重ならないよう十分な間隔をとる。鎖は青系、全順序は緑系、比較不能の注記は赤系で統一する。"
-->

---

### 最大元・最小元と極大元・極小元

実数の[全順序](@def-04-04-total-order-and-chain)では「いちばん大きい元」という概念は1つしかない。しかし一般の半順序集合には[比較不能](@def-04-04-total-order-and-chain)な元が存在するため、「すべての元以上である（最大元）」と「それより真に大きい元が存在しない（極大元）」という**本質的に異なる2つの概念**が分岐する。

::: {#def-04-04-max-min-maximal-minimal}
## 最大元・最小元・極大元・極小元
[半順序集合](@def-04-04-partial-order) $(X, \le)$ とその[部分集合](@def-02-01-subset) $A \subseteq X$ に対し、元 $a \in A$ がそれぞれ以下の条件を満たすとき、対応する名称で呼ぶ。

1. **最大元（greatest element / maximum）:** $A$ のすべての元が $a$ 以下であること。
   $$a \in A \;\land\; \forall x \in A,\; x \le a$$ {#eq-04-04-maximum}
2. **最小元（least element / minimum）:** $A$ のすべての元が $a$ 以上であること。
   $$a \in A \;\land\; \forall x \in A,\; a \le x$$ {#eq-04-04-minimum}
3. **極大元（maximal element）:** $A$ の中に $a$ より真に大きい元が存在しないこと。
   $$a \in A \;\land\; \forall x \in A,\; (a \le x \Rightarrow x = a)$$ {#eq-04-04-maximal}
4. **極小元（minimal element）:** $A$ の中に $a$ より真に小さい元が存在しないこと。
   $$a \in A \;\land\; \forall x \in A,\; (x \le a \Rightarrow x = a)$$ {#eq-04-04-minimal}

$A = X$ のときは、これらをそれぞれ半順序集合 $(X, \le)$ の最大元・最小元・極大元・極小元という。なお、定義に現れる元はすべて $A$ に属する元どうしの比較のみであるため、$A$ における最大元・最小元・極大元・極小元は、[部分順序集合](@def-04-04-total-order-and-chain) $(A, \le\vert_A)$ 自身の最大元・最小元・極大元・極小元と完全に一致する。
:::

[極大元](@def-04-04-max-min-maximal-minimal)と[極小元](@def-04-04-max-min-maximal-minimal)の条件 @eq-04-04-maximal・@eq-04-04-minimal は、狭義順序 $a < x \Leftrightarrow (a \le x \land x \neq a)$、[含意の書き換え](@thm-01-02-implication-laws)、および[量化子の否定法則](@thm-01-03-quantifier-negation)を用いると、直感的な言い換えと厳密に同値であることが確かめられる：
$$\begin{aligned}
\forall x \in A,\; (a \le x \Rightarrow x = a)
&\;\Longleftrightarrow\; \forall x \in A,\; \neg(a \le x \land x \neq a) \\
&\;\Longleftrightarrow\; \neg\bigl(\exists x \in A,\; a < x\bigr)
\end{aligned}$$
同様に、[極小元](@def-04-04-max-min-maximal-minimal)の条件は $\neg\bigl(\exists x \in A,\; x < a\bigr)$ と同値である。また、定義の最初の条件「$a \in A$」により、**[空集合](@def-02-01-empty-set) $A = \emptyset$ には[最大元](@def-04-04-max-min-maximal-minimal)・[最小元](@def-04-04-max-min-maximal-minimal)・[極大元](@def-04-04-max-min-maximal-minimal)・[極小元](@def-04-04-max-min-maximal-minimal)のいずれも存在しない**点に注意しよう。

[最大元](@def-04-04-max-min-maximal-minimal)・[最小元](@def-04-04-max-min-maximal-minimal)・[極大元](@def-04-04-max-min-maximal-minimal)・[極小元](@def-04-04-max-min-maximal-minimal)の間に成り立つ基本構造を、次の定理にまとめて証明する。

::: {#thm-04-04-max-and-maximal-properties}
## 最大元・最小元・極大元・極小元の基本性質
[半順序集合](@def-04-04-partial-order) $(X, \le)$ とその[部分集合](@def-02-01-subset) $A \subseteq X$ に対し、以下が成り立つ。

1. **双対原理（[逆順序](@prp-04-04-induced-dual-product-orders)による入れ替え）:** 元 $a \in A$ が $(X, \le)$ における $A$ の[最小元](@def-04-04-max-min-maximal-minimal)（あるいは[極小元](@def-04-04-max-min-maximal-minimal)）であるための[必要十分条件](@def-01-02-necessary-sufficient)は、$a$ が[逆順序集合](@prp-04-04-induced-dual-product-orders) $(X, \ge)$ における $A$ のそれぞれ[最大元](@def-04-04-max-min-maximal-minimal)（あるいは[極大元](@def-04-04-max-min-maximal-minimal)）であることである。
2. **[最大元](@def-04-04-max-min-maximal-minimal)・[最小元](@def-04-04-max-min-maximal-minimal)の一意性:** $A$ の[最大元](@def-04-04-max-min-maximal-minimal)が存在するならば、それは**ただ一つ**である（この唯一の[最大元](@def-04-04-max-min-maximal-minimal)を $\max A$ と表記する）。同様に、$A$ の[最小元](@def-04-04-max-min-maximal-minimal)が存在するならば、それは**ただ一つ**である（この唯一の[最小元](@def-04-04-max-min-maximal-minimal)を $\min A$ と表記する）。
3. **[最大元](@def-04-04-max-min-maximal-minimal)と[極大元](@def-04-04-max-min-maximal-minimal)の関係:** $a \in A$ が $A$ の[最大元](@def-04-04-max-min-maximal-minimal)ならば、$a$ は $A$ の[極大元](@def-04-04-max-min-maximal-minimal)であり、しかも $A$ の[極大元](@def-04-04-max-min-maximal-minimal)は $a$ の**ただ一つ**に限られる。同様に、$a \in A$ が $A$ の[最小元](@def-04-04-max-min-maximal-minimal)ならば、$a$ は $A$ の唯一の[極小元](@def-04-04-max-min-maximal-minimal)である。
4. **[全順序](@def-04-04-total-order-and-chain)における一致:** $A$ が $(X, \le)$ の[鎖](@def-04-04-total-order-and-chain)である（すなわち $(A, \le\vert_A)$ が[全順序集合](@def-04-04-total-order-and-chain)である。特に $(X, \le)$ 自体が全順序集合であれば、任意の[部分集合](@def-02-01-subset) $A \subseteq X$ がこの条件を満たす）ならば、任意の $a \in A$ に対し、
   $$a \text{ が } A \text{ の最大元} \;\Longleftrightarrow\; a \text{ が } A \text{ の極大元}, \qquad a \text{ が } A \text{ の最小元} \;\Longleftrightarrow\; a \text{ が } A \text{ の極小元}$$
   が成り立つ。
5. **空でない有限[部分集合](@def-02-01-subset)での存在:** $n \in \mathbb{N}$ 個の元で表される空でない有限[部分集合](@def-02-01-subset) $A = \{a_1, \dots, a_n\} \subseteq X$ は、必ず**[極大元](@def-04-04-max-min-maximal-minimal)を少なくとも1つ**、および**[極小元](@def-04-04-max-min-maximal-minimal)を少なくとも1つ**もつ。さらに $(A, \le\vert_A)$ が全順序集合ならば、$A$ は**[最大元](@def-04-04-max-min-maximal-minimal) $\max A$ と[最小元](@def-04-04-max-min-maximal-minimal) $\min A$ をただ一つずつもつ**。
:::

::: {.proof}
**(1)** [逆順序](@prp-04-04-induced-dual-product-orders)の定義 $x \ge y \Leftrightarrow y \le x$ を @eq-04-04-maximum〜@eq-04-04-minimal にそのまま代入すると、
$$a \in A \land \forall x \in A,\; a \le x \;\Longleftrightarrow\; a \in A \land \forall x \in A,\; x \ge a,$$
$$a \in A \land \forall x \in A,\; (x \le a \Rightarrow x = a) \;\Longleftrightarrow\; a \in A \land \forall x \in A,\; (a \ge x \Rightarrow x = a)$$
となるから、[最小元](@def-04-04-max-min-maximal-minimal)・[極小元](@def-04-04-max-min-maximal-minimal)と[逆順序](@prp-04-04-induced-dual-product-orders)での[最大元](@def-04-04-max-min-maximal-minimal)・[極大元](@def-04-04-max-min-maximal-minimal)の一致は定義そのものである。これにより、以下の (2)〜(5) において、[最小元](@def-04-04-max-min-maximal-minimal)・[極小元](@def-04-04-max-min-maximal-minimal)に関する後半の主張は、前半の[最大元](@def-04-04-max-min-maximal-minimal)・[極大元](@def-04-04-max-min-maximal-minimal)の主張を逆順序集合 $(X, \ge)$ に適用するだけで直ちに従う（**双対原理**）。

**(2)** $a_1, a_2 \in A$ がともに $A$ の[最大元](@def-04-04-max-min-maximal-minimal)であると仮定する。$a_2$ が[最大元](@def-04-04-max-min-maximal-minimal)かつ $a_1 \in A$ であることから $a_1 \le a_2$ が成り立ち、逆に $a_1$ が[最大元](@def-04-04-max-min-maximal-minimal)かつ $a_2 \in A$ であることから $a_2 \le a_1$ も成り立つ。よって $\le$ の[反対称律](@def-04-01-fundamental-properties)により $a_1 = a_2$ を得る。[最小元](@def-04-04-max-min-maximal-minimal)の一意性も (1) の双対原理より従う。

**(3)** $a \in A$ が $A$ の[最大元](@def-04-04-max-min-maximal-minimal)であると仮定する。

* **$a$ が[極大元](@def-04-04-max-min-maximal-minimal)であること:** 任意の $x \in A$ に対し $a \le x$ と仮定する。一方 $a$ は $A$ の[最大元](@def-04-04-max-min-maximal-minimal)であるから $x \le a$ も成り立つ。よって[反対称律](@def-04-01-fundamental-properties)より $x = a$ である。したがって $a$ は $A$ の[極大元](@def-04-04-max-min-maximal-minimal)である。
* **[極大元](@def-04-04-max-min-maximal-minimal)の一意性:** $b \in A$ が $A$ の任意の[極大元](@def-04-04-max-min-maximal-minimal)であると仮定する。$a$ は $A$ の[最大元](@def-04-04-max-min-maximal-minimal)かつ $b \in A$ であるから $b \le a$ が成り立つ。すると $b$ の極大性（@eq-04-04-maximal）を $x = a \in A$ に適用して $a = b$ を得る。よって $A$ の[極大元](@def-04-04-max-min-maximal-minimal)は $a$ のただ一つである。

[最小元](@def-04-04-max-min-maximal-minimal)と[極小元](@def-04-04-max-min-maximal-minimal)の主張も (1) の双対原理より従う。

**(4)** $A$ が[鎖](@def-04-04-total-order-and-chain)であると仮定し、任意の $a \in A$ をとる。「[最大元](@def-04-04-max-min-maximal-minimal) $\Rightarrow$ [極大元](@def-04-04-max-min-maximal-minimal)」は (3) で（[鎖](@def-04-04-total-order-and-chain)の仮定なしで）既に示した。逆向き「[極大元](@def-04-04-max-min-maximal-minimal) $\Rightarrow$ [最大元](@def-04-04-max-min-maximal-minimal)」を示すため、$a \in A$ が $A$ の[極大元](@def-04-04-max-min-maximal-minimal)であると仮定する。任意の $x \in A$ をとると、$A$ は[鎖](@def-04-04-total-order-and-chain)であるから @eq-04-04-chain より $x \le a \lor a \le x$ が成り立つ。[場合分けの推論規則](@thm-01-04-inference-laws)を用いる。

* $x \le a$ のとき：求める不等式 $x \le a$ がそのまま成り立つ。
* $a \le x$ のとき：$a$ の極大性（@eq-04-04-maximal）より $x = a$ を得、[反射律](@def-04-01-fundamental-properties)より $x \le a$ が成り立つ。

いずれの場合も $x \le a$ であるから、$a$ は $A$ の[最大元](@def-04-04-max-min-maximal-minimal)である。[最小元](@def-04-04-max-min-maximal-minimal)と[極小元](@def-04-04-max-min-maximal-minimal)の一致も、$(A, \ge\vert_A)$ が再び[全順序集合](@prp-04-04-induced-dual-product-orders)であることから (1) の双対原理より従う。

**(5)** 自然数 $n \in \mathbb{N}$ に関する[述語](@def-01-03-predicate) $P(n)$ を「任意の $a_1, \dots, a_n \in X$ に対し、[部分集合](@def-02-01-subset) $A = \{a_1, \dots, a_n\}$ は少なくとも1つの[極大元](@def-04-04-max-min-maximal-minimal)をもつ」とおき、[数学的帰納法](@prp-01-04-mathematical-induction)で証明する（なお $a_1, \dots, a_n$ に重複があってもそのまま成り立つ）。

* **基底段階（$n = 1$）:** $A = \{a_1\}$ のとき、任意の $x \in A$ は $x = a_1$ であるから $a_1 \le x \Rightarrow x = a_1$ が成り立つ。よって $a_1$ は $A$ の[極大元](@def-04-04-max-min-maximal-minimal)である。
* **帰納段階:** $k \in \mathbb{N}$ を任意に固定し、$P(k)$ が成り立つと仮定する。任意の $a_1, \dots, a_k, a_{k+1} \in X$ に対し、$A' = \{a_1, \dots, a_k\}$ および $A = \{a_1, \dots, a_k, a_{k+1}\} = A' \cup \{a_{k+1}\}$ とおく。帰納法の仮定より、$A'$ は少なくとも1つの[極大元](@def-04-04-max-min-maximal-minimal) $m' \in A'$ をもつ。ここで[排中律](@thm-01-02-basic-laws)により、$m' \le a_{k+1}$ か $m' \not\le a_{k+1}$ かで場合分けする。
  * **場合1（$m' \le a_{k+1}$ のとき）:** $a_{k+1}$ が $A$ の[極大元](@def-04-04-max-min-maximal-minimal)であることを示す。任意の $x \in A$ に対し $a_{k+1} \le x$ と仮定する。$x \in A = A' \cup \{a_{k+1}\}$ より $x = a_{k+1}$ または $x \in A'$ である。$x = a_{k+1}$ なら主張は成り立つ。$x \in A'$ のときは、$m' \le a_{k+1}$ かつ $a_{k+1} \le x$ より[推移律](@def-04-01-fundamental-properties)から $m' \le x$ を得、$m'$ の $A'$ における極大性により $x = m'$ である。すると $m' \le a_{k+1}$ かつ $a_{k+1} \le x = m'$ となるから、[反対称律](@def-04-01-fundamental-properties)により $a_{k+1} = m' = x$ を得る。よっていずれにせよ $x = a_{k+1}$ であり、$a_{k+1}$ は $A$ の[極大元](@def-04-04-max-min-maximal-minimal)である。
  * **場合2（$m' \not\le a_{k+1}$ のとき）:** $m'$ 自身が $A$ の[極大元](@def-04-04-max-min-maximal-minimal)であることを示す。任意の $x \in A$ に対し $m' \le x$ と仮定する。仮定 $m' \not\le a_{k+1}$ より $x \neq a_{k+1}$ であるから、$x \in A'$ でなければならない。したがって $m'$ の $A'$ における極大性より $x = m'$ を得る。よって $m'$ は $A$ の[極大元](@def-04-04-max-min-maximal-minimal)である。

以上より[数学的帰納法](@prp-01-04-mathematical-induction)によってすべての $n \in \mathbb{N}$ で $P(n)$ が成り立ち、[極大元](@def-04-04-max-min-maximal-minimal)の存在が示された。[極小元](@def-04-04-max-min-maximal-minimal)の存在は (1) の双対原理より直ちに従う。さらに $(A, \le\vert_A)$ が全順序集合ならば、(4) により存在する[極大元](@def-04-04-max-min-maximal-minimal)・[極小元](@def-04-04-max-min-maximal-minimal)はそれぞれ[最大元](@def-04-04-max-min-maximal-minimal)・[最小元](@def-04-04-max-min-maximal-minimal)となり、(2) よりただ一つに定まる。
:::

::: {.callout-note}
## よくある誤解：「極大元がただ一つなら最大元になるか？」
[最大元・最小元・極大元・極小元の基本性質](@thm-04-04-max-and-maximal-properties) (3) で「[最大元](@def-04-04-max-min-maximal-minimal)が存在すれば、それは唯一の[極大元](@def-04-04-max-min-maximal-minimal)である」ことを証明した。では逆向きに、**「$A$ の[極大元](@def-04-04-max-min-maximal-minimal)がただ一つだけ存在するとき、それは必ず $A$ の[最大元](@def-04-04-max-min-maximal-minimal)になるか？」**

答えは、**$A$ が有限集合なら真だが、一般の無限半順序集合では偽**である。

* **有限集合の場合（真）:** 空でない有限半順序集合では、[極大元](@def-04-04-max-min-maximal-minimal)がただ一つ $m$ だけならば $m$ は必ず[最大元](@def-04-04-max-min-maximal-minimal)になる（証明は演習問題 2 の (1)）。
* **無限集合の場合（偽）:** たとえば、整数全体 $\mathbb{Z}$ に通常の大小関係を入れ、そこに $\mathbb{Z}$ のどの元とも[比較不能](@def-04-04-total-order-and-chain)な新しい孤立元 $*$ を1つだけ加えた半順序集合 $X = \mathbb{Z} \cup \{*\}$ を考える（本節後半の具体例および @fig-04-04-extremal-and-bounds）。$\mathbb{Z}$ の各元 $n$ には $n < n + 1$ があるため[極大元](@def-04-04-max-min-maximal-minimal)は1つもなく、$*$ だけが**唯一の[極大元](@def-04-04-max-min-maximal-minimal)**となる。しかし $0 \not\le *$ なので、$*$ は[最大元](@def-04-04-max-min-maximal-minimal)ではない。

「[極大元](@def-04-04-max-min-maximal-minimal)が唯一 $\Rightarrow$ [最大元](@def-04-04-max-min-maximal-minimal)」を無根拠に用いてしまうのは順序集合論で最も多い誤りの1つであるため、必ず「有限性」または「全順序性」の有無を確認する習慣をつけよう。
:::

---

### 上界・下界と上限・下限

前項の[最大元・最小元](@def-04-04-max-min-maximal-minimal)は、注目している[部分集合](@def-02-01-subset) $A$ の**内部**（$a \in A$）から探す概念であった。これに対し、実数の開区間 $A = (0, 1) \subsetneq \mathbb{R}$ のように[最大元](@def-04-04-max-min-maximal-minimal)をもたない集合であっても、「外側の集合 $X$ の元で $A$ 全体を上から抑え込む元（上界）」や、その中で最も小さい「境目の元（上限）」を考えることができる。

::: {#def-04-04-bounds-and-sup-inf}
## 上界・下界・有界性と上限・下限
[半順序集合](@def-04-04-partial-order) $(X, \le)$ とその[部分集合](@def-02-01-subset) $A \subseteq X$ に対し、以下を定める。

1. **上界（upper bound）と上に有界:** 元 $u \in X$ が
   $$\forall a \in A,\; a \le u$$ {#eq-04-04-upper-bound}
   を満たすとき、$u$ を $A$ の（$X$ における）**上界**という。$A$ の上界全体の集合を
   $$\operatorname{UB}_X(A) = \bigl\{u \in X \;\big|\; \forall a \in A,\; a \le u\bigr\}$$ {#eq-04-04-ub-set}
   と書く（文脈から台集合 $X$ が明らかなときは $\operatorname{UB}(A)$ と略記する）。$\operatorname{UB}_X(A) \neq \emptyset$（すなわち $A$ の上界が少なくとも1つ存在する）とき、$A$ は**上に有界**（bounded above）であるという。
2. **下界（lower bound）と下に有界:** 元 $\ell \in X$ が
   $$\forall a \in A,\; \ell \le a$$ {#eq-04-04-lower-bound}
   を満たすとき、$\ell$ を $A$ の（$X$ における）**下界**という。$A$ の下界全体の集合を
   $$\operatorname{LB}_X(A) = \bigl\{\ell \in X \;\big|\; \forall a \in A,\; \ell \le a\bigr\}$$ {#eq-04-04-lb-set}
   と書く（略記 $\operatorname{LB}(A)$）。$\operatorname{LB}_X(A) \neq \emptyset$ のとき、$A$ は**下に有界**（bounded below）であるという。$A$ が上に有界かつ下に有界であるとき、$A$ は**有界**（bounded）であるという。
3. **上限（最小上界、supremum / least upper bound）:** 上界全体の集合 $\operatorname{UB}_X(A)$ に[最小元](@def-04-04-max-min-maximal-minimal)が存在するとき、その[最小元](@def-04-04-max-min-maximal-minimal)を $A$ の（$X$ における）**上限**（または**最小上界**）といい、$\sup_X A$（あるいは単に $\sup A$）と書く。すなわち $s \in X$ が $s = \sup A$ であるとは、次の2条件をともに満たすことである。
   * **(i) 上界性:** $\forall a \in A,\; a \le s$（すなわち $s \in \operatorname{UB}_X(A)$）
   * **(ii) 上界の中の最小性:** $\forall u \in X,\; \bigl((\forall a \in A,\; a \le u) \Rightarrow s \le u\bigr)$（すなわち $\forall u \in \operatorname{UB}_X(A),\; s \le u$）
4. **下限（最大下界、infimum / greatest lower bound）:** 下界全体の集合 $\operatorname{LB}_X(A)$ に[最大元](@def-04-04-max-min-maximal-minimal)が存在するとき、その[最大元](@def-04-04-max-min-maximal-minimal)を $A$ の（$X$ における）**下限**（または**最大下界**）といい、$\inf_X A$（あるいは単に $\inf A$）と書く。すなわち $t \in X$ が $t = \inf A$ であるとは、次の2条件をともに満たすことである。
   * **(i) 下界性:** $\forall a \in A,\; t \le a$（すなわち $t \in \operatorname{LB}_X(A)$）
   * **(ii) 下界の中の最大性:** $\forall \ell \in X,\; \bigl((\forall a \in A,\; \ell \le a) \Rightarrow \ell \le t\bigr)$（すなわち $\forall \ell \in \operatorname{LB}_X(A),\; \ell \le t$）
:::

::: {.callout-note}
## 上界・上限は「外側の台集合 $X$」に依存する
[最大元・最小元](@def-04-04-max-min-maximal-minimal)が[部分集合](@def-02-01-subset) $A$ 自身の中だけで決まるのに対し、[上界・下界・上限・下限](@def-04-04-bounds-and-sup-inf)は**どの台集合 $X$ の中で考えているか**に本質的に依存する。たとえば $A = \{q \in \mathbb{Q} \mid q > 0 \land q^2 < 2\}$ は、$X = \mathbb{Q}$ の中では[上限](@def-04-04-bounds-and-sup-inf)をもたないが、$X = \mathbb{R}$ の中では $\sup_{\mathbb{R}} A = \sqrt{2}$ をもつ（本節後半の具体例を参照）。このように外側の台集合を区別する必要がある場面では $\sup_X A, \inf_X A$ のように添字を明示する。
:::

[上限](@def-04-04-bounds-and-sup-inf)・[下限](@def-04-04-bounds-and-sup-inf)の基本性質、[空集合](@def-02-01-empty-set) $\emptyset$ での境界挙動、そして 2.4 節の[一般の和集合・共通部分](@def-02-04-general-union-intersection)との美しい対応を、次の命題で確立しよう。

::: {#prp-04-04-sup-inf-properties}
## 上限・下限の基本性質とべき集合における特徴づけ
[半順序集合](@def-04-04-partial-order) $(X, \le)$ と[部分集合](@def-02-01-subset) $A, B \subseteq X$ に対し、以下が成り立つ。

1. **一意性と双対性:** [上限](@def-04-04-bounds-and-sup-inf) $\sup A$ および[下限](@def-04-04-bounds-and-sup-inf) $\inf A$ はそれぞれ存在するならば**ただ一つ**である。また、$(X, \le)$ における $A$ の[下界](@def-04-04-bounds-and-sup-inf)・[下限](@def-04-04-bounds-and-sup-inf)は、[逆順序集合](@prp-04-04-induced-dual-product-orders) $(X, \ge)$ における $A$ の[上界](@def-04-04-bounds-and-sup-inf)・[上限](@def-04-04-bounds-and-sup-inf)に厳密に一致する。
2. **[最大元](@def-04-04-max-min-maximal-minimal)・[最小元](@def-04-04-max-min-maximal-minimal)との関係:**
   * $A$ が[最大元](@def-04-04-max-min-maximal-minimal) $m = \max A$ をもつならば、$A$ は[上限](@def-04-04-bounds-and-sup-inf)をもち $\sup A = \max A$ である。
   * 逆に $A$ が[上限](@def-04-04-bounds-and-sup-inf) $s = \sup A$ をもつとき、「$s \in A \Leftrightarrow A$ は[最大元](@def-04-04-max-min-maximal-minimal)をもち $\max A = s$」が成り立つ。
   * 双対に、$A$ が[最小元](@def-04-04-max-min-maximal-minimal) $\min A$ をもてば $\inf A = \min A$ であり、$\inf A$ が存在するとき「$\inf A \in A \Leftrightarrow \min A$ が存在して $\min A = \inf A$」である。
3. **単調性:** $A \subseteq B$ であるとする。
   * $\operatorname{UB}_X(B) \subseteq \operatorname{UB}_X(A)$ および $\operatorname{LB}_X(B) \subseteq \operatorname{LB}_X(A)$ が成り立つ。
   * $\sup A$ と $\sup B$ がともに存在するならば、$\sup A \le \sup B$ である。
   * $\inf A$ と $\inf B$ がともに存在するならば、$\inf B \le \inf A$ である（向きが逆転する）。
4. **[空集合](@def-02-01-empty-set) $\emptyset$ に対する境界挙動:**
   $$\operatorname{UB}_X(\emptyset) = X, \qquad \operatorname{LB}_X(\emptyset) = X$$
   が成り立つ。したがって、
   * $\sup \emptyset$ が存在する $\;\Longleftrightarrow\; X$ が[最小元](@def-04-04-max-min-maximal-minimal) $\min X$ をもつ（このとき $\sup \emptyset = \min X$）。
   * $\inf \emptyset$ が存在する $\;\Longleftrightarrow\; X$ が[最大元](@def-04-04-max-min-maximal-minimal) $\max X$ をもつ（このとき $\inf \emptyset = \max X$）。
5. **[べき集合](@def-02-03-power-set) $(\mathcal{P}(U), \subseteq)$ における[上限](@def-04-04-bounds-and-sup-inf)と[下限](@def-04-04-bounds-and-sup-inf)（2.4 節の回収）:** 任意の集合 $U$ に対し、半順序集合 $(\mathcal{P}(U), \subseteq)$ の任意の[部分集合](@def-02-01-subset)（[集合族](@def-02-04-set-family)）$\mathcal{F} \subseteq \mathcal{P}(U)$ はつねに[上限](@def-04-04-bounds-and-sup-inf)と[下限](@def-04-04-bounds-and-sup-inf)をもち、次が成り立つ（ただし $\mathcal{F} = \emptyset$ の[共通部分](@def-02-02-union-intersection)は[空な添字集合の共通部分](@prp-02-04-empty-index)として全体集合 $U$ を固定した値 $U$ とする）。
   $$\sup_{\mathcal{P}(U)} \mathcal{F} = \bigcup \mathcal{F}, \qquad \inf_{\mathcal{P}(U)} \mathcal{F} = \bigcap_{A \in \mathcal{F}} A$$ {#eq-04-04-powerset-sup-inf}
:::

::: {.proof}
**(1)** $\sup A = \min\bigl(\operatorname{UB}_X(A)\bigr)$ および $\inf A = \max\bigl(\operatorname{LB}_X(A)\bigr)$ であるから、一意性は[最大元・最小元の一意性](@thm-04-04-max-and-maximal-properties)より直ちに従う。双対性も、任意の $x \in X$ に対し $(\forall a \in A,\; x \le a) \Leftrightarrow (\forall a \in A,\; a \ge x)$ より $\operatorname{LB}_{(X, \le)}(A) = \operatorname{UB}_{(X, \ge)}(A)$ であり、さらに[双対原理](@thm-04-04-max-and-maximal-properties)より $(X, \le)$ での[最大元](@def-04-04-max-min-maximal-minimal)が $(X, \ge)$ での[最小元](@def-04-04-max-min-maximal-minimal)に一致することから従う。

**(2)** [最大元](@def-04-04-max-min-maximal-minimal)と[上限](@def-04-04-bounds-and-sup-inf)の主張を示す（[最小元](@def-04-04-max-min-maximal-minimal)と[下限](@def-04-04-bounds-and-sup-inf)は (1) の双対性より従う）。

* **前半:** $m = \max A$ と仮定する。$m \in A$ かつ $\forall a \in A,\; a \le m$ より、まず $m \in \operatorname{UB}_X(A)$ である。さらに任意の $u \in \operatorname{UB}_X(A)$ をとると、$m \in A$ に対して上界条件 @eq-04-04-upper-bound を適用すれば $m \le u$ を得る。よって $m = \min(\operatorname{UB}_X(A)) = \sup A$ である。
* **後半:** $s = \sup A$ が存在すると仮定する。（$\Rightarrow$）$s \in A$ ならば、$s \in \operatorname{UB}_X(A)$ より $\forall a \in A,\; a \le s$ であるため、定義 @eq-04-04-maximum より $s = \max A$ である。（$\Leftarrow$）$A$ が[最大元](@def-04-04-max-min-maximal-minimal) $\max A$ をもち $\max A = s$ ならば、[最大元](@def-04-04-max-min-maximal-minimal)の定義より $s = \max A \in A$ である。

**(3)** $A \subseteq B$ と仮定する。任意の $u \in \operatorname{UB}_X(B)$ をとると、任意の $a \in A$ は $A \subseteq B$ より $a \in B$ となるから $a \le u$ を満たす。よって $u \in \operatorname{UB}_X(A)$ であり、$\operatorname{UB}_X(B) \subseteq \operatorname{UB}_X(A)$ を得る。ここで $\sup A, \sup B$ がともに存在すれば、$\sup B \in \operatorname{UB}_X(B) \subseteq \operatorname{UB}_X(A)$ であるから、[上限の定義](@def-04-04-bounds-and-sup-inf) (3)-(ii) により $\sup A \le \sup B$ を得る。[下界](@def-04-04-bounds-and-sup-inf)と[下限](@def-04-04-bounds-and-sup-inf)の主張は (1) の双対性より従う（[逆順序](@prp-04-04-induced-dual-product-orders) $(X, \ge)$ での[上限](@def-04-04-bounds-and-sup-inf)の単調性より $\inf A \ge \inf B$、すなわち元の順序で $\inf B \le \inf A$）。

**(4)** 任意の $x \in X$ に対し、[空集合](@def-02-01-empty-set) $\emptyset$ 上の全称命題 $\forall a \in \emptyset,\; a \le x$ および $\forall a \in \emptyset,\; x \le a$ はともに[空虚な真](@prp-02-01-vacuous-quantifiers)として成り立つ。よって $\operatorname{UB}_X(\emptyset) = X$ かつ $\operatorname{LB}_X(\emptyset) = X$ である。したがって、[上限](@def-04-04-bounds-and-sup-inf)の定義より $\sup \emptyset = \min(\operatorname{UB}_X(\emptyset)) = \min X$（存在も一致）、[下限](@def-04-04-bounds-and-sup-inf)の定義より $\inf \emptyset = \max(\operatorname{LB}_X(\emptyset)) = \max X$（存在も一致）である。

**(5)** [集合族](@def-02-04-set-family) $\mathcal{F} \subseteq \mathcal{P}(U)$ を考える（$\mathcal{F}$ 自身を添字集合とする[添字付き集合族](@def-02-04-set-family) $(A)_{A \in \mathcal{F}}$ とみなす）。

* **[上限](@def-04-04-bounds-and-sup-inf) $\sup_{\mathcal{P}(U)} \mathcal{F} = \bigcup \mathcal{F}$:** まず任意の $A \in \mathcal{F}$ は $A \subseteq U$ を満たすから、[一般の和集合の最小上界性](@eq-02-04-union-bound)（[一般の和集合・共通部分の基本性質](@prp-02-04-basic-properties) (2)）より $\bigcup \mathcal{F} \subseteq U$、すなわち $\bigcup \mathcal{F} \in \mathcal{P}(U)$ である。さらに任意の $B \in \mathcal{P}(U)$ に対し、再び[一般の和集合の最小上界性](@eq-02-04-union-bound)より
  $$B \in \operatorname{UB}_{\mathcal{P}(U)}(\mathcal{F}) \;\Longleftrightarrow\; \bigl(\forall A \in \mathcal{F},\; A \subseteq B\bigr) \;\Longleftrightarrow\; \bigcup \mathcal{F} \subseteq B$$
  が成り立つ。特に $B = \bigcup \mathcal{F}$ で $\bigcup \mathcal{F} \in \operatorname{UB}_{\mathcal{P}(U)}(\mathcal{F})$ であり、かつ任意の[上界](@def-04-04-bounds-and-sup-inf) $B$ に対し $\bigcup \mathcal{F} \subseteq B$ となるから、$\sup_{\mathcal{P}(U)} \mathcal{F} = \bigcup \mathcal{F}$ である（$\mathcal{F} = \emptyset$ のときも $\bigcup \emptyset = \emptyset = \min \mathcal{P}(U)$ となり (4) と整合する）。
* **[下限](@def-04-04-bounds-and-sup-inf) $\inf_{\mathcal{P}(U)} \mathcal{F} = \bigcap_{A \in \mathcal{F}} A$:** 全体集合 $U$ を固定した[共通部分](@def-02-02-union-intersection) $I = \bigcap_{A \in \mathcal{F}} A$（$\mathcal{F} = \emptyset$ では $I = U$）はつねに $I \subseteq U$ すなわち $I \in \mathcal{P}(U)$ を満たす。さらに任意の $B \in \mathcal{P}(U)$ に対し、[一般の共通部分の最大下界性](@eq-02-04-intersection-bound)（[一般の和集合・共通部分の基本性質](@prp-02-04-basic-properties) (3)）より
  $$B \in \operatorname{LB}_{\mathcal{P}(U)}(\mathcal{F}) \;\Longleftrightarrow\; \bigl(\forall A \in \mathcal{F},\; B \subseteq A\bigr) \;\Longleftrightarrow\; B \subseteq I$$
  が成り立つ（全体集合 $U$ 固定ゆえ $\mathcal{F} = \emptyset$ でも成立）。特に $B = I$ で $I \in \operatorname{LB}_{\mathcal{P}(U)}(\mathcal{F})$ であり、かつ任意の[下界](@def-04-04-bounds-and-sup-inf) $B$ に対し $B \subseteq I$ となるから、$\inf_{\mathcal{P}(U)} \mathcal{F} = I$ である（$\mathcal{F} = \emptyset$ では $I = U = \max \mathcal{P}(U)$ となり (4) と整合する）。
:::

[最大元](@def-04-04-max-min-maximal-minimal)・[極大元](@def-04-04-max-min-maximal-minimal)・唯一の[極大元](@def-04-04-max-min-maximal-minimal)の違い、および[上界](@def-04-04-bounds-and-sup-inf)・[上限](@def-04-04-bounds-and-sup-inf)・[最大元](@def-04-04-max-min-maximal-minimal)の違いをハッセ図と数直線で対比したものを @fig-04-04-extremal-and-bounds に示す。

![最大元と極大元の違い（無限反例を含む）および上界・上限・最大元の視覚的比較](../../assets/figures/fig-04-04-extremal-and-bounds.svg){#fig-04-04-extremal-and-bounds}

<!-- FIGURE_SPEC
id: fig-04-04-extremal-and-bounds
output: assets/figures/fig-04-04-extremal-and-bounds.svg
type: svg
size: 960x480
description: |
  3パネル横並び構成で、順序集合における極値と上下限の微妙な差異を視覚化する。
  左パネル「(a) 最大元なし・極大元が複数（有限例）」:
    5元の半順序集合 X = {a, b, c, d, e} のハッセ図（a が最下、b と c が中段、d と e が最上段；a-b, a-c, b-d, c-d, c-e）。
    a を緑枠で「最小元 = 唯一の極小元」、d と e を橙枠で「極大元（2個）・最大元なし」と明示する。
  中央パネル「(b) 唯一の極大元 ≠ 最大元（無限反例）」:
    左側に縦一直線の無限鎖 … < -1 < 0 < 1 < 2 < …（上下に点線と矢印で無限に続くことを示す）、右側に孤立点 *（橙枠・太強調）を配置。
    * に対して「唯一の極大元かつ唯一の極小元だが、0 ≰ * ゆえ最大元ではない」と赤系注記で明示。
  右パネル「(c) 上界はあるが上限がない例（蝶ネクタイ型）」:
    4元集合 X = {a, b, c, d} のハッセ図（下段に a, b、上段に c, d；辺は a-c, a-d, b-c, b-d の4本）。
    下段の A = {a, b} を青破線枠で囲み、上段の UB(A) = {c, d} を紫破線枠で囲む。
    「c, d はともに A の上界（上に有界）だが、c と d が比較不能のため UB(A) に最小元がない ⇒ sup A は存在しない」と注記。
    下部に小さく補助図として実数開区間 A = (0, 1) ⊊ ℝ を描き、「sup A = 1 ∉ A（上限はあるが最大元なし）」を併記する。
labels:
  - "(a) 極大元が複数・最大元なし"
  - "(b) 唯一の極大元 ≠ 最大元"
  - "(c) 上に有界だが上限なし"
  - "最小元 a"
  - "極大元 d, e"
  - "孤立元 *"
  - "A = {a, b}"
  - "UB(A) = {c, d}"
  - "sup A なし"
  - "(0, 1) ⊊ ℝ: sup = 1 ∉ A"
style_notes: "白背景、クリーンな学術図表スタイル。最小元＝緑、極大元＝橙、対象部分集合 A＝青、上界集合 UB(A)＝紫、反例のポイント＝赤で色分けして直感的に比較できるようにする。"
-->

---

### 整列集合

自然数全体の集合 $(\mathbb{N}, \le)$ は、単に[全順序集合](@def-04-04-total-order-and-chain)であるだけでなく、「空でない任意の[部分集合](@def-02-01-subset)が必ず[最小元](@def-04-04-max-min-maximal-minimal)をもつ」というきわめて強い性質を備えている（1.4 節の補足および 3.4 節 @exm-03-04-choice-function-examples で予告した性質である）。この性質を抽象的な[半順序集合](@def-04-04-partial-order)へと一般化したものが**整列集合**である。

::: {#def-04-04-well-ordered-set}
## 整列順序と整列集合
[半順序集合](@def-04-04-partial-order) $(X, \le)$ が次の条件（**整列性**）を満たすとき、$\le$ を $X$ 上の**整列順序**（well-ordering）といい、$(X, \le)$ を**整列集合**（well-ordered set）という。

> $X$ の**任意の空でない[部分集合](@def-02-01-subset)** $A \subseteq X$（$A \neq \emptyset$）が、必ず[最小元](@def-04-04-max-min-maximal-minimal) $\min A \in A$ をもつ。すなわち、
> $$\forall A \in \mathcal{P}(X),\; \bigl(A \neq \emptyset \Rightarrow \exists m \in A,\; \forall a \in A,\; m \le a\bigr)$$ {#eq-04-04-well-ordered}
:::

::: {.callout-note}
## 整列集合の定義に「全順序」を仮定しなくてよい理由
文献によっては[整列集合](@def-04-04-well-ordered-set)を「[全順序集合](@def-04-04-total-order-and-chain)であって任意の空でない[部分集合](@def-02-01-subset)が[最小元](@def-04-04-max-min-maximal-minimal)をもつもの」と定義することもあるが、直後の命題で証明するとおり、半順序集合が @eq-04-04-well-ordered を満たすだけで**全順序律は自動的に導かれる**。したがって、半順序集合の公理に @eq-04-04-well-ordered を加えるだけで完全に同値な定義になる。
:::

まず、[整列集合](@def-04-04-well-ordered-set)が満たす3つの基本性質を確認しよう。

::: {#prp-04-04-well-ordered-basic}
## 整列集合の基本性質
以下が成り立つ。

1. **全順序性:** 任意の[整列集合](@def-04-04-well-ordered-set) $(X, \le)$ は必ず**[全順序集合](@def-04-04-total-order-and-chain)**である。
2. **[部分集合](@def-02-01-subset)への遺伝:** $(X, \le)$ が[整列集合](@def-04-04-well-ordered-set)ならば、任意の[部分集合](@def-02-01-subset) $B \subseteq X$ は[誘導順序](@def-04-04-total-order-and-chain) $\le\vert_B$ に関して再び**[整列集合](@def-04-04-well-ordered-set)**である。
3. **[空集合](@def-02-01-empty-set)と有限全順序集合:** [空集合](@def-02-01-empty-set) $(\emptyset, \emptyset)$ および任意の有限全順序集合 $(X, \le)$（$X = \{x_1, \dots, x_n\},\; n \in \mathbb{N}$）は[整列集合](@def-04-04-well-ordered-set)である。
:::

::: {.proof}
**(1)** $(X, \le)$ を[整列集合](@def-04-04-well-ordered-set)とし、任意の $x, y \in X$ をとる。2元以下からなる[部分集合](@def-02-01-subset) $A = \{x, y\} \subseteq X$ は $x \in A$ ゆえ空でない（$A \neq \emptyset$）。したがって整列性 @eq-04-04-well-ordered により $A$ は[最小元](@def-04-04-max-min-maximal-minimal) $m \in \{x, y\}$ をもつ。$m = x$ のとき $y \in A$ に対し $x = m \le y$ が成り立ち、$m = y$ のとき $x \in A$ に対し $y = m \le x$ が成り立つ。よっていずれにせよ $x \le y \lor y \le x$ であり、$(X, \le)$ は全順序集合である。

**(2)** $(X, \le)$ を[整列集合](@def-04-04-well-ordered-set)、$B \subseteq X$ を任意の[部分集合](@def-02-01-subset)とする。[部分順序集合](@prp-04-04-induced-dual-product-orders)の性質より $(B, \le\vert_B)$ は半順序集合である。ここで $B$ の任意の空でない[部分集合](@def-02-01-subset) $A \subseteq B$（$A \neq \emptyset$）をとると、[包含関係の推移律](@prp-02-01-inclusion-properties)より $A \subseteq X$ でもある。$(X, \le)$ の整列性より $A$ は $(X, \le)$ における[最小元](@def-04-04-max-min-maximal-minimal) $m \in A$（$\forall a \in A,\; m \le a$）をもつ。$m \in A \subseteq B$ かつすべての $a \in A \subseteq B$ について $m \mathrel{(\le\vert_B)} a$ であるから、$m$ は $(B, \le\vert_B)$ における $A$ の[最小元](@def-04-04-max-min-maximal-minimal)である。よって $(B, \le\vert_B)$ は[整列集合](@def-04-04-well-ordered-set)である。

**(3)** $X = \emptyset$ のとき、空でない[部分集合](@def-02-01-subset) $A \subseteq \emptyset$ は存在しないため @eq-04-04-well-ordered は[空虚な真](@prp-02-01-vacuous-quantifiers)として成り立つ。次に $X = \{x_1, \dots, x_n\}$（$n \in \mathbb{N}$）が有限全順序集合のとき、任意の空でない[部分集合](@def-02-01-subset) $A \subseteq X$ も $k$ 個（$1 \le k \le n$）の元からなる有限な[全順序部分集合](@def-04-04-total-order-and-chain)である（実際、$x_1, \dots, x_n$ のうち $A$ に属するものだけを順に抜き出せば有限列で列挙できる）。したがって[有限全順序集合の最小元の存在](@thm-04-04-max-and-maximal-properties)により $A$ は必ず[最小元](@def-04-04-max-min-maximal-minimal) $\min A$ をもつ。よって $(X, \le)$ は[整列集合](@def-04-04-well-ordered-set)である。
:::

[整列集合](@def-04-04-well-ordered-set)が数学において圧倒的な威力を発揮する理由の1つは、1.4 節の[累積帰納法](@thm-01-04-strong-induction)が、自然数 $\mathbb{N}$ を超えて**任意の[整列集合](@def-04-04-well-ordered-set)の上でそのまま成り立つ**ことにある。これを**超限帰納法の原理**という。

::: {#thm-04-04-transfinite-induction}
## 整列集合上の超限帰納法の原理
$(X, \le)$ を[整列集合](@def-04-04-well-ordered-set)とし、$A \subseteq X$ を[部分集合](@def-02-01-subset)とする。任意の $x \in X$ に対して、
$$\Bigl(\forall y \in X,\; (y < x \Rightarrow y \in A)\Bigr) \;\Longrightarrow\; x \in A$$ {#eq-04-04-transfinite-step}
が成り立つならば、$A = X$ である。
:::

::: {.proof}
[背理法](@thm-01-04-inference-laws)によって示す。$A \subseteq X$ であるから、$A \neq X$ と仮定すると[差集合](@def-02-02-difference) $B = X \setminus A \subseteq X$ は空でない（$B \neq \emptyset$；実際、もし $X \setminus A = \emptyset$ なら[部分集合の同値条件](@prp-02-02-subset-equivalences)より $X \subseteq A$ となり $A = X$ となる）。

$(X, \le)$ は[整列集合](@def-04-04-well-ordered-set)であるから、空でない[部分集合](@def-02-01-subset) $B = X \setminus A$ は[最小元](@def-04-04-max-min-maximal-minimal) $m = \min B \in B$ をもつ。ここで任意の $y \in X$ をとり、$y < m$ と仮定する。もし $y \in B$ ならば $m = \min B$ より $m \le y$ となり $y < m$（すなわち $y \le m \land y \neq m$）と[反対称律](@def-04-01-fundamental-properties)から矛盾が生じる。よって $y \notin B = X \setminus A$、すなわち $y \in A$ である。

したがって $m \in X$ に対して前件 $\forall y \in X,\; (y < m \Rightarrow y \in A)$ が真となるから、仮定 @eq-04-04-transfinite-step と[肯定前件](@thm-01-04-inference-laws)により **$m \in A$** を得る。しかしこれは $m \in B = X \setminus A$（すなわち $m \notin A$）に矛盾する。ゆえに[背理法](@thm-01-04-inference-laws)により $A = X$ である。
:::

::: {.callout-note}
## 超限帰納法にはなぜ「基底段階」を別に書かなくてよいのか？
[超限帰納法の原理](@thm-04-04-transfinite-induction)の条件 @eq-04-04-transfinite-step には、一見すると 1.4 節の[数学的帰納法](@prp-01-04-mathematical-induction)・[累積帰納法](@thm-01-04-strong-induction)にあった「基底段階」が見当たらない。しかし $X \neq \emptyset$ のとき、整列性より $X$ には[最小元](@def-04-04-max-min-maximal-minimal) $x_0 = \min X$ が存在する。この $x_0$ に対して $y < x_0$ を満たす元 $y \in X$ は1つも存在しないため、含意の前件 $\forall y \in X,\; (y < x_0 \Rightarrow y \in A)$ は**[空虚な真](@prp-02-01-vacuous-quantifiers)**になる。したがって、$x = x_0$ に対して @eq-04-04-transfinite-step が成り立つこと自体が、まさに「$x_0 \in A$（基底段階）」を要求しているのである。
:::

ここで、1.4 節（[数学的帰納法の原理](@prp-01-04-mathematical-induction)・[累積帰納法の原理](@thm-01-04-strong-induction)）および 3.4 節で予告していた**自然数 $\mathbb{N}$ の整列性**を厳密に回収しよう。通常の大小関係 $\le$ を備えた自然数全体の集合 $(\mathbb{N}, \le)$ において、[数学的帰納法](@prp-01-04-mathematical-induction)・[累積帰納法](@thm-01-04-strong-induction)・整列原理の3つは互いに完全に同値な基本原理である。

::: {#thm-04-04-natural-numbers-well-ordering}
## 自然数 $\mathbb{N}$ の整列性と数学的帰納法の同値性
通常の大小関係 $\le$ を備えた自然数全体の集合 $(\mathbb{N}, \le)$ について、次の3つの原理は互いに同値であり、いずれも成り立つ（本書では 1.4 節の[数学的帰納法の原理](@prp-01-04-mathematical-induction)を出発点としてこれらが確立される）。

1. **[数学的帰納法の原理](@prp-01-04-mathematical-induction):** $\mathbb{N}$ 上の任意の[述語](@def-01-03-predicate) $P(n)$ に対し、$P(1)$ かつ $\forall k \in \mathbb{N},\; (P(k) \Rightarrow P(k + 1))$ ならば $\forall n \in \mathbb{N},\; P(n)$。
2. **[累積帰納法の原理](@thm-01-04-strong-induction):** $\mathbb{N}$ 上の任意の[述語](@def-01-03-predicate) $P(n)$ に対し、$P(1)$ かつ $\forall k \in \mathbb{N},\; \bigl((\forall m \in \mathbb{N},\; m \le k \Rightarrow P(m)) \Rightarrow P(k + 1)\bigr)$ ならば $\forall n \in \mathbb{N},\; P(n)$。
3. **$\mathbb{N}$ の整列原理:** $(\mathbb{N}, \le)$ は**[整列集合](@def-04-04-well-ordered-set)**である（すなわち、任意の空でない[部分集合](@def-02-01-subset) $S \subseteq \mathbb{N}$ は[最小元](@def-04-04-max-min-maximal-minimal) $\min S \in S$ をもつ）。
:::

::: {.proof}
(1) $\Rightarrow$ (2) $\Rightarrow$ (3) $\Rightarrow$ (1) の循環で同値性を示す。なお本書では (1) を自然数 $\mathbb{N}$ の基本原理として採用しているため、これにより (2)・(3) の成立も保証される。

* **【(1) $\Rightarrow$ (2)】** [累積帰納法の原理](@thm-01-04-strong-induction)の証明そのものである。
* **【(2) $\Rightarrow$ (3)】** [累積帰納法](@thm-01-04-strong-induction)の原理 (2) を仮定する。任意の空でない[部分集合](@def-02-01-subset) $S \subseteq \mathbb{N}$（$S \neq \emptyset$）をとり、[背理法](@thm-01-04-inference-laws)のため「$S$ は[最小元](@def-04-04-max-min-maximal-minimal)をもたない」と仮定する。$\mathbb{N}$ 上の[述語](@def-01-03-predicate) $P(n)$ を
  $$P(n) \;\colon\; n \notin S$$
  と定め、(2) を適用する。
  * **基底段階（$P(1)$）:** もし $1 \in S$ であると仮定すると、任意の $s \in S \subseteq \mathbb{N}$ に対して $\mathbb{N}$ の通常の大小関係より $1 \le s$ が成り立つため、$1$ が $S$ の[最小元](@def-04-04-max-min-maximal-minimal)となり仮定に矛盾する。よって $1 \notin S$、すなわち $P(1)$ は真である。
  * **累積帰納段階:** 任意の $k \in \mathbb{N}$ を固定し、$\forall m \in \mathbb{N},\; (m \le k \Rightarrow m \notin S)$ が真であると仮定する。ここで[背理法](@thm-01-04-inference-laws)のため $k + 1 \in S$ と仮定する。任意の $s \in S$ をとると、上の仮定の[対偶](@thm-01-02-contrapositive)より $s \not\le k$ であるから、自然数の通常の大小関係の性質より $k + 1 \le s$ が成り立つ。これは $k + 1$ が $S$ の[最小元](@def-04-04-max-min-maximal-minimal)であることを意味し、仮定に矛盾する。よって $k + 1 \notin S$、すなわち $P(k + 1)$ は真である。

  以上より[累積帰納法](@thm-01-04-strong-induction)の原理 (2) によって $\forall n \in \mathbb{N},\; n \notin S$ を得る。これは $S = \emptyset$ を意味し、$S \neq \emptyset$ に矛盾する。したがって[背理法](@thm-01-04-inference-laws)により $S$ は[最小元](@def-04-04-max-min-maximal-minimal)をもつ。ゆえに $(\mathbb{N}, \le)$ は[整列集合](@def-04-04-well-ordered-set)である。
* **【(3) $\Rightarrow$ (1)】** $(\mathbb{N}, \le)$ の整列性 (3) を仮定する。$\mathbb{N}$ 上の[述語](@def-01-03-predicate) $P(n)$ が $P(1)$ および $\forall k \in \mathbb{N},\; (P(k) \Rightarrow P(k + 1))$ を満たすとする。反例全体の集合
  $$S = \bigl\{n \in \mathbb{N} \;\big|\; \neg P(n)\bigr\} \subseteq \mathbb{N}$$
  を定義し、[背理法](@thm-01-04-inference-laws)のため $S \neq \emptyset$ と仮定する。(3) より $S$ は[最小元](@def-04-04-max-min-maximal-minimal) $m = \min S \in S$ をもつ。仮定より $P(1)$ は真であるから $1 \notin S$、よって $m \neq 1$ であり、自然数の性質から $m \ge 2$ である。そこで $k = m - 1 \in \mathbb{N}$ とおくと $k < m$ である。$m$ は $S$ の[最小元](@def-04-04-max-min-maximal-minimal)であるから $k \notin S$、すなわち $P(k)$ は真である。したがって帰納段階の仮定 $P(k) \Rightarrow P(k + 1)$ と[肯定前件](@thm-01-04-inference-laws)により $P(k + 1)$ すなわち $P(m)$ が真となるが、これは $m \in S$（すなわち $\neg P(m)$）に矛盾する。よって[背理法](@thm-01-04-inference-laws)により $S = \emptyset$、すなわち $\forall n \in \mathbb{N},\; P(n)$ が成り立つ。
:::

::: {.callout-note}
## 第6章への展望：ツォルンの補題と整列可能定理
直後の具体例で確かめるとおり、整数全体 $\mathbb{Z}$ や実数全体 $\mathbb{R}$ は**通常の大小関係 $\le$** に関しては[整列集合](@def-04-04-well-ordered-set)ではない。しかし $\mathbb{Z}$ の場合は、元の並べ方を
$$0 \prec 1 \prec -1 \prec 2 \prec -2 \prec 3 \prec -3 \prec \cdots$$
のように工夫し直すことで、$\mathbb{Z}$ 上に[整列順序](@def-04-04-well-ordered-set) $\preceq$（付随する狭義順序を $\prec$ とする）を入れることができる（演習問題 6 の (1)）。

では、**実数全体 $\mathbb{R}$ にも、あるいは任意の集合 $X$ にも、何らかの[整列順序](@def-04-04-well-ordered-set)を入れることができるだろうか？**

一見すると途方もないこの問いに「YES（任意の集合は[整列順序](@def-04-04-well-ordered-set)をもち得る）」と答えるのが**整列可能定理**である。そして驚くべきことに、第3章（3.4 節）で予告した**選択公理**、本節で定義した[鎖](@def-04-04-total-order-and-chain)・[上界](@def-04-04-bounds-and-sup-inf)・[極大元](@def-04-04-max-min-maximal-minimal)を用いて述べられる**ツォルンの補題**（「任意の[鎖](@def-04-04-total-order-and-chain)が[上界](@def-04-04-bounds-and-sup-inf)をもつ半順序集合には[極大元](@def-04-04-max-min-maximal-minimal)が存在する」）、そして**整列可能定理**の3つは、集合論の枠組みの中で**互いに完全に同値**であることが知られている。第5章で集合の濃度を学んだのち、第6章でこれら三者の同値性を余すところなく証明する。
:::

---

### 具体例・反例

本節で導入したすべての概念——[半順序](@def-04-04-partial-order)・[全順序](@def-04-04-total-order-and-chain)・最大/最小・極大/極小・[上界](@def-04-04-bounds-and-sup-inf)/[下界](@def-04-04-bounds-and-sup-inf)・[上限](@def-04-04-bounds-and-sup-inf)/[下限](@def-04-04-bounds-and-sup-inf)・[整列集合](@def-04-04-well-ordered-set)——が具体的な数学対象でどのように振る舞い、どこで仮定が破れるかをまとめて検証しよう。

::: {#exm-04-04-order-examples-and-counterexamples}
## 順序集合・上下限・整列集合の具体例と反例

1. **数体系の通常順序 $(\mathbb{N}, \le), (\mathbb{Z}, \le), (\mathbb{Q}, \le), (\mathbb{R}, \le)$:**
   * いずれも**[全順序集合](@def-04-04-total-order-and-chain)**である。
   * **整列性の成否:** $(\mathbb{N}, \le)$ は[整列集合](@def-04-04-well-ordered-set)である（[自然数 $\mathbb{N}$ の整列性](@thm-04-04-natural-numbers-well-ordering)）。さらに $\mathbb{N}_0 = \{0, 1, 2, \dots\}$ も通常の順序で[整列集合](@def-04-04-well-ordered-set)である（$0 \in A$ なら $\min A = 0$、$0 \notin A$ なら $A \subseteq \mathbb{N}$ より[最小元](@def-04-04-max-min-maximal-minimal)が存在）。一方、
     * $(\mathbb{Z}, \le)$ は[整列集合](@def-04-04-well-ordered-set)ではない（たとえば $A = \mathbb{Z}$ 自身、あるいは負の整数全体 $\{-1, -2, -3, \dots\}$ が[最小元](@def-04-04-max-min-maximal-minimal)をもたない）。
     * 非負有理数 $(\mathbb{Q}_{\ge 0}, \le)$ や非負実数 $(\mathbb{R}_{\ge 0}, \le)$ は全体としては[最小元](@def-04-04-max-min-maximal-minimal) $0$ をもつが、**[整列集合](@def-04-04-well-ordered-set)ではない**。実際、双方に共通する空でない[部分集合](@def-02-01-subset) $A = \{\frac{1}{n} \mid n \in \mathbb{N}\} \subseteq \mathbb{Q}_{\ge 0} \subsetneq \mathbb{R}_{\ge 0}$（あるいは $\mathbb{R}_{\ge 0}$ では開区間 $(0, 1)$、$\mathbb{Q}_{\ge 0}$ では $\{q \in \mathbb{Q} \mid 0 < q < 1\}$）には[最小元](@def-04-04-max-min-maximal-minimal)が存在しない（任意の $\frac{1}{n} \in A$ に対して $\frac{1}{n+1} \in A$ かつ $\frac{1}{n+1} < \frac{1}{n}$）。
   * **[上限](@def-04-04-bounds-and-sup-inf)の存在と台集合依存性（$\mathbb{Q}$ と $\mathbb{R}$ の決定的違い）:**
     * 実数集合 $(\mathbb{R}, \le)$ における開区間 $I = (0, 1) = \{x \in \mathbb{R} \mid 0 < x < 1\}$ に対し、$\operatorname{UB}_{\mathbb{R}}(I) = [1, \infty)$、$\operatorname{LB}_{\mathbb{R}}(I) = (-\infty, 0]$ であるから、$\sup_{\mathbb{R}} I = 1,\; \inf_{\mathbb{R}} I = 0$ である。$1 \notin I,\; 0 \notin I$ より、[上限・下限と最大元・最小元の関係](@prp-04-04-sup-inf-properties)から $I$ には[最大元](@def-04-04-max-min-maximal-minimal)も[最小元](@def-04-04-max-min-maximal-minimal)も存在しない。
     * [部分集合](@def-02-01-subset) $A = \{q \in \mathbb{Q} \mid q > 0 \land q^2 < 2\}$ は、有理数 $(\mathbb{Q}, \le)$ の中で[上に有界](@def-04-04-bounds-and-sup-inf)（たとえば $2 \in \operatorname{UB}_{\mathbb{Q}}(A)$）であるが、**$\mathbb{Q}$ の中には[上限](@def-04-04-bounds-and-sup-inf) $\sup_{\mathbb{Q}} A$ が存在しない**。実際、任意の有理上界 $u \in \operatorname{UB}_{\mathbb{Q}}(A)$ をとると、$1 \in A$ より $u \ge 1 > 0$ である。ここで有理数 $u' = \frac{2u + 2}{u + 2} \in \mathbb{Q}$（$u > 0$ ゆえ $u' > 0$）を考えると、
       $$u' - u = \frac{2 - u^2}{u + 2}, \qquad (u')^2 - 2 = \frac{2(u^2 - 2)}{(u + 2)^2}$$
       が成り立つ。もし $u^2 < 2$ ならば $u' > u$ かつ $(u')^2 < 2$ となって $u' \in A$ が $u$ の上界性に矛盾する。また $u \in \mathbb{Q}$ ゆえ $u^2 \neq 2$ であるから、必ず $u^2 > 2$ でなければならない。すると上の2式より $0 < u' < u$ かつ $(u')^2 > 2$ を得、任意の $q \in A$ に対し $q^2 < 2 < (u')^2$（$q, u' > 0$）ゆえ $q < u'$、すなわち $u' \in \operatorname{UB}_{\mathbb{Q}}(A)$ となる。したがって任意の[上界](@def-04-04-bounds-and-sup-inf) $u \in \operatorname{UB}_{\mathbb{Q}}(A)$ より真に小さい有理上界 $u'$ がつねに存在するため、$\operatorname{UB}_{\mathbb{Q}}(A)$ には[最小元](@def-04-04-max-min-maximal-minimal)がなく $\sup_{\mathbb{Q}} A$ は存在しない。
     * 一方、同じ集合 $A$ を実数 $(\mathbb{R}, \le)$ の[部分集合](@def-02-01-subset)とみなすと **$\sup_{\mathbb{R}} A = \sqrt{2}$** が存在する。実際、任意の $q \in A$ は $q > 0,\; q^2 < 2 = (\sqrt{2})^2$ ゆえ $q < \sqrt{2}$ を満たすから $\sqrt{2} \in \operatorname{UB}_{\mathbb{R}}(A)$ である。逆に、任意の $u < \sqrt{2}$ について、$u \le 0$ なら $1 \in A$ で $u < 1$、$0 < u < \sqrt{2}$ なら $\sqrt{2}$ の $10$ 進小数表示を $10^{-k} < \sqrt{2} - u$ を満たす十分大きい桁数 $k \in \mathbb{N}$ で切り捨てた有限小数 $q \in \mathbb{Q}$ をとると、$\sqrt{2}$ は無理数ゆえ $0 < \sqrt{2} - q < 10^{-k} < \sqrt{2} - u$ すなわち $0 < u < q < \sqrt{2}$（よって $q^2 < 2$ となり $q \in A$）を満たすため、いずれにせよ $u \notin \operatorname{UB}_{\mathbb{R}}(A)$ である。[対偶](@thm-01-02-contrapositive)より任意の $u \in \operatorname{UB}_{\mathbb{R}}(A)$ で $\sqrt{2} \le u$ が成り立ち、[上限](@def-04-04-bounds-and-sup-inf)の定義より $\sup_{\mathbb{R}} A = \sqrt{2}$ を得る（なお、一般に「[上に有界](@def-04-04-bounds-and-sup-inf)な空でない実数の[部分集合](@def-02-01-subset)がつねに[上限](@def-04-04-bounds-and-sup-inf)をもつ」という性質は解析学における実数の連続性として体系化されるが、本書では実数の構成論には立ち入らない）。

2. **整除関係 $(\mathbb{N}, \mid)$ と反例 $(\mathbb{Z}, \mid)$:**
   * 4.1 節（@exm-04-01-property-classification の (3)）で確認したとおり、$(\mathbb{N}, \mid)$ は**半順序集合**であるが、$2 \nmid 3$ かつ $3 \nmid 2$（[比較不能](@def-04-04-total-order-and-chain)）ゆえ**全順序集合ではない**。
   * 任意の $n \in \mathbb{N}$ に対し $1 \mid n$ であるから、[最小元](@def-04-04-max-min-maximal-minimal)は $\min \mathbb{N} = 1$ である。一方、任意の $n \in \mathbb{N}$ に対し $n \mid 2n$ かつ $n \neq 2n$ ゆえ[極大元](@def-04-04-max-min-maximal-minimal)も[最大元](@def-04-04-max-min-maximal-minimal)も存在しない。
   * 任意の $a, b \in \mathbb{N}$ に対する[部分集合](@def-02-01-subset) $\{a, b\} \subseteq \mathbb{N}$ において、[上界](@def-04-04-bounds-and-sup-inf)は $a, b$ の公倍数全体、[下界](@def-04-04-bounds-and-sup-inf)は公約数全体であるから、
     $$\sup\{a, b\} = \operatorname{lcm}(a, b) \text{（最小公倍数）}, \qquad \inf\{a, b\} = \gcd(a, b) \text{（最大公約数）}$$
     が成り立つ（厳密証明は演習問題 3 の (1)）。
   * $1$ を除いた[部分集合](@def-02-01-subset) $A = \mathbb{N} \setminus \{1\} = \{2, 3, 4, \dots\}$ には[最小元](@def-04-04-max-min-maximal-minimal)が存在しないが、**[極小元](@def-04-04-max-min-maximal-minimal)全体は素数全体 $\{2, 3, 5, 7, 11, \dots\}$ に一致する**（演習問題 3 の (2)）。
   * **反例 $(\mathbb{Z}, \mid)$:** 整数全体 $\mathbb{Z}$ 上の整除関係は[反射的](@def-04-01-fundamental-properties)かつ[推移的](@def-04-01-fundamental-properties)であるが、$2 \mid (-2)$ かつ $(-2) \mid 2$ かつ $2 \neq -2$ より**[反対称律](@def-04-01-fundamental-properties)を満たさないため半順序集合ではない**（このような[反射的](@def-04-01-fundamental-properties)かつ[推移的](@def-04-01-fundamental-properties)な関係は**前順序**と呼ばれ、演習問題 4 で[商集合](@def-04-02-quotient-set)を通じて[半順序](@def-04-04-partial-order)へ変換する方法を扱う）。

3. **[べき集合](@def-02-03-power-set) $(\mathcal{P}(U), \subseteq)$ と[同値関係](@def-04-02-equivalence-relation)全体の集合 $(\operatorname{Eq}(X), \subseteq)$:**
   * 任意の集合 $U$ に対し、$(\mathcal{P}(U), \subseteq)$ は半順序集合であり、[最小元](@def-04-04-max-min-maximal-minimal)は $\emptyset$、[最大元](@def-04-04-max-min-maximal-minimal)は $U$ である。$U$ が相異なる2元 $a \neq b$ をもてば $\{a\}$ と $\{b\}$ が[比較不能](@def-04-04-total-order-and-chain)ゆえ[全順序](@def-04-04-total-order-and-chain)ではない（逆に $U = \emptyset$ または $U = \{a\}$ なら[全順序](@def-04-04-total-order-and-chain)である）。また任意の[集合族](@def-02-04-set-family) $\mathcal{F} \subseteq \mathcal{P}(U)$ に対し $\sup \mathcal{F} = \bigcup \mathcal{F},\; \inf \mathcal{F} = \bigcap_{A \in \mathcal{F}} A$ がつねに存在する（[べき集合における上限と下限](@prp-04-04-sup-inf-properties)）。
   * 4.2 節で導入した[同値関係](@def-04-02-equivalence-relation)全体の集合 $\operatorname{Eq}(X) \subseteq \mathcal{P}(X \times X)$ も、[誘導順序](@def-04-04-total-order-and-chain) $\subseteq$ に関して半順序集合をなす。[同値関係の基本構成](@prp-04-02-equivalence-basic-constructions) (1)・(2)・(4) より、[最小元](@def-04-04-max-min-maximal-minimal)は $\Delta_X$、[最大元](@def-04-04-max-min-maximal-minimal)は $X \times X$ であり、任意の空でない族 $(R_\lambda)_{\lambda \in \Lambda}$ の[下限](@def-04-04-bounds-and-sup-inf)は[共通部分](@def-02-02-union-intersection) $\bigcap_{\lambda \in \Lambda} R_\lambda$、[上限](@def-04-04-bounds-and-sup-inf)は[和集合](@def-02-02-union-intersection)の[同値閉包](@prp-04-02-equivalence-basic-constructions) $\overline{\bigcup_{\lambda \in \Lambda} R_\lambda}$ で与えられる（さらに 4.2 節の[分割の細分と包含関係の対応](@prp-04-02-refinement)により、この[半順序](@def-04-04-partial-order)は[分割](@def-04-02-partition)の細分順序と完全に一対一に対応する）。

4. **「[上に有界](@def-04-04-bounds-and-sup-inf)だが[上限](@def-04-04-bounds-and-sup-inf)なし」および「唯一の[極大元](@def-04-04-max-min-maximal-minimal) $\neq$ [最大元](@def-04-04-max-min-maximal-minimal)」の反例:**
   * **蝶ネクタイ型[半順序](@def-04-04-partial-order)（[上に有界](@def-04-04-bounds-and-sup-inf)だが[上限](@def-04-04-bounds-and-sup-inf)なし）:** $X = \{a, b, c, d\}$ 上に反射対角 $\Delta_X$ と $(a, c), (a, d), (b, c), (b, d)$ を加えた関係 $\le$ を定める（狭義の関係 $<$ を2回連続してたどる組 $x < y < z$ は存在しないため、[反射律](@def-04-01-fundamental-properties)・[反対称律](@def-04-01-fundamental-properties)・[推移律](@def-04-01-fundamental-properties)を満たす[半順序](@def-04-04-partial-order)であることが容易に確かめられる：@fig-04-04-extremal-and-bounds の (c)）。[部分集合](@def-02-01-subset) $A = \{a, b\}$ の[上界](@def-04-04-bounds-and-sup-inf)全体は $\operatorname{UB}_X(A) = \{c, d\} \neq \emptyset$ ゆえ $A$ は[上に有界](@def-04-04-bounds-and-sup-inf)である。しかし $c \not\le d$ かつ $d \not\le c$ より $\operatorname{UB}_X(A)$ に[最小元](@def-04-04-max-min-maximal-minimal)が存在しないため、**$\sup A$ は存在しない**。同様に $B = \{c, d\}$ は[下に有界](@def-04-04-bounds-and-sup-inf)（$\operatorname{LB}_X(B) = \{a, b\}$）だが $\inf B$ は存在しない。
   * **無限[半順序](@def-04-04-partial-order) $X = \mathbb{Z} \cup \{*\}$（唯一の[極大元](@def-04-04-max-min-maximal-minimal) $\neq$ [最大元](@def-04-04-max-min-maximal-minimal)）:** $\mathbb{Z}$ に属さない対象 $*$ を1つ選び、$X = \mathbb{Z} \cup \{*\}$ 上の[半順序](@def-04-04-partial-order) $\le$ を「$\mathbb{Z}$ 上では通常の大小関係とし、$*$ は自身のみと $* \le *$ の関係をもつ（$\mathbb{Z}$ のどの元とも[比較不能](@def-04-04-total-order-and-chain)）」と定める（@fig-04-04-extremal-and-bounds の (b)）。任意の $n \in \mathbb{Z}$ には $n < n + 1$ があるため $n$ は[極大元](@def-04-04-max-min-maximal-minimal)ではなく、また $*$ には $* < x$ となる $x \in X$ が存在しないため、**$*$ は $X$ の唯一の[極大元](@def-04-04-max-min-maximal-minimal)**である。しかし $0 \not\le *$ であるから $*$ は[最大元](@def-04-04-max-min-maximal-minimal)ではない（まったく同様に、$*$ は唯一の[極小元](@def-04-04-max-min-maximal-minimal)でもあるが[最小元](@def-04-04-max-min-maximal-minimal)ではない）。

5. **[整列集合](@def-04-04-well-ordered-set)の非自明な例（$\mathbb{N} \times \mathbb{N}$ の[辞書式順序](@prp-04-04-induced-dual-product-orders)）:**
   $(\mathbb{N}, \le)$ と $(\mathbb{N}, \le)$ の直積 $\mathbb{N} \times \mathbb{N}$ 上の[辞書式順序](@prp-04-04-induced-dual-product-orders) $\le_{\mathrm{lex}}$ は[全順序](@def-04-04-total-order-and-chain)であるだけでなく、実は**[整列集合](@def-04-04-well-ordered-set)**になる（一般の2つの[整列集合](@def-04-04-well-ordered-set)の直積に対する厳密証明は演習問題 6 の (2)）。その元の並びは、
   $$(1, 1) <_{\mathrm{lex}} (1, 2) <_{\mathrm{lex}} (1, 3) <_{\mathrm{lex}} \cdots <_{\mathrm{lex}} (2, 1) <_{\mathrm{lex}} (2, 2) <_{\mathrm{lex}} \cdots <_{\mathrm{lex}} (3, 1) <_{\mathrm{lex}} \cdots$$
   のように「自然数列の無限の列が、さらに自然数個だけ連なった構造」をしている。注目すべきことに、元 $(2, 1)$ は[最小元](@def-04-04-max-min-maximal-minimal)ではないにもかかわらず、その直前の元（$(2, 1)$ に被覆される元、すなわち $(2, 1)$ より真に小さい元全体の集合の[最大元](@def-04-04-max-min-maximal-minimal)）が存在しない——すなわち、[整列集合](@def-04-04-well-ordered-set)であっても「すべての元が直前の元をもつ」わけではない。
:::

[整列集合](@def-04-04-well-ordered-set)と非整列集合の決定的な違い、および $\mathbb{N} \times \mathbb{N}$ の[辞書式順序](@prp-04-04-induced-dual-product-orders)の整列構造を @fig-04-04-well-ordered-and-lex に示す。

![整列集合と非整列集合の対比および直積 N × N の辞書式順序の整列構造](../../assets/figures/fig-04-04-well-ordered-and-lex.svg){#fig-04-04-well-ordered-and-lex}

<!-- FIGURE_SPEC
id: fig-04-04-well-ordered-and-lex
output: assets/figures/fig-04-04-well-ordered-and-lex.svg
type: svg
size: 960x460
description: |
  左右2パネル構成で、整列集合と非整列集合の比較および N × N の辞書式順序の構造を視覚化する。
  左パネル「(a) 整列集合 vs 非整列集合（数体系の通常順序）」:
    縦に3段の数直線を並べて比較:
      上段「○ (ℕ, ≤) は整列集合」: 離散点 1, 2, 3, 4, 5, … を描き、任意の空でない部分集合 A（例: {3, 5, 6, …} を青丸強調）の先頭に「必ず最小元 min A = 3 がある」と緑矢印で示す。
      中段「× (ℤ, ≤) は非整列」: …, -3, -2, -1, 0, 1, 2, … を描き、左へ無限に続く部分集合 {…, -3, -2, -1} に赤破線矢印で「左に果てしなく下がる ⇒ 最小元なし」。
      下段「× (ℝ_{≥ 0}, ≤) は非整列」: 0 から右へ伸びる半直線上に開区間 (0, 1)（0 を白抜き丸）または点列 1, 1/2, 1/3, 1/4, … を描き、「下に有界（inf = 0）でも 0 ∉ A のため最小元なし」と赤注記。
  右パネル「(b) (ℕ × ℕ, ≤_{lex}) の辞書式順序（整列集合）」:
    横軸を第2成分 j = 1, 2, 3, 4, …、縦軸（上から下または下から上へ段落）を第1成分 i = 1, 2, 3, … として格子点を描く。
    i = 1 の行: (1, 1) → (1, 2) → (1, 3) → …（青実線矢印）
    その右端の「…」から破線矢印で次の行の先頭 (2, 1) へジャンプし、
    i = 2 の行: (2, 1) → (2, 2) → (2, 3) → …（緑実線矢印）
    さらに i = 3 の行: (3, 1) → (3, 2) → (3, 3) → …（橙実線矢印）へと続く様子を描く。
    点 (2, 1) に注目吹き出し「(2, 1) は最小元でないが直前の元をもたない（極限的な点）」。
    下部に「空でない部分集合 A は、まず第1成分の最小値 i_0 をとり、次に i_0 行目の第2成分の最小値 j_0 をとれば必ず最小元 (i_0, j_0) が定まる」と直感の要点を添える。
labels:
  - "(a) 整列集合 vs 非整列集合"
  - "(b) (ℕ × ℕ, ≤_lex) の整列構造"
  - "○ (ℕ, ≤): 任意の空でない A に min A あり"
  - "× (ℤ, ≤): 最小元なし"
  - "× (ℝ_{≥0}, ≤): (0, 1) や {1/n} に最小元なし"
  - "(1, 1)"
  - "(1, 2)"
  - "(2, 1)"
  - "(2, 2)"
  - "(3, 1)"
style_notes: "白背景、クリーンな学術図表スタイル。整列集合の成功例は青・緑、非整列の反例は赤で強調し、辞書式順序の行ジャンプ破線が点のラベルと重ならないよう十分な行間をとる。"
-->

---

### 演習問題

1. （ハッセ図・極値・[上下限](@def-04-04-bounds-and-sup-inf)の具体計算）自然数 $12$ の正の約数全体 $D_{12} = \{1, 2, 3, 4, 6, 12\}$ に整除関係 $\mid$ を入れた[半順序集合](@def-04-04-partial-order) $(D_{12}, \mid)$ を考える。
   1. 次の各[部分集合](@def-02-01-subset) $A \subseteq D_{12}$ について、[最大元・最小元・極大元・極小元](@def-04-04-max-min-maximal-minimal)、および $D_{12}$ における[上界全体 $\operatorname{UB}(A)$・下界全体 $\operatorname{LB}(A)$・上限 $\sup A$・下限 $\inf A$](@def-04-04-bounds-and-sup-inf)をすべて求めよ（存在しないものは「存在しない」と明記せよ）。
      * **(i)** $A_1 = \{2, 3, 4\}$
      * **(ii)** $A_2 = \{2, 4, 6\}$
      * **(iii)** $A_3 = \{1, 2, 4, 12\}$
   2. $(D_{12}, \mid)$ の[鎖](@def-04-04-total-order-and-chain)のうち、元の個数が最大になるものをすべて列挙せよ。

2. （唯一の[極大元](@def-04-04-max-min-maximal-minimal)と[最大元](@def-04-04-max-min-maximal-minimal)の関係：有限 vs 無限）半順序集合 $(X, \le)$ について、以下を証明または検証せよ。
   1. $X$ が $n \in \mathbb{N}$ 個の元からなる空でない有限半順序集合であり、かつ $X$ の[極大元](@def-04-04-max-min-maximal-minimal)が**ただ一つ** $m \in X$ だけであると仮定する。このとき $m$ は $X$ の**[最大元](@def-04-04-max-min-maximal-minimal)**であることを証明せよ。（ヒント：任意の $x \in X$ に対し、[部分集合](@def-02-01-subset) $S_x = \{y \in X \mid x \le y\}$ に[空でない有限部分集合での極大元の存在](@thm-04-04-max-and-maximal-properties)を適用せよ。）
   2. @exm-04-04-order-examples-and-counterexamples の (4) で構成した無限半順序集合 $X = \mathbb{Z} \cup \{*\}$ において、実際に $\le$ が[半順序](@def-04-04-partial-order)であること、$*$ が唯一の[極大元](@def-04-04-max-min-maximal-minimal)であること、および $*$ が[最大元](@def-04-04-max-min-maximal-minimal)でないことを厳密に検証せよ。

3. （整除関係 $(\mathbb{N}, \mid)$ の順序論的構造）整除順序 $(\mathbb{N}, \mid)$ について、初等整数論の既知の事実（最小公倍数・最大公約数・素数の定義）を用いて以下を証明せよ。
   1. 任意の $a, b \in \mathbb{N}$ に対し、[部分集合](@def-02-01-subset) $\{a, b\} \subseteq \mathbb{N}$ の[上限](@def-04-04-bounds-and-sup-inf)と[下限](@def-04-04-bounds-and-sup-inf)がそれぞれ存在し、
      $$\sup\{a, b\} = \operatorname{lcm}(a, b), \qquad \inf\{a, b\} = \gcd(a, b)$$
      であることを証明せよ（ここで $\operatorname{lcm}(a, b)$ は「$a, b$ の正の公倍数のうち通常の大小関係で最小のもの」であり、さらに任意の公倍数が $\operatorname{lcm}(a, b)$ の倍数になる既知の性質を用いてよい。$\gcd(a, b)$ も同様に「任意の公約数が $\gcd(a, b)$ を割り切る」性質を用いてよい）。
   2. [部分集合](@def-02-01-subset) $A = \mathbb{N} \setminus \{1\}$ の[極小元](@def-04-04-max-min-maximal-minimal)全体の集合は、素数全体の集合と一致することを証明せよ。

4. （前順序から[商集合](@def-04-02-quotient-set)への[半順序](@def-04-04-partial-order)の誘導：4.2〜4.3 節との統合）集合 $X$ 上の[二項関係](@def-04-01-binary-relation) $\preceq \;\subseteq X \times X$ が**[反射律](@def-04-01-fundamental-properties)**と**[推移律](@def-04-01-fundamental-properties)**を満たすとき、$\preceq$ を $X$ 上の**前順序**（preorder / quasi-order）という（[反対称律](@def-04-01-fundamental-properties)は仮定しない）。前順序 $\preceq$ に対し、$X$ 上の[二項関係](@def-04-01-binary-relation) $\sim$ を
   $$x \sim y \;\overset{\text{def}}{\Longleftrightarrow}\; (x \preceq y \land y \preceq x)$$
   によって定める。
   1. $\sim$ は $X$ 上の**[同値関係](@def-04-02-equivalence-relation)**であることを証明せよ。
   2. [商集合](@def-04-02-quotient-set) $X / {\sim}$ 上の[二項関係](@def-04-01-binary-relation) $\le$ を、[代表元](@def-04-02-equivalence-class) $x, y \in X$ を用いて
      $$[x]_\sim \le [y]_\sim \;\overset{\text{def}}{\Longleftrightarrow}\; x \preceq y$$
      によって定めたい。この関係が[代表元](@def-04-02-equivalence-class)の選び方に依存せず **well-defined** であること（すなわち $x_1 \sim x_2 \land y_1 \sim y_2 \Rightarrow (x_1 \preceq y_1 \Leftrightarrow x_2 \preceq y_2)$）を示し、さらに $(X / {\sim}, \le)$ が**半順序集合**であることを証明せよ。
   3. この構成を整数上の整除関係 $(\mathbb{Z}, \mid)$ に適用すると、[同値関係](@def-04-02-equivalence-relation) $\sim$ および[商集合](@def-04-02-quotient-set) $\mathbb{Z} / {\sim}$ の[半順序](@def-04-04-partial-order)構造がどのようなものになるか具体的に記述せよ。

5. （順序保存写像と順序同型）2つの半順序集合 $(X, \le_X), (Y, \le_Y)$ の間の[写像](@def-03-01-map) $f: X \to Y$ が、
   * 任意の $x_1, x_2 \in X$ に対し $x_1 \le_X x_2 \Rightarrow f(x_1) \le_Y f(x_2)$ を満たすとき、$f$ を**順序保存写像**（order-preserving map / 広義単調増加写像）という。
   * 任意の $x_1, x_2 \in X$ に対し $x_1 <_X x_2 \Rightarrow f(x_1) <_Y f(x_2)$ を満たすとき、$f$ を**狭義順序保存写像**（strictly order-preserving map / 狭義単調増加写像）という。
   * $f$ が[全単射](@def-03-03-injective-surjective-bijective)であり、かつ $f$ と[逆写像](@def-03-03-inverses) $f^{-1}: Y \to X$ がともに順序保存写像であるとき（すなわち $f$ が[全単射](@def-03-03-injective-surjective-bijective)かつ $\forall x_1, x_2 \in X,\; (x_1 \le_X x_2 \Leftrightarrow f(x_1) \le_Y f(x_2))$）、$f$ を**順序同型**（order isomorphism）という。

   このとき、以下を証明または構成せよ。
   1. $(X, \le_X)$ が**全順序集合**であり、$f: X \to Y$ が狭義順序保存写像ならば、$f$ は必ず[単射](@def-03-03-injective-surjective-bijective)であることを示せ。さらに $f$ が[全射](@def-03-03-injective-surjective-bijective)であれば、$f$ は**順序同型**である（したがって $(Y, \le_Y)$ も全順序集合になる）ことを証明せよ。
   2. 一般の半順序集合においては、$f: X \to Y$ が**順序保存写像かつ[全単射](@def-03-03-injective-surjective-bijective)**であっても、[逆写像](@def-03-03-inverses) $f^{-1}$ が順序保存写像にならない（すなわち順序同型でない）場合があることを、具体的な有限半順序集合の反例で示せ。

6. （[整列集合](@def-04-04-well-ordered-set)の構成：$\mathbb{Z}$ の整列化と[辞書式順序](@prp-04-04-induced-dual-product-orders)）
   1. 整数全体の集合 $\mathbb{Z}$ から自然数全体の集合 $\mathbb{N}$ への[写像](@def-03-01-map) $g: \mathbb{Z} \to \mathbb{N}$ を
      $$g(n) = \begin{cases} 2n & (n > 0) \\ 1 - 2n & (n \le 0) \end{cases}$$
      で定義するとき、$g$ が[全単射](@def-03-03-injective-surjective-bijective)であることを確認し、$m \preceq n \overset{\text{def}}{\Leftrightarrow} g(m) \le g(n)$ で定まる[二項関係](@def-04-01-binary-relation) $\preceq$ が $\mathbb{Z}$ 上の**[整列順序](@def-04-04-well-ordered-set)**であることを証明せよ（これにより $0 \prec 1 \prec -1 \prec 2 \prec -2 \prec \cdots$ の順に整列される）。
   2. $(X, \le_X)$ と $(Y, \le_Y)$ がともに**[整列集合](@def-04-04-well-ordered-set)**であるとき、[直積集合](@def-02-03-cartesian-product) $X \times Y$ 上の**[辞書式順序](@prp-04-04-induced-dual-product-orders)** $\le_{\mathrm{lex}}$ もまた**[整列集合](@def-04-04-well-ordered-set)**であることを証明せよ。

::: {.callout-tip collapse="true"}
## ヒント・解答方針

**問1**

* **(1)**
  * **(i) $A_1 = \{2, 3, 4\}$:**
    * [最大元](@def-04-04-max-min-maximal-minimal)：存在しない（$A_1$ の各元を確認すると、$3 \nmid 2$ より $2$ は、$4 \nmid 3$ より $3$ は、$3 \nmid 4$ より $4$ はいずれも[最大元](@def-04-04-max-min-maximal-minimal)でない。あるいは[極大元](@def-04-04-max-min-maximal-minimal)が $3, 4$ の2個あるため[最大元と極大元の関係](@thm-04-04-max-and-maximal-properties)の[対偶](@thm-01-02-contrapositive)からも直ちに従う）。[最小元](@def-04-04-max-min-maximal-minimal)：存在しない（$2 \nmid 3$ より $2$ は、$3 \nmid 2$ より $3$ は、$4 \nmid 2$ より $4$ はいずれも[最小元](@def-04-04-max-min-maximal-minimal)でない。あるいは[極小元](@def-04-04-max-min-maximal-minimal)が $2, 3$ の2個あるため[最小元と極小元の関係](@thm-04-04-max-and-maximal-properties)の[対偶](@thm-01-02-contrapositive)からも従う）。
    * [極大元](@def-04-04-max-min-maximal-minimal)：$3, 4$（$A_1$ 内に $3$ や $4$ の真の倍数はなく、$2 \mid 4$ より $2$ は極大でない）。[極小元](@def-04-04-max-min-maximal-minimal)：$2, 3$（$2 \mid 4$ より $4$ は極小でない）。
    * $\operatorname{UB}(A_1) = \{12\}$ ゆえ $\sup A_1 = 12$。$\operatorname{LB}(A_1) = \{1\}$ ゆえ $\inf A_1 = 1$。
  * **(ii) $A_2 = \{2, 4, 6\}$:**
    * [最大元](@def-04-04-max-min-maximal-minimal)：存在しない。[最小元](@def-04-04-max-min-maximal-minimal)：$2$（$2 \mid 2,\; 2 \mid 4,\; 2 \mid 6$）。
    * [極大元](@def-04-04-max-min-maximal-minimal)：$4, 6$。[極小元](@def-04-04-max-min-maximal-minimal)：$2$（[最小元](@def-04-04-max-min-maximal-minimal)なので唯一の[極小元](@def-04-04-max-min-maximal-minimal)）。
    * $\operatorname{UB}(A_2) = \{12\}$ ゆえ $\sup A_2 = 12$。$\operatorname{LB}(A_2) = \{1, 2\}$ ゆえ $\inf A_2 = 2 = \min A_2$。
  * **(iii) $A_3 = \{1, 2, 4, 12\}$:** $1 \mid 2 \mid 4 \mid 12$ より[鎖](@def-04-04-total-order-and-chain)（[全順序部分集合](@def-04-04-total-order-and-chain)）である。
    * [最大元](@def-04-04-max-min-maximal-minimal)＝唯一の[極大元](@def-04-04-max-min-maximal-minimal)：$12$。[最小元](@def-04-04-max-min-maximal-minimal)＝唯一の[極小元](@def-04-04-max-min-maximal-minimal)：$1$。
    * $\operatorname{UB}(A_3) = \{12\}$ ゆえ $\sup A_3 = 12$。$\operatorname{LB}(A_3) = \{1\}$ ゆえ $\inf A_3 = 1$。
* **(2)** $12 = 2^2 \cdot 3$ の素因数の個数が $3$ 個であるため、最長の[鎖](@def-04-04-total-order-and-chain)の長さは $4$ 元であり、次の3本がすべてである：
  $$\{1, 2, 4, 12\}, \qquad \{1, 2, 6, 12\}, \qquad \{1, 3, 6, 12\}$$

**問2**

* **(1)** 任意の $x \in X$ を固定し、$S_x = \{y \in X \mid x \le y\} \subseteq X$ とおく。[反射律](@def-04-01-fundamental-properties)より $x \in S_x$ であるから $S_x$ は空でない有限[部分集合](@def-02-01-subset)であり、[空でない有限部分集合での極大元の存在](@thm-04-04-max-and-maximal-properties)により $S_x$ は少なくとも1つの[極大元](@def-04-04-max-min-maximal-minimal) $m_0 \in S_x$ をもつ。ここで $m_0$ が $X$ 全体の[極大元](@def-04-04-max-min-maximal-minimal)であることを示す：任意の $z \in X$ に対し $m_0 \le z$ と仮定すると、$m_0 \in S_x$ より $x \le m_0$ であるから[推移律](@def-04-01-fundamental-properties)により $x \le z$、すなわち $z \in S_x$ である。よって $m_0$ の $S_x$ における極大性から $z = m_0$ を得る。したがって $m_0$ は $X$ の[極大元](@def-04-04-max-min-maximal-minimal)である。仮定より $X$ の[極大元](@def-04-04-max-min-maximal-minimal)は $m$ ただ一つであるから $m_0 = m$ を得、$m = m_0 \in S_x$ より $x \le m$ が成り立つ。$x \in X$ は任意であったから $m$ は $X$ の[最大元](@def-04-04-max-min-maximal-minimal)である。
* **(2)** 関係 $\le$ を集合で表すと $(\le_{\mathbb{Z}}) \cup \{(*, *)\}$ である。[反射律](@def-04-01-fundamental-properties)は $\Delta_X = \Delta_{\mathbb{Z}} \cup \{(*, *)\} \subseteq (\le)$ より成立。[反対称律](@def-04-01-fundamental-properties)・[推移律](@def-04-01-fundamental-properties)も、$*$ を含む[順序対](@def-02-03-ordered-pair)は $(*, *)$ しか存在しないため、すべて $\mathbb{Z}$ 内の組かすべて $*$ の組に帰着し容易に成り立つ。任意の $n \in \mathbb{Z}$ は $n < n + 1$ より[極大元](@def-04-04-max-min-maximal-minimal)でなく、一方 $* \le x$ を満たす $x \in X$ は $x = *$ のみゆえ $*$ は唯一の[極大元](@def-04-04-max-min-maximal-minimal)である。しかし $(0, *) \notin (\le)$ ゆえ $0 \not\le *$ であり、$*$ は[最大元](@def-04-04-max-min-maximal-minimal)ではない。

**問3**

* **(1)** $L = \operatorname{lcm}(a, b)$ とおく。$L$ は $a, b$ の公倍数ゆえ $a \mid L \land b \mid L$、すなわち $L \in \operatorname{UB}_{\mathbb{N}}(\{a, b\})$ である。さらに任意の $u \in \operatorname{UB}_{\mathbb{N}}(\{a, b\})$（すなわち $a \mid u \land b \mid u$ を満たす公倍数 $u \in \mathbb{N}$）に対し、初等整数論の既知の性質より $L \mid u$ が成り立つ。よって $L = \sup\{a, b\}$ である。[下限](@def-04-04-bounds-and-sup-inf)も同様に、$d = \gcd(a, b)$ は $d \mid a \land d \mid b$ より $d \in \operatorname{LB}_{\mathbb{N}}(\{a, b\})$ であり、任意の公約数 $\ell \in \operatorname{LB}_{\mathbb{N}}(\{a, b\})$ に対し $\ell \mid d$ が成り立つため $d = \inf\{a, b\}$ である。
* **(2)** 任意の $n \in A = \mathbb{N} \setminus \{1\}$ に対し、$n$ が $A$ の[極小元](@def-04-04-max-min-maximal-minimal)であるとは「$\forall d \in \mathbb{N},\; ((d \ge 2 \land d \mid n) \Rightarrow d = n)$」と書き換えられる。これは「$n \ge 2$ かつ $n$ の正の約数が $1$ と $n$ 自身のみであること」、すなわち $n$ が素数であることの定義と完全に一致する。

**問4**

* **(1)** **[反射律](@def-04-01-fundamental-properties):** 任意の $x \in X$ で $x \preceq x$ ゆえ $x \preceq x \land x \preceq x$、すなわち $x \sim x$。**[対称律](@def-04-01-fundamental-properties):** $x \sim y \Leftrightarrow (x \preceq y \land y \preceq x) \Leftrightarrow (y \preceq x \land x \preceq y) \Leftrightarrow y \sim x$。**[推移律](@def-04-01-fundamental-properties):** $x \sim y \land y \sim z$ なら $x \preceq y \land y \preceq z$ より $x \preceq z$、かつ $z \preceq y \land y \preceq x$ より $z \preceq x$、よって $x \sim z$。
* **(2)** **well-defined 性:** $x_1 \sim x_2$ かつ $y_1 \sim y_2$ と仮定する。もし $x_1 \preceq y_1$ ならば、$x_2 \preceq x_1$（$x_1 \sim x_2$ より）、$x_1 \preceq y_1$、$y_1 \preceq y_2$（$y_1 \sim y_2$ より）に $\preceq$ の[推移律](@def-04-01-fundamental-properties)を2回適用して $x_2 \preceq y_2$ を得る。対称性により逆向き $x_2 \preceq y_2 \Rightarrow x_1 \preceq y_1$ も同様に成り立つ。よって関係 $\le$ は[代表元](@def-04-02-equivalence-class)によらず well-defined に定まる。
  **半順序性:**
  * [反射律](@def-04-01-fundamental-properties)：任意の $[x]_\sim \in X / {\sim}$ に対し $x \preceq x$ より $[x]_\sim \le [x]_\sim$。
  * [反対称律](@def-04-01-fundamental-properties)：$[x]_\sim \le [y]_\sim$ かつ $[y]_\sim \le [x]_\sim$ ならば定義より $x \preceq y \land y \preceq x$ すなわち $x \sim y$ であり、[同値類の基本性質](@thm-04-02-equivalence-class-properties) (2) より $[x]_\sim = [y]_\sim$ を得る。
  * [推移律](@def-04-01-fundamental-properties)：$[x]_\sim \le [y]_\sim$ かつ $[y]_\sim \le [z]_\sim$ ならば $x \preceq y \land y \preceq z$ より $x \preceq z$、よって $[x]_\sim \le [z]_\sim$。
* **(3)** $(\mathbb{Z}, \mid)$ において $a \mid b \land b \mid a$ となるための[必要十分条件](@def-01-02-necessary-sufficient)は $b = \pm a$ すなわち $|a| = |b|$ である（$a = 0$ のときは $0 \mid b \Leftrightarrow b = 0$ ゆえ $b = 0 = \pm a$）。よって[同値類](@def-04-02-equivalence-class)は $[0] = \{0\}$ および各 $n \in \mathbb{N}$ に対する $[n] = \{n, -n\}$ であり、[商集合](@def-04-02-quotient-set) $\mathbb{Z} / {\sim}$ は非負整数 $\mathbb{N}_0 = \{0, 1, 2, \dots\}$ と自然に一対一対応する。誘導された[半順序](@def-04-04-partial-order)は $\mathbb{N}_0$ 上の整除関係 $\mid$ に一致し、[最小元](@def-04-04-max-min-maximal-minimal)は $[1] = \{1, -1\}$、**[最大元](@def-04-04-max-min-maximal-minimal)は $[0] = \{0\}$**（任意の $a \in \mathbb{Z}$ で $a \mid 0$ のため）となる。

**問5**

* **(1)** **単射性:** 任意の $x_1, x_2 \in X$ に対し $x_1 \neq x_2$ と仮定する（[対偶](@thm-01-02-contrapositive)で示す）。$(X, \le_X)$ は全順序集合ゆえ三分律より $x_1 <_X x_2$ または $x_2 <_X x_1$ である。前者なら $f(x_1) <_Y f(x_2)$ ゆえ $f(x_1) \neq f(x_2)$、後者なら $f(x_2) <_Y f(x_1)$ ゆえやはり $f(x_1) \neq f(x_2)$。よって $f$ は[単射](@def-03-03-injective-surjective-bijective)である。
  **[全射](@def-03-03-injective-surjective-bijective)なら順序同型:** $f$ がさらに[全射](@def-03-03-injective-surjective-bijective)ならば[全単射](@def-03-03-injective-surjective-bijective)であり[逆写像](@def-03-03-inverses) $f^{-1}: Y \to X$ がただ一つ存在する（[逆写像の存在と一意性](@thm-03-03-inverse-existence-uniqueness)）。まず $f$ は広義の順序保存写像である（$x_1 \le_X x_2$ なら $x_1 = x_2$ で $f(x_1) = f(x_2)$、$x_1 <_X x_2$ で $f(x_1) <_Y f(x_2)$ よりいずれにせよ $f(x_1) \le_Y f(x_2)$）。次に $f^{-1}$ の順序保存性を示すため、任意の $y_1, y_2 \in Y$ に対し $y_1 \le_Y y_2$ と仮定し、$x_1 = f^{-1}(y_1),\; x_2 = f^{-1}(y_2)$ とおく。[背理法](@thm-01-04-inference-laws)のため $x_1 \not\le_X x_2$ と仮定すると、$(X, \le_X)$ の三分律より $x_2 <_X x_1$ となるから、狭義順序保存性より $y_2 = f(x_2) <_Y f(x_1) = y_1$ を得るが、これは $y_1 \le_Y y_2$ と[反対称律](@def-04-01-fundamental-properties)に矛盾する。よって $x_1 \le_X x_2$、すなわち $f^{-1}(y_1) \le_X f^{-1}(y_2)$ である。さらに任意の $y_1, y_2 \in Y$ は $x_1 \le_X x_2 \lor x_2 \le_X x_1$ から $y_1 \le_Y y_2 \lor y_2 \le_Y y_1$ を満たすため $(Y, \le_Y)$ も全順序集合になる。
* **(2)** たとえば2元集合 $X = Y = \{1, 2\}$ を考え、$X$ には[対角集合](@def-04-01-special-relations) $\le_X\; = \Delta_X$（$1$ と $2$ が[比較不能](@def-04-04-total-order-and-chain)な離散順序）、$Y$ には通常の大小関係 $\le_Y\; = \{(1, 1), (2, 2), (1, 2)\}$ を入れ、[恒等写像](@def-03-01-basic-maps) $f = \mathrm{id}_{\{1, 2\}}: (X, \le_X) \to (Y, \le_Y)$ を考える。$f$ は[全単射](@def-03-03-injective-surjective-bijective)であり、$x_1 \le_X x_2 \Leftrightarrow x_1 = x_2 \Rightarrow f(x_1) = f(x_2) \Rightarrow f(x_1) \le_Y f(x_2)$ より順序保存写像（しかも狭義順序保存写像でもある：前件 $x_1 <_X x_2$ が空虚に偽）である。しかし[逆写像](@def-03-03-inverses) $f^{-1} = \mathrm{id}_{\{1, 2\}}$ については $1 \le_Y 2$ にもかかわらず $f^{-1}(1) = 1 \not\le_X 2 = f^{-1}(2)$ であるため、$f^{-1}$ は順序保存写像ではない。

**問6**

* **(1)** $g$ は正の整数 $1, 2, 3, \dots$ を正の偶数 $2, 4, 6, \dots$ へ、$0$ 以下の整数 $0, -1, -2, \dots$ を正の奇数 $1, 3, 5, \dots$ へそれぞれ一対一に対応させるため[全単射](@def-03-03-injective-surjective-bijective)である（実際、[逆写像](@def-03-03-inverses)は $k \in \mathbb{N}$ が偶数なら $\frac{k}{2}$、奇数なら $-\frac{k - 1}{2}$ で与えられる）。
  半順序性：$g$ が[単射](@def-03-03-injective-surjective-bijective)であるため、任意の $m, n, p \in \mathbb{Z}$ に対し[反射律](@def-04-01-fundamental-properties)・[推移律](@def-04-01-fundamental-properties)は $\mathbb{N}$ の通常順序から直ちに従い、[反対称律](@def-04-01-fundamental-properties)も $g(m) \le g(n) \land g(n) \le g(m) \Rightarrow g(m) = g(n) \Rightarrow m = n$（$g$ の単射性）より成り立つ。
  整列性：任意の空でない[部分集合](@def-02-01-subset) $A \subseteq \mathbb{Z}$ をとると、[像](@def-03-02-image-and-preimage) $g(A) \subseteq \mathbb{N}$ は[空でない](@prp-03-02-basic-properties)。$(\mathbb{N}, \le)$ は[整列集合](@thm-04-04-natural-numbers-well-ordering)であるから $g(A)$ は[最小元](@def-04-04-max-min-maximal-minimal) $k_0 = \min g(A) \in g(A)$ をもつ。$a_0 = g^{-1}(k_0) \in A$ とおけば、任意の $a \in A$ に対し $g(a) \in g(A)$ より $g(a_0) = k_0 \le g(a)$、すなわち $a_0 \preceq a$ が成り立つため $a_0 = \min A$ である。よって $(\mathbb{Z}, \preceq)$ は[整列集合](@def-04-04-well-ordered-set)である。
* **(2)** $(X \times Y, \le_{\mathrm{lex}})$ が半順序集合（さらには全順序集合）であることは[整列集合の全順序性](@prp-04-04-well-ordered-basic)と[辞書式順序の性質](@prp-04-04-induced-dual-product-orders)より既に分かっている。任意の空でない[部分集合](@def-02-01-subset) $A \subseteq X \times Y$（$A \neq \emptyset$）をとる。
  * **第1段階（第1成分の最小値）:** [第1射影](@def-03-01-basic-maps) $\pi_1: X \times Y \to X$ による像 $A_1 = \pi_1(A) = \{x \in X \mid \exists y \in Y,\; (x, y) \in A\} \subseteq X$ は $A \neq \emptyset$ より空でない。$(X, \le_X)$ は[整列集合](@def-04-04-well-ordered-set)であるから、$A_1$ は[最小元](@def-04-04-max-min-maximal-minimal) $x_0 = \min A_1 \in A_1$ をもつ。
  * **第2段階（$x_0$ 行目での第2成分の最小値）:** $x_0 \in A_1$ の定義より、集合 $A_2 = \{y \in Y \mid (x_0, y) \in A\} \subseteq Y$ は空でない。$(Y, \le_Y)$ は[整列集合](@def-04-04-well-ordered-set)であるから、$A_2$ は[最小元](@def-04-04-max-min-maximal-minimal) $y_0 = \min A_2 \in A_2$ をもつ。
  * **[最小元](@def-04-04-max-min-maximal-minimal)の検証:** $(x_0, y_0) \in A$ である。任意の $(x, y) \in A$ をとると、$x \in A_1$ より $x_0 \le_X x$ が成り立つ。
    * $x_0 <_X x$ のとき：定義 @eq-04-04-lex-order より直ちに $(x_0, y_0) \le_{\mathrm{lex}} (x, y)$。
    * $x_0 = x$ のとき：$(x_0, y) = (x, y) \in A$ ゆえ $y \in A_2$ であり、$y_0 = \min A_2$ より $y_0 \le_Y y$ を得、再び定義 @eq-04-04-lex-order より $(x_0, y_0) \le_{\mathrm{lex}} (x, y)$。
  よって $(x_0, y_0) = \min A$ であり、$(X \times Y, \le_{\mathrm{lex}})$ は[整列集合](@def-04-04-well-ordered-set)である。
:::
