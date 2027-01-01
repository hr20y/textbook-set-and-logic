## 対等と可算集合

### 導入

第1章から第4章にかけて、私たちは[命題](@def-01-01-proposition)・述語論理、[集合](@def-02-01-set-and-membership)の基本演算、[写像](@def-03-01-map)、そして[同値関係](@def-04-02-equivalence-relation)・[順序関係](@def-04-04-partial-order)という大学数学の骨格を整備してきた。第5章では、これらすべての道具を総動員して、[集合](@def-02-01-set-and-membership)の「要素の多さ（大きさ）」を無限集合にまで拡張して捉える**濃度**（cardinality）の理論を展開する。

有限個の元からなる[集合](@def-02-01-set-and-membership)であれば、元を「$1, 2, \dots, n$」と数え上げることで大きさを比較できる。しかし自然数全体 $\mathbb{N}$、整数全体 $\mathbb{Z}$、有理数全体 $\mathbb{Q}$、実数全体 $\mathbb{R}$ のような無限集合では、最後まで数え切ることができない。19世紀後半に集合論を創始したゲオルク・カントール（Georg Cantor）の画期的な発想は、「2つの[集合](@def-02-01-set-and-membership)の大きさが等しい」という概念を、要素を数える操作から切り離し、**2つの[集合](@def-02-01-set-and-membership)の間に[全単射](@def-03-03-injective-surjective-bijective)が存在すること（対等）**として定義した点にある。

この単純な定義から出発すると、私たちの有限の直感を覆す驚くべき現象が次々と現れる。たとえば、$\mathbb{N}$ はその[真部分集合](@def-02-01-subset)である正の偶数全体 $2\mathbb{N}$ と同じ大きさをもち、さらに $\mathbb{Z}$ や稠密に分布する $\mathbb{Q}$ さえも $\mathbb{N}$ とまったく同じ大きさ（可算無限）であることが厳密に証明される。一方、次節 5.2 節では、実数全体 $\mathbb{R}$ は $\mathbb{N}$ とは決して一対一に対応づけられない「真に大きな無限」（非可算集合）であることを示す。

本節では、以下の4つの柱に沿って濃度の基礎を厳密に構築する。

1. **[集合](@def-02-01-set-and-membership)の対等:** [全単射](@def-03-03-injective-surjective-bijective)の存在によって定まる対等関係 $A \approx B$ を定義し、[同値律](@def-04-02-equivalence-relation)および[互いに素](@def-02-02-union-intersection)な[和集合](@def-02-02-union-intersection)・[直積](@def-02-03-cartesian-product)・[配置集合](@def-03-01-set-of-maps)・[べき集合](@def-02-03-power-set)との整合性を証明する。
2. **有限集合と無限集合:** 標準有限集合 $I_n = \{1, \dots, n\}$ との対等によって有限集合・無限集合を定義し、**鳩の巣原理**、元の個数 $|A|$ の一意性、[真部分集合](@def-02-01-subset)との非対等性、同個数集合間での[単射](@def-03-03-injective-surjective-bijective)・[全射](@def-03-03-injective-surjective-bijective)・[全単射](@def-03-03-injective-surjective-bijective)の[同値性](@def-01-01-biconditional)、および $\mathbb{N}$ の無限性を確立する。
3. **可算集合とその特徴づけ:** 可算無限集合・可算集合・非可算集合を定義し、$\mathbb{N}$ の任意の[部分集合](@def-02-01-subset)が可算であることを再帰定理や選択公理を用いずに直接証明したうえで、[単射](@def-03-03-injective-surjective-bijective) $A \to \mathbb{N}$ および（$A \neq \emptyset$ における）[全射](@def-03-03-injective-surjective-bijective) $\mathbb{N} \to A$ による[同値](@def-01-01-biconditional)な特徴づけを導く。
4. **$\mathbb{Z}, \mathbb{N} \times \mathbb{N}, \mathbb{Q}$ の可算性と[可算和](@def-02-04-general-union-intersection):** 明示的な[全単射](@def-03-03-injective-surjective-bijective)（特に**カントールの対関数**）を用いて $\mathbb{Z} \approx \mathbb{N}$ と $\mathbb{N} \times \mathbb{N} \approx \mathbb{N}$ を証明し、さらに[全射像](@def-03-02-image-and-preimage)の可算性と無限性から $\mathbb{Q} \approx \mathbb{N}$ を導いたうえで、[有限直積](@def-02-03-finite-cartesian-product)・有限和・**[可算和](@def-02-04-general-union-intersection)の可算性**（および有限列全体・有限部分集合全体の可算性）を確立する。

---

### 集合の対等

まず、2つの[集合](@def-02-01-set-and-membership)の「大きさが等しい」ことを表す最も基本的な関係——**対等**——を定義しよう。

::: {#def-05-01-equinumerosity}
## 集合の対等
2つの[集合](@def-02-01-set-and-membership) $A, B$ に対し、$A$ から $B$ への**[全単射](@def-03-03-injective-surjective-bijective)** $f: A \to B$ が存在するとき、$A$ と $B$ は**対等**（equinumerous / equipotent、または**同じ濃度をもつ**）であるといい、
$$A \approx B$$ {#eq-05-01-equinumerosity}
と表記する。また、$A$ と $B$ が対等でないこと（すなわち $A$ から $B$ への[全単射](@def-03-03-injective-surjective-bijective)が存在しないこと）を $A \not\approx B$ と書く。
:::

::: {.callout-note}
## 対等の記号について
集合論の文献では、[対等](@def-05-01-equinumerosity)を $A \sim B$ と表記する流儀と $A \approx B$ と表記する流儀の双方が広く用いられる。本書では、4.2 節で導入した一般的な[同値関係](@def-04-02-equivalence-relation)の中置記号 $\sim$ との混同を避けるため、[対等](@def-05-01-equinumerosity)には一貫して **$A \approx B$** を用いる。なお、5.3 節で濃度の大小比較を導入したのちも、$A \approx B$ は「$A$ と $B$ が[同じ濃度](@def-05-01-equinumerosity)をもつこと」を表す基本記号として機能する。
:::

[対等関係](@def-05-01-equinumerosity) $\approx$ は、[同値関係](@def-04-02-equivalence-relation)と同じ3つの法則（[反射律](@def-04-01-fundamental-properties)・[対称律](@def-04-01-fundamental-properties)・[推移律](@def-04-01-fundamental-properties)）を満たし、さらに第2章・第3章で導入した基本的な集合演算とよく整合する。

::: {#prp-05-01-equinumerosity-properties}
## 対等の基本性質と集合演算との整合性
任意の[集合](@def-02-01-set-and-membership) $A, B, C, A', B'$ に対し、以下が成り立つ。

1. **[同値律](@def-04-02-equivalence-relation):**
   * **[反射律](@def-04-01-fundamental-properties):** $A \approx A$
   * **[対称律](@def-04-01-fundamental-properties):** $A \approx B \;\Rightarrow\; B \approx A$
   * **[推移律](@def-04-01-fundamental-properties):** $(A \approx B \land B \approx C) \;\Rightarrow\; A \approx C$
   特に、任意の固定された[集合族](@def-02-04-set-family) $\mathcal{U}$ 上に[制限](@def-04-01-relation-operations)された[二項関係](@def-04-01-binary-relation) $\{(X, Y) \in \mathcal{U} \times \mathcal{U} \mid X \approx Y\}$ は、$\mathcal{U}$ 上の[同値関係](@def-04-02-equivalence-relation)である。
2. **[空集合](@def-02-01-empty-set)および単元集合との[対等](@def-05-01-equinumerosity):**
   * $A \approx \emptyset \;\Longleftrightarrow\; A = \emptyset$
   * 任意の対象 $a, b$ に対し $\{a\} \approx \{b\}$ である。
3. **基本集合演算との整合性:** $A \approx A'$ かつ $B \approx B'$ であると仮定する。このとき次が成り立つ。
   * **(i) [互いに素](@def-02-02-union-intersection)な[和集合](@def-02-02-union-intersection):** $A \cap B = \emptyset$ かつ $A' \cap B' = \emptyset$ ならば、$A \cup B \approx A' \cup B'$。
   * **(ii) [直積集合](@def-02-03-cartesian-product):** $A \times B \approx A' \times B'$。
   * **(iii) [配置集合](@def-03-01-set-of-maps):** $B^A \approx (B')^{A'}$。
   * **(iv) [べき集合](@def-02-03-power-set):** $\mathcal{P}(A) \approx \mathcal{P}(A')$。
:::

::: {.proof}
**(1)** [反射律](@def-04-01-fundamental-properties)・[対称律](@def-04-01-fundamental-properties)・[推移律](@def-04-01-fundamental-properties)を第3章の基本定理から順に確認する。

* **[反射律](@def-04-01-fundamental-properties):** [恒等写像](@def-03-01-basic-maps) $\mathrm{id}_A: A \to A$ は $\mathrm{id}_A \circ \mathrm{id}_A = \mathrm{id}_A$ より自身の[逆写像](@def-03-03-inverses)をもつから、[逆写像の存在と一意性](@thm-03-03-inverse-existence-uniqueness)により[全単射](@def-03-03-injective-surjective-bijective)である。よって $A \approx A$。
* **[対称律](@def-04-01-fundamental-properties):** $A \approx B$ と仮定すると、[全単射](@def-03-03-injective-surjective-bijective) $f: A \to B$ が存在する。[逆写像の存在と一意性](@thm-03-03-inverse-existence-uniqueness)により[逆写像](@def-03-03-inverses) $f^{-1}: B \to A$ が存在し、さらに[逆写像も全単射であること](@prp-03-03-inverse-properties)より $f^{-1}$ も[全単射](@def-03-03-injective-surjective-bijective)である（$(f^{-1})^{-1} = f$）。よって $B \approx A$。
* **[推移律](@def-04-01-fundamental-properties):** $A \approx B$ かつ $B \approx C$ と仮定すると、[全単射](@def-03-03-injective-surjective-bijective) $f: A \to B$ および $g: B \to C$ が存在する。[全単射の合成の性質](@thm-03-03-composition-inj-surj)により、[合成写像](@def-03-03-composition) $g \circ f: A \to C$ も[全単射](@def-03-03-injective-surjective-bijective)である。よって $A \approx C$。

任意の[集合族](@def-02-04-set-family) $\mathcal{U}$ に対し、$\{(X, Y) \in \mathcal{U} \times \mathcal{U} \mid X \approx Y\} \subseteq \mathcal{U} \times \mathcal{U}$ が[反射律](@def-04-01-fundamental-properties)・[対称律](@def-04-01-fundamental-properties)・[推移律](@def-04-01-fundamental-properties)を満たすことは上の3性質から直ちに従う。

**(2)**

* **($A \approx \emptyset \Leftrightarrow A = \emptyset$):** ($\Leftarrow$) は[反射律](@def-04-01-fundamental-properties) $\emptyset \approx \emptyset$ そのものである。($\Rightarrow$) [対偶](@thm-01-02-contrapositive)で示す。$A \neq \emptyset$ と仮定すると、[非空集合から空集合への写像の非存在](@prp-03-01-boundary-maps)より $\emptyset^A = \emptyset$ であり、$A$ から $\emptyset$ への[写像](@def-03-01-map)自体が1つも存在しない。したがって[全単射](@def-03-03-injective-surjective-bijective)も存在せず $A \not\approx \emptyset$ である。
* **($\{a\} \approx \{b\}$):** [定値写像](@def-03-01-basic-maps) $c_b: \{a\} \to \{b\},\; a \mapsto b$ および $c_a: \{b\} \to \{a\},\; b \mapsto a$ は $c_a \circ c_b = \mathrm{id}_{\{a\}}$、$c_b \circ c_a = \mathrm{id}_{\{b\}}$ を満たすから、[逆写像の存在と一意性](@thm-03-03-inverse-existence-uniqueness)により $c_b$ は[全単射](@def-03-03-injective-surjective-bijective)である。よって $\{a\} \approx \{b\}$。

**(3)** 仮定より[全単射](@def-03-03-injective-surjective-bijective) $f: A \to A'$ および $g: B \to B'$ が存在し、[逆写像の存在と一意性](@thm-03-03-inverse-existence-uniqueness)よりそれぞれの[逆写像](@def-03-03-inverses) $f^{-1}: A' \to A$、$g^{-1}: B' \to B$ が存在する。以下、各演算について[全単射](@def-03-03-injective-surjective-bijective)とその[逆写像](@def-03-03-inverses)を明示的に構成する。

* **(i) [互いに素](@def-02-02-union-intersection)な[和集合](@def-02-02-union-intersection):** $A \cap B = \emptyset$ かつ $A' \cap B' = \emptyset$ とする。[包含写像](@def-03-01-basic-maps) $\iota_{A'}: A' \to A' \cup B'$、$\iota_{B'}: B' \to A' \cup B'$ を用いて、2つの[写像](@def-03-01-map) $\iota_{A'} \circ f: A \to A' \cup B'$ および $\iota_{B'} \circ g: B \to A' \cup B'$ を考える。$A \cap B = \emptyset$ であるから[共通部分](@def-02-02-union-intersection)での一致条件は[空虚な真](@prp-02-01-vacuous-quantifiers)として成り立ち、[写像の貼り合わせ](@prp-03-01-gluing-maps)により、
  $$h(x) = \begin{cases} f(x) & (x \in A) \\ g(x) & (x \in B) \end{cases}$$
  を満たす[写像](@def-03-01-map) $h: A \cup B \to A' \cup B'$ がただ一つ存在する。まったく同様に、[包含写像](@def-03-01-basic-maps) $\iota_A: A \to A \cup B$、$\iota_B: B \to A \cup B$ を用いて2つの[写像](@def-03-01-map) $\iota_A \circ f^{-1}: A' \to A \cup B$ および $\iota_B \circ g^{-1}: B' \to A \cup B$ を構成し、$A' \cap B' = \emptyset$ のもとで[写像の貼り合わせ](@prp-03-01-gluing-maps)を適用すると、
  $$k(y) = \begin{cases} f^{-1}(y) & (y \in A') \\ g^{-1}(y) & (y \in B') \end{cases}$$
  を満たす[写像](@def-03-01-map) $k: A' \cup B' \to A \cup B$ を得る。任意の $x \in A \cup B$ に対し、$x \in A$ ならば $h(x) = f(x) \in A'$ ゆえ $k(h(x)) = f^{-1}(f(x)) = x$ であり、$x \in B$ ならば $h(x) = g(x) \in B'$ ゆえ $k(h(x)) = g^{-1}(g(x)) = x$ である。よって[写像の相等条件](@prp-03-01-map-equality)より $k \circ h = \mathrm{id}_{A \cup B}$ である。対称に $h \circ k = \mathrm{id}_{A' \cup B'}$ も成り立つため、[逆写像の存在と一意性](@thm-03-03-inverse-existence-uniqueness)より $h$ は[全単射](@def-03-03-injective-surjective-bijective)であり $A \cup B \approx A' \cup B'$ を得る。
* **(ii) [直積集合](@def-02-03-cartesian-product):** [写像](@def-03-01-map) $\Phi: A \times B \to A' \times B'$ および $\Psi: A' \times B' \to A \times B$ を
  $$\Phi(a, b) = \bigl(f(a), g(b)\bigr), \qquad \Psi(a', b') = \bigl(f^{-1}(a'), g^{-1}(b')\bigr)$$
  と定める（[順序対の相等条件](@thm-02-03-ordered-pair-equality)より well-defined である）。任意の $(a, b) \in A \times B$ に対し $(\Psi \circ \Phi)(a, b) = \bigl(f^{-1}(f(a)), g^{-1}(g(b))\bigr) = (a, b)$、任意の $(a', b') \in A' \times B'$ に対し $(\Phi \circ \Psi)(a', b') = (a', b')$ が成り立つ。よって[逆写像の存在と一意性](@thm-03-03-inverse-existence-uniqueness)により $\Phi$ は[全単射](@def-03-03-injective-surjective-bijective)であり $A \times B \approx A' \times B'$ である。
* **(iii) [配置集合](@def-03-01-set-of-maps):** [写像](@def-03-01-map) $\Theta: B^A \to (B')^{A'}$ および $\Xi: (B')^{A'} \to B^A$ を
  $$\Theta(u) = g \circ u \circ f^{-1}, \qquad \Xi(v) = g^{-1} \circ v \circ f$$
  と定める（任意の $u \in B^A$ に対し $A' \xrightarrow{f^{-1}} A \xrightarrow{u} B \xrightarrow{g} B'$ ゆえ $\Theta(u) \in (B')^{A'}$、同様に $\Xi(v) \in B^A$ であり、[空集合](@def-02-01-empty-set)の場合も含め[合成写像の正当性](@prp-03-03-composition-basic)より well-defined である）。[合成写像の結合法則と単位律](@prp-03-03-composition-basic)より、任意の $u \in B^A$ に対し
  $$(\Xi \circ \Theta)(u) = g^{-1} \circ (g \circ u \circ f^{-1}) \circ f = (g^{-1} \circ g) \circ u \circ (f^{-1} \circ f) = \mathrm{id}_B \circ u \circ \mathrm{id}_A = u$$
  であり、同様に任意の $v \in (B')^{A'}$ に対し $(\Theta \circ \Xi)(v) = v$ である。よって[逆写像の存在と一意性](@thm-03-03-inverse-existence-uniqueness)より $\Theta$ は[全単射](@def-03-03-injective-surjective-bijective)であり $B^A \approx (B')^{A'}$ を得る。
* **(iv) [べき集合](@def-02-03-power-set):** [写像](@def-03-01-map) $\widehat{f}: \mathcal{P}(A) \to \mathcal{P}(A')$ および $\widehat{f^{-1}}: \mathcal{P}(A') \to \mathcal{P}(A)$ を[部分集合の像](@def-03-02-image-and-preimage)によって
  $$\widehat{f}(S) = f(S) \quad (S \subseteq A), \qquad \widehat{f^{-1}}(T) = f^{-1}(T) \quad (T \subseteq A')$$
  と定める（[逆写像による像と逆像の一致](@prp-03-03-inverse-properties)より $f^{-1}(T)$ は[逆写像](@def-03-03-inverses) $f^{-1}$ による[像](@def-03-02-image-and-preimage)かつ $f$ による[逆像](@def-03-02-image-and-preimage)に一致する）。[合成写像による像の公式](@prp-03-03-composition-image-preimage)と[像の定義](@def-03-02-image-and-preimage)・[恒等写像の定義](@def-03-01-basic-maps)より、任意の $S \in \mathcal{P}(A)$ に対し $(\widehat{f^{-1}} \circ \widehat{f})(S) = (f^{-1} \circ f)(S) = \mathrm{id}_A(S) = S$、任意の $T \in \mathcal{P}(A')$ に対し $(\widehat{f} \circ \widehat{f^{-1}})(T) = (f \circ f^{-1})(T) = \mathrm{id}_{A'}(T) = T$ が成り立つ。よって[逆写像の存在と一意性](@thm-03-03-inverse-existence-uniqueness)より $\widehat{f}$ は[全単射](@def-03-03-injective-surjective-bijective)であり $\mathcal{P}(A) \approx \mathcal{P}(A')$ を得る。
:::

::: {.callout-note}
## 注意：なぜ「すべての集合の全体の上での同値関係」とは言えないのか？
4.2 節で定義した[同値関係](@def-04-02-equivalence-relation)は、固定された[台集合](@def-04-01-binary-relation) $X$ 上の[二項関係](@def-04-01-binary-relation) $R \subseteq X \times X$ である。一方、2.1 節のコラム（ラッセルのパラドックス）で確認したとおり、「すべての[集合](@def-02-01-set-and-membership)を集めた全体」は[集合](@def-02-01-set-and-membership)をなさない。そのため、[対等](@def-05-01-equinumerosity) $\approx$ は「すべての[集合](@def-02-01-set-and-membership)からなる[台集合](@def-04-01-binary-relation)上の[同値関係](@def-04-02-equivalence-relation)」として扱うことはできず、任意の固定された[集合族](@def-02-04-set-family) $\mathcal{U}$（たとえば $\mathcal{P}(U)$ など）の上に[制限](@def-04-01-relation-operations)したときに初めて 4.2 節の厳密な意味での[同値関係](@def-04-02-equivalence-relation)となる。もっとも、任意の[集合](@def-02-01-set-and-membership) $A, B, C$ に対して[反射律](@def-04-01-fundamental-properties)・[対称律](@def-04-01-fundamental-properties)・[推移律](@def-04-01-fundamental-properties)（[同値律](@def-04-02-equivalence-relation)）が成り立つため、日常の議論では[同値関係](@def-04-02-equivalence-relation)とまったく同様に扱える。

また、[互いに素な和と対等の整合性](@prp-05-01-equinumerosity-properties)において**「[互いに素](@def-02-02-union-intersection)」という仮定 $A \cap B = \emptyset,\; A' \cap B' = \emptyset$ は本質的**である。たとえば $A = A' = \{1, 2\}$、$B = \{2, 3\}$、$B' = \{3, 4\}$ とすると $A \approx A'$ かつ $B \approx B'$ であるが、$A \cup B = \{1, 2, 3\}$ と $A' \cup B' = \{1, 2, 3, 4\}$ は[対等](@def-05-01-equinumerosity)ではない（前者の元は3個、後者の元は4個で、$3 \neq 4$）。
:::

---

### 有限集合と無限集合

高校数学やこれまでの章では「有限集合」を直感的な意味で用いてきたが、ここに[対等関係](@def-05-01-equinumerosity) $\approx$ を用いて**有限集合**と**無限集合**を完全に厳密に定義しよう。

::: {#def-05-01-finite-and-infinite}
## 標準有限集合・有限集合・無限集合
各非負整数 $n \in \mathbb{N}_0 = \{0, 1, 2, \dots\}$ に対し、**標準有限集合** $I_n$ を
$$I_n = \{k \in \mathbb{N} \mid 1 \le k \le n\} = \{1, 2, \dots, n\} \quad (n \in \mathbb{N}), \qquad I_0 = \emptyset$$ {#eq-05-01-standard-finite-set}
によって定める（$I_n$ は $1$ 以上 $n$ 以下の自然数全体であり、$n = 0$ のときは[空集合](@def-02-01-empty-set) $\emptyset$ である）。

[集合](@def-02-01-set-and-membership) $A$ について、
1. ある $n \in \mathbb{N}_0$ が存在して $A \approx I_n$ が成り立つとき、$A$ を**有限集合**（finite set）という。
2. $A$ が有限集合でないとき——すなわち、すべての $n \in \mathbb{N}_0$ に対して $A \not\approx I_n$ であるとき——$A$ を**無限集合**（infinite set）という。
:::

「$A \approx I_m$ かつ $A \approx I_n$ ならば必ず $m = n$ である（すなわち[有限集合](@def-05-01-finite-and-infinite)の元の個数がただ一つに定まる）」という事実は直感的には当たり前に見えるが、厳密な数学では証明すべき定理である。この核心を支えるのが、組合せ論でも名高い**鳩の巣原理**（pigeonhole principle）である。

::: {#lem-05-01-pigeonhole-and-finite-subsets}
## 鳩の巣原理と標準有限集合の部分集合
任意の $m, n \in \mathbb{N}_0$ に対し、以下が成り立つ。

1. **鳩の巣原理（[単射](@def-03-03-injective-surjective-bijective)版）:** [単射](@def-03-03-injective-surjective-bijective) $f: I_m \to I_n$ が存在するならば、$m \le n$ である（[対偶](@thm-01-02-contrapositive)：$m > n$ ならば $I_m$ から $I_n$ への[単射](@def-03-03-injective-surjective-bijective)は存在しない）。
2. **[標準有限集合](@def-05-01-finite-and-infinite)の[部分集合](@def-02-01-subset):** 任意の[部分集合](@def-02-01-subset) $S \subseteq I_n$ に対し、ある $k \in \mathbb{N}_0$ が存在して $k \le n$ かつ $S \approx I_k$ が成り立つ。さらに $S \subsetneq I_n$（[真部分集合](@def-02-01-subset)）ならば $k < n$ である。
:::

::: {.proof}
**(1)** $n \in \mathbb{N}_0$ に関する[数学的帰納法](@prp-01-04-mathematical-induction)（$n = 0$ を基底とし、$n \ge 0$ から $n + 1$ へ進めるという $0$ 開始版）によって、[述語](@def-01-03-predicate)
$$P(n) \;\colon\; \forall m \in \mathbb{N}_0,\; \bigl((\exists f: I_m \to I_n,\; f \text{ は単射}) \Rightarrow m \le n\bigr)$$
を証明する。

* **[基底段階](@prp-01-04-mathematical-induction)（$n = 0$）:** $I_0 = \emptyset$ であり、[単射](@def-03-03-injective-surjective-bijective) $f: I_m \to \emptyset$ が存在すると仮定する。もし $m \ge 1$ ならば $1 \in I_m$ より $I_m \neq \emptyset$ であるから、[非空集合から空集合への写像の非存在](@prp-03-01-boundary-maps)により $\emptyset^{I_m} = \emptyset$ となり、[写像](@def-03-01-map) $f$ の存在に[矛盾](@def-01-02-tautology-contradiction)する。よって $m = 0 \le 0$ であり、$P(0)$ が成り立つ。
* **[帰納段階](@prp-01-04-mathematical-induction):** $n \in \mathbb{N}_0$ を任意に固定し、$P(n)$ が成り立つと仮定する。任意の $m \in \mathbb{N}_0$ と[単射](@def-03-03-injective-surjective-bijective) $f: I_m \to I_{n+1}$ をとる。$m = 0$ ならば $0 \le n + 1$ が直ちに成り立つ。そこで $m \ge 1$ と仮定する（したがって $m - 1 \in \mathbb{N}_0$ かつ $I_m = I_{m-1} \cup \{m\}$ である）。[排中律](@thm-01-02-basic-laws)により、$n + 1 \in \operatorname{Im}(f)$ か否かで[場合分け](@thm-01-04-inference-laws)する。
  * **場合1（$n + 1 \notin \operatorname{Im}(f)$ のとき）:** すべての $k \in I_m$ に対し $f(k) \in I_{n+1} \setminus \{n + 1\} = I_n$ が成り立つ。したがって $f$ の[終域](@def-03-01-map)を $I_n$ に狭めた[写像](@def-03-01-map) $g: I_m \to I_n,\; k \mapsto f(k)$ が well-defined に定まり、$f$ が[単射](@def-03-03-injective-surjective-bijective)であることから $g$ も[単射](@def-03-03-injective-surjective-bijective)である。[帰納法の仮定](@prp-01-04-mathematical-induction) $P(n)$ を $g$ に適用すると $m \le n < n + 1$ を得る。
  * **場合2（$n + 1 \in \operatorname{Im}(f)$ のとき）:** ある $k_0 \in I_m$ が存在して $f(k_0) = n + 1$ である。ここで $I_m$ 上で $k_0$ と $m$ を入れ替える[写像](@def-03-01-map) $\tau: I_m \to I_m$ を、
    $$\tau(k) = \begin{cases} m & (k = k_0) \\ k_0 & (k = m) \\ k & (k \in I_m \setminus \{k_0, m\}) \end{cases}$$
    と定める（$k_0 = m$ のときは $\tau = \mathrm{id}_{I_m}$ となる）。容易に確かめられるとおり $\tau \circ \tau = \mathrm{id}_{I_m}$ であるから、[逆写像の存在と一意性](@thm-03-03-inverse-existence-uniqueness)により $\tau$ は[全単射](@def-03-03-injective-surjective-bijective)であり、[合成写像](@def-03-03-composition) $f' = f \circ \tau: I_m \to I_{n+1}$ は[単射](@def-03-03-injective-surjective-bijective)（[単射の合成](@thm-03-03-composition-inj-surj)）かつ $f'(m) = f(\tau(m)) = f(k_0) = n + 1$ を満たす。よって任意の $k \in I_{m-1}$ に対して $k \neq m$ ゆえ $f'$ の[単射性](@def-03-03-injective-surjective-bijective)から $f'(k) \neq f'(m) = n + 1$、すなわち $f'(k) \in I_{n+1} \setminus \{n + 1\} = I_n$ である。したがって、[制限](@def-03-01-restriction-and-extension) $f'|_{I_{m-1}}: I_{m-1} \to I_{n+1}$ の[終域](@def-03-01-map)を $I_n$ に狭めた[写像](@def-03-01-map) $h: I_{m-1} \to I_n,\; k \mapsto f'(k)$ が well-defined に定まり、$f'$ の[単射性](@def-03-03-injective-surjective-bijective)から $h$ も[単射](@def-03-03-injective-surjective-bijective)である。[帰納法の仮定](@prp-01-04-mathematical-induction) $P(n)$ を $h$ に適用すると $m - 1 \le n$、すなわち $m \le n + 1$ を得る。

以上より $P(n + 1)$ が成り立ち、[数学的帰納法](@prp-01-04-mathematical-induction)によってすべての $n \in \mathbb{N}_0$ で (1) が証明された。

**(2)** 同じく $n \in \mathbb{N}_0$ に関する[数学的帰納法](@prp-01-04-mathematical-induction)で、[述語](@def-01-03-predicate)
$$Q(n) \;\colon\; \forall S \subseteq I_n,\; \exists k \in \mathbb{N}_0,\; \bigl(k \le n \land S \approx I_k \land (S \subsetneq I_n \Rightarrow k < n)\bigr)$$
を証明する。

* **[基底段階](@prp-01-04-mathematical-induction)（$n = 0$）:** $I_0 = \emptyset$ の[部分集合](@def-02-01-subset)は $S = \emptyset = I_0$ のみであり（[空集合の最小性](@prp-02-01-empty-set-properties)と[反対称律](@prp-02-01-inclusion-properties)）、$k = 0$ とおけば $0 \le 0$ かつ $S \approx I_0$ であり、[真部分集合](@def-02-01-subset)は存在しないため $S \subsetneq I_0 \Rightarrow 0 < 0$ も[空虚な真](@prp-02-01-vacuous-quantifiers)として成り立つ。
* **[帰納段階](@prp-01-04-mathematical-induction):** $n \in \mathbb{N}_0$ を任意に固定し、$Q(n)$ が成り立つと仮定する。任意の[部分集合](@def-02-01-subset) $S \subseteq I_{n+1}$ をとり、$S' = S \cap I_n \subseteq I_n$ とおく。[帰納法の仮定](@prp-01-04-mathematical-induction) $Q(n)$ より、ある $k' \in \mathbb{N}_0$（$k' \le n$）が存在して $S' \approx I_{k'}$ であり、さらに $S' \subsetneq I_n$ ならば $k' < n$ である。ここで $n + 1 \in S$ か否かで[場合分け](@thm-01-04-inference-laws)する。
  * **場合1（$n + 1 \notin S$ のとき）:** $S \subseteq I_{n+1} \setminus \{n + 1\} = I_n$ であるから $S = S' \approx I_{k'}$ である。$k = k'$ とおくと $k = k' \le n < n + 1$ であり（$S \subsetneq I_{n+1}$ のときも自動的に $k < n + 1$）、条件を満たす。
  * **場合2（$n + 1 \in S$ のとき）:** $S = S' \cup \{n + 1\}$ かつ $S' \cap \{n + 1\} = \emptyset$（$S' \subseteq I_n$ ゆえ）である。一方 $I_{k'+1} = I_{k'} \cup \{k' + 1\}$ かつ $I_{k'} \cap \{k' + 1\} = \emptyset$ である。$S' \approx I_{k'}$ かつ $\{n + 1\} \approx \{k' + 1\}$（[空集合・単元集合との対等](@prp-05-01-equinumerosity-properties)）であるから、[互いに素な和と対等の整合性](@prp-05-01-equinumerosity-properties)により $S \approx I_{k'+1}$ を得る。$k = k' + 1$ とおけば $k \le n + 1$ である。さらに $S \subsetneq I_{n+1}$ ならば、$n + 1 \in S$ であるから $I_n$ の中に $S$ に属さない元が存在し、$S' = S \cap I_n \subsetneq I_n$ となる。したがって[帰納法の仮定](@prp-01-04-mathematical-induction)より $k' < n$ であり、$k = k' + 1 < n + 1$ が成り立つ。

以上より $Q(n + 1)$ が成り立ち、[数学的帰納法](@prp-01-04-mathematical-induction)によって (2) が証明された。
:::

[鳩の巣原理と標準有限集合の部分集合に関する補題](@lem-05-01-pigeonhole-and-finite-subsets)を用いると、[有限集合](@def-05-01-finite-and-infinite)のあらゆる基本性質——そして $\mathbb{N}$ が[無限集合](@def-05-01-finite-and-infinite)であること——が一気に、しかも完全に厳密に導かれる。

::: {#thm-05-01-finite-set-properties}
## 有限集合の元の個数と基本性質
以下が成り立つ。

1. **元の個数の一意性（well-defined 性）:** 任意の $m, n \in \mathbb{N}_0$ に対し、$I_m \approx I_n \Leftrightarrow m = n$ である。したがって、任意の[有限集合](@def-05-01-finite-and-infinite) $A$ に対し $A \approx I_n$ を満たす非負整数 $n \in \mathbb{N}_0$ は**ただ一つ**定まる。この唯一の $n$ を $A$ の**元の個数**（有限濃度）といい、$|A|$ と表記する（$|A| = 0 \Leftrightarrow A = \emptyset$）。また、[有限集合](@def-05-01-finite-and-infinite) $A, B$ に対し $A \approx B \Leftrightarrow |A| = |B|$ である。
2. **[部分集合](@def-02-01-subset)の[有限性](@def-05-01-finite-and-infinite)と[真部分集合](@def-02-01-subset)との[非対等性](@def-05-01-equinumerosity):** [有限集合](@def-05-01-finite-and-infinite) $A$ の任意の[部分集合](@def-02-01-subset) $B \subseteq A$ は[有限集合](@def-05-01-finite-and-infinite)であり、$|B| \le |A|$ が成り立つ。さらに、
   $$B \subsetneq A \;\Longleftrightarrow\; |B| < |A|$$ {#eq-05-01-proper-subset-size}
   が成り立つ。特に、**[有限集合](@def-05-01-finite-and-infinite)は自身のどの[真部分集合](@def-02-01-subset)とも[対等](@def-05-01-equinumerosity)にならない**（$B \subsetneq A \Rightarrow B \not\approx A$）。
3. **有限和の[有限性](@def-05-01-finite-and-infinite)と加法性:** $A, B$ がともに[有限集合](@def-05-01-finite-and-infinite)ならば、[和集合](@def-02-02-union-intersection) $A \cup B$ も[有限集合](@def-05-01-finite-and-infinite)であり、
   * $A \cap B = \emptyset$ のとき $|A \cup B| = |A| + |B|$（特に $x \notin A$ のとき $|A \cup \{x\}| = |A| + 1$）。
   * 一般の[有限集合](@def-05-01-finite-and-infinite) $A, B$ に対し $|A \cup B| \le |A| + |B|$。
4. **同じ元の個数をもつ[有限集合](@def-05-01-finite-and-infinite)間の[写像](@def-03-01-map):** $|A| = |B|$ を満たす[有限集合](@def-05-01-finite-and-infinite) $A, B$ の間の[写像](@def-03-01-map) $f: A \to B$ について、次の3条件は互いに[同値](@def-01-01-biconditional)である。
   $$\text{(a) } f \text{ は単射} \;\Longleftrightarrow\; \text{(b) } f \text{ は全射} \;\Longleftrightarrow\; \text{(c) } f \text{ は全単射}$$ {#eq-05-01-finite-inj-surj-bij}
5. **自然数集合 $\mathbb{N}$ の[無限性](@def-05-01-finite-and-infinite):** 自然数全体の[集合](@def-02-01-set-and-membership) $\mathbb{N}$ は**[無限集合](@def-05-01-finite-and-infinite)**である。
:::

::: {.proof}
**(1)** まず $I_m \approx I_n \Leftrightarrow m = n$ を示す。($\Leftarrow$) $m = n$ ならば $I_m = I_n$ であるから、[対等の同値律](@prp-05-01-equinumerosity-properties)より $I_m \approx I_n$ である。($\Rightarrow$) $I_m \approx I_n$ と仮定すると、[全単射](@def-03-03-injective-surjective-bijective)（特に[単射](@def-03-03-injective-surjective-bijective)）$f: I_m \to I_n$ およびその[逆写像](@def-03-03-inverses)（[単射](@def-03-03-injective-surjective-bijective)）$f^{-1}: I_n \to I_m$ が存在するから、[鳩の巣原理](@lem-05-01-pigeonhole-and-finite-subsets)を双方に適用して $m \le n$ かつ $n \le m$、すなわち $m = n$ を得る。よって[有限集合](@def-05-01-finite-and-infinite) $A$ が $A \approx I_m$ かつ $A \approx I_n$ を満たせば、[対等の同値律](@prp-05-01-equinumerosity-properties)より $I_m \approx I_n$ ゆえ $m = n$ となり、$|A|$ はただ一つ定まる。また $|A| = 0 \Leftrightarrow A \approx I_0 = \emptyset \Leftrightarrow A = \emptyset$（[空集合・単元集合との対等](@prp-05-01-equinumerosity-properties)）であり、$A \approx B \Leftrightarrow I_{|A|} \approx I_{|B|} \Leftrightarrow |A| = |B|$ も[推移律](@prp-05-01-equinumerosity-properties)・[対称律](@prp-05-01-equinumerosity-properties)より直ちに従う。

**(2)** $A$ を[有限集合](@def-05-01-finite-and-infinite)、$n = |A|$ とし、[全単射](@def-03-03-injective-surjective-bijective) $\alpha: A \to I_n$ をとる。任意の[部分集合](@def-02-01-subset) $B \subseteq A$ に対し、[像](@def-03-02-image-and-preimage) $S = \alpha(B) \subseteq I_n$ を考える。$\alpha$ の[制限](@def-03-01-restriction-and-extension)の[終域](@def-03-01-map)を $S$ に絞った[写像](@def-03-01-map) $\alpha_B: B \to S,\; b \mapsto \alpha(b)$ は、$\alpha$ が[単射](@def-03-03-injective-surjective-bijective)ゆえ[単射](@def-03-03-injective-surjective-bijective)であり[像](@def-03-02-image-and-preimage)の定義より[全射](@def-03-03-injective-surjective-bijective)であるから[全単射](@def-03-03-injective-surjective-bijective)である。すなわち $B \approx S$。ここで[標準有限集合の部分集合に関する補題](@lem-05-01-pigeonhole-and-finite-subsets)により、ある $k \in \mathbb{N}_0$（$k \le n$）が存在して $S \approx I_k$ である。[推移律](@def-04-01-fundamental-properties)より $B \approx I_k$ となるから $B$ は[有限集合](@def-05-01-finite-and-infinite)であり、$|B| = k \le n = |A|$ を得る。

さらに @eq-05-01-proper-subset-size を示す。($\Rightarrow$) $B \subsetneq A$ と仮定すると、ある $a_0 \in A \setminus B$ が存在する。$\alpha$ は[単射](@def-03-03-injective-surjective-bijective)であるから $\alpha(a_0) \notin \alpha(B) = S$（実際、$\alpha(a_0) = \alpha(b)$ なる $b \in B$ があれば $a_0 = b \in B$ となり[矛盾](@def-01-02-tautology-contradiction)する）。よって $S \subsetneq I_n$ であり、[標準有限集合の部分集合に関する補題](@lem-05-01-pigeonhole-and-finite-subsets)より $|B| = k < n = |A|$ を得る。($\Leftarrow$) $|B| < |A|$ ならば $|B| \neq |A|$ であるから $B \neq A$ であり、$B \subseteq A$ とあわせて $B \subsetneq A$ である。最後に、$B \subsetneq A$ のとき $|B| < |A|$ ゆえ $|B| \neq |A|$ となり、(1) より $B \not\approx A$ を得る。

**(3)** まず $A \cap B = \emptyset$ の場合を示す。$m = |A|,\; n = |B|$ とおくと $A \approx I_m,\; B \approx I_n$ である。[集合](@def-02-01-set-and-membership) $J = \{m + k \mid k \in I_n\} = \{j \in \mathbb{N} \mid m + 1 \le j \le m + n\}$ をとる（$n = 0$ のときは $J = \emptyset$）。[写像](@def-03-01-map) $I_n \to J,\; k \mapsto m + k$ は[逆写像](@def-03-03-inverses) $j \mapsto j - m$ をもつため[全単射](@def-03-03-injective-surjective-bijective)であり、$I_n \approx J$、したがって[推移律](@def-04-01-fundamental-properties)より $B \approx J$ である。また $I_m \cap J = \emptyset$ かつ $I_m \cup J = I_{m+n}$ であるから、[互いに素な和と対等の整合性](@prp-05-01-equinumerosity-properties)により
$$A \cup B \approx I_m \cup J = I_{m+n}$$
を得る。よって $A \cup B$ は[有限集合](@def-05-01-finite-and-infinite)であり、$|A \cup B| = m + n = |A| + |B|$ である。特に $x \notin A$ のとき $A \cap \{x\} = \emptyset$ かつ $|\{x\}| = 1$（$\{x\} \approx \{1\} = I_1$）より $|A \cup \{x\}| = |A| + 1$ を得る。

一般の[有限集合](@def-05-01-finite-and-infinite) $A, B$ については、[差集合](@def-02-02-difference)を用いて $A \cup B = A \cup (B \setminus A)$ と表せ、しかも $A \cap (B \setminus A) = \emptyset$ である（[差集合の定義](@def-02-02-difference)）。$B \setminus A \subseteq B$ であるから (2) により $B \setminus A$ は[有限集合](@def-05-01-finite-and-infinite)かつ $|B \setminus A| \le |B|$ であり、上の[互いに素](@def-02-02-union-intersection)な場合の結果を適用すると $A \cup B$ は[有限集合](@def-05-01-finite-and-infinite)かつ $|A \cup B| = |A| + |B \setminus A| \le |A| + |B|$ を得る。

**(4)** (c) $\Rightarrow$ (a) および (c) $\Rightarrow$ (b) は[全単射の定義](@def-03-03-injective-surjective-bijective)そのものである。よって (a) $\Rightarrow$ (b)（これにより (a) $\Rightarrow$ (c)）および (b) $\Rightarrow$ (c) を示せばよい。$n = |A| = |B|$ とおく。

* **【(a) $\Rightarrow$ (b)】** $f: A \to B$ が[単射](@def-03-03-injective-surjective-bijective)であると仮定する。$f$ の[終域](@def-03-01-map)を[値域](@def-03-01-map) $\operatorname{Im}(f) \subseteq B$ に絞った[写像](@def-03-01-map) $f_0: A \to \operatorname{Im}(f),\; a \mapsto f(a)$ は[単射](@def-03-03-injective-surjective-bijective)かつ[全射](@def-03-03-injective-surjective-bijective)（すなわち[全単射](@def-03-03-injective-surjective-bijective)）であるから、$A \approx \operatorname{Im}(f)$ である。よって (1) より $\operatorname{Im}(f)$ は[有限集合](@def-05-01-finite-and-infinite)かつ $|\operatorname{Im}(f)| = |A| = |B|$ である。もし $\operatorname{Im}(f) \subsetneq B$ ならば (2) より $|\operatorname{Im}(f)| < |B|$ となり[矛盾](@def-01-02-tautology-contradiction)する。したがって $\operatorname{Im}(f) = B$ であり、[全射の特徴づけ](@prp-03-03-fiber-characterization)より $f$ は[全射](@def-03-03-injective-surjective-bijective)である。
* **【(b) $\Rightarrow$ (c)】** $f: A \to B$ が[全射](@def-03-03-injective-surjective-bijective)であると仮定する。$A \approx I_n$ より[全単射](@def-03-03-injective-surjective-bijective) $\alpha: A \to I_n$ を1つ固定する。任意の $y \in B$ に対し、$f$ の[全射性](@def-03-03-injective-surjective-bijective)より[ファイバー](@def-03-02-image-and-preimage) $f^{-1}(\{y\}) \subseteq A$ は空でない（[全射の特徴づけ](@prp-03-03-fiber-characterization)）。よって[像](@def-03-02-image-and-preimage) $\alpha\bigl(f^{-1}(\{y\})\bigr) \subseteq I_n \subseteq \mathbb{N}$ も空でない（[像の空集合判定](@prp-03-02-basic-properties)）。自然数全体の[集合](@def-02-01-set-and-membership) $(\mathbb{N}, \le)$ の[整列性](@thm-04-04-natural-numbers-well-ordering)により、この空でない[部分集合](@def-02-01-subset)は[最小元](@def-04-04-max-min-maximal-minimal) $k_y = \min \alpha\bigl(f^{-1}(\{y\})\bigr) \in I_n$ をただ一つもつ。そこで[写像](@def-03-01-map) $h: B \to A$ を
  $$h(y) = \alpha^{-1}(k_y) \qquad (y \in B)$$
  と定める。任意の $y \in B$ に対し $k_y \in \alpha\bigl(f^{-1}(\{y\})\bigr)$ より $h(y) = \alpha^{-1}(k_y) \in f^{-1}(\{y\})$、すなわち $f(h(y)) = y$ であるから、$f \circ h = \mathrm{id}_B$ が成り立つ（$h$ は $f$ の[右逆写像](@def-03-03-inverses)であり、逆に $f$ は $h$ の[左逆写像](@def-03-03-inverses)である）。[左逆写像と単射の関係](@prp-03-03-one-sided-inverses)により $h: B \to A$ は**[単射](@def-03-03-injective-surjective-bijective)**である。ここで $|B| = |A|$ であるから、すでに証明した【(a) $\Rightarrow$ (b)】を[写像](@def-03-01-map) $h: B \to A$ に適用すると $h$ は[全射](@def-03-03-injective-surjective-bijective)でもあり、したがって**[全単射](@def-03-03-injective-surjective-bijective)**である。[逆写像の存在と一意性](@thm-03-03-inverse-existence-uniqueness)により $h$ は[逆写像](@def-03-03-inverses) $h^{-1}: A \to B$ をもち、[合成写像の結合法則と単位律](@prp-03-03-composition-basic)から
  $$f = f \circ \mathrm{id}_A = f \circ (h \circ h^{-1}) = (f \circ h) \circ h^{-1} = \mathrm{id}_B \circ h^{-1} = h^{-1}$$
  を得る。[全単射](@def-03-03-injective-surjective-bijective)の[逆写像](@def-03-03-inverses) $h^{-1}$ は[全単射](@def-03-03-injective-surjective-bijective)であるから、$f = h^{-1}$ は[全単射](@def-03-03-injective-surjective-bijective)である。

**(5)** 自然数集合 $\mathbb{N}$ とその[真部分集合](@def-02-01-subset) $\mathbb{N} \setminus \{1\} = \{2, 3, 4, \dots\} \subsetneq \mathbb{N}$ の間の[写像](@def-03-01-map)
$$s: \mathbb{N} \to \mathbb{N} \setminus \{1\}, \qquad s(n) = n + 1$$
を考える。任意の $m \in \mathbb{N} \setminus \{1\}$ は $m \ge 2$ ゆえ $m - 1 \in \mathbb{N}$ であり、$t: \mathbb{N} \setminus \{1\} \to \mathbb{N},\; m \mapsto m - 1$ が well-defined に定まって $t \circ s = \mathrm{id}_{\mathbb{N}}$、$s \circ t = \mathrm{id}_{\mathbb{N} \setminus \{1\}}$ を満たす。よって[逆写像の存在と一意性](@thm-03-03-inverse-existence-uniqueness)により $s$ は[全単射](@def-03-03-injective-surjective-bijective)であり、$\mathbb{N} \approx \mathbb{N} \setminus \{1\}$ が成り立つ。したがって (2) の[対偶](@thm-01-02-contrapositive)より $\mathbb{N}$ は[有限集合](@def-05-01-finite-and-infinite)ではない、すなわち**[無限集合](@def-05-01-finite-and-infinite)**である。
:::

::: {.callout-note}
## 補足：デデキント無限と第6章への予告
[部分集合の有限性と元の個数の比較](@thm-05-01-finite-set-properties)で見たように、[有限集合](@def-05-01-finite-and-infinite)は決して自身の[真部分集合](@def-02-01-subset)と[対等](@def-05-01-equinumerosity)にならない。逆に、「**自身の[真部分集合](@def-02-01-subset)と[対等](@def-05-01-equinumerosity)になる[集合](@def-02-01-set-and-membership)**（$\exists B \subsetneq A,\; B \approx A$）」のことを**デデキント無限集合**（Dedekind-infinite set）という。

[有限集合とその真部分集合との非対等性](@thm-05-01-finite-set-properties)の[対偶](@thm-01-02-contrapositive)より、**すべてのデデキント無限集合は[無限集合](@def-05-01-finite-and-infinite)である**（選択公理なしで成立）。では逆に、「**すべての[無限集合](@def-05-01-finite-and-infinite)はデデキント無限集合か？**（すなわち、任意の[無限集合](@def-05-01-finite-and-infinite)は $\mathbb{N}$ と[対等](@def-05-01-equinumerosity)な[部分集合](@def-02-01-subset)を含むか？）」という問いはどうだろうか。

直感的には、[無限集合](@def-05-01-finite-and-infinite) $A$ から元を1つ取り出して $a_1$ とし、残りの $A \setminus \{a_1\}$（まだ空でない）から $a_2$ を取り出し、……と無限回繰り返せば可算無限部分集合 $\{a_1, a_2, a_3, \dots\} \subseteq A$ が得られそうに思える。しかし、このように**直前の選択結果に依存して次の[集合](@def-02-01-set-and-membership)から元を選び続ける操作**をそのまま正当化するには、一般の可算選択公理（独立な可算族からの同時選択）とは区別される**従属選択公理**（Axiom of Dependent Choice, $\mathrm{DC}$）型の原理が関わる。一方、各 $n \in \mathbb{N}$ に対する[単射](@def-03-03-injective-surjective-bijective)の[集合](@def-02-01-set-and-membership) $\{f: I_n \to A \mid f \text{ は単射}\}$ の族を用いる工夫をすれば、**可算選択公理**（$\mathrm{AC}_\omega$）からも「すべての[無限集合](@def-05-01-finite-and-infinite)はデデキント無限である」ことが導かれる（すなわち $\mathrm{AC}_\omega$ は[十分条件](@def-01-02-necessary-sufficient)である）。

他方で、ZF が無矛盾であるという仮定のもとでは、「すべての[無限集合](@def-05-01-finite-and-infinite)はデデキント無限である」という[命題](@def-01-01-proposition)は選択公理を含まない公理系 ZF のみからは証明できないと同時に、**可算選択公理 $\mathrm{AC}_\omega$ そのものより真に弱い**ことも知られている（したがって $\mathrm{AC}_\omega$ が[必要条件](@def-01-02-necessary-sufficient)というわけではない）。第6章 6.1 節では、選択公理および可算選択公理を正式に導入したうえで、この[命題](@def-01-01-proposition)の導出と位置づけを改めて整理する。
:::

![有限集合の鳩の巣原理、無限集合の真部分集合との対等、および整数集合 Z と自然数集合 N の全単射](../../assets/figures/fig-05-01-equinumerosity-and-hilbert.svg){#fig-05-01-equinumerosity-and-hilbert}

<!-- FIGURE_SPEC
id: fig-05-01-equinumerosity-and-hilbert
output: assets/figures/fig-05-01-equinumerosity-and-hilbert.svg
type: svg
size: 960x440
description: |
  3パネル横並び構成で、有限集合と無限集合の決定的違いおよび Z ≈ N の構成を視覚化する。
  左パネル「(a) 鳩の巣原理（有限集合）」:
    左に I_4 = {1, 2, 3, 4} の4点、右に I_3 = {1, 2, 3} の3点を縦に並べ、写像 f: I_4 → I_3 の矢印を描く（1→1, 2→2, 3→3, 4→3）。
    右側の点 3 に2本の矢印が衝突する箇所を赤丸で強調し、「m > n のとき単射は存在しない（必ず衝突）」と赤系注記。
  中央パネル「(b) 無限集合と真部分集合の対等（ヒルベルトのホテル）」:
    上下2段に無限列を描き、上段の ℕ = {1, 2, 3, 4, 5, …} から下段の ℕ \ {1} = {2, 3, 4, 5, 6, …} へ斜め右下の青矢印 s(n) = n + 1 を描く。
    下段の左端に空いた 1 号室（白抜き点線丸「空き: 1」）を示し、「全体 ℕ と真部分集合 ℕ \ {1} が全単射で対応（有限集合では不可能）」と注記。
  右パネル「(c) ℤ ≈ ℕ の交互配置（全単射 f）」:
    中央に整数直線 …, -3, -2, -1, 0, 1, 2, 3, … を描き、0 を起点に 0 → 1 → -1 → 2 → -2 → 3 → -3 → … と左右交互に広がる螺旋／ジグザグの緑矢印を描いて、各整数の上に自然数番号 1, 2, 3, 4, 5, 6, 7, … を対応づけて表示する。
    下部に式「f(n) = 2n (n > 0), 1 - 2n (n ≤ 0)」を添える。
labels:
  - "(a) 鳩の巣原理: I_4 → I_3"
  - "(b) ℕ ≈ ℕ \\ {1}（ヒルベルトのホテル）"
  - "(c) ℤ ≈ ℕ の交互列挙"
  - "衝突（非単射）"
  - "s(n) = n + 1"
  - "空き: 1"
  - "f(n) = 2n (n > 0), 1 - 2n (n ≤ 0)"
style_notes: "白背景、クリーンな学術図表スタイル。有限の衝突は赤、無限シフトは青、Z の交互列挙は緑で色分けし、ラベルと矢印が重ならないよう十分な余白を確保する。"
-->

[有限集合](@def-05-01-finite-and-infinite)の[鳩の巣原理](@lem-05-01-pigeonhole-and-finite-subsets)と、[無限集合](@def-05-01-finite-and-infinite)における「[真部分集合](@def-02-01-subset)との[対等](@def-05-01-equinumerosity)（ヒルベルトの無限ホテル）」、および次項以降で扱う $\mathbb{Z} \approx \mathbb{N}$ の対応構造を @fig-05-01-equinumerosity-and-hilbert に示した。

---

### 可算集合とその特徴づけ

自然数全体の[集合](@def-02-01-set-and-membership) $\mathbb{N}$ は、最も基本的な[無限集合](@def-05-01-finite-and-infinite)である。$\mathbb{N}$ と[対等](@def-05-01-equinumerosity)な[集合](@def-02-01-set-and-membership)、およびそれを[有限集合](@def-05-01-finite-and-infinite)まで広げた[集合族](@def-02-04-set-family)に、正式な名称を与えよう。

::: {#def-05-01-countable-set}
## 可算無限集合・可算集合・非可算集合
[集合](@def-02-01-set-and-membership) $A$ について、以下を定める。

1. **$A \approx \mathbb{N}$** であるとき、$A$ を**可算無限集合**（countably infinite set / denumerable set、または**可付番集合**）という。すなわち、[全単射](@def-03-03-injective-surjective-bijective) $f: \mathbb{N} \to A$ が存在し、$A$ の元を重複なく漏れなく無限列 $a_1, a_2, a_3, \dots$（$a_n = f(n)$）として番号づけできる[集合](@def-02-01-set-and-membership)である。
2. $A$ が**[有限集合](@def-05-01-finite-and-infinite)または可算無限集合**であるとき、$A$ を**可算集合**（countable set、または**高々可算な[集合](@def-02-01-set-and-membership)** at most countable set）という。
3. $A$ が可算集合でないとき——すなわち、$A$ が[有限集合](@def-05-01-finite-and-infinite)でも可算無限集合でもないとき——$A$ を**非可算集合**（uncountable set）という。
:::

::: {.callout-note}
## 「可算集合」の2つの流儀について
数学の文献には、次の2通りの用語流儀が存在する。

* **広義の流儀（本書で採用）:** 「有限または[可算無限](@def-05-01-countable-set)」を**[可算集合](@def-05-01-countable-set)**、「$\mathbb{N}$ と[対等](@def-05-01-equinumerosity)」を**[可算無限集合](@def-05-01-countable-set)**と呼ぶ。この流儀では「[非可算集合](@def-05-01-countable-set)＝[可算](@def-05-01-countable-set)でない[集合](@def-02-01-set-and-membership)」「[可算集合](@def-05-01-countable-set)の[部分集合](@def-02-01-subset)・[全射像](@def-03-02-image-and-preimage)・有限和は[可算集合](@def-05-01-countable-set)」「（列挙族付きの）[可算和](@def-02-04-general-union-intersection)は[可算集合](@def-05-01-countable-set)」のように、有限と[可算無限](@def-05-01-countable-set)を[場合分け](@thm-01-04-inference-laws)せずに簡潔かつ統一的に述べられる。
* **狭義の流儀:** 「$\mathbb{N}$ と[対等](@def-05-01-equinumerosity)な[集合](@def-02-01-set-and-membership)」のみを「[可算集合](@def-05-01-countable-set)（[可付番集合](@def-05-01-countable-set)）」と呼び、「有限または[可算無限](@def-05-01-countable-set)」を「[高々可算](@def-05-01-countable-set)な[集合](@def-02-01-set-and-membership)」と呼んで区別する。

他の教科書や論文を読む際は、著者が「[可算](@def-05-01-countable-set)」に[有限集合](@def-05-01-finite-and-infinite)を含めているかどうかを冒頭の定義で確認する習慣をつけよう。なお、[非可算集合](@def-05-01-countable-set)が実際に存在すること（特に $\mathbb{R}$ や $\mathcal{P}(\mathbb{N})$ が[非可算](@def-05-01-countable-set)であること）は次節 5.2 節で証明する。
:::

[可算集合](@def-05-01-countable-set)の理論を展開するうえで最初に必要となる鍵は、**「$\mathbb{N}$ の任意の[部分集合](@def-02-01-subset)は[可算集合](@def-05-01-countable-set)である」**という事実である。直感的には、[無限部分集合](@def-05-01-finite-and-infinite) $S \subseteq \mathbb{N}$ の元を小さい順に $s_1 < s_2 < s_3 < \dots$ と並べれば $\mathbb{N} \to S$ の[全単射](@def-03-03-injective-surjective-bijective)が得られそうに思えるが、「順に並べる」という帰納的定義を厳密に正当化するには本来は自然数上の再帰定理が必要になる。ここでは**[逆向きの写像](@def-03-01-map) $g: S \to \mathbb{N}$ を「$s$ 以下にある $S$ の[元の個数](@thm-05-01-finite-set-properties)」として直接定義する**ことで、再帰定理も選択公理も一切使わずに完全に初等かつ厳密に証明しよう。

::: {#lem-05-01-subset-of-N}
## $\mathbb{N}$ の部分集合の可算性
自然数全体の[集合](@def-02-01-set-and-membership) $\mathbb{N}$ の任意の[部分集合](@def-02-01-subset) $S \subseteq \mathbb{N}$ は**[可算集合](@def-05-01-countable-set)**である。より詳しく、$S$ が[無限部分集合](@def-05-01-finite-and-infinite)ならば $S \approx \mathbb{N}$ である。
:::

::: {.proof}
$S$ が[有限集合](@def-05-01-finite-and-infinite)であれば[可算集合の定義](@def-05-01-countable-set)より直ちに[可算集合](@def-05-01-countable-set)である。そこで $S \subseteq \mathbb{N}$ が**[無限集合](@def-05-01-finite-and-infinite)**であると仮定し、$S \approx \mathbb{N}$ を示す。

各 $s \in S$ に対し、[部分集合](@def-02-01-subset)
$$S_{\le s} = \{t \in S \mid t \le s\} \subseteq I_s$$
を考える。$I_s$ は[有限集合](@def-05-01-finite-and-infinite)であるから、[部分集合の有限性と元の個数の比較](@thm-05-01-finite-set-properties)により $S_{\le s}$ は[有限集合](@def-05-01-finite-and-infinite)である。しかも $s \in S_{\le s}$ ゆえ $S_{\le s} \neq \emptyset$ であり、$|S_{\le s}| \in \mathbb{N}$ がただ一つ定まる（[有限集合の元の個数の一意性](@thm-05-01-finite-set-properties)）。したがって[写像](@def-03-01-map)
$$g: S \to \mathbb{N}, \qquad g(s) = |S_{\le s}| = \bigl|\{t \in S \mid t \le s\}\bigr|$$ {#eq-05-01-counting-map}
は well-defined である。以下、$g$ が[全単射](@def-03-03-injective-surjective-bijective)であることを示す。

* **$g$ の[単射性](@def-03-03-injective-surjective-bijective)（狭義単調性）:** 任意の $s_1, s_2 \in S$ に対し $s_1 \neq s_2$ と仮定する（[対偶](@thm-01-02-contrapositive)で示す）。$(\mathbb{N}, \le)$ は[全順序集合](@def-04-04-total-order-and-chain)であるから、一般性を失わず $s_1 < s_2$ としてよい。このとき、任意の $t \in S_{\le s_1}$ は $t \le s_1 < s_2$ より $t \in S_{\le s_2}$ を満たすため $S_{\le s_1} \subseteq S_{\le s_2}$ である。さらに $s_2 \in S_{\le s_2}$ かつ $s_2 \notin S_{\le s_1}$（$s_2 > s_1$ ゆえ）であるから、真の[包含](@def-02-01-subset) $S_{\le s_1} \subsetneq S_{\le s_2}$ が成り立つ。よって[部分集合の有限性と元の個数の比較](@thm-05-01-finite-set-properties)（@eq-05-01-proper-subset-size）により $g(s_1) = |S_{\le s_1}| < |S_{\le s_2}| = g(s_2)$、したがって $g(s_1) \neq g(s_2)$ を得る。ゆえに $g$ は[単射](@def-03-03-injective-surjective-bijective)である。
* **$g$ の[全射性](@def-03-03-injective-surjective-bijective):** すべての $n \in \mathbb{N}$ に対して $\exists s \in S,\; g(s) = n$ が成り立つことを、$n$ に関する[数学的帰納法](@prp-01-04-mathematical-induction)で証明する。
  * **[基底段階](@prp-01-04-mathematical-induction)（$n = 1$）:** $S$ は[無限集合](@def-05-01-finite-and-infinite)ゆえ空でない（$S \neq \emptyset$）。$(\mathbb{N}, \le)$ の[整列性](@thm-04-04-natural-numbers-well-ordering)より $S$ は[最小元](@def-04-04-max-min-maximal-minimal) $s_1 = \min S \in S$ をもつ。任意の $t \in S_{\le s_1}$ は $t \le s_1$ かつ $s_1 \le t$（最小性）を満たすため $t = s_1$ であり、$S_{\le s_1} = \{s_1\}$ を得る。よって $g(s_1) = |\{s_1\}| = 1$ である。
  * **[帰納段階](@prp-01-04-mathematical-induction):** $k \in \mathbb{N}$ を任意に固定し、ある $s_k \in S$ が存在して $g(s_k) = |S_{\le s_k}| = k$ が成り立つと仮定する。ここで[部分集合](@def-02-01-subset)
    $$T = \{t \in S \mid t > s_k\} = S \setminus S_{\le s_k} \subseteq \mathbb{N}$$
    を考える。もし $T = \emptyset$ であると仮定すると、$S = S_{\le s_k} \subseteq I_{s_k}$ となり、[部分集合の有限性と元の個数の比較](@thm-05-01-finite-set-properties)より $S$ が[有限集合](@def-05-01-finite-and-infinite)となって $S$ が[無限集合](@def-05-01-finite-and-infinite)である仮定に[矛盾](@def-01-02-tautology-contradiction)する。したがって $T \neq \emptyset$ である。再び $(\mathbb{N}, \le)$ の[整列性](@thm-04-04-natural-numbers-well-ordering)により、$T$ は[最小元](@def-04-04-max-min-maximal-minimal) $s_{k+1} = \min T \in T \subseteq S$ をもつ。

    ここで $S_{\le s_{k+1}} = S_{\le s_k} \cup \{s_{k+1}\}$ が成り立つことを[双方向包含](@prp-02-01-inclusion-properties)で示す。
    * ($\supseteq$): $s_k < s_{k+1}$（$s_{k+1} \in T$ ゆえ）より任意の $t \in S_{\le s_k}$ は $t \le s_k < s_{k+1}$ を満たすから $S_{\le s_k} \subseteq S_{\le s_{k+1}}$、また $s_{k+1} \in S_{\le s_{k+1}}$ である。
    * ($\subseteq$): 任意の $t \in S_{\le s_{k+1}}$（すなわち $t \in S \land t \le s_{k+1}$）をとる。$t \le s_k$ ならば $t \in S_{\le s_k}$ である。一方 $t > s_k$ ならば $t \in T$ となるから、$s_{k+1} = \min T$ より $s_{k+1} \le t$ が成り立ち、$t \le s_{k+1}$ とあわせて $t = s_{k+1}$ を得る。よっていずれにせよ $t \in S_{\le s_k} \cup \{s_{k+1}\}$ である。

    さらに $s_{k+1} > s_k$ より $s_{k+1} \notin S_{\le s_k}$ であるから、[有限和の有限性と加法性](@thm-05-01-finite-set-properties)により
    $$g(s_{k+1}) = |S_{\le s_{k+1}}| = |S_{\le s_k} \cup \{s_{k+1}\}| = |S_{\le s_k}| + 1 = k + 1$$
    を得る。

  以上より[数学的帰納法](@prp-01-04-mathematical-induction)によってすべての $n \in \mathbb{N}$ に対し $n \in \operatorname{Im}(g)$ となり、$g$ は[全射](@def-03-03-injective-surjective-bijective)である。

よって $g: S \to \mathbb{N}$ は[全単射](@def-03-03-injective-surjective-bijective)であり、$S \approx \mathbb{N}$ が証明された。
:::

[自然数の部分集合の可算性](@lem-05-01-subset-of-N)を土台にすると、与えられた[集合](@def-02-01-set-and-membership)が[可算集合](@def-05-01-countable-set)であることを判定するための最も強力な定理——**[単射](@def-03-03-injective-surjective-bijective)・[全射](@def-03-03-injective-surjective-bijective)による[可算集合](@def-05-01-countable-set)の特徴づけ**——が直ちに得られる。特に「[全射](@def-03-03-injective-surjective-bijective) $\mathbb{N} \to A$ の存在 $\Rightarrow$ [単射](@def-03-03-injective-surjective-bijective) $A \to \mathbb{N}$ の存在」の証明では、$\mathbb{N}$ の[整列性](@thm-04-04-natural-numbers-well-ordering)を用いることで**選択公理を一切使わずに**明示的な[右逆写像](@def-03-03-inverses)を構成できる点に注目しよう。

::: {#thm-05-01-countable-characterizations}
## 可算集合の同値な特徴づけと継承性
以下が成り立つ。

1. **[単射](@def-03-03-injective-surjective-bijective)による特徴づけ:** 任意の[集合](@def-02-01-set-and-membership) $A$（[空集合](@def-02-01-empty-set)を含む）に対し、
   $$A \text{ が可算集合} \;\Longleftrightarrow\; \text{単射 } f: A \to \mathbb{N} \text{ が存在する。}$$ {#eq-05-01-countable-inj}
2. **[全射](@def-03-03-injective-surjective-bijective)による特徴づけ:** 任意の**空でない**[集合](@def-02-01-set-and-membership) $A$（$A \neq \emptyset$）に対し、次の3条件は互いに[同値](@def-01-01-biconditional)である。
   * **(a)** $A$ は[可算集合](@def-05-01-countable-set)である。
   * **(b)** [単射](@def-03-03-injective-surjective-bijective) $f: A \to \mathbb{N}$ が存在する。
   * **(c)** [全射](@def-03-03-injective-surjective-bijective) $g: \mathbb{N} \to A$ が存在する。
3. **継承性と[可算無限集合](@def-05-01-countable-set)の判定:**
   * **(i) [部分集合](@def-02-01-subset):** [可算集合](@def-05-01-countable-set) $A$ の任意の[部分集合](@def-02-01-subset) $B \subseteq A$ は[可算集合](@def-05-01-countable-set)である。
   * **(ii) [全射像](@def-03-02-image-and-preimage):** [可算集合](@def-05-01-countable-set) $A$ から[集合](@def-02-01-set-and-membership) $B$ への[全射](@def-03-03-injective-surjective-bijective) $h: A \to B$ が存在するならば、$B$ も[可算集合](@def-05-01-countable-set)である。
   * **(iii) 無限な[可算集合](@def-05-01-countable-set):** [集合](@def-02-01-set-and-membership) $A$ が[可算集合](@def-05-01-countable-set)であり、かつある[無限集合](@def-05-01-finite-and-infinite) $B$ からの[単射](@def-03-03-injective-surjective-bijective) $B \to A$ が存在する（特に、$A$ が[無限部分集合](@def-05-01-finite-and-infinite)を含む、あるいは[単射](@def-03-03-injective-surjective-bijective) $\mathbb{N} \to A$ が存在する）ならば、$A$ は**[可算無限集合](@def-05-01-countable-set)**（$A \approx \mathbb{N}$）である。
:::

::: {.proof}
**(1)** 双方向を示す。

* **($\Rightarrow$):** $A$ が[可算集合](@def-05-01-countable-set)であると仮定する。
  * $A$ が[有限集合](@def-05-01-finite-and-infinite)のとき：ある $n \in \mathbb{N}_0$ と[全単射](@def-03-03-injective-surjective-bijective) $\alpha: A \to I_n$ が存在する。[包含写像](@def-03-01-basic-maps) $\iota: I_n \to \mathbb{N}$（$n = 0$ のときは[空写像](@prp-03-01-boundary-maps) $\emptyset \to \mathbb{N}$）は[単射](@def-03-03-injective-surjective-bijective)であるから、[合成写像](@def-03-03-composition) $f = \iota \circ \alpha: A \to \mathbb{N}$ は[単射](@def-03-03-injective-surjective-bijective)である（[単射の合成](@thm-03-03-composition-inj-surj)）。
  * $A$ が[可算無限集合](@def-05-01-countable-set)のとき：[全単射](@def-03-03-injective-surjective-bijective)（特に[単射](@def-03-03-injective-surjective-bijective)）$f: A \to \mathbb{N}$ が存在する。
* **($\Leftarrow$):** [単射](@def-03-03-injective-surjective-bijective) $f: A \to \mathbb{N}$ が存在すると仮定する。$S = \operatorname{Im}(f) \subseteq \mathbb{N}$ とおくと、$f$ の[終域](@def-03-01-map)を $S$ に絞った[写像](@def-03-01-map) $f_0: A \to S,\; a \mapsto f(a)$ は[単射](@def-03-03-injective-surjective-bijective)かつ[全射](@def-03-03-injective-surjective-bijective)（すなわち[全単射](@def-03-03-injective-surjective-bijective)）であるから、$A \approx S$ が成り立つ。[自然数の部分集合の可算性](@lem-05-01-subset-of-N)により $S$ は[有限集合](@def-05-01-finite-and-infinite)または $S \approx \mathbb{N}$ であるから、[対等の同値律](@prp-05-01-equinumerosity-properties)により $A$ も[有限集合](@def-05-01-finite-and-infinite)または $A \approx \mathbb{N}$、すなわち[可算集合](@def-05-01-countable-set)である。

**(2)** $A \neq \emptyset$ とする。(a) $\Leftrightarrow$ (b) は (1) で示されたから、(a) $\Rightarrow$ (c) および (c) $\Rightarrow$ (b) を示す。

* **【(a) $\Rightarrow$ (c)】** $A$ が[可算無限集合](@def-05-01-countable-set)ならば $A \approx \mathbb{N}$、[対称律](@def-04-01-fundamental-properties)より $\mathbb{N} \approx A$ であるから[全単射](@def-03-03-injective-surjective-bijective)（特に[全射](@def-03-03-injective-surjective-bijective)）$g: \mathbb{N} \to A$ が存在する。$A$ が空でない[有限集合](@def-05-01-finite-and-infinite)ならば、ある $n \in \mathbb{N}$（$A \neq \emptyset$ ゆえ $n \ge 1$）と[全単射](@def-03-03-injective-surjective-bijective) $\beta: I_n \to A$ が存在する。そこで $g: \mathbb{N} \to A$ を
  $$g(k) = \begin{cases} \beta(k) & (1 \le k \le n) \\ \beta(n) & (k > n) \end{cases}$$
  と定めると、任意の $a \in A$ に対し $k = \beta^{-1}(a) \in I_n$ が $g(k) = \beta(k) = a$ を満たすため、$g$ は[全射](@def-03-03-injective-surjective-bijective)である。
* **【(c) $\Rightarrow$ (b)】** [全射](@def-03-03-injective-surjective-bijective) $g: \mathbb{N} \to A$ が存在すると仮定する。任意の $a \in A$ に対し、$g$ の[全射性](@def-03-03-injective-surjective-bijective)より[ファイバー](@def-03-02-image-and-preimage) $g^{-1}(\{a\}) \subseteq \mathbb{N}$ は空でない（[全射の特徴づけ](@prp-03-03-fiber-characterization)）。$(\mathbb{N}, \le)$ は[整列集合である](@thm-04-04-natural-numbers-well-ordering)から、各 $a \in A$ に対し[最小元](@def-04-04-max-min-maximal-minimal) $\min g^{-1}(\{a\}) \in \mathbb{N}$ がただ一つ定まる。そこで[写像](@def-03-01-map)
  $$f: A \to \mathbb{N}, \qquad f(a) = \min g^{-1}(\{a\})$$
  を定義する。任意の $a \in A$ に対し $f(a) \in g^{-1}(\{a\})$ より $g(f(a)) = a$、すなわち $g \circ f = \mathrm{id}_A$ が成り立つ（$f$ は $g$ の[右逆写像](@def-03-03-inverses)であり、逆に $g$ は $f$ の[左逆写像](@def-03-03-inverses)である）。したがって[左逆写像と単射の関係](@prp-03-03-one-sided-inverses)により $f: A \to \mathbb{N}$ は[単射](@def-03-03-injective-surjective-bijective)である。

**(3)**

* **(i)** $A$ が[可算集合](@def-05-01-countable-set)ならば (1) より[単射](@def-03-03-injective-surjective-bijective) $f: A \to \mathbb{N}$ が存在する。[包含写像](@def-03-01-basic-maps) $\iota: B \to A$ は[単射](@def-03-03-injective-surjective-bijective)であるから、[合成写像](@def-03-03-composition) $f \circ \iota: B \to \mathbb{N}$ も[単射](@def-03-03-injective-surjective-bijective)（[単射の合成](@thm-03-03-composition-inj-surj)）となり、(1) より $B$ は[可算集合](@def-05-01-countable-set)である。
* **(ii)** $A = \emptyset$ のとき、[全射](@def-03-03-injective-surjective-bijective) $h: \emptyset \to B$ の[値域](@def-03-01-map)は $B = \operatorname{Im}(h) = \emptyset$ であるから $B = \emptyset$ は[有限集合](@def-05-01-finite-and-infinite)（したがって[可算集合](@def-05-01-countable-set)）である。$A \neq \emptyset$ のときも $h$ が[全射](@def-03-03-injective-surjective-bijective)ゆえ $B = \operatorname{Im}(h) \neq \emptyset$ である。(2) より[全射](@def-03-03-injective-surjective-bijective) $g: \mathbb{N} \to A$ が存在し、[合成写像](@def-03-03-composition) $h \circ g: \mathbb{N} \to B$ も[全射](@def-03-03-injective-surjective-bijective)（[全射の合成](@thm-03-03-composition-inj-surj)）であるから、再び (2) より $B$ は[可算集合](@def-05-01-countable-set)である。
* **(iii)** [無限集合](@def-05-01-finite-and-infinite) $B$ からの[単射](@def-03-03-injective-surjective-bijective) $j: B \to A$ が存在するとき、もし $A$ が[有限集合](@def-05-01-finite-and-infinite)であると仮定すると、$B \approx \operatorname{Im}(j) \subseteq A$ および[部分集合の有限性と元の個数の比較](@thm-05-01-finite-set-properties)により $\operatorname{Im}(j)$ が[有限集合](@def-05-01-finite-and-infinite)となり、[対等の推移律](@prp-05-01-equinumerosity-properties)から $B$ も[有限集合](@def-05-01-finite-and-infinite)となって $B$ が[無限集合](@def-05-01-finite-and-infinite)である仮定に[矛盾](@def-01-02-tautology-contradiction)する。したがって $A$ は[有限集合](@def-05-01-finite-and-infinite)ではない。$A$ は[可算集合](@def-05-01-countable-set)（[有限集合](@def-05-01-finite-and-infinite)または[可算無限集合](@def-05-01-countable-set)）であるから、$A$ は[可算無限集合](@def-05-01-countable-set)（$A \approx \mathbb{N}$）でなければならない。
:::

---

### $\mathbb{Z}, \mathbb{N} \times \mathbb{N}, \mathbb{Q}$ の可算性と可算和

いよいよ具体的な数体系の[可算無限性](@def-05-01-countable-set)と、集合演算による[可算性](@def-05-01-countable-set)の保存則を確立しよう。まず整数全体の[集合](@def-02-01-set-and-membership) $\mathbb{Z}$ と[直積集合](@def-02-03-cartesian-product) $\mathbb{N} \times \mathbb{N}$ がともに $\mathbb{N}$ と[対等](@def-05-01-equinumerosity)であることを、明示的な[全単射](@def-03-03-injective-surjective-bijective)を構成して証明する。

::: {#prp-05-01-Z-and-NxN-countable}
## $\mathbb{Z}$ および $\mathbb{N} \times \mathbb{N}$ の可算無限性
以下が成り立つ。

1. **整数全体の[集合](@def-02-01-set-and-membership) $\mathbb{Z}$:** $\mathbb{Z} \approx \mathbb{N}$ である（すなわち $\mathbb{Z}$ は[可算無限集合](@def-05-01-countable-set)である）。
2. **自然数の[直積](@def-02-03-cartesian-product) $\mathbb{N} \times \mathbb{N}$:** $\mathbb{N} \times \mathbb{N} \approx \mathbb{N}$ である。具体的には、**カントールの対関数**（Cantor pairing function）
   $$\varphi: \mathbb{N} \times \mathbb{N} \to \mathbb{N}, \qquad \varphi(m, n) = \frac{(m + n - 2)(m + n - 1)}{2} + m$$ {#eq-05-01-cantor-pairing}
   は[全単射](@def-03-03-injective-surjective-bijective)である。
:::

::: {.proof}
**(1)** [写像](@def-03-01-map) $f: \mathbb{Z} \to \mathbb{N}$ および $g: \mathbb{N} \to \mathbb{Z}$ を次のように定める（@fig-05-01-equinumerosity-and-hilbert の (c)）。
$$f(n) = \begin{cases} 2n & (n > 0) \\ 1 - 2n & (n \le 0) \end{cases}, \qquad g(k) = \begin{cases} \dfrac{k}{2} & (k \text{ が偶数}) \\[6pt] -\dfrac{k - 1}{2} & (k \text{ が奇数}) \end{cases}$$
$n > 0$ のとき $2n \in \mathbb{N}$（偶数）、$n \le 0$ のとき $1 - 2n \ge 1$ より $1 - 2n \in \mathbb{N}$（奇数）であるから $f$ は well-defined であり、同様に $g$ も well-defined である。任意の $n \in \mathbb{Z}$ に対し、

* $n > 0$ のとき：$f(n) = 2n$ は偶数ゆえ $(g \circ f)(n) = \frac{2n}{2} = n$。
* $n \le 0$ のとき：$f(n) = 1 - 2n$ は奇数ゆえ $(g \circ f)(n) = -\frac{(1 - 2n) - 1}{2} = -\frac{-2n}{2} = n$。

また任意の $k \in \mathbb{N}$ に対し、

* $k$ が偶数（$k = 2m,\; m \in \mathbb{N}$）のとき：$g(k) = m > 0$ ゆえ $(f \circ g)(k) = 2m = k$。
* $k$ が奇数（$k = 2m - 1,\; m \in \mathbb{N}$）のとき：$g(k) = -(m - 1) = 1 - m \le 0$ ゆえ $(f \circ g)(k) = 1 - 2(1 - m) = 2m - 1 = k$。

したがって[写像の相等条件](@prp-03-01-map-equality)より $g \circ f = \mathrm{id}_{\mathbb{Z}}$ かつ $f \circ g = \mathrm{id}_{\mathbb{N}}$ であり、[逆写像の存在と一意性](@thm-03-03-inverse-existence-uniqueness)により $f$ は[全単射](@def-03-03-injective-surjective-bijective)である。よって $\mathbb{Z} \approx \mathbb{N}$。

**(2)** 各 $s \in \mathbb{N}$ に対し、三角数（0開始）を
$$T_s = \frac{(s - 1)s}{2} \in \mathbb{N}_0$$
とおく（$s - 1$ と $s$ は連続する2整数ゆえ積は偶数であり $T_s \in \mathbb{N}_0$ である）。すると $T_1 = 0$、および任意の $s \in \mathbb{N}$ に対し
$$T_{s+1} - T_s = \frac{s(s + 1) - (s - 1)s}{2} = s > 0$$ {#eq-05-01-triangular-diff}
が成り立つ。特に $s_1 < s_2$ ならば $s_1 + 1 \le s_2$ ゆえ $T_{s_1 + 1} \le T_{s_2}$ である（$T_s$ は $s$ について狭義単調増加）。

いま任意の $(m, n) \in \mathbb{N} \times \mathbb{N}$ に対し、対角線番号 $s = m + n - 1 \in \mathbb{N}$ とおくと、$m \ge 1$ かつ $n \ge 1$ より $1 \le m \le s$ であり、@eq-05-01-cantor-pairing は
$$\varphi(m, n) = T_s + m$$
と書ける。$T_s \in \mathbb{N}_0$ かつ $m \in \mathbb{N}$ より $\varphi(m, n) \in \mathbb{N}$ であり、さらに $1 \le m \le s$ と @eq-05-01-triangular-diff から、
$$T_s < \varphi(m, n) \le T_s + s = T_{s+1}$$ {#eq-05-01-cantor-band}
が成り立つ（つまり $s = m + n - 1$ が一定の対角線上の点たちは、区間 $\{T_s + 1, \dots, T_{s+1}\}$ に過不足なく収まる）。以下、$\varphi$ の[単射性](@def-03-03-injective-surjective-bijective)と[全射性](@def-03-03-injective-surjective-bijective)を示す。

* **$\varphi$ の[単射性](@def-03-03-injective-surjective-bijective):** $\varphi(m_1, n_1) = \varphi(m_2, n_2)$ と仮定し、$s_1 = m_1 + n_1 - 1$、$s_2 = m_2 + n_2 - 1$ とおく。もし $s_1 < s_2$ ならば $s_1 + 1 \le s_2$ ゆえ @eq-05-01-cantor-band と $T_s$ の単調性から
  $$\varphi(m_1, n_1) \le T_{s_1 + 1} \le T_{s_2} < \varphi(m_2, n_2)$$
  となり[矛盾](@def-01-02-tautology-contradiction)する。同様に $s_2 < s_1$ でも[矛盾](@def-01-02-tautology-contradiction)する。よって $s_1 = s_2$ である。すると $T_{s_1} + m_1 = \varphi(m_1, n_1) = \varphi(m_2, n_2) = T_{s_1} + m_2$ より $m_1 = m_2$ を得、さらに $n_1 = s_1 + 1 - m_1 = s_2 + 1 - m_2 = n_2$ であるから、[順序対の相等条件](@thm-02-03-ordered-pair-equality)より $(m_1, n_1) = (m_2, n_2)$ を得る。
* **$\varphi$ の[全射性](@def-03-03-injective-surjective-bijective):** 任意の $k \in \mathbb{N}$ を固定し、[部分集合](@def-02-01-subset)
  $$A_k = \{r \in \mathbb{N} \mid T_{r+1} \ge k\} \subseteq \mathbb{N}$$
  を考える。$T_{k+1} = \frac{k(k + 1)}{2} \ge k$（$k + 1 \ge 2$ ゆえ）であるから $k \in A_k$、すなわち $A_k \neq \emptyset$ である。$(\mathbb{N}, \le)$ の[整列性](@thm-04-04-natural-numbers-well-ordering)により $A_k$ は[最小元](@def-04-04-max-min-maximal-minimal) $s = \min A_k \in \mathbb{N}$ をもつ。
  * $s \in A_k$ より $T_{s+1} \ge k$ である。
  * 一方、$T_s < k$ が成り立つ（実際、$s = 1$ のときは $T_1 = 0 < 1 \le k$ であり、$s \ge 2$ のときは $s - 1 \in \mathbb{N}$ が $s$ の最小性より $s - 1 \notin A_k$ を満たすため $T_s = T_{(s-1)+1} < k$ である）。

  ここで $m = k - T_s$、$n = s + 1 - m$ とおく。$T_s < k \le T_{s+1} = T_s + s$（@eq-05-01-triangular-diff）であるから $1 \le m \le s$ であり、よって $m \in \mathbb{N}$ かつ $n = s + 1 - m \ge 1$ より $n \in \mathbb{N}$ である。さらに $m + n - 1 = s$ となるから、
  $$\varphi(m, n) = T_s + m = T_s + (k - T_s) = k$$
  を得る。よって $\varphi$ は[全射](@def-03-03-injective-surjective-bijective)である。

以上より $\varphi: \mathbb{N} \times \mathbb{N} \to \mathbb{N}$ は[全単射](@def-03-03-injective-surjective-bijective)であり、$\mathbb{N} \times \mathbb{N} \approx \mathbb{N}$ が証明された。
:::

::: {.callout-note}
## 補足：単射による $\mathbb{N} \times \mathbb{N}$ の可算性の別証
単に $\mathbb{N} \times \mathbb{N}$ が[可算無限](@def-05-01-countable-set)であることを示すだけであれば、[カントールの対関数](@prp-05-01-Z-and-NxN-countable)を明示する代わりに、素因数分解の一意性を用いて $(m, n) \mapsto 2^m 3^n$ が[単射](@def-03-03-injective-surjective-bijective) $\mathbb{N} \times \mathbb{N} \to \mathbb{N}$ であることを示し、[単射による可算性の特徴づけと可算無限集合の判定](@thm-05-01-countable-characterizations)を適用する手もある（演習問題 3 の (1)）。このように、**「具体的な[全単射](@def-03-03-injective-surjective-bijective)を構成する」**方法と**「[単射・全射による特徴づけ](@thm-05-01-countable-characterizations)に流し込む」**方法の2つの武器を自在に使い分けるのが、濃度論の実践のコツである。
:::

[整数全体および自然数の順序対全体の可算無限性](@prp-05-01-Z-and-NxN-countable)と[可算集合の特徴づけと継承性](@thm-05-01-countable-characterizations)を組み合わせると、有限個の[可算集合](@def-05-01-countable-set)の[直積](@def-02-03-finite-cartesian-product)・[和集合](@def-02-04-general-union-intersection)の[可算性](@def-05-01-countable-set)、および有理数全体の[集合](@def-02-01-set-and-membership) $\mathbb{Q}$ の[可算無限性](@def-05-01-countable-set)が鮮やかに導かれる。

::: {#thm-05-01-finite-ops-and-Q}
## 有限個の可算集合の演算と有理数集合 $\mathbb{Q}$ の可算無限性
以下が成り立つ。

1. **有限個の[可算集合](@def-05-01-countable-set)の[直積](@def-02-03-finite-cartesian-product):** $A, B$ が[可算集合](@def-05-01-countable-set)ならば、[直積集合](@def-02-03-cartesian-product) $A \times B$ も[可算集合](@def-05-01-countable-set)である（さらに一方が[可算無限集合](@def-05-01-countable-set)で他方が空でないならば $A \times B \approx \mathbb{N}$）。より一般に、任意の $n \in \mathbb{N}$ と[可算集合](@def-05-01-countable-set) $A_1, \dots, A_n$ に対し、[有限直積](@def-02-03-finite-cartesian-product) $A_1 \times \dots \times A_n$ は[可算集合](@def-05-01-countable-set)である（特に $\mathbb{N}^n \approx \mathbb{N}$）。
2. **有限個の[可算集合](@def-05-01-countable-set)の[和集合](@def-02-04-general-union-intersection):** $A, B$ が[可算集合](@def-05-01-countable-set)ならば、[和集合](@def-02-02-union-intersection) $A \cup B$ も[可算集合](@def-05-01-countable-set)である。より一般に、任意の $n \in \mathbb{N}$ と[可算集合](@def-05-01-countable-set) $A_1, \dots, A_n$ に対し、[和集合](@def-02-04-general-union-intersection) $\bigcup_{i=1}^{n} A_i$ は[可算集合](@def-05-01-countable-set)である。
3. **有理数集合 $\mathbb{Q}$ の[可算無限性](@def-05-01-countable-set):** 有理数全体の[集合](@def-02-01-set-and-membership) $\mathbb{Q}$ は[可算無限集合](@def-05-01-countable-set)である（$\mathbb{Q} \approx \mathbb{N}$）。
:::

::: {.proof}
**(1)** $A, B$ が[可算集合](@def-05-01-countable-set)であるとする。[単射による可算性の特徴づけ](@thm-05-01-countable-characterizations)により、[単射](@def-03-03-injective-surjective-bijective) $f: A \to \mathbb{N}$ および[単射](@def-03-03-injective-surjective-bijective) $g: B \to \mathbb{N}$ が存在する。そこで[写像](@def-03-01-map) $\Psi: A \times B \to \mathbb{N} \times \mathbb{N}$ を $\Psi(a, b) = (f(a), g(b))$ と定めると、$f, g$ の[単射性](@def-03-03-injective-surjective-bijective)と[順序対の相等条件](@thm-02-03-ordered-pair-equality)より $\Psi$ は[単射](@def-03-03-injective-surjective-bijective)である。[カントールの対関数](@prp-05-01-Z-and-NxN-countable) $\varphi: \mathbb{N} \times \mathbb{N} \to \mathbb{N}$ は[全単射](@def-03-03-injective-surjective-bijective)（特に[単射](@def-03-03-injective-surjective-bijective)）であるから、[合成写像](@def-03-03-composition) $\varphi \circ \Psi: A \times B \to \mathbb{N}$ は[単射](@def-03-03-injective-surjective-bijective)（[単射の合成](@thm-03-03-composition-inj-surj)）となり、[単射による可算性の特徴づけ](@thm-05-01-countable-characterizations)より $A \times B$ は[可算集合](@def-05-01-countable-set)である。さらに、たとえば $A \approx \mathbb{N}$ かつ $b_0 \in B$ が存在するとき、$a \mapsto (a, b_0)$ は[単射](@def-03-03-injective-surjective-bijective) $A \to A \times B$ を与えるから、[可算無限集合の判定](@thm-05-01-countable-characterizations)より $A \times B \approx \mathbb{N}$ である（$B \approx \mathbb{N}, A \neq \emptyset$ でも同様）。

有限個 $n \in \mathbb{N}$ に対する主張は $n$ に関する[数学的帰納法](@prp-01-04-mathematical-induction)で従う：$n = 1$ では $A_1$ 自身が[可算](@def-05-01-countable-set)、$n = k$ で $A_1 \times \dots \times A_k$ が[可算](@def-05-01-countable-set)ならば $A_1 \times \dots \times A_{k+1} = (A_1 \times \dots \times A_k) \times A_{k+1}$（[有限個の直積の定義](@def-02-03-finite-cartesian-product)）は2つの[可算集合](@def-05-01-countable-set)の[直積](@def-02-03-cartesian-product)ゆえ[可算](@def-05-01-countable-set)である。特に $\mathbb{N}^n$ についても、$n = 1$ で $\mathbb{N}^1 = \mathbb{N}$、[帰納段階](@prp-01-04-mathematical-induction)で $\mathbb{N}^k \approx \mathbb{N}$ かつ $\mathbb{N} \neq \emptyset$ より $\mathbb{N}^{k+1} = \mathbb{N}^k \times \mathbb{N} \approx \mathbb{N}$ を得る。

**(2)** $A, B$ が[可算集合](@def-05-01-countable-set)であるとする。[単射による可算性の特徴づけ](@thm-05-01-countable-characterizations)により[単射](@def-03-03-injective-surjective-bijective) $f: A \to \mathbb{N}$ および[単射](@def-03-03-injective-surjective-bijective) $g: B \to \mathbb{N}$ が存在する。ここで $A \cup B = A \cup (B \setminus A)$（$A \cap (B \setminus A) = \emptyset$）と[互いに素](@def-02-02-union-intersection)な和に分解し、[写像](@def-03-01-map) $h: A \cup B \to \mathbb{N}$ を
$$h(x) = \begin{cases} 2f(x) & (x \in A) \\ 2g(x) - 1 & (x \in B \setminus A) \end{cases}$$
と定める（$x \in A$ と $x \in B \setminus A$ は互いに排他的であり、$2f(x) \in \mathbb{N}$ は偶数、$2g(x) - 1 \in \mathbb{N}$ は奇数であるから well-defined である）。いま $h(x_1) = h(x_2)$ と仮定すると、偶数と奇数は決して等しくならないため、「$x_1, x_2 \in A$」か「$x_1, x_2 \in B \setminus A$」のどちらか一方のみが成り立つ。前者なら $2f(x_1) = 2f(x_2) \Rightarrow f(x_1) = f(x_2) \Rightarrow x_1 = x_2$（$f$ の[単射性](@def-03-03-injective-surjective-bijective)）、後者なら $2g(x_1) - 1 = 2g(x_2) - 1 \Rightarrow g(x_1) = g(x_2) \Rightarrow x_1 = x_2$（$g$ の[単射性](@def-03-03-injective-surjective-bijective)）を得る。よって $h$ は[単射](@def-03-03-injective-surjective-bijective)であり、[単射による可算性の特徴づけ](@thm-05-01-countable-characterizations)より $A \cup B$ は[可算集合](@def-05-01-countable-set)である。

有限個 $n \in \mathbb{N}$ に対する $\bigcup_{i=1}^{n} A_i$ の[可算性](@def-05-01-countable-set)は、$\bigcup_{i=1}^{k+1} A_i = \left(\bigcup_{i=1}^{k} A_i\right) \cup A_{k+1}$ を用いて[数学的帰納法](@prp-01-04-mathematical-induction)により直ちに従う。

**(3)** [写像](@def-03-01-map) $q: \mathbb{Z} \times \mathbb{N} \to \mathbb{Q}$ を
$$q(a, b) = \frac{a}{b} \qquad ((a, b) \in \mathbb{Z} \times \mathbb{N})$$
によって定める（任意の $b \in \mathbb{N}$ は $b \neq 0$ ゆえ well-defined）。任意の有理数 $r \in \mathbb{Q}$ は整数 $a \in \mathbb{Z}$ と正の整数 $b \in \mathbb{N}$ を用いて $r = \frac{a}{b}$ と表せるから、$q$ は**[全射](@def-03-03-injective-surjective-bijective)**である。ここで[整数全体の可算無限性](@prp-05-01-Z-and-NxN-countable)より $\mathbb{Z}$ は[可算集合](@def-05-01-countable-set)であり、(1) により $\mathbb{Z} \times \mathbb{N}$ も[可算集合](@def-05-01-countable-set)である。したがって[可算集合の全射像の可算性](@thm-05-01-countable-characterizations)により、$\mathbb{Q}$ は[可算集合](@def-05-01-countable-set)である。さらに $\mathbb{N} \subseteq \mathbb{Q}$ であり $\mathbb{N}$ は[無限集合](@def-05-01-finite-and-infinite)（[自然数全体の無限性](@thm-05-01-finite-set-properties)）であるから、[可算無限集合の判定](@thm-05-01-countable-characterizations)により $\mathbb{Q}$ は**[可算無限集合](@def-05-01-countable-set)**（$\mathbb{Q} \approx \mathbb{N}$）である。
:::

![カントールの対関数による N × N の対角線走査と有理数集合 Q の可算性](../../assets/figures/fig-05-01-cantor-pairing-and-rationals.svg){#fig-05-01-cantor-pairing-and-rationals}

<!-- FIGURE_SPEC
id: fig-05-01-cantor-pairing-and-rationals
output: assets/figures/fig-05-01-cantor-pairing-and-rationals.svg
type: svg
size: 960x460
description: |
  左右2パネル構成で、カントールの対関数による N × N の全単射と有理数 Q の可算性を視覚化する。
  左パネル「(a) カントールの対関数 φ: ℕ × ℕ → ℕ」:
    縦軸（下向き）に m = 1, 2, 3, 4、横軸（右向き）に n = 1, 2, 3, 4 の格子を描く。
    各格子点 (m, n) の位置に丸印と対関数値 φ(m, n) を付記:
      s = 1 (m+n=2): (1,1)=1
      s = 2 (m+n=3): (1,2)=2 → (2,1)=3
      s = 3 (m+n=4): (1,3)=4 → (2,2)=5 → (3,1)=6
      s = 4 (m+n=5): (1,4)=7 → (2,3)=8 → (3,2)=9 → (4,1)=10
    同一対角線 (m+n = 一定) を左下向きの青実線矢印で結び、対角線の末尾から次の対角線の先頭へ破線矢印でジャンプする様子を描く。
    下部に式「φ(m, n) = (m+n-2)(m+n-1)/2 + m = T_s + m」を明記。
  右パネル「(b) 有理数 ℚ の可算性（全射 q: ℤ × ℕ → ℚ と正の有理数の走査）」:
    上部に概念図「ℤ × ℕ （可算無限） ── 全射 q(a,b) = a/b ──▶ ℚ （可算無限）」を緑帯で示す。
    下部に正の有理数 a/b の 4×4 格子（行 a=1..4、列 b=1..4）を描き、既約分数（1/1, 1/2, 2/1, 1/3, 3/1, 1/4, 2/3, 3/2, 4/1 等）を濃い緑丸で強調、約分重複する分数（2/2, 2/4, 3/3, 4/2, 4/4 等）を薄い灰色の打ち消し丸で示し、対角線矢印で重複を飛ばせば ℚ_{>0} の列挙も直接得られることを注記。
labels:
  - "(a) カントールの対関数 φ: ℕ × ℕ → ℕ"
  - "(b) 有理数集合 ℚ の可算性"
  - "m = 1, 2, 3, 4"
  - "n = 1, 2, 3, 4"
  - "φ(m, n) = T_s + m"
  - "全射 q(a, b) = a / b"
  - "既約分数（採用）"
  - "重複（約分で既出）"
style_notes: "白背景、クリーンな学術図表スタイル。格子点の間隔を十分に広く取り、対角線矢印と数値ラベルが重ならないように配置する。青＝対関数、緑＝既約分数・全射、灰色＝重複分で統一する。"
-->

[カントールの対関数](@prp-05-01-Z-and-NxN-countable)による $\mathbb{N} \times \mathbb{N}$ の対角線走査と、正の有理数 $\mathbb{Q}_{>0}$ の格子配置・[全射](@def-03-03-injective-surjective-bijective)による[可算性](@def-05-01-countable-set)の視覚的イメージを @fig-05-01-cantor-pairing-and-rationals に示した。

次に、[有限個の可算集合の和集合に関する結果](@thm-05-01-finite-ops-and-Q)を、**[可算個](@def-05-01-countable-set)の[集合](@def-02-01-set-and-membership)の[和集合](@def-02-04-general-union-intersection)（[可算和](@def-02-04-general-union-intersection)）**へと拡張しよう。ここでは選択公理を暗黙に用いることを避け、各成分集合 $A_\lambda$ に対する列挙（[単射](@def-03-03-injective-surjective-bijective)または[全射](@def-03-03-injective-surjective-bijective)）の族が与えられている状況として厳密に定式化する。

::: {#thm-05-01-countable-union}
## 可算和の可算性（列挙族付き定式化）
$\Lambda$ を[可算集合](@def-05-01-countable-set)とし、$(A_\lambda)_{\lambda \in \Lambda}$ を[添字付き集合族](@def-02-04-set-family)とする。次のいずれか一方の条件が成り立つならば、[一般の和集合](@def-02-04-general-union-intersection) $\bigcup_{\lambda \in \Lambda} A_\lambda$ は**[可算集合](@def-05-01-countable-set)**である。

1. **[単射族](@def-03-03-injective-surjective-bijective)が与えられている場合:** 各 $\lambda \in \Lambda$ に対する[単射](@def-03-03-injective-surjective-bijective) $f_\lambda: A_\lambda \to \mathbb{N}$ からなる[写像](@def-03-01-map)の族 $(f_\lambda)_{\lambda \in \Lambda}$ が与えられている。
2. **[全射族](@def-03-03-injective-surjective-bijective)が与えられている場合:** $\Lambda' = \{\lambda \in \Lambda \mid A_\lambda \neq \emptyset\}$ とおくとき、各 $\lambda \in \Lambda'$ に対する[全射](@def-03-03-injective-surjective-bijective) $g_\lambda: \mathbb{N} \to A_\lambda$ からなる[写像](@def-03-01-map)の族 $(g_\lambda)_{\lambda \in \Lambda'}$ が与えられている。
:::

::: {.proof}
$U = \bigcup_{\lambda \in \Lambda} A_\lambda$ とおく。$U = \emptyset$ のときは[有限集合](@def-05-01-finite-and-infinite)ゆえ[可算集合](@def-05-01-countable-set)である。以下 $U \neq \emptyset$ とする（したがって $\Lambda \neq \emptyset$ かつ $\Lambda' \neq \emptyset$ である）。

**(1)** $\Lambda$ は[可算集合](@def-05-01-countable-set)であるから、[単射による可算性の特徴づけ](@thm-05-01-countable-characterizations)により[単射](@def-03-03-injective-surjective-bijective) $\alpha: \Lambda \to \mathbb{N}$ が存在する。ここで任意の $x \in U = \bigcup_{\lambda \in \Lambda} A_\lambda$ に対し、$x$ が属する[集合](@def-02-01-set-and-membership)の添字番号の[集合](@def-02-01-set-and-membership)
$$N_x = \bigl\{\alpha(\lambda) \in \mathbb{N} \;\big|\; \lambda \in \Lambda \land x \in A_\lambda\bigr\} \subseteq \mathbb{N}$$
を考える。[一般の和集合の定義](@def-02-04-general-union-intersection)より $x \in A_\lambda$ を満たす $\lambda \in \Lambda$ が少なくとも1つ存在するから、$N_x$ は $\mathbb{N}$ の空でない[部分集合](@def-02-01-subset)である。$(\mathbb{N}, \le)$ の[整列性](@thm-04-04-natural-numbers-well-ordering)により、$N_x$ は[最小元](@def-04-04-max-min-maximal-minimal) $n_x = \min N_x \in \mathbb{N}$ をただ一つもつ。さらに $\alpha: \Lambda \to \mathbb{N}$ は[単射](@def-03-03-injective-surjective-bijective)であるから、$\alpha(\lambda_x) = n_x$ を満たす添字 $\lambda_x \in \Lambda$ も**ただ一つ**定まり、$n_x \in N_x$ の定義より $x \in A_{\lambda_x}$ である。

そこで[写像](@def-03-01-map) $F: U \to \mathbb{N} \times \mathbb{N}$ を
$$F(x) = \bigl(n_x,\; f_{\lambda_x}(x)\bigr) \qquad (x \in U)$$ {#eq-05-01-union-injection}
によって定める（$n_x \in \mathbb{N}$ および $\lambda_x \in \Lambda$ は各 $x \in U$ に対しただ一つ定まり、$x \in A_{\lambda_x}$ ゆえ $f_{\lambda_x}(x) \in \mathbb{N}$ もただ一つ定まるため well-defined である）。いま $F(x) = F(y)$（$x, y \in U$）と仮定すると、[順序対の相等条件](@thm-02-03-ordered-pair-equality)より
$$n_x = n_y \qquad\text{かつ}\qquad f_{\lambda_x}(x) = f_{\lambda_y}(y)$$
を得る。前者の $\alpha(\lambda_x) = n_x = n_y = \alpha(\lambda_y)$ と $\alpha$ の[単射性](@def-03-03-injective-surjective-bijective)より **$\lambda_x = \lambda_y$** である。これを後者に代入すると $f_{\lambda_x}(x) = f_{\lambda_x}(y)$ となり、$f_{\lambda_x}: A_{\lambda_x} \to \mathbb{N}$ の[単射性](@def-03-03-injective-surjective-bijective)により $x = y$ を得る。したがって $F: U \to \mathbb{N} \times \mathbb{N}$ は[単射](@def-03-03-injective-surjective-bijective)である。[カントールの対関数](@prp-05-01-Z-and-NxN-countable) $\varphi: \mathbb{N} \times \mathbb{N} \to \mathbb{N}$ と[合成](@def-03-03-composition)した $\varphi \circ F: U \to \mathbb{N}$ は[単射](@def-03-03-injective-surjective-bijective)となるから、[単射による可算性の特徴づけ](@thm-05-01-countable-characterizations)により $U$ は[可算集合](@def-05-01-countable-set)である。

**(2)** $\Lambda' \subseteq \Lambda$ は[可算集合](@def-05-01-countable-set)の空でない[部分集合](@def-02-01-subset)であるから、[可算性の継承性と全射による特徴づけ](@thm-05-01-countable-characterizations)により、[全射](@def-03-03-injective-surjective-bijective) $\beta: \mathbb{N} \to \Lambda'$ が存在する。ここで[写像](@def-03-01-map) $G: \mathbb{N} \times \mathbb{N} \to U$ を
$$G(m, k) = g_{\beta(m)}(k) \qquad ((m, k) \in \mathbb{N} \times \mathbb{N})$$
と定める（各 $m \in \mathbb{N}$ で $\beta(m) \in \Lambda'$、$g_{\beta(m)}(k) \in A_{\beta(m)} \subseteq U$ ゆえ well-defined）。任意の $x \in U = \bigcup_{\lambda \in \Lambda} A_\lambda$ をとると、ある $\lambda \in \Lambda$ が存在して $x \in A_\lambda$ であり、この $\lambda$ は $A_\lambda \neq \emptyset$ ゆえ $\lambda \in \Lambda'$ を満たす。$\beta$ の[全射性](@def-03-03-injective-surjective-bijective)よりある $m \in \mathbb{N}$ で $\beta(m) = \lambda$ であり、$g_\lambda: \mathbb{N} \to A_\lambda$ の[全射性](@def-03-03-injective-surjective-bijective)よりある $k \in \mathbb{N}$ で $g_\lambda(k) = x$ である。よって $G(m, k) = g_{\beta(m)}(k) = g_\lambda(k) = x$ となり、$G: \mathbb{N} \times \mathbb{N} \to U$ は**[全射](@def-03-03-injective-surjective-bijective)**である。$\mathbb{N} \times \mathbb{N}$ は[可算集合](@def-05-01-countable-set)（[自然数の順序対全体の可算無限性](@prp-05-01-Z-and-NxN-countable)）であるから、[可算集合の全射像の可算性](@thm-05-01-countable-characterizations)により $U$ は[可算集合](@def-05-01-countable-set)である。

（なお (2) の条件のもとで各 $\lambda \in \Lambda'$ に対し $f_\lambda(x) = \min g_\lambda^{-1}(\{x\})$、また $\lambda \in \Lambda \setminus \Lambda'$ に対し $f_\lambda$ を[空写像](@prp-03-01-boundary-maps)とおけば、(1) の条件へ直接帰着させることもできる。）
:::

::: {.callout-note}
## 重要コラム：可算和の可算性と「可算選択公理」（第6章 6.1 節への橋渡し）
通常の数学（ZFC）の教科書では、[列挙族を伴う可算和の可算性](@thm-05-01-countable-union)はしばしば
> 「[可算個](@def-05-01-countable-set)の[可算集合](@def-05-01-countable-set)の[和集合](@def-02-04-general-union-intersection) $\bigcup_{n=1}^{\infty} A_n$ は[可算集合](@def-05-01-countable-set)である」

と簡潔に述べられる。しかし、なぜ本節の[列挙族を伴う可算和の可算性](@thm-05-01-countable-union)では単に「各 $\lambda \in \Lambda$ で $A_\lambda$ が[可算集合](@def-05-01-countable-set)である」と仮定せず、わざわざ**[単射族](@def-03-03-injective-surjective-bijective) $(f_\lambda)_{\lambda \in \Lambda}$（または[全射族](@def-03-03-injective-surjective-bijective) $(g_\lambda)$）が与えられていること**を仮定したのだろうか？

仮定「すべての $n \in \mathbb{N}$ に対し $A_n$ が[可算集合](@def-05-01-countable-set)である」を論理式で書き下すと、
$$\forall n \in \mathbb{N},\; \exists f \in \mathbb{N}^{A_n},\; (f \text{ は単射})$$
となる。すなわち、各 $n \in \mathbb{N}$ に対し「$A_n$ から $\mathbb{N}$ への[単射全体](@def-03-03-injective-surjective-bijective)の[集合](@def-02-01-set-and-membership) $E_n = \{f \in \mathbb{N}^{A_n} \mid f \text{ は単射}\}$」が空でないことだけが分かっている。ここから1つの[単射族](@def-03-03-injective-surjective-bijective) $(f_n)_{n \in \mathbb{N}} \in \prod_{n \in \mathbb{N}} E_n$ を取り出す操作は、まさに 3.4 節で導入した**[可算無限個](@def-05-01-countable-set)の空でない[集合族](@def-02-04-set-family) $(E_n)_{n \in \mathbb{N}}$ に対する[選択関数](@def-03-04-choice-function)の存在**（$\prod_{n \in \mathbb{N}} E_n \neq \emptyset$）を要請している！

[有限個の可算集合の和集合の可算性](@thm-05-01-finite-ops-and-Q)を示すには有限回の選択で済むため選択公理は不要だが、[可算無限個](@def-05-01-countable-set)の一般の[集合族](@def-02-04-set-family) $(A_n)_{n \in \mathbb{N}}$ に対して[単射族](@def-03-03-injective-surjective-bijective) $(f_n)_{n \in \mathbb{N}} \in \prod_{n \in \mathbb{N}} E_n$ の存在を保証するには、「[可算個](@def-05-01-countable-set)の空でない[集合](@def-02-01-set-and-membership)の族には[選択関数](@def-03-04-choice-function)が存在する」という**可算選択公理**（Axiom of Countable Choice, $\mathrm{AC}_\omega$）を仮定すれば十分である。一方、ZF が無矛盾であるという仮定のもとでは、選択公理を含まない公理系 ZF のみからは「[可算個](@def-05-01-countable-set)の[可算集合](@def-05-01-countable-set)（さらに言えば2元集合の[可算族](@def-05-01-countable-set)ですら）の[和集合](@def-02-04-general-union-intersection)が[可算](@def-05-01-countable-set)であること」は証明できない。同時に、「[可算個](@def-05-01-countable-set)の[可算集合](@def-05-01-countable-set)の[和集合](@def-02-04-general-union-intersection)は[可算集合](@def-05-01-countable-set)である」という[命題](@def-01-01-proposition)自体は **$\mathrm{AC}_\omega$ より真に弱い**ことが知られている（すなわち ZF で証明できないことと、$\mathrm{AC}_\omega$ そのものが[必要条件](@def-01-02-necessary-sufficient)であることは区別して理解する必要がある）。

一方、実際の数学の応用——たとえば有限列全体の[集合](@def-02-01-set-and-membership)や[有限部分集合](@def-05-01-finite-and-infinite)全体の[集合](@def-02-01-set-and-membership)、共通の[可算集合](@def-05-01-countable-set) $X$ の[部分集合族](@def-02-04-set-family) $A_n \subseteq X$ の[和集合](@def-02-04-general-union-intersection)、$\mathbb{Q}$ の[可算性](@def-05-01-countable-set)など——では、各 $A_n$ に一様な公式で[単射](@def-03-03-injective-surjective-bijective) $f_n$ を明示できるため、選択公理なしで[列挙族を伴う可算和の可算性](@thm-05-01-countable-union)をそのまま適用できる。可算選択公理から一般の「[可算和](@def-02-04-general-union-intersection)の[可算性](@def-05-01-countable-set)」が導かれる仕組みとその役割については、第6章 6.1 節で正式に回収する。
:::

[列挙族を伴う可算和の可算性](@thm-05-01-countable-union)の最も重要な応用の1つとして、[可算集合](@def-05-01-countable-set) $A$ から作られる「すべての有限列の[集合](@def-02-01-set-and-membership)」および「すべての[有限部分集合](@def-05-01-finite-and-infinite)の[集合](@def-02-01-set-and-membership)」がいずれも（選択公理なしで）[可算集合](@def-05-01-countable-set)になることを証明しよう。これは代数学における多項式環や計算機科学における有限文字列集合の[可算性](@def-05-01-countable-set)の直接の根拠となる。

::: {#cor-05-01-finite-sequences-and-subsets}
## 可算集合の有限列全体と有限部分集合全体の可算性
$A$ を[可算集合](@def-05-01-countable-set)とする。このとき、以下の[集合](@def-02-01-set-and-membership)はいずれも**[可算集合](@def-05-01-countable-set)**である。

1. **$A$ の[有限部分集合](@def-05-01-finite-and-infinite)全体の[集合](@def-02-01-set-and-membership):**
   $$\mathcal{P}_{\mathrm{fin}}(A) = \bigl\{F \in \mathcal{P}(A) \;\big|\; F \text{ は有限集合}\bigr\}$$ {#eq-05-01-finite-powerset}
2. **$A$ の[有限直積](@def-02-03-finite-cartesian-product)の[可算和](@def-02-04-general-union-intersection)および（[写像表示](@def-03-01-map)による）有限列全体の[集合](@def-02-01-set-and-membership):**
   $$\bigcup_{n \in \mathbb{N}} A^n \qquad\text{および}\qquad \bigcup_{n \in \mathbb{N}_0} A^{I_n}$$ {#eq-05-01-finite-sequences}

さらに、$A \neq \emptyset$ ならば[写像表示](@def-03-01-map)による有限列全体の[集合](@def-02-01-set-and-membership) $\bigcup_{n \in \mathbb{N}_0} A^{I_n}$ は[可算無限集合](@def-05-01-countable-set)であり、$A$ が[可算無限集合](@def-05-01-countable-set)ならば $\mathcal{P}_{\mathrm{fin}}(A)$ および $\bigcup_{n \in \mathbb{N}} A^n$ も[可算無限集合](@def-05-01-countable-set)である。
:::

::: {.proof}
まず準備として、自然数の[有限部分集合](@def-05-01-finite-and-infinite)を2進展開で符号化する[写像](@def-03-01-map)
$$\beta: \mathcal{P}_{\mathrm{fin}}(\mathbb{N}) \to \mathbb{N}_0, \qquad \beta(F) = \begin{cases} 0 & (F = \emptyset) \\[4pt] \displaystyle\sum_{s \in F} 2^{s - 1} & (F \neq \emptyset) \end{cases}$$ {#eq-05-01-binary-encoding}
が**[単射](@def-03-03-injective-surjective-bijective)**であることを証明する（$F$ は[有限集合](@def-05-01-finite-and-infinite)であるから右辺は有限和であり、加法の交換・結合法則より和の順序によらずただ一つの非負整数として定まる）。

**$\beta$ の[単射性](@def-03-03-injective-surjective-bijective)の証明:** $F, G \in \mathcal{P}_{\mathrm{fin}}(\mathbb{N})$ に対し $F \neq G$ と仮定する（[対偶](@thm-01-02-contrapositive)で示す）。対称差 $D = (F \setminus G) \cup (G \setminus F) \subseteq \mathbb{N}$ を考えると、$F \neq G$ ゆえ $D \neq \emptyset$ であり、[部分集合と有限和の有限性](@thm-05-01-finite-set-properties)より $D$ は[有限集合](@def-05-01-finite-and-infinite)である。$(\mathbb{N}, \le)$ は[全順序集合](@def-04-04-total-order-and-chain)であるから、空でない[有限部分集合](@def-05-01-finite-and-infinite) $D$ は[最大元](@def-04-04-max-min-maximal-minimal) $m = \max D \in \mathbb{N}$ をもつ（[有限全順序集合における最大元の存在](@thm-04-04-max-and-maximal-properties)）。$F$ と $G$ の対称性より、一般性を失わず $m \in F \setminus G$（すなわち $m \in F$ かつ $m \notin G$）と仮定してよい。

任意の $s \in \mathbb{N}$ について、$s > m$ ならば $m = \max D$ より $s \notin D$、すなわち $s \in F \Leftrightarrow s \in G$ が成り立つ。そこで
$$C = \{s \in F \mid s > m\} = \{s \in G \mid s > m\}, \qquad F' = \{s \in F \mid s < m\}, \qquad G' = \{s \in G \mid s < m\}$$
とおくと、$F = C \cup \{m\} \cup F'$ および $G = C \cup G'$ はいずれも[対ごとに互いに素](@def-02-04-pairwise-disjoint)な[集合](@def-02-01-set-and-membership)の和（$C, F', G'$ は[空集合](@def-02-01-empty-set)になり得る）として表される。よって $C$ の寄与が相殺され、等比数列の和の公式（$m = 1$ のときは $F' = G' = \emptyset$ ゆえ $0$ とみなす）を用いて、
$$\begin{aligned}
\beta(F) - \beta(G)
&= 2^{m - 1} + \sum_{s \in F'} 2^{s - 1} - \sum_{s \in G'} 2^{s - 1} \\
&\ge 2^{m - 1} - \sum_{s = 1}^{m - 1} 2^{s - 1}
= 2^{m - 1} - (2^{m - 1} - 1) = 1 > 0
\end{aligned}$$
を得る（$G' \subseteq \{1, \dots, m - 1\}$ かつ各項 $2^{s-1} > 0$ を用いた）。したがって $\beta(F) \neq \beta(G)$ であり、$\beta: \mathcal{P}_{\mathrm{fin}}(\mathbb{N}) \to \mathbb{N}_0$ は[単射](@def-03-03-injective-surjective-bijective)である。

いま $A$ は[可算集合](@def-05-01-countable-set)であるから、[単射による可算性の特徴づけ](@thm-05-01-countable-characterizations)により[単射](@def-03-03-injective-surjective-bijective) $f: A \to \mathbb{N}$ を1つ固定する。

**(1) $\mathcal{P}_{\mathrm{fin}}(A)$ の[可算性](@def-05-01-countable-set):** 任意の[有限部分集合](@def-05-01-finite-and-infinite) $F \in \mathcal{P}_{\mathrm{fin}}(A)$ に対し、[制限](@def-03-01-restriction-and-extension) $f|_F: F \to \mathbb{N}$ の[終域](@def-03-01-map)を[像](@def-03-02-image-and-preimage) $f(F) \subseteq \mathbb{N}$ に狭めた[写像](@def-03-01-map) $F \to f(F),\; a \mapsto f(a)$ は[単射](@def-03-03-injective-surjective-bijective)かつ[全射](@def-03-03-injective-surjective-bijective)（すなわち[全単射](@def-03-03-injective-surjective-bijective)）となるから $F \approx f(F)$ であり、したがって $f(F) \in \mathcal{P}_{\mathrm{fin}}(\mathbb{N})$ である。そこで[写像](@def-03-01-map)
$$\Psi: \mathcal{P}_{\mathrm{fin}}(A) \to \mathbb{N}, \qquad \Psi(F) = \beta\bigl(f(F)\bigr) + 1$$
を定める（$\beta(f(F)) \in \mathbb{N}_0$ ゆえ $\Psi(F) \in \mathbb{N}$）。$\Psi(F_1) = \Psi(F_2)$ と仮定すると $\beta(f(F_1)) = \beta(f(F_2))$ であり、$\beta$ の[単射性](@def-03-03-injective-surjective-bijective)から $f(F_1) = f(F_2)$ を得る。さらに $f$ が[単射](@def-03-03-injective-surjective-bijective)であることから、[像と逆像による単射の特徴づけ](@prp-03-03-image-preimage-characterization)により $F_1 = f^{-1}(f(F_1)) = f^{-1}(f(F_2)) = F_2$ を得る。よって $\Psi$ は[単射](@def-03-03-injective-surjective-bijective)であり、[単射による可算性の特徴づけ](@thm-05-01-countable-characterizations)より $\mathcal{P}_{\mathrm{fin}}(A)$ は[可算集合](@def-05-01-countable-set)である。

**(2) $\bigcup_{n \in \mathbb{N}} A^n$ の[可算性](@def-05-01-countable-set):** 各 $n \in \mathbb{N}$ に対し、[写像](@def-03-01-map) $h_n: A^n \to \mathbb{N}$ を次のように定める。任意の順序 $n$ 組 $(a_1, \dots, a_n) \in A^n$ に対し、累積和
$$s_j = \sum_{i = 1}^{j} f(a_i) \in \mathbb{N} \qquad (1 \le j \le n)$$
とおく。各 $i$ で $f(a_i) \in \mathbb{N}$（すなわち $f(a_i) \ge 1$）であるから、$1 \le s_1 < s_2 < \dots < s_n$ であり、空でない[有限部分集合](@def-05-01-finite-and-infinite) $\{s_1, \dots, s_n\} \in \mathcal{P}_{\mathrm{fin}}(\mathbb{N}) \setminus \{\emptyset\}$ が定まる。そこで
$$h_n(a_1, \dots, a_n) = \beta\bigl(\{s_1, \dots, s_n\}\bigr) = \sum_{j = 1}^{n} 2^{s_j - 1} \in \mathbb{N}$$
とおく。ここで各 $h_n$ が[単射](@def-03-03-injective-surjective-bijective)であることを確認する。$h_n(a_1, \dots, a_n) = h_n(b_1, \dots, b_n)$ と仮定し、対応する累積和を $s_1 < \dots < s_n$ および $t_1 < \dots < t_n$ とおく。$\beta$ の[単射性](@def-03-03-injective-surjective-bijective)より、[集合](@def-02-01-set-and-membership)として $S = \{s_1, \dots, s_n\} = \{t_1, \dots, t_n\}$ が一致する。ここで任意の $j \in \{1, \dots, n\}$ に対し、$s_1 < \dots < s_n$ より $\{u \in S \mid u \le s_j\} = \{s_1, \dots, s_j\}$ は[元の個数](@thm-05-01-finite-set-properties)がちょうど $j$ であり、同様に $\{u \in S \mid u \le t_j\} = \{t_1, \dots, t_j\}$ も[元の個数](@thm-05-01-finite-set-properties)がちょうど $j$ である。一方、[自然数の部分集合の可算性](@lem-05-01-subset-of-N)の証明とまったく同様に[写像](@def-03-01-map) $u \mapsto |\{v \in S \mid v \le u\}|$ は $S$ 上で狭義単調増加（[単射](@def-03-03-injective-surjective-bijective)）であるから、すべての $j \in \{1, \dots, n\}$ で $s_j = t_j$ が従う。したがって $f(a_1) = s_1 = t_1 = f(b_1)$、および各 $j \ge 2$ で $f(a_j) = s_j - s_{j-1} = t_j - t_{j-1} = f(b_j)$ となり、$f$ の[単射性](@def-03-03-injective-surjective-bijective)よりすべての $j$ で $a_j = b_j$、すなわち $(a_1, \dots, a_n) = (b_1, \dots, b_n)$（[順序組の相等条件](@prp-02-03-n-tuple-equality)）を得る。

こうして[可算添字集合](@def-05-01-countable-set) $\mathbb{N}$ に添字づけられた明示的な[単射族](@def-03-03-injective-surjective-bijective) $(h_n: A^n \to \mathbb{N})_{n \in \mathbb{N}}$ が得られたため、[列挙族を伴う可算和の可算性](@thm-05-01-countable-union)により $\bigcup_{n \in \mathbb{N}} A^n$ は[可算集合](@def-05-01-countable-set)である。

同様に、[写像表示](@def-03-01-map)の有限列全体 $\bigcup_{n \in \mathbb{N}_0} A^{I_n}$ についても、$n = 0$ では $A^{I_0} = A^\emptyset = \{(\emptyset, A, \emptyset)\}$ に対し[単射](@def-03-03-injective-surjective-bijective) $\tilde{h}_0: A^{I_0} \to \mathbb{N},\; (\emptyset, A, \emptyset) \mapsto 1$ を定め、各 $n \in \mathbb{N}$ では自然な[全単射](@def-03-03-injective-surjective-bijective) $\Phi_n: A^{I_n} \to A^n,\; w \mapsto (w(1), \dots, w(n))$（[一般の直積と配置集合・有限直積の対応](@prp-03-04-basic-properties)）との[合成](@def-03-03-composition) $\tilde{h}_n = h_n \circ \Phi_n: A^{I_n} \to \mathbb{N}$ を定めれば、[可算添字集合](@def-05-01-countable-set) $\mathbb{N}_0$（$n \mapsto n + 1$ が[全単射](@def-03-03-injective-surjective-bijective) $\mathbb{N}_0 \to \mathbb{N}$ を与えるため[可算無限集合](@def-05-01-countable-set)）上の明示的な[単射族](@def-03-03-injective-surjective-bijective) $(\tilde{h}_n)_{n \in \mathbb{N}_0}$ が得られるため、[列挙族を伴う可算和の可算性](@thm-05-01-countable-union)より $\bigcup_{n \in \mathbb{N}_0} A^{I_n}$ も[可算集合](@def-05-01-countable-set)である。

最後に後半の[可算無限性](@def-05-01-countable-set)を確認する。

* **$A \neq \emptyset$ のときの $\bigcup_{n \in \mathbb{N}_0} A^{I_n}$:** ある $a_0 \in A$ を1つ固定し、各 $n \in \mathbb{N}$ に[定値写像](@def-03-01-basic-maps) $c_{a_0}^{(n)}: I_n \to A,\; k \mapsto a_0$ を対応させる[写像](@def-03-01-map) $\mathbb{N} \to \bigcup_{n \in \mathbb{N}_0} A^{I_n}$ を考える。$m \neq n$ のとき $I_m \neq I_n$（[有限集合の元の個数の一意性](@thm-05-01-finite-set-properties)より $I_m \not\approx I_n$）であるため、[写像の相等条件](@prp-03-01-map-equality)より[定義域](@def-03-01-map)の異なる $c_{a_0}^{(m)}$ と $c_{a_0}^{(n)}$ は必ず相異なる。よって[単射](@def-03-03-injective-surjective-bijective) $\mathbb{N} \to \bigcup_{n \in \mathbb{N}_0} A^{I_n}$ が存在し、[可算無限集合の判定](@thm-05-01-countable-characterizations)より $\bigcup_{n \in \mathbb{N}_0} A^{I_n}$ は[可算無限集合](@def-05-01-countable-set)である。
* **$A \approx \mathbb{N}$ のときの $\mathcal{P}_{\mathrm{fin}}(A)$ および $\bigcup_{n \in \mathbb{N}} A^n$:** [写像](@def-03-01-map) $A \to \mathcal{P}_{\mathrm{fin}}(A),\; a \mapsto \{a\}$ は[単射](@def-03-03-injective-surjective-bijective)であり、また $A = A^1 \subseteq \bigcup_{n \in \mathbb{N}} A^n$ であるから、いずれも[無限集合](@def-05-01-finite-and-infinite) $A$ からの[単射](@def-03-03-injective-surjective-bijective)をもつ。したがって[可算無限集合の判定](@thm-05-01-countable-characterizations)より、$\mathcal{P}_{\mathrm{fin}}(A)$ および $\bigcup_{n \in \mathbb{N}} A^n$ はともに[可算無限集合](@def-05-01-countable-set)である。
:::

::: {.callout-note}
## 補足：有限列の2つの表現（$A^n$ と $A^{I_n}$）
2.3 節で帰納的に定義した順序 $n$ 組の[直積](@def-02-03-finite-cartesian-product) $A^n$ と、3.1 節の[配置集合](@def-03-01-set-of-maps) $A^{I_n}$ は、各 $n \in \mathbb{N}$ ごとに[全単射](@def-03-03-injective-surjective-bijective) $(a_1, \dots, a_n) \mapsto (i \mapsto a_i)$ で一対一に対応する。しかし 2.3 節では順序 $1$ 組を $(a) = a$ と定義しているため、たとえば $A = \{1, 2, (1, 2)\}$ のように[順序対](@def-02-03-ordered-pair)自体を元に含む[集合](@def-02-01-set-and-membership)では $(1, 2) \in A^1 \cap A^2$ となり、[和集合](@def-02-04-general-union-intersection) $\bigcup_{n \in \mathbb{N}} A^n$ では異なる長さの[順序組](@def-02-03-finite-cartesian-product)が[集合](@def-02-01-set-and-membership)として一致して「列の長さ」が一意に復元できないことがある。

これに対し、[写像表示](@def-03-01-map) $w \in A^{I_n}$ を採用すると、異なる長さ $m \neq n$ に対して[定義域](@def-03-01-map) $I_m \neq I_n$ となるため、[集合](@def-02-01-set-and-membership) $A$ の構造によらず無条件に $A^{I_m} \cap A^{I_n} = \emptyset$（[対ごとに互いに素](@def-02-04-pairwise-disjoint)）が保証されて列の長さ $n$ が厳密に保存される。さらに、長さ $0$ の空列（[空写像](@prp-03-01-boundary-maps) $(\emptyset, A, \emptyset)$）ただ1元からなる単元集合 $A^{I_0} = A^\emptyset = \{(\emptyset, A, \emptyset)\}$ も統一的に併せて $\bigcup_{n \in \mathbb{N}_0} A^{I_n}$ として扱えるという利点がある。
:::

---

### 具体例・反例

本節の諸定理が具体的な数学的対象でどのように働き、どこで有限の直感と食い違うかを確認しよう。

::: {#exm-05-01-cardinality-examples}
## 対等と可算集合の具体例および注意すべき反例

1. **ヒルベルトの無限ホテル（$\mathbb{N} \approx \mathbb{N} \setminus \{1\} \approx 2\mathbb{N} \approx \mathbb{N}_0$）:**
   無限に多くの客室（$1$ 号室、$2$ 号室、$3$ 号室、……）が満室のホテルを考える。
   * **新たな客が1人到着したとき（$\mathbb{N} \approx \mathbb{N}_0$）:** $k$ 号室の客を $k + 1$ 号室へ移せば $1$ 号室が空き、新客（$0$ 番）を $1$ 号室へ案内できる。数学的には[全単射](@def-03-03-injective-surjective-bijective) $\mathbb{N}_0 \to \mathbb{N},\; n \mapsto n + 1$ に対応する。
   * **新たな客が[可算無限](@def-05-01-countable-set)人到着したとき（$\mathbb{N} \approx 2\mathbb{N}$）:** $k$ 号室の客を $2k$ 号室へ移せば、偶数号室全体 $2\mathbb{N} = \{2, 4, 6, \dots\}$ が既存の客で埋まり、奇数号室全体 $2\mathbb{N} - 1 = \{1, 3, 5, \dots\}$ がすべて空く。これは[全単射](@def-03-03-injective-surjective-bijective) $\mathbb{N} \to 2\mathbb{N},\; n \mapsto 2n$ および $\mathbb{N} \approx \mathbb{N} \cup \mathbb{N}'$（2つの[可算無限集合](@def-05-01-countable-set)の[互いに素](@def-02-02-union-intersection)な[和集合](@def-02-02-union-intersection)が再び $\mathbb{N}$ と[対等](@def-05-01-equinumerosity)）に対応する。
   * **[可算無限](@def-05-01-countable-set)台のバスそれぞれに[可算無限](@def-05-01-countable-set)人の客が乗って到着したとき:** 既存の客と新規の客すべてに $(m, n) \in \mathbb{N} \times \mathbb{N}$ の番号を振り、[カントールの対関数](@prp-05-01-Z-and-NxN-countable) $\varphi(m, n)$ で部屋を割り当てれば全員を収容できる。

2. **幾何学的な「長さ」と「[対等](@def-05-01-equinumerosity)」の決定的違い（$(0, 1) \approx \mathbb{R}$）:**
   実数の開区間 $(0, 1) = \{x \in \mathbb{R} \mid 0 < x < 1\}$ は長さが $1$ の[有界](@def-04-04-bounds-and-sup-inf)な区間であり、$\mathbb{R}$ のごく一部の[真部分集合](@def-02-01-subset)にすぎない。しかし、[写像](@def-03-01-map)
   $$f: (0, 1) \to \mathbb{R}, \qquad f(x) = \ln\frac{x}{1 - x}$$
   および
   $$g: \mathbb{R} \to (0, 1), \qquad g(y) = \frac{e^y}{1 + e^y}$$
   を考えると、任意の $x \in (0, 1)$ に対し $\frac{x}{1 - x} > 0$ ゆえ $f(x) \in \mathbb{R}$ が定まり、任意の $y \in \mathbb{R}$ に対し $0 < e^y < 1 + e^y$ ゆえ $0 < g(y) < 1$（すなわち $g(y) \in (0, 1)$）が定まる。さらに[合成](@def-03-03-composition)を計算すると、
   $$(f \circ g)(y) = \ln\frac{\frac{e^y}{1 + e^y}}{1 - \frac{e^y}{1 + e^y}} = \ln\frac{e^y}{1} = y, \qquad (g \circ f)(x) = \frac{\frac{x}{1 - x}}{1 + \frac{x}{1 - x}} = \frac{\frac{x}{1 - x}}{\frac{1}{1 - x}} = x$$
   が成り立つため、[逆写像の存在と一意性](@thm-03-03-inverse-existence-uniqueness)により $f$ は[全単射](@def-03-03-injective-surjective-bijective)であり、**$(0, 1) \approx \mathbb{R}$** である。この事実は、次節 5.2 節で「$(0, 1)$ の[非可算性](@def-05-01-countable-set)」から直ちに「$\mathbb{R}$ の[非可算性](@def-05-01-countable-set)」を導く際の重要な橋渡しとなる。

3. **格子点集合 $\mathbb{Z}^n$ および整数係数多項式全体 $\mathbb{Z}[x]$ の[可算無限性](@def-05-01-countable-set):**
   * 任意の次元 $n \in \mathbb{N}$ に対し、$\mathbb{Z} \approx \mathbb{N}$ と[有限個の可算集合の直積の可算性](@thm-05-01-finite-ops-and-Q)より、$n$ 次元格子点集合 $\mathbb{Z}^n$ は[可算無限集合](@def-05-01-countable-set)である。
   * 整数係数の1変数多項式全体 $\mathbb{Z}[x] = \{a_0 + a_1 x + \dots + a_d x^d \mid d \in \mathbb{N}_0,\; a_0, \dots, a_d \in \mathbb{Z}\}$ を考える。零多項式には長さ $1$ の[写像](@def-03-01-map) $w_0 \in \mathbb{Z}^{I_1}$（$w_0(1) = 0$）を、非零多項式 $p(x) = a_0 + a_1 x + \dots + a_d x^d$（$d = \deg(p) \in \mathbb{N}_0,\; a_d \neq 0$）には長さ $d + 1$ の係数列を表す[写像](@def-03-01-map) $w_p \in \mathbb{Z}^{I_{d+1}}$（$w_p(k) = a_{k-1}$）を対応させると、多項式の相等（各次数の係数の一致）より $\mathbb{Z}[x]$ から $\bigcup_{n \in \mathbb{N}} \mathbb{Z}^{I_n}$ への[単射](@def-03-03-injective-surjective-bijective)が得られる（詳細検証は演習問題 6 の (1)）。[有限列全体の可算性](@cor-05-01-finite-sequences-and-subsets)と[可算無限集合の判定](@thm-05-01-countable-characterizations)より、$\mathbb{Z}[x]$ は[可算無限集合](@def-05-01-countable-set)である（同様にして有理係数多項式全体 $\mathbb{Q}[x]$ も[可算無限集合](@def-05-01-countable-set)となる）。

4. **注意：[有限直積](@def-02-03-finite-cartesian-product)は[可算](@def-05-01-countable-set)だが「[無限直積](@def-03-04-general-cartesian-product)」は[可算](@def-05-01-countable-set)とは限らない（5.2 節への予告）:**
   [有限個の可算集合の直積の可算性](@thm-05-01-finite-ops-and-Q)では、任意の $n \in \mathbb{N}$ に対して[有限直積](@def-02-03-finite-cartesian-product) $\{0, 1\}^n$ や $\mathbb{N}^n$ が[可算集合](@def-05-01-countable-set)であることを[数学的帰納法](@prp-01-04-mathematical-induction)で証明した。しかし[数学的帰納法](@prp-01-04-mathematical-induction)が保証するのは「すべての**有限な** $n \in \mathbb{N}$」に対する成立のみであり、無限個への極限までは保証しない。実際、2元集合 $\{0, 1\}$ の**[可算無限個](@def-05-01-countable-set)の[直積](@def-03-04-general-cartesian-product)** $\{0, 1\}^{\mathbb{N}}$（$0$ と $1$ からなる無限列全体）は、次節 5.2 節でカントールの対角線論法によって証明するとおり**[非可算集合](@def-05-01-countable-set)**になる。「有限個で成り立つ性質が無限個でもそのまま成り立つとは限らない」という好例である。
:::

![可算和の N × N への単射埋め込みと、開区間 (0, 1) と実数直線 R の全単射](../../assets/figures/fig-05-01-countable-union-and-interval.svg){#fig-05-01-countable-union-and-interval}

<!-- FIGURE_SPEC
id: fig-05-01-countable-union-and-interval
output: assets/figures/fig-05-01-countable-union-and-interval.svg
type: svg
size: 960x440
description: |
  左右2パネル構成で、可算和の可算性の証明構造と (0, 1) ≈ R の全単射を視覚化する。
  左パネル「(a) 可算和 ⋃ A_λ の ℕ × ℕ への単射埋め込み」:
    縦方向に添字行 α(λ) = 1, 2, 3, …（各行に集合 A_{λ_1}, A_{λ_2}, A_{λ_3}, … の元を f_λ で横方向に並べた格子）を描く。
    ある重複元 x が行 1（A_{λ_1}）と行 3（A_{λ_3}）の双方に現れる状況を点線で結び、最小行番号 n_x = 1 の位置 (1, f_{λ_1}(x)) を青丸で採用し、行 3 側の重複点を薄い灰色×印で除外する様子を示す。
    下部に式「F(x) = (n_x, f_{λ_x}(x)) ∈ ℕ × ℕ（最小の行番号 n_x = min N_x を選ぶ）」を注記。
  右パネル「(b) 開区間 (0, 1) と実数直線 ℝ の全単射」:
    直交座標平面上に、横軸 x ∈ (0, 1)（x = 0 と x = 1 に灰色の縦漸近線）、縦軸 y ∈ ℝ を描き、ロジット関数 y = f(x) = ln(x / (1 - x)) の滑らかなS字曲線（(0.5, 0) を通り、x→0+ で -∞、x→1- で +∞ に発散）を緑実線でプロットする。
    横軸の開区間 (0, 1) を太い青線分（両端白抜き丸）で強調し、任意の水平線 y = y_0 が曲線とただ1点 x_0 = e^{y_0}/(1+e^{y_0}) で交わる様子を橙点線で示して全単射であることを視覚化する。
labels:
  - "(a) 可算和 ⋃ A_λ の単射 F: U → ℕ × ℕ"
  - "(b) 全単射 f(x) = ln(x / (1 - x)): (0, 1) → ℝ"
  - "n_x = min N_x で採用"
  - "重複（スキップ）"
  - "F(x) = (n_x, f_{λ_x}(x))"
  - "x = 0"
  - "x = 1"
  - "(0.5, 0)"
  - "y = ln(x / (1 - x))"
style_notes: "白背景、クリーンな学術図表スタイル。左パネルは格子配置と最小行選択のルールが直感的に分かるよう青・灰で対比し、右パネルは漸近線と単調増加グラフを滑らかかつ正確に描画する。"
-->

[可算和](@def-02-04-general-union-intersection)の $\mathbb{N} \times \mathbb{N}$ への[単射による埋め込み](@thm-05-01-countable-union)を @fig-05-01-countable-union-and-interval の (a) に、開区間 $(0, 1)$ と実数直線 $\mathbb{R}$ の[全単射](@def-03-03-injective-surjective-bijective)（@exm-05-01-cardinality-examples の (2)）を @fig-05-01-countable-union-and-interval の (b) に示した。

---

### 演習問題

1. （具体的な[全単射](@def-03-03-injective-surjective-bijective)の構成）以下の各組の[集合](@def-02-01-set-and-membership)が[対等](@def-05-01-equinumerosity)であることを、具体的な[全単射](@def-03-03-injective-surjective-bijective) $f$ を構成し（[逆写像](@def-03-03-inverses)の確認または[単射](@def-03-03-injective-surjective-bijective)・[全射](@def-03-03-injective-surjective-bijective)の検証によって）証明せよ。
   1. $\mathbb{N}_0 \approx \mathbb{N}$、および任意の実数 $a < b$、$c < d$ に対する開区間 $(a, b) \approx (c, d)$。
   2. 閉区間 $[0, 1]$ と開区間 $(0, 1)$（すなわち **$[0, 1] \approx (0, 1)$**）。（ヒント：ヒルベルトの無限ホテルの手法を[可算列](@def-05-01-countable-set) $\{\frac{1}{n} \mid n \in \mathbb{N},\; n \ge 2\} \subseteq (0, 1)$ に適用し、端点 $0, 1$ をこの列の先頭に押し込めよ。）

2. （[有限集合](@def-05-01-finite-and-infinite)の演算と[元の個数](@thm-05-01-finite-set-properties)の公式）$A, B$ を[有限集合](@def-05-01-finite-and-infinite)とする。[有限集合の基本性質](@thm-05-01-finite-set-properties)など本節の定理と[数学的帰納法](@prp-01-04-mathematical-induction)を用いて、以下の公式をすべて厳密に証明せよ（特に $A = \emptyset$ や $B = \emptyset$ の境界条件も確認すること）。
   1. **包除原理（2集合版）:** $|A \cup B| = |A| + |B| - |A \cap B|$（すなわち $|A \cup B| + |A \cap B| = |A| + |B|$）。
   2. **[直積集合](@def-02-03-cartesian-product)の[元の個数](@thm-05-01-finite-set-properties):** $A \times B$ は[有限集合](@def-05-01-finite-and-infinite)であり、$|A \times B| = |A| \cdot |B|$。
   3. **[配置集合](@def-03-01-set-of-maps)の[元の個数](@thm-05-01-finite-set-properties):** $B^A$ は[有限集合](@def-05-01-finite-and-infinite)であり、$|B^A| = |B|^{|A|}$（ただし $0^0 = 1$ と約束する：[空写像の存在と一意性](@prp-03-01-boundary-maps)と整合することを確認せよ）。
   4. **[べき集合](@def-02-03-power-set)の[元の個数](@thm-05-01-finite-set-properties):** $\mathcal{P}(A)$ は[有限集合](@def-05-01-finite-and-infinite)であり、$|\mathcal{P}(A)| = 2^{|A|}$（ヒント：[特性関数](@def-03-01-basic-maps) $\chi_S \in \{0, 1\}^A$ を用いて $\mathcal{P}(A) \approx \{0, 1\}^A$ を示し、(3) を適用せよ）。

3. （$\mathbb{N} \times \mathbb{N}$ の[可算無限性](@def-05-01-countable-set)の別証）初等整数論の既知の事実（素因数分解の一意性）を用いて、以下を証明せよ。
   1. [写像](@def-03-01-map) $f: \mathbb{N} \times \mathbb{N} \to \mathbb{N},\; f(m, n) = 2^m 3^n$ が[単射](@def-03-03-injective-surjective-bijective)であることを示し、[可算集合の特徴づけと継承性](@thm-05-01-countable-characterizations)を用いて $\mathbb{N} \times \mathbb{N} \approx \mathbb{N}$ の別証を与えよ。
   2. [写像](@def-03-01-map) $\psi: \mathbb{N} \times \mathbb{N} \to \mathbb{N},\; \psi(m, n) = 2^{m - 1}(2n - 1)$ が**[全単射](@def-03-03-injective-surjective-bijective)**であることを証明せよ。

4. （有理数集合の[単射](@def-03-03-injective-surjective-bijective)による別証と開区間内の有理数）以下を証明せよ。
   1. 任意の有理数 $r \in \mathbb{Q}$ が「$r = 0$ のときは $(0, 1)$、$r \neq 0$ のときは[互いに素](@def-02-02-union-intersection)な整数 $p \in \mathbb{Z} \setminus \{0\}$ と正の整数 $q \in \mathbb{N}$ による既約分数表示 $r = \frac{p}{q}$」として一意に表されることを用いて、[単射](@def-03-03-injective-surjective-bijective) $\iota_{\mathbb{Q}}: \mathbb{Q} \to \mathbb{Z} \times \mathbb{N}$ を構成し、$\mathbb{Q} \approx \mathbb{N}$ の別証を与えよ。
   2. 開区間 $(0, 1)$ に含まれる有理数全体の[集合](@def-02-01-set-and-membership) $\mathbb{Q} \cap (0, 1)$ は[可算無限集合](@def-05-01-countable-set)であることを証明せよ。

5. （[可算無限集合](@def-05-01-countable-set)への元の追加・除去）$A$ を[可算無限集合](@def-05-01-countable-set)（$A \approx \mathbb{N}$）とする。このとき以下を証明せよ。
   1. 任意の[可算集合](@def-05-01-countable-set) $B$ に対し、[和集合](@def-02-02-union-intersection) $A \cup B$ は[可算無限集合](@def-05-01-countable-set)である（すなわち $A \cup B \approx A$）。
   2. 任意の[有限部分集合](@def-05-01-finite-and-infinite) $F \subseteq A$ に対し、[差集合](@def-02-02-difference) $A \setminus F$ は[可算無限集合](@def-05-01-countable-set)である（すなわち $A \setminus F \approx A$）。
   3. 一方、$B \subseteq A$ が**[可算無限部分集合](@def-05-01-countable-set)**のときは、$A \setminus B$ は[有限集合](@def-05-01-finite-and-infinite)（[空集合](@def-02-01-empty-set)を含む）にも[可算無限集合](@def-05-01-countable-set)にもなり得ることを具体例で示せ。

6. （多項式集合および[互いに素](@def-02-02-union-intersection)な開区間族の[可算性](@def-05-01-countable-set)）以下を（選択公理を使わずに）証明せよ。
   1. 整数係数多項式全体の[集合](@def-02-01-set-and-membership) $\mathbb{Z}[x]$（@exm-05-01-cardinality-examples の (3)）は[可算無限集合](@def-05-01-countable-set)であることを、[単射](@def-03-03-injective-surjective-bijective) $\mathbb{Z}[x] \to \bigcup_{n \in \mathbb{N}} \mathbb{Z}^{I_n}$ を明示して厳密に証明せよ。
   2. 実数直線 $\mathbb{R}$ 上の空でない開区間 $(a, b)$（$a, b \in \mathbb{R},\; a < b$）からなる[集合族](@def-02-04-set-family) $\mathcal{I} \subseteq \mathcal{P}(\mathbb{R})$ が**[対ごとに互いに素](@def-02-04-pairwise-disjoint)**（すなわち任意の $J_1, J_2 \in \mathcal{I}$ に対し $J_1 \neq J_2 \Rightarrow J_1 \cap J_2 = \emptyset$）であると仮定する。このとき、$\mathcal{I}$ は必ず**[可算集合](@def-05-01-countable-set)**であることを証明せよ。（ヒント：$\mathbb{Q} \approx \mathbb{N}$ の[全単射](@def-03-03-injective-surjective-bijective) $\alpha: \mathbb{Q} \to \mathbb{N}$ を1つ固定し、各開区間 $J \in \mathcal{I}$ が有理数を含むことから $J \cap \mathbb{Q} \neq \emptyset$ となることを用いて、$\mathbb{N}$ の[整列性](@thm-04-04-natural-numbers-well-ordering)により $\mathcal{I} \to \mathbb{N}$ の[単射](@def-03-03-injective-surjective-bijective)を構成せよ。）

::: {.callout-tip collapse="true"}
## ヒント・解答方針

**問1**

* **(1)**
  * $\mathbb{N}_0 \approx \mathbb{N}$：$f: \mathbb{N}_0 \to \mathbb{N},\; n \mapsto n + 1$ と $g: \mathbb{N} \to \mathbb{N}_0,\; k \mapsto k - 1$ が互いに[逆写像](@def-03-03-inverses)（$g \circ f = \mathrm{id}_{\mathbb{N}_0},\; f \circ g = \mathrm{id}_{\mathbb{N}}$）であるから[全単射](@def-03-03-injective-surjective-bijective)。
  * $(a, b) \approx (c, d)$：1次関数 $f: (a, b) \to (c, d),\; x \mapsto c + \frac{d - c}{b - a}(x - a)$ を考える。$b - a > 0,\; d - c > 0$ より $a < x < b \Leftrightarrow 0 < \frac{x - a}{b - a} < 1 \Leftrightarrow c < f(x) < d$ ゆえ well-defined であり、[逆写像](@def-03-03-inverses) $g(y) = a + \frac{b - a}{d - c}(y - c)$ をもつため[全単射](@def-03-03-injective-surjective-bijective)である。
* **(2)** [可算列](@def-05-01-countable-set)の[集合](@def-02-01-set-and-membership) $E = \bigl\{\frac{1}{n} \;\big|\; n \in \mathbb{N},\; n \ge 2\bigr\} = \bigl\{\frac{1}{2}, \frac{1}{3}, \frac{1}{4}, \dots\bigr\} \subseteq (0, 1)$ をとり、[写像](@def-03-01-map) $f: [0, 1] \to (0, 1)$ を
  $$f(x) = \begin{cases} \dfrac{1}{2} & (x = 0) \\[6pt] \dfrac{1}{3} & (x = 1) \\[6pt] \dfrac{1}{n + 2} & \left(x = \dfrac{1}{n},\; n \in \mathbb{N},\; n \ge 2\right) \\[6pt] x & \bigl(x \in (0, 1) \setminus E\bigr) \end{cases}$$
  と定める。$f$ は $\{0, 1\} \cup E$ を $E$ へ一対一に対応させ（$0 \mapsto \frac{1}{2},\; 1 \mapsto \frac{1}{3},\; \frac{1}{2} \mapsto \frac{1}{4},\; \frac{1}{3} \mapsto \frac{1}{5}, \dots$）、残りの点 $(0, 1) \setminus E$ を恒等的に写す。[逆写像](@def-03-03-inverses) $g: (0, 1) \to [0, 1]$ は $g(\frac{1}{2}) = 0,\; g(\frac{1}{3}) = 1,\; g(\frac{1}{m}) = \frac{1}{m - 2}$ ($m \ge 4$)、その他の $y \in (0, 1) \setminus E$ で $g(y) = y$ と明示でき、$g \circ f = \mathrm{id}_{[0, 1]}$ かつ $f \circ g = \mathrm{id}_{(0, 1)}$ より $f$ は[全単射](@def-03-03-injective-surjective-bijective)である。

**問2**

* **(1)** $A \cup B = A \cup (B \setminus A)$（[互いに素](@def-02-02-union-intersection)）かつ $B = (A \cap B) \cup (B \setminus A)$（[互いに素](@def-02-02-union-intersection)）である。[部分集合と有限和の有限性](@thm-05-01-finite-set-properties)より、$|A \cup B| = |A| + |B \setminus A|$ および $|B| = |A \cap B| + |B \setminus A|$ が成り立つ。後者より $|B \setminus A| = |B| - |A \cap B|$ を前者に代入すれば $|A \cup B| = |A| + |B| - |A \cap B|$ を得る（$A = \emptyset$ や $B = \emptyset$ でも $|A \cap B| = 0$ となりそのまま成立）。
* **(2)** $m = |A|,\; n = |B|$ とおくと $A \times B \approx I_m \times I_n$（[直積と対等の整合性](@prp-05-01-equinumerosity-properties)）であるから、$|I_m \times I_n| = m \cdot n$ を $m \in \mathbb{N}_0$ に関する[数学的帰納法](@prp-01-04-mathematical-induction)で示せばよい。
  * $m = 0$：$I_0 \times I_n = \emptyset \times I_n = \emptyset$ ゆえ $|\emptyset| = 0 = 0 \cdot n$。
  * $m \to m + 1$：$I_{m+1} \times I_n = (I_m \times I_n) \cup (\{m + 1\} \times I_n)$ は[互いに素](@def-02-02-union-intersection)な[和集合](@def-02-02-union-intersection)であり（[直積と和集合の分配法則](@thm-02-03-cartesian-product-operations)）、$\{m + 1\} \times I_n \approx I_n$（$(m + 1, j) \mapsto j$ が[全単射](@def-03-03-injective-surjective-bijective)）ゆえ、[帰納法の仮定](@prp-01-04-mathematical-induction)と[有限和の有限性と加法性](@thm-05-01-finite-set-properties)より $|I_{m+1} \times I_n| = m \cdot n + n = (m + 1) \cdot n$。
* **(3)** $m = |A|,\; n = |B|$ とおくと $B^A \approx I_n^{I_m}$（[配置集合と対等の整合性](@prp-05-01-equinumerosity-properties)）であるから、$|I_n^{I_m}| = n^m$ を $m \in \mathbb{N}_0$ に関する[数学的帰納法](@prp-01-04-mathematical-induction)で示せばよい。
  * $m = 0$：$I_0 = \emptyset$ ゆえ、[空写像の存在と一意性](@prp-03-01-boundary-maps)より $I_n^\emptyset = \{(\emptyset, I_n, \emptyset)\}$ は[空写像](@prp-03-01-boundary-maps)ただ1元からなる単元集合であり、$|I_n^\emptyset| = 1 = n^0$（$n = 0$ でも[空写像](@prp-03-01-boundary-maps)がただ1つ存在するため $0^0 = 1$ と完全に整合する！）。
  * $m \to m + 1$：[写像の制限](@def-03-01-restriction-and-extension)と値への対応 $\Phi: I_n^{I_{m+1}} \to I_n^{I_m} \times I_n,\; u \mapsto (u|_{I_m}, u(m + 1))$ を考える。$I_{m+1} = I_m \cup \{m + 1\}$（[互いに素](@def-02-02-union-intersection)）であるから、[写像の貼り合わせ](@prp-03-01-gluing-maps)により $\Phi$ は[全単射](@def-03-03-injective-surjective-bijective)である。したがって (2) と[帰納法の仮定](@prp-01-04-mathematical-induction)から $|I_n^{I_{m+1}}| = |I_n^{I_m}| \cdot |I_n| = n^m \cdot n = n^{m+1}$ を得る（$n = 0$ のときも $0^{m+1} = 0$ となり[非空集合から空集合への写像の非存在](@prp-03-01-boundary-maps)と整合する）。
* **(4)** [写像](@def-03-01-map) $\Xi: \mathcal{P}(A) \to \{0, 1\}^A,\; S \mapsto \chi_S$（[特性関数](@def-03-01-basic-maps)）と、[逆向き写像](@def-03-01-map) $\Upsilon: \{0, 1\}^A \to \mathcal{P}(A),\; u \mapsto u^{-1}(\{1\})$ を考える。任意の $S \in \mathcal{P}(A)$ で $\chi_S^{-1}(\{1\}) = \{a \in A \mid \chi_S(a) = 1\} = S$ である。また任意の $u \in \{0, 1\}^A$ と任意の $a \in A$ に対し、$u$ の[終域](@def-03-01-map)が $\{0, 1\}$ であるため $u(a) \in \{0, 1\}$ であり、$\chi_{u^{-1}(\{1\})}(a) = 1 \Leftrightarrow a \in u^{-1}(\{1\}) \Leftrightarrow u(a) = 1$（したがって $\chi_{u^{-1}(\{1\})}(a) = 0 \Leftrightarrow u(a) = 0$）より $\chi_{u^{-1}(\{1\})} = u$ が成り立つ。よって $\Xi$ は[全単射](@def-03-03-injective-surjective-bijective)であり $\mathcal{P}(A) \approx \{0, 1\}^A$ を得、(3) より $|\mathcal{P}(A)| = |\{0, 1\}|^{|A|} = 2^{|A|}$ である。

**問3**

* **(1)** $f(m_1, n_1) = f(m_2, n_2)$ すなわち $2^{m_1} 3^{n_1} = 2^{m_2} 3^{n_2}$ と仮定する。素因数分解の一意性により、素因数 $2$ の指数と素因数 $3$ の指数がそれぞれ一致するため $m_1 = m_2$ かつ $n_1 = n_2$、すなわち $(m_1, n_1) = (m_2, n_2)$ である。よって $f$ は[単射](@def-03-03-injective-surjective-bijective)であり、[単射による可算性の特徴づけ](@thm-05-01-countable-characterizations)より $\mathbb{N} \times \mathbb{N}$ は[可算集合](@def-05-01-countable-set)である。さらに $k \mapsto (k, 1)$ は[単射](@def-03-03-injective-surjective-bijective) $\mathbb{N} \to \mathbb{N} \times \mathbb{N}$ であるから、[可算無限集合の判定](@thm-05-01-countable-characterizations)より $\mathbb{N} \times \mathbb{N} \approx \mathbb{N}$ である。
* **(2)** **[単射性](@def-03-03-injective-surjective-bijective):** $2^{m_1 - 1}(2n_1 - 1) = 2^{m_2 - 1}(2n_2 - 1)$ と仮定する。$2n_1 - 1$ と $2n_2 - 1$ はともに奇数であるから素因数 $2$ をもたない。素因数分解の一意性（あるいは $m_1 < m_2$ と仮定して両辺を $2^{m_1 - 1}$ で割ると左辺が奇数・右辺が偶数となり[矛盾](@def-01-02-tautology-contradiction)する議論）より $m_1 - 1 = m_2 - 1$、すなわち $m_1 = m_2$ を得る。両辺を $2^{m_1 - 1} > 0$ で割れば $2n_1 - 1 = 2n_2 - 1$ ゆえ $n_1 = n_2$ となる。
  **[全射性](@def-03-03-injective-surjective-bijective):** 任意の $k \in \mathbb{N}$ をとる。[集合](@def-02-01-set-and-membership) $E_k = \{r \in \mathbb{N}_0 \mid 2^r \text{ が } k \text{ を割り切る}\}$ を考えると、$0 \in E_k$ かつ任意の $r \in E_k$ で $r < 2^r \le k$ ゆえ $E_k$ は空でない[有限部分集合](@def-05-01-finite-and-infinite)であり、[最大元](@def-04-04-max-min-maximal-minimal) $r_0 = \max E_k \in \mathbb{N}_0$ をもつ。$q = k / 2^{r_0} \in \mathbb{N}$ とおくと、$r_0$ の最大性より $q$ は $2$ で割り切れない（すなわち奇数である）。よってある $n \in \mathbb{N}$ が存在して $q = 2n - 1$ と書け、$m = r_0 + 1 \in \mathbb{N}$ とおけば $\psi(m, n) = 2^{r_0}(2n - 1) = k$ を得る。

**問4**

* **(1)** 各 $r \in \mathbb{Q}$ に対し、$r = 0$ なら $\iota_{\mathbb{Q}}(0) = (0, 1)$、$r \neq 0$ なら一意な既約分数表示 $r = \frac{p}{q}$（$p \in \mathbb{Z} \setminus \{0\},\; q \in \mathbb{N},\; \gcd(|p|, q) = 1$）に対して $\iota_{\mathbb{Q}}(r) = (p, q)$ と定める。もし $\iota_{\mathbb{Q}}(r_1) = \iota_{\mathbb{Q}}(r_2) = (p, q)$ ならば $r_1 = \frac{p}{q} = r_2$（$p = 0, q = 1$ の場合も $r_1 = 0 = r_2$）であるから、$\iota_{\mathbb{Q}}: \mathbb{Q} \to \mathbb{Z} \times \mathbb{N}$ は[単射](@def-03-03-injective-surjective-bijective)である。$\mathbb{Z} \times \mathbb{N} \approx \mathbb{N}$ との[合成](@def-03-03-composition)により[単射](@def-03-03-injective-surjective-bijective) $\mathbb{Q} \to \mathbb{N}$ を得るので $\mathbb{Q}$ は[可算集合](@def-05-01-countable-set)であり、$\mathbb{N} \subseteq \mathbb{Q}$ より[可算無限集合](@def-05-01-countable-set)である。
* **(2)** $\mathbb{Q} \cap (0, 1) \subseteq \mathbb{Q}$ は[可算集合](@def-05-01-countable-set)の[部分集合](@def-02-01-subset)であるから[可算集合](@def-05-01-countable-set)である（[可算集合の部分集合の可算性](@thm-05-01-countable-characterizations)）。一方、[写像](@def-03-01-map) $j: \mathbb{N} \to \mathbb{Q} \cap (0, 1),\; n \mapsto \frac{1}{n + 1}$ は任意の $n \in \mathbb{N}$ で $0 < \frac{1}{n + 1} < 1$ かつ $\frac{1}{n_1 + 1} = \frac{1}{n_2 + 1} \Rightarrow n_1 = n_2$ より[単射](@def-03-03-injective-surjective-bijective)である。したがって[可算無限集合の判定](@thm-05-01-countable-characterizations)により $\mathbb{Q} \cap (0, 1)$ は[可算無限集合](@def-05-01-countable-set)である。

**問5**

* **(1)** $A, B$ がともに[可算集合](@def-05-01-countable-set)であるから、[有限個の可算集合の和集合の可算性](@thm-05-01-finite-ops-and-Q)により $A \cup B$ は[可算集合](@def-05-01-countable-set)である。また[無限集合](@def-05-01-finite-and-infinite) $A$ が[部分集合](@def-02-01-subset) $A \subseteq A \cup B$ をなすから、[可算無限集合の判定](@thm-05-01-countable-characterizations)により $A \cup B$ は[可算無限集合](@def-05-01-countable-set)（$A \cup B \approx \mathbb{N} \approx A$）である。
* **(2)** $A \setminus F \subseteq A$ は[可算集合](@def-05-01-countable-set)の[部分集合](@def-02-01-subset)であるから[可算集合](@def-05-01-countable-set)である。ここで[背理法](@thm-01-04-inference-laws)のため $A \setminus F$ が[有限集合](@def-05-01-finite-and-infinite)であると仮定すると、$A = (A \setminus F) \cup F$ は2つの[有限集合](@def-05-01-finite-and-infinite)の[和集合](@def-02-02-union-intersection)となるから、[有限和の有限性と加法性](@thm-05-01-finite-set-properties)により $A$ が[有限集合](@def-05-01-finite-and-infinite)となり $A \approx \mathbb{N}$ に[矛盾](@def-01-02-tautology-contradiction)する。よって $A \setminus F$ は[無限集合](@def-05-01-finite-and-infinite)であり、[可算](@def-05-01-countable-set)かつ無限ゆえ[可算無限集合](@def-05-01-countable-set)（$A \setminus F \approx \mathbb{N} \approx A$）である。
* **(3)** $A = \mathbb{N}$ とする。
  * $B = \mathbb{N}$（[可算無限](@def-05-01-countable-set)）なら $A \setminus B = \emptyset$（[元の個数](@thm-05-01-finite-set-properties) $0$ の[有限集合](@def-05-01-finite-and-infinite)）。
  * $B = \{n \in \mathbb{N} \mid n \ge 4\}$（[可算無限](@def-05-01-countable-set)）なら $A \setminus B = \{1, 2, 3\}$（[元の個数](@thm-05-01-finite-set-properties) $3$ の[有限集合](@def-05-01-finite-and-infinite)）。
  * $B = 2\mathbb{N} = \{2, 4, 6, \dots\}$（[可算無限](@def-05-01-countable-set)）なら $A \setminus B = \{1, 3, 5, \dots\}$（$k \mapsto 2k - 1$ により $\mathbb{N}$ と[対等](@def-05-01-equinumerosity)な[可算無限集合](@def-05-01-countable-set)）。

**問6**

* **(1)** 整数係数多項式 $p(x) \in \mathbb{Z}[x]$ に対し、[写像](@def-03-01-map) $\Phi: \mathbb{Z}[x] \to \bigcup_{n \in \mathbb{N}} \mathbb{Z}^{I_n}$ を次のように定める。
  * $p(x) = 0$（零多項式）のとき：長さ $1$ の[写像](@def-03-01-map) $w_0 \in \mathbb{Z}^{I_1}$（$w_0(1) = 0$）に対応させる。
  * $p(x) \neq 0$ のとき：$p(x) = a_0 + a_1 x + \dots + a_d x^d$（$d = \deg(p) \in \mathbb{N}_0,\; a_d \neq 0$）に対し、長さ $d + 1$ の[写像](@def-03-01-map) $w_p \in \mathbb{Z}^{I_{d+1}}$ を $w_p(k) = a_{k - 1}$（$1 \le k \le d + 1$）で定め、$\Phi(p) = w_p$ とする。

  $\Phi(p) = \Phi(q)$ と仮定する。まず $p = 0$ のとき、$\Phi(q) = \Phi(0) = w_0 \in \mathbb{Z}^{I_1}$ であるから、[写像の相等条件](@prp-03-01-map-equality)より $\operatorname{dom}(\Phi(q)) = I_1$ かつ $(\Phi(q))(1) = w_0(1) = 0$ である。一方、非零の $0$ 次多項式 $q = a_0 \neq 0$ では $(\Phi(q))(1) = a_0 \neq 0$、正の次数の多項式 $q$ では[定義域](@def-03-01-map)が $I_{\deg(q)+1} \neq I_1$ であるから、$q = 0 = p$ でなければならない。対称に $q = 0$ のときも $p = 0 = q$ である。次に $p \neq 0$ かつ $q \neq 0$ のときは、それぞれの次数 $d_p = \deg(p),\; d_q = \deg(q) \in \mathbb{N}_0$ に対し、[定義域](@def-03-01-map)の一致 $I_{d_p + 1} = I_{d_q + 1}$ より $d_p = d_q$（[有限集合の元の個数の一意性](@thm-05-01-finite-set-properties)）を得、さらにすべての $k \in I_{d_p + 1}$ で値 $w_p(k) = w_q(k)$（すなわち全係数）が一致するから $p = q$ である。よって $\Phi$ は[単射](@def-03-03-injective-surjective-bijective)である。[有限列全体と有限部分集合全体の可算性](@cor-05-01-finite-sequences-and-subsets)より $\bigcup_{n \in \mathbb{N}_0} \mathbb{Z}^{I_n}$ は[可算集合](@def-05-01-countable-set)であり、その[部分集合](@def-02-01-subset) $\bigcup_{n \in \mathbb{N}} \mathbb{Z}^{I_n}$ も[可算集合の部分集合の可算性](@thm-05-01-countable-characterizations)より[可算集合](@def-05-01-countable-set)であるから、[単射による可算性の特徴づけ](@thm-05-01-countable-characterizations)により $\mathbb{Z}[x]$ は[可算集合](@def-05-01-countable-set)である。また定数多項式として $\mathbb{Z} \subseteq \mathbb{Z}[x]$（あるいは[単射](@def-03-03-injective-surjective-bijective) $n \mapsto n x$）を含むため[無限集合](@def-05-01-finite-and-infinite)であり、したがって $\mathbb{Z}[x]$ は[可算無限集合](@def-05-01-countable-set)である。
* **(2)** $\mathbb{Q} \approx \mathbb{N}$（[有理数全体の可算無限性](@thm-05-01-finite-ops-and-Q)）であるから、[全単射](@def-03-03-injective-surjective-bijective) $\alpha: \mathbb{Q} \to \mathbb{N}$ を1つ固定する。任意の開区間 $J = (a, b) \in \mathcal{I}$（$a < b$）に対し、有理数の稠密性より $a < q < b$ を満たす有理数 $q \in \mathbb{Q}$ が少なくとも1つ存在する（実際、$b - a > 0$ より $n > \frac{1}{b - a}$ なる $n \in \mathbb{N}$ をとれば、$na < m < nb$ を満たす整数 $m \in \mathbb{Z}$ が存在して $q = \frac{m}{n} \in (a, b) \cap \mathbb{Q}$ となる）。よって $J \cap \mathbb{Q} \neq \emptyset$ であり、[像](@def-03-02-image-and-preimage) $\alpha(J \cap \mathbb{Q}) \subseteq \mathbb{N}$ は空でない。$(\mathbb{N}, \le)$ の[整列性](@thm-04-04-natural-numbers-well-ordering)により[最小元](@def-04-04-max-min-maximal-minimal) $\min \alpha(J \cap \mathbb{Q}) \in \mathbb{N}$ がただ一つ定まるから、[写像](@def-03-01-map)
  $$F: \mathcal{I} \to \mathbb{N}, \qquad F(J) = \min \alpha(J \cap \mathbb{Q})$$
  が（選択公理を一切使わずに）well-defined に定まる。ここで $F(J_1) = F(J_2) = k$ と仮定すると、$q_0 = \alpha^{-1}(k) \in \mathbb{Q}$ は $q_0 \in J_1 \cap \mathbb{Q}$ かつ $q_0 \in J_2 \cap \mathbb{Q}$ を満たすため、$q_0 \in J_1 \cap J_2$ すなわち $J_1 \cap J_2 \neq \emptyset$ である。$\mathcal{I}$ は[対ごとに互いに素](@def-02-04-pairwise-disjoint)であるから、[対偶](@thm-01-02-contrapositive)より $J_1 = J_2$ を得る。したがって $F: \mathcal{I} \to \mathbb{N}$ は[単射](@def-03-03-injective-surjective-bijective)であり、[単射による可算性の特徴づけ](@thm-05-01-countable-characterizations)により $\mathcal{I}$ は[可算集合](@def-05-01-countable-set)である。
:::
