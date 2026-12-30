## 対等と可算集合

### 導入

第1章から第4章にかけて、私たちは命題・述語論理、集合の基本演算、写像、そして同値関係・順序関係という大学数学の骨格を整備してきた。第5章では、これらすべての道具を総動員して、集合の「要素の多さ（大きさ）」を無限集合にまで拡張して捉える**濃度**（cardinality）の理論を展開する。

有限個の元からなる集合であれば、元を「$1, 2, \dots, n$」と数え上げることで大きさを比較できる。しかし自然数全体 $\mathbb{N}$、整数全体 $\mathbb{Z}$、有理数全体 $\mathbb{Q}$、実数全体 $\mathbb{R}$ のような無限集合では、最後まで数え切ることができない。19世紀後半に集合論を創始したゲオルク・カントール（Georg Cantor）の画期的な発想は、「2つの集合の大きさが等しい」という概念を、要素を数える操作から切り離し、**2つの集合の間に全単射が存在すること（対等）**として定義した点にある。

この単純な定義から出発すると、私たちの有限の直感を覆す驚くべき現象が次々と現れる。たとえば、$\mathbb{N}$ はその真部分集合である正の偶数全体 $2\mathbb{N}$ と同じ大きさをもち、さらに $\mathbb{Z}$ や稠密に分布する $\mathbb{Q}$ さえも $\mathbb{N}$ とまったく同じ大きさ（可算無限）であることが厳密に証明される。一方、次節 5.2 節では、実数全体 $\mathbb{R}$ は $\mathbb{N}$ とは決して一対一に対応づけられない「真に大きな無限」（非可算集合）であることを示す。

本節では、以下の4つの柱に沿って濃度の基礎を厳密に構築する。

1. **集合の対等:** 全単射の存在によって定まる対等関係 $A \approx B$ を定義し、同値律および互いに素な和集合・直積・配置集合・べき集合との整合性を証明する。
2. **有限集合と無限集合:** 標準有限集合 $I_n = \{1, \dots, n\}$ との対等によって有限集合・無限集合を定義し、**鳩の巣原理**、元の個数 $|A|$ の一意性、真部分集合との非対等性、同個数集合間での単射・全射・全単射の同値性、および $\mathbb{N}$ の無限性を確立する。
3. **可算集合とその特徴づけ:** 可算無限集合・可算集合・非可算集合を定義し、$\mathbb{N}$ の任意の部分集合が可算であることを再帰定理や選択公理を用いずに直接証明したうえで、単射 $A \to \mathbb{N}$ および（$A \neq \emptyset$ における）全射 $\mathbb{N} \to A$ による同値な特徴づけを導く。
4. **$\mathbb{Z}, \mathbb{N} \times \mathbb{N}, \mathbb{Q}$ の可算性と可算和:** 明示的な全単射（特に**カントールの対関数**）を用いて $\mathbb{Z} \approx \mathbb{N}$ と $\mathbb{N} \times \mathbb{N} \approx \mathbb{N}$ を証明し、さらに全射像の可算性と無限性から $\mathbb{Q} \approx \mathbb{N}$ を導いたうえで、有限直積・有限和・**可算和の可算性**（および有限列全体・有限部分集合全体の可算性）を確立する。

---

### 集合の対等

まず、2つの集合の「大きさが等しい」ことを表す最も基本的な関係——**対等**——を定義しよう。

::: {#def-05-01-equinumerosity}
## 集合の対等
2つの集合 $A, B$ に対し、$A$ から $B$ への**全単射** $f: A \to B$（@def-03-03-injective-surjective-bijective）が存在するとき、$A$ と $B$ は**対等**（equinumerous / equipotent、または**同じ濃度をもつ**）であるといい、
$$A \approx B$$ {#eq-05-01-equinumerosity}
と表記する。また、$A$ と $B$ が対等でないこと（すなわち $A$ から $B$ への全単射が存在しないこと）を $A \not\approx B$ と書く。
:::

::: {.callout-note}
## 対等の記号について
集合論の文献では、対等を $A \sim B$ と表記する流儀と $A \approx B$ と表記する流儀の双方が広く用いられる。本書では、4.2 節で導入した一般的な同値関係の中置記号 $\sim$（@def-04-02-equivalence-relation）との混同を避けるため、対等には一貫して **$A \approx B$** を用いる。なお、5.3 節で濃度の大小比較を導入したのちも、$A \approx B$ は「$A$ と $B$ が同じ濃度をもつこと」を表す基本記号として機能する。
:::

対等関係 $\approx$ は、同値関係と同じ3つの法則（反射律・対称律・推移律）を満たし、さらに第2章・第3章で導入した基本的な集合演算とよく整合する。

::: {#prp-05-01-equinumerosity-properties}
## 対等の基本性質と集合演算との整合性
任意の集合 $A, B, C, A', B'$ に対し、以下が成り立つ。

1. **同値律:**
   * **反射律:** $A \approx A$
   * **対称律:** $A \approx B \;\Rightarrow\; B \approx A$
   * **推移律:** $(A \approx B \land B \approx C) \;\Rightarrow\; A \approx C$
   特に、任意の固定された集合族 $\mathcal{U}$ 上に制限された二項関係 $\{(X, Y) \in \mathcal{U} \times \mathcal{U} \mid X \approx Y\}$ は、$\mathcal{U}$ 上の同値関係（@def-04-02-equivalence-relation）である。
2. **空集合および単元集合との対等:**
   * $A \approx \emptyset \;\Longleftrightarrow\; A = \emptyset$
   * 任意の対象 $a, b$ に対し $\{a\} \approx \{b\}$ である。
3. **基本集合演算との整合性:** $A \approx A'$ かつ $B \approx B'$ であると仮定する。このとき次が成り立つ。
   * **(i) 互いに素な和集合:** $A \cap B = \emptyset$ かつ $A' \cap B' = \emptyset$ ならば、$A \cup B \approx A' \cup B'$。
   * **(ii) 直積集合:** $A \times B \approx A' \times B'$。
   * **(iii) 配置集合:** $B^A \approx (B')^{A'}$。
   * **(iv) べき集合:** $\mathcal{P}(A) \approx \mathcal{P}(A')$。
:::

::: {.proof}
**(1)** 反射律・対称律・推移律を第3章の基本定理から順に確認する。

* **反射律:** 恒等写像 $\mathrm{id}_A: A \to A$（@def-03-01-basic-maps の (1)）は $\mathrm{id}_A \circ \mathrm{id}_A = \mathrm{id}_A$ より自身の逆写像をもつから、@thm-03-03-inverse-existence-uniqueness により全単射である。よって $A \approx A$。
* **対称律:** $A \approx B$ と仮定すると、全単射 $f: A \to B$ が存在する。@thm-03-03-inverse-existence-uniqueness により逆写像 $f^{-1}: B \to A$ が存在し、さらに @prp-03-03-inverse-properties の (2) より $f^{-1}$ も全単射である（$(f^{-1})^{-1} = f$）。よって $B \approx A$。
* **推移律:** $A \approx B$ かつ $B \approx C$ と仮定すると、全単射 $f: A \to B$ および $g: B \to C$ が存在する。合成写像の保存則（@thm-03-03-composition-inj-surj の (3)）により合成写像 $g \circ f: A \to C$ は全単射である。よって $A \approx C$。

任意の集合族 $\mathcal{U}$ に対し、$\{(X, Y) \in \mathcal{U} \times \mathcal{U} \mid X \approx Y\} \subseteq \mathcal{U} \times \mathcal{U}$ が反射律・対称律・推移律を満たすことは上の3性質から直ちに従う。

**(2)**

* **($A \approx \emptyset \Leftrightarrow A = \emptyset$):** ($\Leftarrow$) は反射律 $\emptyset \approx \emptyset$ そのものである。($\Rightarrow$) 対偶（@thm-01-02-contrapositive）で示す。$A \neq \emptyset$ と仮定すると、3.1 節の境界挙動（@prp-03-01-boundary-maps の (2)）より $\emptyset^A = \emptyset$ であり、$A$ から $\emptyset$ への写像自体が1つも存在しない。したがって全単射も存在せず $A \not\approx \emptyset$ である。
* **($\{a\} \approx \{b\}$):** 定値写像 $c_b: \{a\} \to \{b\},\; a \mapsto b$ および $c_a: \{b\} \to \{a\},\; b \mapsto a$ は $c_a \circ c_b = \mathrm{id}_{\{a\}}$、$c_b \circ c_a = \mathrm{id}_{\{b\}}$ を満たすから、@thm-03-03-inverse-existence-uniqueness により $c_b$ は全単射である。よって $\{a\} \approx \{b\}$。

**(3)** 仮定より全単射 $f: A \to A'$ および $g: B \to B'$ が存在し、@thm-03-03-inverse-existence-uniqueness よりそれぞれの逆写像 $f^{-1}: A' \to A$、$g^{-1}: B' \to B$ が存在する。以下、各演算について全単射とその逆写像を明示的に構成する。

* **(i) 互いに素な和集合:** $A \cap B = \emptyset$ かつ $A' \cap B' = \emptyset$ とする。包含写像 $\iota_{A'}: A' \to A' \cup B'$、$\iota_{B'}: B' \to A' \cup B'$ を用いて、2つの写像 $\iota_{A'} \circ f: A \to A' \cup B'$ および $\iota_{B'} \circ g: B \to A' \cup B'$ を考える。$A \cap B = \emptyset$ であるから共通部分での一致条件は空虚な真（@prp-02-01-vacuous-quantifiers の (1)）として成り立ち、写像の貼り合わせ（@prp-03-01-gluing-maps）により、
  $$h(x) = \begin{cases} f(x) & (x \in A) \\ g(x) & (x \in B) \end{cases}$$
  を満たす写像 $h: A \cup B \to A' \cup B'$ がただ一つ存在する。まったく同様に、包含写像 $\iota_A: A \to A \cup B$、$\iota_B: B \to A \cup B$ を用いて2つの写像 $\iota_A \circ f^{-1}: A' \to A \cup B$ および $\iota_B \circ g^{-1}: B' \to A \cup B$ を構成し、$A' \cap B' = \emptyset$ のもとで @prp-03-01-gluing-maps を適用すると、
  $$k(y) = \begin{cases} f^{-1}(y) & (y \in A') \\ g^{-1}(y) & (y \in B') \end{cases}$$
  を満たす写像 $k: A' \cup B' \to A \cup B$ を得る。任意の $x \in A \cup B$ に対し、$x \in A$ ならば $h(x) = f(x) \in A'$ ゆえ $k(h(x)) = f^{-1}(f(x)) = x$ であり、$x \in B$ ならば $h(x) = g(x) \in B'$ ゆえ $k(h(x)) = g^{-1}(g(x)) = x$ である。よって @prp-03-01-map-equality より $k \circ h = \mathrm{id}_{A \cup B}$ である。対称に $h \circ k = \mathrm{id}_{A' \cup B'}$ も成り立つため、@thm-03-03-inverse-existence-uniqueness より $h$ は全単射であり $A \cup B \approx A' \cup B'$ を得る。
* **(ii) 直積集合:** 写像 $\Phi: A \times B \to A' \times B'$ および $\Psi: A' \times B' \to A \times B$ を
  $$\Phi(a, b) = \bigl(f(a), g(b)\bigr), \qquad \Psi(a', b') = \bigl(f^{-1}(a'), g^{-1}(b')\bigr)$$
  と定める（順序対の相等条件 @thm-02-03-ordered-pair-equality より well-defined である）。任意の $(a, b) \in A \times B$ に対し $(\Psi \circ \Phi)(a, b) = \bigl(f^{-1}(f(a)), g^{-1}(g(b))\bigr) = (a, b)$、任意の $(a', b') \in A' \times B'$ に対し $(\Phi \circ \Psi)(a', b') = (a', b')$ が成り立つ。よって @thm-03-03-inverse-existence-uniqueness により $\Phi$ は全単射であり $A \times B \approx A' \times B'$ である。
* **(iii) 配置集合:** 写像 $\Theta: B^A \to (B')^{A'}$ および $\Xi: (B')^{A'} \to B^A$ を
  $$\Theta(u) = g \circ u \circ f^{-1}, \qquad \Xi(v) = g^{-1} \circ v \circ f$$
  と定める（任意の $u \in B^A$ に対し $A' \xrightarrow{f^{-1}} A \xrightarrow{u} B \xrightarrow{g} B'$ ゆえ $\Theta(u) \in (B')^{A'}$、同様に $\Xi(v) \in B^A$ であり、空集合の場合も含め合成写像の正当性 @prp-03-03-composition-basic の (1) より well-defined である）。合成の結合法則と単位律（@prp-03-03-composition-basic の (2)・(3)）より、任意の $u \in B^A$ に対し
  $$(\Xi \circ \Theta)(u) = g^{-1} \circ (g \circ u \circ f^{-1}) \circ f = (g^{-1} \circ g) \circ u \circ (f^{-1} \circ f) = \mathrm{id}_B \circ u \circ \mathrm{id}_A = u$$
  であり、同様に任意の $v \in (B')^{A'}$ に対し $(\Theta \circ \Xi)(v) = v$ である。よって @thm-03-03-inverse-existence-uniqueness より $\Theta$ は全単射であり $B^A \approx (B')^{A'}$ を得る。
* **(iv) べき集合:** 写像 $\widehat{f}: \mathcal{P}(A) \to \mathcal{P}(A')$ および $\widehat{f^{-1}}: \mathcal{P}(A') \to \mathcal{P}(A)$ を部分集合の像（@def-03-02-image-and-preimage の (1)）によって
  $$\widehat{f}(S) = f(S) \quad (S \subseteq A), \qquad \widehat{f^{-1}}(T) = f^{-1}(T) \quad (T \subseteq A')$$
  と定める（@prp-03-03-inverse-properties の (4) より $f^{-1}(T)$ は逆写像 $f^{-1}$ による像かつ $f$ による逆像に一致する）。合成写像による像の公式（@prp-03-03-composition-image-preimage の (1)）と像・恒等写像の定義（@def-03-02-image-and-preimage の (1)・@def-03-01-basic-maps の (1)）より、任意の $S \in \mathcal{P}(A)$ に対し $(\widehat{f^{-1}} \circ \widehat{f})(S) = (f^{-1} \circ f)(S) = \mathrm{id}_A(S) = S$、任意の $T \in \mathcal{P}(A')$ に対し $(\widehat{f} \circ \widehat{f^{-1}})(T) = (f \circ f^{-1})(T) = \mathrm{id}_{A'}(T) = T$ が成り立つ。よって @thm-03-03-inverse-existence-uniqueness より $\widehat{f}$ は全単射であり $\mathcal{P}(A) \approx \mathcal{P}(A')$ を得る。
:::

::: {.callout-note}
## 注意：なぜ「すべての集合の全体の上での同値関係」とは言えないのか？
4.2 節で定義した同値関係（@def-04-02-equivalence-relation）は、固定された台集合 $X$ 上の二項関係 $R \subseteq X \times X$ である。一方、2.1 節のコラム（ラッセルのパラドックス）で確認したとおり、「すべての集合を集めた全体」は集合をなさない。そのため、対等 $\approx$ は「すべての集合からなる台集合上の同値関係」として扱うことはできず、任意の固定された集合族 $\mathcal{U}$（たとえば $\mathcal{P}(U)$ など）の上に制限したときに初めて 4.2 節の厳密な意味での同値関係となる。もっとも、任意の集合 $A, B, C$ に対して反射律・対称律・推移律（同値律）が成り立つため、日常の議論では同値関係とまったく同様に扱える。

また、@prp-05-01-equinumerosity-properties の (3)-(i) において**「互いに素」という仮定 $A \cap B = \emptyset,\; A' \cap B' = \emptyset$ は本質的**である。たとえば $A = A' = \{1, 2\}$、$B = \{2, 3\}$、$B' = \{3, 4\}$ とすると $A \approx A'$ かつ $B \approx B'$ であるが、$A \cup B = \{1, 2, 3\}$ と $A' \cup B' = \{1, 2, 3, 4\}$ は対等ではない（直後の @thm-05-01-finite-set-properties より $3 \neq 4$）。
:::

---

### 有限集合と無限集合

高校数学やこれまでの章では「有限集合」を直感的な意味で用いてきたが、ここに対等関係 $\approx$ を用いて**有限集合**と**無限集合**を完全に厳密に定義しよう。

::: {#def-05-01-finite-and-infinite}
## 標準有限集合・有限集合・無限集合
各非負整数 $n \in \mathbb{N}_0 = \{0, 1, 2, \dots\}$ に対し、**標準有限集合** $I_n$ を
$$I_n = \{k \in \mathbb{N} \mid 1 \le k \le n\} = \{1, 2, \dots, n\} \quad (n \in \mathbb{N}), \qquad I_0 = \emptyset$$ {#eq-05-01-standard-finite-set}
によって定める（$I_n$ は $1$ 以上 $n$ 以下の自然数全体であり、$n = 0$ のときは空集合 $\emptyset$ である）。

集合 $A$ について、
1. ある $n \in \mathbb{N}_0$ が存在して $A \approx I_n$ が成り立つとき、$A$ を**有限集合**（finite set）という。
2. $A$ が有限集合でないとき——すなわち、すべての $n \in \mathbb{N}_0$ に対して $A \not\approx I_n$ であるとき——$A$ を**無限集合**（infinite set）という。
:::

「$A \approx I_m$ かつ $A \approx I_n$ ならば必ず $m = n$ である（すなわち有限集合の元の個数がただ一つに定まる）」という事実は直感的には当たり前に見えるが、厳密な数学では証明すべき定理である。この核心を支えるのが、組合せ論でも名高い**鳩の巣原理**（pigeonhole principle）である。

::: {#lem-05-01-pigeonhole-and-finite-subsets}
## 鳩の巣原理と標準有限集合の部分集合
任意の $m, n \in \mathbb{N}_0$ に対し、以下が成り立つ。

1. **鳩の巣原理（単射版）:** 単射 $f: I_m \to I_n$ が存在するならば、$m \le n$ である（対偶：$m > n$ ならば $I_m$ から $I_n$ への単射は存在しない）。
2. **標準有限集合の部分集合:** 任意の部分集合 $S \subseteq I_n$ に対し、ある $k \in \mathbb{N}_0$ が存在して $k \le n$ かつ $S \approx I_k$ が成り立つ。さらに $S \subsetneq I_n$（真部分集合）ならば $k < n$ である。
:::

::: {.proof}
**(1)** $n \in \mathbb{N}_0$ に関する数学的帰納法（$n = 0$ を基底とし、$n \ge 0$ から $n + 1$ へ進める：@prp-01-04-mathematical-induction の $0$ 開始版）によって、述語
$$P(n) \;\colon\; \forall m \in \mathbb{N}_0,\; \bigl((\exists f: I_m \to I_n,\; f \text{ は単射}) \Rightarrow m \le n\bigr)$$
を証明する。

* **基底段階（$n = 0$）:** $I_0 = \emptyset$ であり、単射 $f: I_m \to \emptyset$ が存在すると仮定する。もし $m \ge 1$ ならば $1 \in I_m$ より $I_m \neq \emptyset$ であるから、@prp-03-01-boundary-maps の (2) により $\emptyset^{I_m} = \emptyset$ となり、写像 $f$ の存在に矛盾する。よって $m = 0 \le 0$ であり、$P(0)$ が成り立つ。
* **帰納段階:** $n \in \mathbb{N}_0$ を任意に固定し、$P(n)$ が成り立つと仮定する。任意の $m \in \mathbb{N}_0$ と単射 $f: I_m \to I_{n+1}$ をとる。$m = 0$ ならば $0 \le n + 1$ が直ちに成り立つ。そこで $m \ge 1$ と仮定する（したがって $m - 1 \in \mathbb{N}_0$ かつ $I_m = I_{m-1} \cup \{m\}$ である）。排中律（@thm-01-02-basic-laws の (7)）により、$n + 1 \in \operatorname{Im}(f)$ か否かで場合分けする。
  * **場合1（$n + 1 \notin \operatorname{Im}(f)$ のとき）:** すべての $k \in I_m$ に対し $f(k) \in I_{n+1} \setminus \{n + 1\} = I_n$ が成り立つ。したがって $f$ の終域を $I_n$ に狭めた写像 $g: I_m \to I_n,\; k \mapsto f(k)$ が well-defined に定まり、$f$ が単射であることから $g$ も単射である。帰納法の仮定 $P(n)$ を $g$ に適用すると $m \le n < n + 1$ を得る。
  * **場合2（$n + 1 \in \operatorname{Im}(f)$ のとき）:** ある $k_0 \in I_m$ が存在して $f(k_0) = n + 1$ である。ここで $I_m$ 上で $k_0$ と $m$ を入れ替える写像 $\tau: I_m \to I_m$ を、
    $$\tau(k) = \begin{cases} m & (k = k_0) \\ k_0 & (k = m) \\ k & (k \in I_m \setminus \{k_0, m\}) \end{cases}$$
    と定める（$k_0 = m$ のときは $\tau = \mathrm{id}_{I_m}$ となる）。容易に確かめられるとおり $\tau \circ \tau = \mathrm{id}_{I_m}$ であるから、@thm-03-03-inverse-existence-uniqueness により $\tau$ は全単射であり、合成写像 $f' = f \circ \tau: I_m \to I_{n+1}$ は単射（@thm-03-03-composition-inj-surj の (1)）かつ $f'(m) = f(\tau(m)) = f(k_0) = n + 1$ を満たす。よって任意の $k \in I_{m-1}$ に対して $k \neq m$ ゆえ $f'$ の単射性から $f'(k) \neq f'(m) = n + 1$、すなわち $f'(k) \in I_{n+1} \setminus \{n + 1\} = I_n$ である。したがって、制限 $f'|_{I_{m-1}}: I_{m-1} \to I_{n+1}$ の終域を $I_n$ に狭めた写像 $h: I_{m-1} \to I_n,\; k \mapsto f'(k)$ が well-defined に定まり、$f'$ の単射性から $h$ も単射である。帰納法の仮定 $P(n)$ を $h$ に適用すると $m - 1 \le n$、すなわち $m \le n + 1$ を得る。

以上より $P(n + 1)$ が成り立ち、数学的帰納法によってすべての $n \in \mathbb{N}_0$ で (1) が証明された。

**(2)** 同じく $n \in \mathbb{N}_0$ に関する数学的帰納法で、述語
$$Q(n) \;\colon\; \forall S \subseteq I_n,\; \exists k \in \mathbb{N}_0,\; \bigl(k \le n \land S \approx I_k \land (S \subsetneq I_n \Rightarrow k < n)\bigr)$$
を証明する。

* **基底段階（$n = 0$）:** $I_0 = \emptyset$ の部分集合は $S = \emptyset = I_0$ のみであり（@prp-02-01-empty-set-properties の (1) と反対称律）、$k = 0$ とおけば $0 \le 0$ かつ $S \approx I_0$ であり、真部分集合は存在しないため $S \subsetneq I_0 \Rightarrow 0 < 0$ も空虚な真として成り立つ。
* **帰納段階:** $n \in \mathbb{N}_0$ を任意に固定し、$Q(n)$ が成り立つと仮定する。任意の部分集合 $S \subseteq I_{n+1}$ をとり、$S' = S \cap I_n \subseteq I_n$ とおく。帰納法の仮定 $Q(n)$ より、ある $k' \in \mathbb{N}_0$（$k' \le n$）が存在して $S' \approx I_{k'}$ であり、さらに $S' \subsetneq I_n$ ならば $k' < n$ である。ここで $n + 1 \in S$ か否かで場合分けする。
  * **場合1（$n + 1 \notin S$ のとき）:** $S \subseteq I_{n+1} \setminus \{n + 1\} = I_n$ であるから $S = S' \approx I_{k'}$ である。$k = k'$ とおくと $k = k' \le n < n + 1$ であり（$S \subsetneq I_{n+1}$ のときも自動的に $k < n + 1$）、条件を満たす。
  * **場合2（$n + 1 \in S$ のとき）:** $S = S' \cup \{n + 1\}$ かつ $S' \cap \{n + 1\} = \emptyset$（$S' \subseteq I_n$ ゆえ）である。一方 $I_{k'+1} = I_{k'} \cup \{k' + 1\}$ かつ $I_{k'} \cap \{k' + 1\} = \emptyset$ である。$S' \approx I_{k'}$ かつ $\{n + 1\} \approx \{k' + 1\}$（@prp-05-01-equinumerosity-properties の (2)）であるから、互いに素な和集合の整合性（@prp-05-01-equinumerosity-properties の (3)-(i)）により $S \approx I_{k'+1}$ を得る。$k = k' + 1$ とおけば $k \le n + 1$ である。さらに $S \subsetneq I_{n+1}$ ならば、$n + 1 \in S$ であるから $I_n$ の中に $S$ に属さない元が存在し、$S' = S \cap I_n \subsetneq I_n$ となる。したがって帰納法の仮定より $k' < n$ であり、$k = k' + 1 < n + 1$ が成り立つ。

以上より $Q(n + 1)$ が成り立ち、数学的帰納法によって (2) が証明された。
:::

@lem-05-01-pigeonhole-and-finite-subsets を用いると、有限集合のあらゆる基本性質——そして $\mathbb{N}$ が無限集合であること——が一気に、しかも完全に厳密に導かれる。

::: {#thm-05-01-finite-set-properties}
## 有限集合の元の個数と基本性質
以下が成り立つ。

1. **元の個数の一意性（well-defined 性）:** 任意の $m, n \in \mathbb{N}_0$ に対し、$I_m \approx I_n \Leftrightarrow m = n$ である。したがって、任意の有限集合 $A$ に対し $A \approx I_n$ を満たす非負整数 $n \in \mathbb{N}_0$ は**ただ一つ**定まる。この唯一の $n$ を $A$ の**元の個数**（有限濃度）といい、$|A|$ と表記する（$|A| = 0 \Leftrightarrow A = \emptyset$）。また、有限集合 $A, B$ に対し $A \approx B \Leftrightarrow |A| = |B|$ である。
2. **部分集合の有限性と真部分集合との非対等性:** 有限集合 $A$ の任意の部分集合 $B \subseteq A$ は有限集合であり、$|B| \le |A|$ が成り立つ。さらに、
   $$B \subsetneq A \;\Longleftrightarrow\; |B| < |A|$$ {#eq-05-01-proper-subset-size}
   が成り立つ。特に、**有限集合は自身のどの真部分集合とも対等にならない**（$B \subsetneq A \Rightarrow B \not\approx A$）。
3. **有限和の有限性と加法性:** $A, B$ がともに有限集合ならば、和集合 $A \cup B$ も有限集合であり、
   * $A \cap B = \emptyset$ のとき $|A \cup B| = |A| + |B|$（特に $x \notin A$ のとき $|A \cup \{x\}| = |A| + 1$）。
   * 一般の有限集合 $A, B$ に対し $|A \cup B| \le |A| + |B|$。
4. **同じ元の個数をもつ有限集合間の写像:** $|A| = |B|$ を満たす有限集合 $A, B$ の間の写像 $f: A \to B$ について、次の3条件は互いに同値である。
   $$\text{(a) } f \text{ は単射} \;\Longleftrightarrow\; \text{(b) } f \text{ は全射} \;\Longleftrightarrow\; \text{(c) } f \text{ は全単射}$$ {#eq-05-01-finite-inj-surj-bij}
5. **自然数集合 $\mathbb{N}$ の無限性:** 自然数全体の集合 $\mathbb{N}$ は**無限集合**である。
:::

::: {.proof}
**(1)** まず $I_m \approx I_n \Leftrightarrow m = n$ を示す。($\Leftarrow$) $m = n$ ならば $I_m = I_n$ であるから、対等の反射律（@prp-05-01-equinumerosity-properties の (1)）より $I_m \approx I_n$ である。($\Rightarrow$) $I_m \approx I_n$ と仮定すると、全単射（特に単射）$f: I_m \to I_n$ およびその逆写像（単射）$f^{-1}: I_n \to I_m$ が存在するから、鳩の巣原理（@lem-05-01-pigeonhole-and-finite-subsets の (1)）を双方に適用して $m \le n$ かつ $n \le m$、すなわち $m = n$ を得る。よって有限集合 $A$ が $A \approx I_m$ かつ $A \approx I_n$ を満たせば、対等の対称律・推移律（@prp-05-01-equinumerosity-properties の (1)）より $I_m \approx I_n$ ゆえ $m = n$ となり、$|A|$ はただ一つ定まる。また $|A| = 0 \Leftrightarrow A \approx I_0 = \emptyset \Leftrightarrow A = \emptyset$（@prp-05-01-equinumerosity-properties の (2)）であり、$A \approx B \Leftrightarrow I_{|A|} \approx I_{|B|} \Leftrightarrow |A| = |B|$ も推移律・対称律より直ちに従う。

**(2)** $A$ を有限集合、$n = |A|$ とし、全単射 $\alpha: A \to I_n$ をとる。任意の部分集合 $B \subseteq A$ に対し、像 $S = \alpha(B) \subseteq I_n$ を考える。$\alpha$ の制限の終域を $S$ に絞った写像 $\alpha_B: B \to S,\; b \mapsto \alpha(b)$ は、$\alpha$ が単射ゆえ単射であり像の定義より全射であるから全単射である。すなわち $B \approx S$。ここで @lem-05-01-pigeonhole-and-finite-subsets の (2) により、ある $k \in \mathbb{N}_0$（$k \le n$）が存在して $S \approx I_k$ である。推移律より $B \approx I_k$ となるから $B$ は有限集合であり、$|B| = k \le n = |A|$ を得る。

さらに @eq-05-01-proper-subset-size を示す。($\Rightarrow$) $B \subsetneq A$ と仮定すると、ある $a_0 \in A \setminus B$ が存在する。$\alpha$ は単射であるから $\alpha(a_0) \notin \alpha(B) = S$（実際、$\alpha(a_0) = \alpha(b)$ なる $b \in B$ があれば $a_0 = b \in B$ となり矛盾する）。よって $S \subsetneq I_n$ であり、@lem-05-01-pigeonhole-and-finite-subsets の (2) より $|B| = k < n = |A|$ を得る。($\Leftarrow$) $|B| < |A|$ ならば $|B| \neq |A|$ であるから $B \neq A$ であり、$B \subseteq A$ とあわせて $B \subsetneq A$ である。最後に、$B \subsetneq A$ のとき $|B| < |A|$ ゆえ $|B| \neq |A|$ となり、(1) より $B \not\approx A$ を得る。

**(3)** まず $A \cap B = \emptyset$ の場合を示す。$m = |A|,\; n = |B|$ とおくと $A \approx I_m,\; B \approx I_n$ である。集合 $J = \{m + k \mid k \in I_n\} = \{j \in \mathbb{N} \mid m + 1 \le j \le m + n\}$ をとる（$n = 0$ のときは $J = \emptyset$）。写像 $I_n \to J,\; k \mapsto m + k$ は逆写像 $j \mapsto j - m$ をもつため全単射であり、$I_n \approx J$、したがって推移律より $B \approx J$ である。また $I_m \cap J = \emptyset$ かつ $I_m \cup J = I_{m+n}$ であるから、@prp-05-01-equinumerosity-properties の (3)-(i) により
$$A \cup B \approx I_m \cup J = I_{m+n}$$
を得る。よって $A \cup B$ は有限集合であり、$|A \cup B| = m + n = |A| + |B|$ である。特に $x \notin A$ のとき $A \cap \{x\} = \emptyset$ かつ $|\{x\}| = 1$（$\{x\} \approx \{1\} = I_1$）より $|A \cup \{x\}| = |A| + 1$ を得る。

一般の有限集合 $A, B$ については、差集合を用いて $A \cup B = A \cup (B \setminus A)$ と表せ、しかも $A \cap (B \setminus A) = \emptyset$ である（@def-02-02-difference）。$B \setminus A \subseteq B$ であるから (2) により $B \setminus A$ は有限集合かつ $|B \setminus A| \le |B|$ であり、上の互いに素な場合の結果を適用すると $A \cup B$ は有限集合かつ $|A \cup B| = |A| + |B \setminus A| \le |A| + |B|$ を得る。

**(4)** (c) $\Rightarrow$ (a) および (c) $\Rightarrow$ (b) は全単射の定義（@def-03-03-injective-surjective-bijective の (3)）そのものである。よって (a) $\Rightarrow$ (b)（これにより (a) $\Rightarrow$ (c)）および (b) $\Rightarrow$ (c) を示せばよい。$n = |A| = |B|$ とおく。

* **【(a) $\Rightarrow$ (b)】** $f: A \to B$ が単射であると仮定する。$f$ の終域を値域 $\operatorname{Im}(f) \subseteq B$ に絞った写像 $f_0: A \to \operatorname{Im}(f),\; a \mapsto f(a)$ は単射かつ全射（すなわち全単射）であるから、$A \approx \operatorname{Im}(f)$ である。よって (1) より $\operatorname{Im}(f)$ は有限集合かつ $|\operatorname{Im}(f)| = |A| = |B|$ である。もし $\operatorname{Im}(f) \subsetneq B$ ならば (2) より $|\operatorname{Im}(f)| < |B|$ となり矛盾する。したがって $\operatorname{Im}(f) = B$ であり、@prp-03-03-fiber-characterization の (2) より $f$ は全射である。
* **【(b) $\Rightarrow$ (c)】** $f: A \to B$ が全射であると仮定する。$A \approx I_n$ より全単射 $\alpha: A \to I_n$ を1つ固定する。任意の $y \in B$ に対し、$f$ の全射性よりファイバー $f^{-1}(\{y\}) \subseteq A$ は空でない（@prp-03-03-fiber-characterization の (2)）。よって像 $\alpha\bigl(f^{-1}(\{y\})\bigr) \subseteq I_n \subseteq \mathbb{N}$ も空でない（@prp-03-02-basic-properties の (4)）。自然数全体の集合 $(\mathbb{N}, \le)$ の整列性（@thm-04-04-natural-numbers-well-ordering）により、この空でない部分集合は最小元 $k_y = \min \alpha\bigl(f^{-1}(\{y\})\bigr) \in I_n$ をただ一つもつ。そこで写像 $h: B \to A$ を
  $$h(y) = \alpha^{-1}(k_y) \qquad (y \in B)$$
  と定める。任意の $y \in B$ に対し $k_y \in \alpha\bigl(f^{-1}(\{y\})\bigr)$ より $h(y) = \alpha^{-1}(k_y) \in f^{-1}(\{y\})$、すなわち $f(h(y)) = y$ であるから、$f \circ h = \mathrm{id}_B$ が成り立つ（$h$ は $f$ の右逆写像であり、逆に $f$ は $h$ の左逆写像である）。@prp-03-03-one-sided-inverses の (1) により $h: B \to A$ は**単射**である。ここで $|B| = |A|$ であるから、すでに証明した【(a) $\Rightarrow$ (b)】を写像 $h: B \to A$ に適用すると $h$ は全射でもあり、したがって**全単射**である。@thm-03-03-inverse-existence-uniqueness により $h$ は逆写像 $h^{-1}: A \to B$ をもち、合成の結合法則と単位律（@prp-03-03-composition-basic の (2)・(3)）から
  $$f = f \circ \mathrm{id}_A = f \circ (h \circ h^{-1}) = (f \circ h) \circ h^{-1} = \mathrm{id}_B \circ h^{-1} = h^{-1}$$
  を得る。全単射の逆写像 $h^{-1}$ は全単射であるから、$f = h^{-1}$ は全単射である。

**(5)** 自然数集合 $\mathbb{N}$ とその真部分集合 $\mathbb{N} \setminus \{1\} = \{2, 3, 4, \dots\} \subsetneq \mathbb{N}$ の間の写像
$$s: \mathbb{N} \to \mathbb{N} \setminus \{1\}, \qquad s(n) = n + 1$$
を考える。任意の $m \in \mathbb{N} \setminus \{1\}$ は $m \ge 2$ ゆえ $m - 1 \in \mathbb{N}$ であり、$t: \mathbb{N} \setminus \{1\} \to \mathbb{N},\; m \mapsto m - 1$ が well-defined に定まって $t \circ s = \mathrm{id}_{\mathbb{N}}$、$s \circ t = \mathrm{id}_{\mathbb{N} \setminus \{1\}}$ を満たす。よって @thm-03-03-inverse-existence-uniqueness により $s$ は全単射であり、$\mathbb{N} \approx \mathbb{N} \setminus \{1\}$ が成り立つ。したがって (2) の対偶より $\mathbb{N}$ は有限集合ではない、すなわち**無限集合**である。
:::

::: {.callout-note}
## 補足：デデキント無限と第6章への予告
@thm-05-01-finite-set-properties の (2) で見たように、有限集合は決して自身の真部分集合と対等にならない。逆に、「**自身の真部分集合と対等になる集合**（$\exists B \subsetneq A,\; B \approx A$）」のことを**デデキント無限集合**（Dedekind-infinite set）という。

@thm-05-01-finite-set-properties の (2) の対偶より、**すべてのデデキント無限集合は無限集合である**（選択公理なしで成立）。では逆に、「**すべての無限集合はデデキント無限集合か？**（すなわち、任意の無限集合は $\mathbb{N}$ と対等な部分集合を含むか？）」という問いはどうだろうか。

直感的には、無限集合 $A$ から元を1つ取り出して $a_1$ とし、残りの $A \setminus \{a_1\}$（まだ空でない）から $a_2$ を取り出し、……と無限回繰り返せば可算無限部分集合 $\{a_1, a_2, a_3, \dots\} \subseteq A$ が得られそうに思える。しかし、このように**直前の選択結果に依存して次の集合から元を選び続ける操作**をそのまま正当化するには、一般の可算選択公理（独立な可算族からの同時選択）とは区別される**従属選択公理**（Axiom of Dependent Choice, $\mathrm{DC}$）型の原理が関わる。一方、各 $n \in \mathbb{N}$ に対する単射の集合 $\{f: I_n \to A \mid f \text{ は単射}\}$ の族を用いる工夫をすれば、**可算選択公理**（$\mathrm{AC}_\omega$）からも「すべての無限集合はデデキント無限である」ことが導かれる（すなわち $\mathrm{AC}_\omega$ は十分条件である）。

他方で、ZF が無矛盾であるという仮定のもとでは、「すべての無限集合はデデキント無限である」という命題は選択公理を含まない公理系 ZF のみからは証明できないと同時に、**可算選択公理 $\mathrm{AC}_\omega$ そのものより真に弱い**ことも知られている（したがって $\mathrm{AC}_\omega$ が必要条件というわけではない）。第6章 6.1 節では、選択公理および可算選択公理を正式に導入したうえで、この命題の導出と位置づけを改めて整理する。
:::

有限集合の鳩の巣原理と、無限集合における「真部分集合との対等（ヒルベルトの無限ホテル）」、および次項以降で扱う $\mathbb{Z} \approx \mathbb{N}$ の対応構造を @fig-05-01-equinumerosity-and-hilbert に示す。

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

---

### 可算集合とその特徴づけ

自然数全体の集合 $\mathbb{N}$ は、最も基本的な無限集合である。$\mathbb{N}$ と対等な集合、およびそれを有限集合まで広げた集合族に、正式な名称を与えよう。

::: {#def-05-01-countable-set}
## 可算無限集合・可算集合・非可算集合
集合 $A$ について、以下を定める。

1. **$A \approx \mathbb{N}$** であるとき、$A$ を**可算無限集合**（countably infinite set / denumerable set、または**可付番集合**）という。すなわち、全単射 $f: \mathbb{N} \to A$ が存在し、$A$ の元を重複なく漏れなく無限列 $a_1, a_2, a_3, \dots$（$a_n = f(n)$）として番号づけできる集合である。
2. $A$ が**有限集合または可算無限集合**であるとき、$A$ を**可算集合**（countable set、または**高々可算な集合** at most countable set）という。
3. $A$ が可算集合でないとき——すなわち、$A$ が有限集合でも可算無限集合でもないとき——$A$ を**非可算集合**（uncountable set）という。
:::

::: {.callout-note}
## 「可算集合」の2つの流儀について
数学の文献には、次の2通りの用語流儀が存在する。

* **広義の流儀（本書で採用）:** 「有限または可算無限」を**可算集合**、「$\mathbb{N}$ と対等」を**可算無限集合**と呼ぶ。この流儀では「非可算集合＝可算でない集合」「可算集合の部分集合・全射像・有限和は可算集合」「（列挙族付きの）可算和は可算集合」のように、有限と可算無限を場合分けせずに簡潔かつ統一的に述べられる。
* **狭義の流儀:** 「$\mathbb{N}$ と対等な集合」のみを「可算集合（可付番集合）」と呼び、「有限または可算無限」を「高々可算な集合」と呼んで区別する。

他の教科書や論文を読む際は、著者が「可算」に有限集合を含めているかどうかを冒頭の定義で確認する習慣をつけよう。なお、非可算集合が実際に存在すること（特に $\mathbb{R}$ や $\mathcal{P}(\mathbb{N})$ が非可算であること）は次節 5.2 節で証明する。
:::

可算集合の理論を展開するうえで最初に必要となる鍵は、**「$\mathbb{N}$ の任意の部分集合は可算集合である」**という事実である。直感的には、無限部分集合 $S \subseteq \mathbb{N}$ の元を小さい順に $s_1 < s_2 < s_3 < \dots$ と並べれば $\mathbb{N} \to S$ の全単射が得られそうに思えるが、「順に並べる」という帰納的定義を厳密に正当化するには本来は自然数上の再帰定理が必要になる。ここでは**逆向きの写像 $g: S \to \mathbb{N}$ を「$s$ 以下にある $S$ の元の個数」として直接定義する**ことで、再帰定理も選択公理も一切使わずに完全に初等かつ厳密に証明しよう。

::: {#lem-05-01-subset-of-N}
## $\mathbb{N}$ の部分集合の可算性
自然数全体の集合 $\mathbb{N}$ の任意の部分集合 $S \subseteq \mathbb{N}$ は**可算集合**である。より詳しく、$S$ が無限部分集合ならば $S \approx \mathbb{N}$ である。
:::

::: {.proof}
$S$ が有限集合であれば定義（@def-05-01-countable-set の (2)）より直ちに可算集合である。そこで $S \subseteq \mathbb{N}$ が**無限集合**であると仮定し、$S \approx \mathbb{N}$ を示す。

各 $s \in S$ に対し、部分集合
$$S_{\le s} = \{t \in S \mid t \le s\} \subseteq I_s$$
を考える。$I_s$ は有限集合であるから、@thm-05-01-finite-set-properties の (2) により $S_{\le s}$ は有限集合である。しかも $s \in S_{\le s}$ ゆえ $S_{\le s} \neq \emptyset$ であり、$|S_{\le s}| \in \mathbb{N}$ がただ一つ定まる（@thm-05-01-finite-set-properties の (1)）。したがって写像
$$g: S \to \mathbb{N}, \qquad g(s) = |S_{\le s}| = \bigl|\{t \in S \mid t \le s\}\bigr|$$ {#eq-05-01-counting-map}
は well-defined である。以下、$g$ が全単射であることを示す。

* **$g$ の単射性（狭義単調性）:** 任意の $s_1, s_2 \in S$ に対し $s_1 \neq s_2$ と仮定する（対偶で示す）。$(\mathbb{N}, \le)$ は全順序集合であるから、一般性を失わず $s_1 < s_2$ としてよい。このとき、任意の $t \in S_{\le s_1}$ は $t \le s_1 < s_2$ より $t \in S_{\le s_2}$ を満たすため $S_{\le s_1} \subseteq S_{\le s_2}$ である。さらに $s_2 \in S_{\le s_2}$ かつ $s_2 \notin S_{\le s_1}$（$s_2 > s_1$ ゆえ）であるから、真の包含 $S_{\le s_1} \subsetneq S_{\le s_2}$ が成り立つ。よって @thm-05-01-finite-set-properties の (2)（@eq-05-01-proper-subset-size）により $g(s_1) = |S_{\le s_1}| < |S_{\le s_2}| = g(s_2)$、したがって $g(s_1) \neq g(s_2)$ を得る。ゆえに $g$ は単射である。
* **$g$ の全射性:** すべての $n \in \mathbb{N}$ に対して $\exists s \in S,\; g(s) = n$ が成り立つことを、$n$ に関する数学的帰納法（@prp-01-04-mathematical-induction）で証明する。
  * **基底段階（$n = 1$）:** $S$ は無限集合ゆえ空でない（$S \neq \emptyset$）。$(\mathbb{N}, \le)$ の整列性（@thm-04-04-natural-numbers-well-ordering）より $S$ は最小元 $s_1 = \min S \in S$ をもつ。任意の $t \in S_{\le s_1}$ は $t \le s_1$ かつ $s_1 \le t$（最小性）を満たすため $t = s_1$ であり、$S_{\le s_1} = \{s_1\}$ を得る。よって $g(s_1) = |\{s_1\}| = 1$ である。
  * **帰納段階:** $k \in \mathbb{N}$ を任意に固定し、ある $s_k \in S$ が存在して $g(s_k) = |S_{\le s_k}| = k$ が成り立つと仮定する。ここで部分集合
    $$T = \{t \in S \mid t > s_k\} = S \setminus S_{\le s_k} \subseteq \mathbb{N}$$
    を考える。もし $T = \emptyset$ であると仮定すると、$S = S_{\le s_k} \subseteq I_{s_k}$ となり、@thm-05-01-finite-set-properties の (2) より $S$ が有限集合となって $S$ が無限集合である仮定に矛盾する。したがって $T \neq \emptyset$ である。再び $(\mathbb{N}, \le)$ の整列性（@thm-04-04-natural-numbers-well-ordering）により、$T$ は最小元 $s_{k+1} = \min T \in T \subseteq S$ をもつ。

    ここで $S_{\le s_{k+1}} = S_{\le s_k} \cup \{s_{k+1}\}$ が成り立つことを双方向包含で示す。
    * ($\supseteq$): $s_k < s_{k+1}$（$s_{k+1} \in T$ ゆえ）より任意の $t \in S_{\le s_k}$ は $t \le s_k < s_{k+1}$ を満たすから $S_{\le s_k} \subseteq S_{\le s_{k+1}}$、また $s_{k+1} \in S_{\le s_{k+1}}$ である。
    * ($\subseteq$): 任意の $t \in S_{\le s_{k+1}}$（すなわち $t \in S \land t \le s_{k+1}$）をとる。$t \le s_k$ ならば $t \in S_{\le s_k}$ である。一方 $t > s_k$ ならば $t \in T$ となるから、$s_{k+1} = \min T$ より $s_{k+1} \le t$ が成り立ち、$t \le s_{k+1}$ とあわせて $t = s_{k+1}$ を得る。よっていずれにせよ $t \in S_{\le s_k} \cup \{s_{k+1}\}$ である。

    さらに $s_{k+1} > s_k$ より $s_{k+1} \notin S_{\le s_k}$ であるから、@thm-05-01-finite-set-properties の (3) により
    $$g(s_{k+1}) = |S_{\le s_{k+1}}| = |S_{\le s_k} \cup \{s_{k+1}\}| = |S_{\le s_k}| + 1 = k + 1$$
    を得る。

  以上より数学的帰納法によってすべての $n \in \mathbb{N}$ に対し $n \in \operatorname{Im}(g)$ となり、$g$ は全射である。

よって $g: S \to \mathbb{N}$ は全単射であり、$S \approx \mathbb{N}$ が証明された。
:::

@lem-05-01-subset-of-N を土台にすると、与えられた集合が可算集合であることを判定するための最も強力な定理——**単射・全射による可算集合の特徴づけ**——が直ちに得られる。特に「全射 $\mathbb{N} \to A$ の存在 $\Rightarrow$ 単射 $A \to \mathbb{N}$ の存在」の証明では、$\mathbb{N}$ の整列性を用いることで**選択公理を一切使わずに**明示的な右逆写像を構成できる点に注目しよう。

::: {#thm-05-01-countable-characterizations}
## 可算集合の同値な特徴づけと継承性
以下が成り立つ。

1. **単射による特徴づけ:** 任意の集合 $A$（空集合を含む）に対し、
   $$A \text{ が可算集合} \;\Longleftrightarrow\; \text{単射 } f: A \to \mathbb{N} \text{ が存在する。}$$ {#eq-05-01-countable-inj}
2. **全射による特徴づけ:** 任意の**空でない**集合 $A$（$A \neq \emptyset$）に対し、次の3条件は互いに同値である。
   * **(a)** $A$ は可算集合である。
   * **(b)** 単射 $f: A \to \mathbb{N}$ が存在する。
   * **(c)** 全射 $g: \mathbb{N} \to A$ が存在する。
3. **継承性と可算無限集合の判定:**
   * **(i) 部分集合:** 可算集合 $A$ の任意の部分集合 $B \subseteq A$ は可算集合である。
   * **(ii) 全射像:** 可算集合 $A$ から集合 $B$ への全射 $h: A \to B$ が存在するならば、$B$ も可算集合である。
   * **(iii) 無限な可算集合:** 集合 $A$ が可算集合であり、かつある無限集合 $B$ からの単射 $B \to A$ が存在する（特に、$A$ が無限部分集合を含む、あるいは単射 $\mathbb{N} \to A$ が存在する）ならば、$A$ は**可算無限集合**（$A \approx \mathbb{N}$）である。
:::

::: {.proof}
**(1)** 双方向を示す。

* **($\Rightarrow$):** $A$ が可算集合であると仮定する。
  * $A$ が有限集合のとき：ある $n \in \mathbb{N}_0$ と全単射 $\alpha: A \to I_n$ が存在する。包含写像 $\iota: I_n \to \mathbb{N}$（$n = 0$ のときは空写像 $\emptyset \to \mathbb{N}$）は単射であるから、合成写像 $f = \iota \circ \alpha: A \to \mathbb{N}$ は単射である（@thm-03-03-composition-inj-surj の (1)）。
  * $A$ が可算無限集合のとき：全単射（特に単射）$f: A \to \mathbb{N}$ が存在する。
* **($\Leftarrow$):** 単射 $f: A \to \mathbb{N}$ が存在すると仮定する。$S = \operatorname{Im}(f) \subseteq \mathbb{N}$ とおくと、$f$ の終域を $S$ に絞った写像 $f_0: A \to S,\; a \mapsto f(a)$ は単射かつ全射（すなわち全単射）であるから、$A \approx S$ が成り立つ。@lem-05-01-subset-of-N により $S$ は有限集合または $S \approx \mathbb{N}$ であるから、対等の推移律（@prp-05-01-equinumerosity-properties の (1)）により $A$ も有限集合または $A \approx \mathbb{N}$、すなわち可算集合である。

**(2)** $A \neq \emptyset$ とする。(a) $\Leftrightarrow$ (b) は (1) で示されたから、(a) $\Rightarrow$ (c) および (c) $\Rightarrow$ (b) を示す。

* **【(a) $\Rightarrow$ (c)】** $A$ が可算無限集合ならば $A \approx \mathbb{N}$、対称律より $\mathbb{N} \approx A$ であるから全単射（特に全射）$g: \mathbb{N} \to A$ が存在する。$A$ が空でない有限集合ならば、ある $n \in \mathbb{N}$（$A \neq \emptyset$ ゆえ $n \ge 1$）と全単射 $\beta: I_n \to A$ が存在する。そこで $g: \mathbb{N} \to A$ を
  $$g(k) = \begin{cases} \beta(k) & (1 \le k \le n) \\ \beta(n) & (k > n) \end{cases}$$
  と定めると、任意の $a \in A$ に対し $k = \beta^{-1}(a) \in I_n$ が $g(k) = \beta(k) = a$ を満たすため、$g$ は全射である。
* **【(c) $\Rightarrow$ (b)】** 全射 $g: \mathbb{N} \to A$ が存在すると仮定する。任意の $a \in A$ に対し、$g$ の全射性よりファイバー $g^{-1}(\{a\}) \subseteq \mathbb{N}$ は空でない（@prp-03-03-fiber-characterization の (2)）。$(\mathbb{N}, \le)$ は整列集合であるから（@thm-04-04-natural-numbers-well-ordering）、各 $a \in A$ に対し最小元 $\min g^{-1}(\{a\}) \in \mathbb{N}$ がただ一つ定まる。そこで写像
  $$f: A \to \mathbb{N}, \qquad f(a) = \min g^{-1}(\{a\})$$
  を定義する。任意の $a \in A$ に対し $f(a) \in g^{-1}(\{a\})$ より $g(f(a)) = a$、すなわち $g \circ f = \mathrm{id}_A$ が成り立つ（$f$ は $g$ の右逆写像であり、逆に $g$ は $f$ の左逆写像である）。したがって @prp-03-03-one-sided-inverses の (1) により $f: A \to \mathbb{N}$ は単射である。

**(3)**

* **(i)** $A$ が可算集合ならば (1) より単射 $f: A \to \mathbb{N}$ が存在する。包含写像 $\iota: B \to A$ は単射であるから、合成写像 $f \circ \iota: B \to \mathbb{N}$ も単射（@thm-03-03-composition-inj-surj の (1)）となり、(1) より $B$ は可算集合である。
* **(ii)** $A = \emptyset$ のとき、全射 $h: \emptyset \to B$ の値域は $B = \operatorname{Im}(h) = \emptyset$ であるから $B = \emptyset$ は有限集合（したがって可算集合）である。$A \neq \emptyset$ のときも $h$ が全射ゆえ $B = \operatorname{Im}(h) \neq \emptyset$ である。(2) より全射 $g: \mathbb{N} \to A$ が存在し、合成写像 $h \circ g: \mathbb{N} \to B$ も全射（@thm-03-03-composition-inj-surj の (2)）であるから、再び (2) より $B$ は可算集合である。
* **(iii)** 無限集合 $B$ からの単射 $j: B \to A$ が存在するとき、もし $A$ が有限集合であると仮定すると、$B \approx \operatorname{Im}(j) \subseteq A$ および @thm-05-01-finite-set-properties の (2) により $\operatorname{Im}(j)$ が有限集合となり、対等の推移律から $B$ も有限集合となって $B$ が無限集合である仮定に矛盾する。したがって $A$ は有限集合ではない。$A$ は可算集合（有限集合または可算無限集合）であるから、$A$ は可算無限集合（$A \approx \mathbb{N}$）でなければならない。
:::

---

### $\mathbb{Z}, \mathbb{N} \times \mathbb{N}, \mathbb{Q}$ の可算性と可算和

いよいよ具体的な数体系の可算無限性と、集合演算による可算性の保存則を確立しよう。まず整数全体の集合 $\mathbb{Z}$ と直積集合 $\mathbb{N} \times \mathbb{N}$ がともに $\mathbb{N}$ と対等であることを、明示的な全単射を構成して証明する。

::: {#prp-05-01-Z-and-NxN-countable}
## $\mathbb{Z}$ および $\mathbb{N} \times \mathbb{N}$ の可算無限性
以下が成り立つ。

1. **整数全体の集合 $\mathbb{Z}$:** $\mathbb{Z} \approx \mathbb{N}$ である（すなわち $\mathbb{Z}$ は可算無限集合である）。
2. **自然数の直積 $\mathbb{N} \times \mathbb{N}$:** $\mathbb{N} \times \mathbb{N} \approx \mathbb{N}$ である。具体的には、**カントールの対関数**（Cantor pairing function）
   $$\varphi: \mathbb{N} \times \mathbb{N} \to \mathbb{N}, \qquad \varphi(m, n) = \frac{(m + n - 2)(m + n - 1)}{2} + m$$ {#eq-05-01-cantor-pairing}
   は全単射である。
:::

::: {.proof}
**(1)** 写像 $f: \mathbb{Z} \to \mathbb{N}$ および $g: \mathbb{N} \to \mathbb{Z}$ を次のように定める（@fig-05-01-equinumerosity-and-hilbert の (c)）。
$$f(n) = \begin{cases} 2n & (n > 0) \\ 1 - 2n & (n \le 0) \end{cases}, \qquad g(k) = \begin{cases} \dfrac{k}{2} & (k \text{ が偶数}) \\[6pt] -\dfrac{k - 1}{2} & (k \text{ が奇数}) \end{cases}$$
$n > 0$ のとき $2n \in \mathbb{N}$（偶数）、$n \le 0$ のとき $1 - 2n \ge 1$ より $1 - 2n \in \mathbb{N}$（奇数）であるから $f$ は well-defined であり、同様に $g$ も well-defined である。任意の $n \in \mathbb{Z}$ に対し、

* $n > 0$ のとき：$f(n) = 2n$ は偶数ゆえ $(g \circ f)(n) = \frac{2n}{2} = n$。
* $n \le 0$ のとき：$f(n) = 1 - 2n$ は奇数ゆえ $(g \circ f)(n) = -\frac{(1 - 2n) - 1}{2} = -\frac{-2n}{2} = n$。

また任意の $k \in \mathbb{N}$ に対し、

* $k$ が偶数（$k = 2m,\; m \in \mathbb{N}$）のとき：$g(k) = m > 0$ ゆえ $(f \circ g)(k) = 2m = k$。
* $k$ が奇数（$k = 2m - 1,\; m \in \mathbb{N}$）のとき：$g(k) = -(m - 1) = 1 - m \le 0$ ゆえ $(f \circ g)(k) = 1 - 2(1 - m) = 2m - 1 = k$。

したがって @prp-03-01-map-equality より $g \circ f = \mathrm{id}_{\mathbb{Z}}$ かつ $f \circ g = \mathrm{id}_{\mathbb{N}}$ であり、@thm-03-03-inverse-existence-uniqueness により $f$ は全単射である。よって $\mathbb{Z} \approx \mathbb{N}$。

**(2)** 各 $s \in \mathbb{N}$ に対し、三角数（0開始）を
$$T_s = \frac{(s - 1)s}{2} \in \mathbb{N}_0$$
とおく（$s - 1$ と $s$ は連続する2整数ゆえ積は偶数であり $T_s \in \mathbb{N}_0$ である）。すると $T_1 = 0$、および任意の $s \in \mathbb{N}$ に対し
$$T_{s+1} - T_s = \frac{s(s + 1) - (s - 1)s}{2} = s > 0$$ {#eq-05-01-triangular-diff}
が成り立つ。特に $s_1 < s_2$ ならば $s_1 + 1 \le s_2$ ゆえ $T_{s_1 + 1} \le T_{s_2}$ である（$T_s$ は $s$ について狭義単調増加）。

いま任意の $(m, n) \in \mathbb{N} \times \mathbb{N}$ に対し、対角線番号 $s = m + n - 1 \in \mathbb{N}$ とおくと、$m \ge 1$ かつ $n \ge 1$ より $1 \le m \le s$ であり、@eq-05-01-cantor-pairing は
$$\varphi(m, n) = T_s + m$$
と書ける。$T_s \in \mathbb{N}_0$ かつ $m \in \mathbb{N}$ より $\varphi(m, n) \in \mathbb{N}$ であり、さらに $1 \le m \le s$ と @eq-05-01-triangular-diff から、
$$T_s < \varphi(m, n) \le T_s + s = T_{s+1}$$ {#eq-05-01-cantor-band}
が成り立つ（つまり $s = m + n - 1$ が一定の対角線上の点たちは、区間 $\{T_s + 1, \dots, T_{s+1}\}$ に過不足なく収まる）。以下、$\varphi$ の単射性と全射性を示す。

* **$\varphi$ の単射性:** $\varphi(m_1, n_1) = \varphi(m_2, n_2)$ と仮定し、$s_1 = m_1 + n_1 - 1$、$s_2 = m_2 + n_2 - 1$ とおく。もし $s_1 < s_2$ ならば $s_1 + 1 \le s_2$ ゆえ @eq-05-01-cantor-band と $T_s$ の単調性から
  $$\varphi(m_1, n_1) \le T_{s_1 + 1} \le T_{s_2} < \varphi(m_2, n_2)$$
  となり矛盾する。同様に $s_2 < s_1$ でも矛盾する。よって $s_1 = s_2$ である。すると $T_{s_1} + m_1 = \varphi(m_1, n_1) = \varphi(m_2, n_2) = T_{s_1} + m_2$ より $m_1 = m_2$ を得、さらに $n_1 = s_1 + 1 - m_1 = s_2 + 1 - m_2 = n_2$ であるから、順序対の相等条件（@thm-02-03-ordered-pair-equality）より $(m_1, n_1) = (m_2, n_2)$ を得る。
* **$\varphi$ の全射性:** 任意の $k \in \mathbb{N}$ を固定し、部分集合
  $$A_k = \{r \in \mathbb{N} \mid T_{r+1} \ge k\} \subseteq \mathbb{N}$$
  を考える。$T_{k+1} = \frac{k(k + 1)}{2} \ge k$（$k + 1 \ge 2$ ゆえ）であるから $k \in A_k$、すなわち $A_k \neq \emptyset$ である。$(\mathbb{N}, \le)$ の整列性（@thm-04-04-natural-numbers-well-ordering）により $A_k$ は最小元 $s = \min A_k \in \mathbb{N}$ をもつ。
  * $s \in A_k$ より $T_{s+1} \ge k$ である。
  * 一方、$T_s < k$ が成り立つ（実際、$s = 1$ のときは $T_1 = 0 < 1 \le k$ であり、$s \ge 2$ のときは $s - 1 \in \mathbb{N}$ が $s$ の最小性より $s - 1 \notin A_k$ を満たすため $T_s = T_{(s-1)+1} < k$ である）。

  ここで $m = k - T_s$、$n = s + 1 - m$ とおく。$T_s < k \le T_{s+1} = T_s + s$（@eq-05-01-triangular-diff）であるから $1 \le m \le s$ であり、よって $m \in \mathbb{N}$ かつ $n = s + 1 - m \ge 1$ より $n \in \mathbb{N}$ である。さらに $m + n - 1 = s$ となるから、
  $$\varphi(m, n) = T_s + m = T_s + (k - T_s) = k$$
  を得る。よって $\varphi$ は全射である。

以上より $\varphi: \mathbb{N} \times \mathbb{N} \to \mathbb{N}$ は全単射であり、$\mathbb{N} \times \mathbb{N} \approx \mathbb{N}$ が証明された。
:::

::: {.callout-note}
## 補足：単射による $\mathbb{N} \times \mathbb{N}$ の可算性の別証
単に $\mathbb{N} \times \mathbb{N}$ が可算無限であることを示すだけであれば、カントールの対関数を明示する代わりに、素因数分解の一意性を用いて $(m, n) \mapsto 2^m 3^n$ が単射 $\mathbb{N} \times \mathbb{N} \to \mathbb{N}$ であることを示し、@thm-05-01-countable-characterizations の (1)・(3)-(iii) を適用する手もある（演習問題 3 の (1)）。このように、**「具体的な全単射を構成する」**方法と**「単射・全射による特徴づけ（@thm-05-01-countable-characterizations）に流し込む」**方法の2つの武器を自在に使い分けるのが、濃度論の実践のコツである。
:::

@prp-05-01-Z-and-NxN-countable と @thm-05-01-countable-characterizations を組み合わせると、有限個の可算集合の直積・和集合の可算性、および有理数全体の集合 $\mathbb{Q}$ の可算無限性が鮮やかに導かれる。

::: {#thm-05-01-finite-ops-and-Q}
## 有限個の可算集合の演算と有理数集合 $\mathbb{Q}$ の可算無限性
以下が成り立つ。

1. **有限個の可算集合の直積:** $A, B$ が可算集合ならば、直積集合 $A \times B$ も可算集合である（さらに一方が可算無限集合で他方が空でないならば $A \times B \approx \mathbb{N}$）。より一般に、任意の $n \in \mathbb{N}$ と可算集合 $A_1, \dots, A_n$ に対し、有限直積 $A_1 \times \dots \times A_n$ は可算集合である（特に $\mathbb{N}^n \approx \mathbb{N}$）。
2. **有限個の可算集合の和集合:** $A, B$ が可算集合ならば、和集合 $A \cup B$ も可算集合である。より一般に、任意の $n \in \mathbb{N}$ と可算集合 $A_1, \dots, A_n$ に対し、和集合 $\bigcup_{i=1}^{n} A_i$ は可算集合である。
3. **有理数集合 $\mathbb{Q}$ の可算無限性:** 有理数全体の集合 $\mathbb{Q}$ は可算無限集合である（$\mathbb{Q} \approx \mathbb{N}$）。
:::

::: {.proof}
**(1)** $A, B$ が可算集合であるとする。@thm-05-01-countable-characterizations の (1) により、単射 $f: A \to \mathbb{N}$ および単射 $g: B \to \mathbb{N}$ が存在する。そこで写像 $\Psi: A \times B \to \mathbb{N} \times \mathbb{N}$ を $\Psi(a, b) = (f(a), g(b))$ と定めると、$f, g$ の単射性と順序対の相等条件（@thm-02-03-ordered-pair-equality）より $\Psi$ は単射である。カントールの対関数 $\varphi: \mathbb{N} \times \mathbb{N} \to \mathbb{N}$（@prp-05-01-Z-and-NxN-countable の (2)）は全単射（特に単射）であるから、合成写像 $\varphi \circ \Psi: A \times B \to \mathbb{N}$ は単射（@thm-03-03-composition-inj-surj の (1)）となり、@thm-05-01-countable-characterizations の (1) より $A \times B$ は可算集合である。さらに、たとえば $A \approx \mathbb{N}$ かつ $b_0 \in B$ が存在するとき、$a \mapsto (a, b_0)$ は単射 $A \to A \times B$ を与えるから、@thm-05-01-countable-characterizations の (3)-(iii) より $A \times B \approx \mathbb{N}$ である（$B \approx \mathbb{N}, A \neq \emptyset$ でも同様）。

有限個 $n \in \mathbb{N}$ に対する主張は $n$ に関する数学的帰納法（@prp-01-04-mathematical-induction）で従う：$n = 1$ では $A_1$ 自身が可算、$n = k$ で $A_1 \times \dots \times A_k$ が可算ならば $A_1 \times \dots \times A_{k+1} = (A_1 \times \dots \times A_k) \times A_{k+1}$（@def-02-03-finite-cartesian-product）は2つの可算集合の直積ゆえ可算である。特に $\mathbb{N}^n$ についても、$n = 1$ で $\mathbb{N}^1 = \mathbb{N}$、帰納段階で $\mathbb{N}^k \approx \mathbb{N}$ かつ $\mathbb{N} \neq \emptyset$ より $\mathbb{N}^{k+1} = \mathbb{N}^k \times \mathbb{N} \approx \mathbb{N}$ を得る。

**(2)** $A, B$ が可算集合であるとする。@thm-05-01-countable-characterizations の (1) により単射 $f: A \to \mathbb{N}$ および単射 $g: B \to \mathbb{N}$ が存在する。ここで $A \cup B = A \cup (B \setminus A)$（$A \cap (B \setminus A) = \emptyset$）と互いに素な和に分解し、写像 $h: A \cup B \to \mathbb{N}$ を
$$h(x) = \begin{cases} 2f(x) & (x \in A) \\ 2g(x) - 1 & (x \in B \setminus A) \end{cases}$$
と定める（$x \in A$ と $x \in B \setminus A$ は互いに排他的であり、$2f(x) \in \mathbb{N}$ は偶数、$2g(x) - 1 \in \mathbb{N}$ は奇数であるから well-defined である）。いま $h(x_1) = h(x_2)$ と仮定すると、偶数と奇数は決して等しくならないため、「$x_1, x_2 \in A$」か「$x_1, x_2 \in B \setminus A$」のどちらか一方のみが成り立つ。前者なら $2f(x_1) = 2f(x_2) \Rightarrow f(x_1) = f(x_2) \Rightarrow x_1 = x_2$（$f$ の単射性）、後者なら $2g(x_1) - 1 = 2g(x_2) - 1 \Rightarrow g(x_1) = g(x_2) \Rightarrow x_1 = x_2$（$g$ の単射性）を得る。よって $h$ は単射であり、@thm-05-01-countable-characterizations の (1) より $A \cup B$ は可算集合である。

有限個 $n \in \mathbb{N}$ に対する $\bigcup_{i=1}^{n} A_i$ の可算性は、$\bigcup_{i=1}^{k+1} A_i = \left(\bigcup_{i=1}^{k} A_i\right) \cup A_{k+1}$ を用いて数学的帰納法により直ちに従う。

**(3)** 写像 $q: \mathbb{Z} \times \mathbb{N} \to \mathbb{Q}$ を
$$q(a, b) = \frac{a}{b} \qquad ((a, b) \in \mathbb{Z} \times \mathbb{N})$$
によって定める（任意の $b \in \mathbb{N}$ は $b \neq 0$ ゆえ well-defined）。任意の有理数 $r \in \mathbb{Q}$ は整数 $a \in \mathbb{Z}$ と正の整数 $b \in \mathbb{N}$ を用いて $r = \frac{a}{b}$ と表せるから、$q$ は**全射**である。ここで @prp-05-01-Z-and-NxN-countable の (1) より $\mathbb{Z}$ は可算集合であり、(1) により $\mathbb{Z} \times \mathbb{N}$ も可算集合である。したがって全射像の継承性（@thm-05-01-countable-characterizations の (3)-(ii)）により、$\mathbb{Q}$ は可算集合である。さらに $\mathbb{N} \subseteq \mathbb{Q}$ であり $\mathbb{N}$ は無限集合（@thm-05-01-finite-set-properties の (5)）であるから、@thm-05-01-countable-characterizations の (3)-(iii) により $\mathbb{Q}$ は**可算無限集合**（$\mathbb{Q} \approx \mathbb{N}$）である。
:::

カントールの対関数による $\mathbb{N} \times \mathbb{N}$ の対角線走査と、正の有理数 $\mathbb{Q}_{>0}$ の格子配置・全射による可算性の視覚的イメージを @fig-05-01-cantor-pairing-and-rationals に示す。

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

次に、2つ・有限個の和集合（@thm-05-01-finite-ops-and-Q の (2)）を、**可算個の集合の和集合（可算和）**へと拡張しよう。ここでは選択公理を暗黙に用いることを避け、各成分集合 $A_\lambda$ に対する列挙（単射または全射）の族が与えられている状況として厳密に定式化する。

::: {#thm-05-01-countable-union}
## 可算和の可算性（列挙族付き定式化）
$\Lambda$ を可算集合とし、$(A_\lambda)_{\lambda \in \Lambda}$ を添字付き集合族とする。次のいずれか一方の条件が成り立つならば、一般の和集合 $\bigcup_{\lambda \in \Lambda} A_\lambda$ は**可算集合**である。

1. **単射族が与えられている場合:** 各 $\lambda \in \Lambda$ に対する単射 $f_\lambda: A_\lambda \to \mathbb{N}$ からなる写像の族 $(f_\lambda)_{\lambda \in \Lambda}$ が与えられている。
2. **全射族が与えられている場合:** $\Lambda' = \{\lambda \in \Lambda \mid A_\lambda \neq \emptyset\}$ とおくとき、各 $\lambda \in \Lambda'$ に対する全射 $g_\lambda: \mathbb{N} \to A_\lambda$ からなる写像の族 $(g_\lambda)_{\lambda \in \Lambda'}$ が与えられている。
:::

::: {.proof}
$U = \bigcup_{\lambda \in \Lambda} A_\lambda$ とおく。$U = \emptyset$ のときは有限集合ゆえ可算集合である。以下 $U \neq \emptyset$ とする（したがって $\Lambda \neq \emptyset$ かつ $\Lambda' \neq \emptyset$ である）。

**(1)** $\Lambda$ は可算集合であるから、@thm-05-01-countable-characterizations の (1) により単射 $\alpha: \Lambda \to \mathbb{N}$ が存在する。ここで任意の $x \in U = \bigcup_{\lambda \in \Lambda} A_\lambda$ に対し、$x$ が属する集合の添字番号の集合
$$N_x = \bigl\{\alpha(\lambda) \in \mathbb{N} \;\big|\; \lambda \in \Lambda \land x \in A_\lambda\bigr\} \subseteq \mathbb{N}$$
を考える。$x \in U$ の定義（@def-02-04-general-union-intersection）より $x \in A_\lambda$ を満たす $\lambda \in \Lambda$ が少なくとも1つ存在するから、$N_x$ は $\mathbb{N}$ の空でない部分集合である。$(\mathbb{N}, \le)$ の整列性（@thm-04-04-natural-numbers-well-ordering）により、$N_x$ は最小元 $n_x = \min N_x \in \mathbb{N}$ をただ一つもつ。さらに $\alpha: \Lambda \to \mathbb{N}$ は単射であるから、$\alpha(\lambda_x) = n_x$ を満たす添字 $\lambda_x \in \Lambda$ も**ただ一つ**定まり、$n_x \in N_x$ の定義より $x \in A_{\lambda_x}$ である。

そこで写像 $F: U \to \mathbb{N} \times \mathbb{N}$ を
$$F(x) = \bigl(n_x,\; f_{\lambda_x}(x)\bigr) \qquad (x \in U)$$ {#eq-05-01-union-injection}
によって定める（$n_x \in \mathbb{N}$ および $\lambda_x \in \Lambda$ は各 $x \in U$ に対しただ一つ定まり、$x \in A_{\lambda_x}$ ゆえ $f_{\lambda_x}(x) \in \mathbb{N}$ もただ一つ定まるため well-defined である）。いま $F(x) = F(y)$（$x, y \in U$）と仮定すると、順序対の相等条件（@thm-02-03-ordered-pair-equality）より
$$n_x = n_y \qquad\text{かつ}\qquad f_{\lambda_x}(x) = f_{\lambda_y}(y)$$
を得る。前者の $\alpha(\lambda_x) = n_x = n_y = \alpha(\lambda_y)$ と $\alpha$ の単射性より **$\lambda_x = \lambda_y$** である。これを後者に代入すると $f_{\lambda_x}(x) = f_{\lambda_x}(y)$ となり、$f_{\lambda_x}: A_{\lambda_x} \to \mathbb{N}$ の単射性により $x = y$ を得る。したがって $F: U \to \mathbb{N} \times \mathbb{N}$ は単射である。カントールの対関数 $\varphi: \mathbb{N} \times \mathbb{N} \to \mathbb{N}$（@prp-05-01-Z-and-NxN-countable の (2)）と合成した $\varphi \circ F: U \to \mathbb{N}$ は単射となるから、@thm-05-01-countable-characterizations の (1) により $U$ は可算集合である。

**(2)** $\Lambda' \subseteq \Lambda$ は可算集合の空でない部分集合であるから、@thm-05-01-countable-characterizations の (3)-(i) および (2) により、全射 $\beta: \mathbb{N} \to \Lambda'$ が存在する。ここで写像 $G: \mathbb{N} \times \mathbb{N} \to U$ を
$$G(m, k) = g_{\beta(m)}(k) \qquad ((m, k) \in \mathbb{N} \times \mathbb{N})$$
と定める（各 $m \in \mathbb{N}$ で $\beta(m) \in \Lambda'$、$g_{\beta(m)}(k) \in A_{\beta(m)} \subseteq U$ ゆえ well-defined）。任意の $x \in U = \bigcup_{\lambda \in \Lambda} A_\lambda$ をとると、ある $\lambda \in \Lambda$ が存在して $x \in A_\lambda$ であり、この $\lambda$ は $A_\lambda \neq \emptyset$ ゆえ $\lambda \in \Lambda'$ を満たす。$\beta$ の全射性よりある $m \in \mathbb{N}$ で $\beta(m) = \lambda$ であり、$g_\lambda: \mathbb{N} \to A_\lambda$ の全射性よりある $k \in \mathbb{N}$ で $g_\lambda(k) = x$ である。よって $G(m, k) = g_{\beta(m)}(k) = g_\lambda(k) = x$ となり、$G: \mathbb{N} \times \mathbb{N} \to U$ は**全射**である。$\mathbb{N} \times \mathbb{N}$ は可算集合（@prp-05-01-Z-and-NxN-countable の (2)）であるから、全射像の継承性（@thm-05-01-countable-characterizations の (3)-(ii)）により $U$ は可算集合である。

（なお (2) の条件のもとで各 $\lambda \in \Lambda'$ に対し $f_\lambda(x) = \min g_\lambda^{-1}(\{x\})$、また $\lambda \in \Lambda \setminus \Lambda'$ に対し $f_\lambda$ を空写像とおけば、(1) の条件へ直接帰着させることもできる。）
:::

::: {.callout-note}
## 重要コラム：可算和の可算性と「可算選択公理」（第6章 6.1 節への橋渡し）
通常の数学（ZFC）の教科書では、@thm-05-01-countable-union はしばしば
> 「可算個の可算集合の和集合 $\bigcup_{n=1}^{\infty} A_n$ は可算集合である」

と簡潔に述べられる。しかし、なぜ本節の @thm-05-01-countable-union では単に「各 $\lambda \in \Lambda$ で $A_\lambda$ が可算集合である」と仮定せず、わざわざ**単射族 $(f_\lambda)_{\lambda \in \Lambda}$（または全射族 $(g_\lambda)$）が与えられていること**を仮定したのだろうか？

仮定「すべての $n \in \mathbb{N}$ に対し $A_n$ が可算集合である」を論理式で書き下すと、
$$\forall n \in \mathbb{N},\; \exists f \in \mathbb{N}^{A_n},\; (f \text{ は単射})$$
となる。すなわち、各 $n \in \mathbb{N}$ に対し「$A_n$ から $\mathbb{N}$ への単射全体の集合 $E_n = \{f \in \mathbb{N}^{A_n} \mid f \text{ は単射}\}$」が空でないことだけが分かっている。ここから1つの単射族 $(f_n)_{n \in \mathbb{N}} \in \prod_{n \in \mathbb{N}} E_n$ を取り出す操作は、まさに 3.4 節で導入した**可算無限個の空でない集合族 $(E_n)_{n \in \mathbb{N}}$ に対する選択関数の存在**（$\prod_{n \in \mathbb{N}} E_n \neq \emptyset$）を要請している！

有限和（@thm-05-01-finite-ops-and-Q の (2)）では有限回の選択で済むため選択公理は不要だが、可算無限個の一般の集合族 $(A_n)_{n \in \mathbb{N}}$ に対して単射族 $(f_n)_{n \in \mathbb{N}} \in \prod_{n \in \mathbb{N}} E_n$ の存在を保証するには、「可算個の空でない集合の族には選択関数が存在する」という**可算選択公理**（Axiom of Countable Choice, $\mathrm{AC}_\omega$）を仮定すれば十分である。一方、ZF が無矛盾であるという仮定のもとでは、選択公理を含まない公理系 ZF のみからは「可算個の可算集合（さらに言えば2元集合の可算族ですら）の和集合が可算であること」は証明できない。同時に、「可算個の可算集合の和集合は可算集合である」という命題自体は **$\mathrm{AC}_\omega$ より真に弱い**ことが知られている（すなわち ZF で証明できないことと、$\mathrm{AC}_\omega$ そのものが必要条件であることは区別して理解する必要がある）。

一方、実際の数学の応用——たとえば直後の @cor-05-01-finite-sequences-and-subsets や、共通の可算集合 $X$ の部分集合族 $A_n \subseteq X$ の和集合、$\mathbb{Q}$ の可算性など——では、各 $A_n$ に一様な公式で単射 $f_n$ を明示できるため、選択公理なしで @thm-05-01-countable-union をそのまま適用できる。可算選択公理から一般の「可算和の可算性」が導かれる仕組みとその役割については、第6章 6.1 節で正式に回収する。
:::

@thm-05-01-countable-union の最も重要な応用の1つとして、可算集合 $A$ から作られる「すべての有限列の集合」および「すべての有限部分集合の集合」がいずれも（選択公理なしで）可算集合になることを証明しよう。これは代数学における多項式環や計算機科学における有限文字列集合の可算性の直接の根拠となる。

::: {#cor-05-01-finite-sequences-and-subsets}
## 可算集合の有限列全体と有限部分集合全体の可算性
$A$ を可算集合とする。このとき、以下の集合はいずれも**可算集合**である。

1. **$A$ の有限部分集合全体の集合:**
   $$\mathcal{P}_{\mathrm{fin}}(A) = \bigl\{F \in \mathcal{P}(A) \;\big|\; F \text{ は有限集合}\bigr\}$$ {#eq-05-01-finite-powerset}
2. **$A$ の有限直積の可算和および（写像表示による）有限列全体の集合:**
   $$\bigcup_{n \in \mathbb{N}} A^n \qquad\text{および}\qquad \bigcup_{n \in \mathbb{N}_0} A^{I_n}$$ {#eq-05-01-finite-sequences}

さらに、$A \neq \emptyset$ ならば写像表示による有限列全体の集合 $\bigcup_{n \in \mathbb{N}_0} A^{I_n}$ は可算無限集合であり、$A$ が可算無限集合ならば $\mathcal{P}_{\mathrm{fin}}(A)$ および $\bigcup_{n \in \mathbb{N}} A^n$ も可算無限集合である。
:::

::: {.proof}
まず準備として、自然数の有限部分集合を2進展開で符号化する写像
$$\beta: \mathcal{P}_{\mathrm{fin}}(\mathbb{N}) \to \mathbb{N}_0, \qquad \beta(F) = \begin{cases} 0 & (F = \emptyset) \\[4pt] \displaystyle\sum_{s \in F} 2^{s - 1} & (F \neq \emptyset) \end{cases}$$ {#eq-05-01-binary-encoding}
が**単射**であることを証明する（$F$ は有限集合であるから右辺は有限和であり、加法の交換・結合法則より和の順序によらずただ一つの非負整数として定まる）。

**$\beta$ の単射性の証明:** $F, G \in \mathcal{P}_{\mathrm{fin}}(\mathbb{N})$ に対し $F \neq G$ と仮定する（対偶で示す）。対称差 $D = (F \setminus G) \cup (G \setminus F) \subseteq \mathbb{N}$ を考えると、$F \neq G$ ゆえ $D \neq \emptyset$ であり、@thm-05-01-finite-set-properties の (2)・(3) より $D$ は有限集合である。$(\mathbb{N}, \le)$ は全順序集合であるから、空でない有限部分集合 $D$ は最大元 $m = \max D \in \mathbb{N}$ をもつ（@thm-04-04-max-and-maximal-properties の (5)）。$F$ と $G$ の対称性より、一般性を失わず $m \in F \setminus G$（すなわち $m \in F$ かつ $m \notin G$）と仮定してよい。

任意の $s \in \mathbb{N}$ について、$s > m$ ならば $m = \max D$ より $s \notin D$、すなわち $s \in F \Leftrightarrow s \in G$ が成り立つ。そこで
$$C = \{s \in F \mid s > m\} = \{s \in G \mid s > m\}, \qquad F' = \{s \in F \mid s < m\}, \qquad G' = \{s \in G \mid s < m\}$$
とおくと、$F = C \cup \{m\} \cup F'$ および $G = C \cup G'$ はいずれも対ごとに互いに素な集合の和（$C, F', G'$ は空集合になり得る）として表される。よって $C$ の寄与が相殺され、等比数列の和の公式（$m = 1$ のときは $F' = G' = \emptyset$ ゆえ $0$ とみなす）を用いて、
$$\begin{aligned}
\beta(F) - \beta(G)
&= 2^{m - 1} + \sum_{s \in F'} 2^{s - 1} - \sum_{s \in G'} 2^{s - 1} \\
&\ge 2^{m - 1} - \sum_{s = 1}^{m - 1} 2^{s - 1}
= 2^{m - 1} - (2^{m - 1} - 1) = 1 > 0
\end{aligned}$$
を得る（$G' \subseteq \{1, \dots, m - 1\}$ かつ各項 $2^{s-1} > 0$ を用いた）。したがって $\beta(F) \neq \beta(G)$ であり、$\beta: \mathcal{P}_{\mathrm{fin}}(\mathbb{N}) \to \mathbb{N}_0$ は単射である。

いま $A$ は可算集合であるから、@thm-05-01-countable-characterizations の (1) により単射 $f: A \to \mathbb{N}$ を1つ固定する。

**(1) $\mathcal{P}_{\mathrm{fin}}(A)$ の可算性:** 任意の有限部分集合 $F \in \mathcal{P}_{\mathrm{fin}}(A)$ に対し、制限 $f|_F: F \to \mathbb{N}$ の終域を像 $f(F) \subseteq \mathbb{N}$ に狭めた写像 $F \to f(F),\; a \mapsto f(a)$ は単射かつ全射（すなわち全単射）となるから $F \approx f(F)$ であり、したがって $f(F) \in \mathcal{P}_{\mathrm{fin}}(\mathbb{N})$ である。そこで写像
$$\Psi: \mathcal{P}_{\mathrm{fin}}(A) \to \mathbb{N}, \qquad \Psi(F) = \beta\bigl(f(F)\bigr) + 1$$
を定める（$\beta(f(F)) \in \mathbb{N}_0$ ゆえ $\Psi(F) \in \mathbb{N}$）。$\Psi(F_1) = \Psi(F_2)$ と仮定すると $\beta(f(F_1)) = \beta(f(F_2))$ であり、$\beta$ の単射性から $f(F_1) = f(F_2)$ を得る。さらに $f$ が単射であることから、像による単射の特徴づけ（@prp-03-03-image-preimage-characterization の (1)-(b)）により $F_1 = f^{-1}(f(F_1)) = f^{-1}(f(F_2)) = F_2$ を得る。よって $\Psi$ は単射であり、@thm-05-01-countable-characterizations の (1) より $\mathcal{P}_{\mathrm{fin}}(A)$ は可算集合である。

**(2) $\bigcup_{n \in \mathbb{N}} A^n$ の可算性:** 各 $n \in \mathbb{N}$ に対し、写像 $h_n: A^n \to \mathbb{N}$ を次のように定める。任意の順序 $n$ 組 $(a_1, \dots, a_n) \in A^n$ に対し、累積和
$$s_j = \sum_{i = 1}^{j} f(a_i) \in \mathbb{N} \qquad (1 \le j \le n)$$
とおく。各 $i$ で $f(a_i) \in \mathbb{N}$（すなわち $f(a_i) \ge 1$）であるから、$1 \le s_1 < s_2 < \dots < s_n$ であり、空でない有限部分集合 $\{s_1, \dots, s_n\} \in \mathcal{P}_{\mathrm{fin}}(\mathbb{N}) \setminus \{\emptyset\}$ が定まる。そこで
$$h_n(a_1, \dots, a_n) = \beta\bigl(\{s_1, \dots, s_n\}\bigr) = \sum_{j = 1}^{n} 2^{s_j - 1} \in \mathbb{N}$$
とおく。ここで各 $h_n$ が単射であることを確認する。$h_n(a_1, \dots, a_n) = h_n(b_1, \dots, b_n)$ と仮定し、対応する累積和を $s_1 < \dots < s_n$ および $t_1 < \dots < t_n$ とおく。$\beta$ の単射性より、集合として $S = \{s_1, \dots, s_n\} = \{t_1, \dots, t_n\}$ が一致する。ここで任意の $j \in \{1, \dots, n\}$ に対し、$s_1 < \dots < s_n$ より $\{u \in S \mid u \le s_j\} = \{s_1, \dots, s_j\}$ は元の個数がちょうど $j$ であり、同様に $\{u \in S \mid u \le t_j\} = \{t_1, \dots, t_j\}$ も元の個数がちょうど $j$ である。一方、@lem-05-01-subset-of-N の証明とまったく同様に写像 $u \mapsto |\{v \in S \mid v \le u\}|$ は $S$ 上で狭義単調増加（単射）であるから、すべての $j \in \{1, \dots, n\}$ で $s_j = t_j$ が従う。したがって $f(a_1) = s_1 = t_1 = f(b_1)$、および各 $j \ge 2$ で $f(a_j) = s_j - s_{j-1} = t_j - t_{j-1} = f(b_j)$ となり、$f$ の単射性よりすべての $j$ で $a_j = b_j$、すなわち $(a_1, \dots, a_n) = (b_1, \dots, b_n)$（@prp-02-03-n-tuple-equality）を得る。

こうして可算添字集合 $\mathbb{N}$ に添字づけられた明示的な単射族 $(h_n: A^n \to \mathbb{N})_{n \in \mathbb{N}}$ が得られたため、可算和の可算性（@thm-05-01-countable-union の (1)）により $\bigcup_{n \in \mathbb{N}} A^n$ は可算集合である。

同様に、写像表示の有限列全体 $\bigcup_{n \in \mathbb{N}_0} A^{I_n}$ についても、$n = 0$ では $A^{I_0} = A^\emptyset = \{(\emptyset, A, \emptyset)\}$ に対し単射 $\tilde{h}_0: A^{I_0} \to \mathbb{N},\; (\emptyset, A, \emptyset) \mapsto 1$ を定め、各 $n \in \mathbb{N}$ では自然な全単射 $\Phi_n: A^{I_n} \to A^n,\; w \mapsto (w(1), \dots, w(n))$（3.4 節 @prp-03-04-basic-properties の (4)・(5)）との合成 $\tilde{h}_n = h_n \circ \Phi_n: A^{I_n} \to \mathbb{N}$ を定めれば、可算添字集合 $\mathbb{N}_0$（$n \mapsto n + 1$ が全単射 $\mathbb{N}_0 \to \mathbb{N}$ を与えるため可算無限集合）上の明示的な単射族 $(\tilde{h}_n)_{n \in \mathbb{N}_0}$ が得られるため、@thm-05-01-countable-union の (1) より $\bigcup_{n \in \mathbb{N}_0} A^{I_n}$ も可算集合である。

最後に後半の可算無限性を確認する。

* **$A \neq \emptyset$ のときの $\bigcup_{n \in \mathbb{N}_0} A^{I_n}$:** ある $a_0 \in A$ を1つ固定し、各 $n \in \mathbb{N}$ に定値写像 $c_{a_0}^{(n)}: I_n \to A,\; k \mapsto a_0$（@def-03-01-basic-maps の (3)）を対応させる写像 $\mathbb{N} \to \bigcup_{n \in \mathbb{N}_0} A^{I_n}$ を考える。$m \neq n$ のとき $I_m \neq I_n$（@thm-05-01-finite-set-properties の (1) より $I_m \not\approx I_n$）であるため、写像の相等条件（@prp-03-01-map-equality）より定義域の異なる $c_{a_0}^{(m)}$ と $c_{a_0}^{(n)}$ は必ず相異なる。よって単射 $\mathbb{N} \to \bigcup_{n \in \mathbb{N}_0} A^{I_n}$ が存在し、@thm-05-01-countable-characterizations の (3)-(iii) より $\bigcup_{n \in \mathbb{N}_0} A^{I_n}$ は可算無限集合である。
* **$A \approx \mathbb{N}$ のときの $\mathcal{P}_{\mathrm{fin}}(A)$ および $\bigcup_{n \in \mathbb{N}} A^n$:** 写像 $A \to \mathcal{P}_{\mathrm{fin}}(A),\; a \mapsto \{a\}$ は単射であり、また $A = A^1 \subseteq \bigcup_{n \in \mathbb{N}} A^n$ であるから、いずれも無限集合 $A$ からの単射をもつ。したがって @thm-05-01-countable-characterizations の (3)-(iii) より、$\mathcal{P}_{\mathrm{fin}}(A)$ および $\bigcup_{n \in \mathbb{N}} A^n$ はともに可算無限集合である。
:::

::: {.callout-note}
## 補足：有限列の2つの表現（$A^n$ と $A^{I_n}$）
2.3 節で帰納的に定義した順序 $n$ 組の直積 $A^n$ と、3.1 節の配置集合 $A^{I_n}$ は、各 $n \in \mathbb{N}$ ごとに全単射 $(a_1, \dots, a_n) \mapsto (i \mapsto a_i)$ で一対一に対応する。しかし 2.3 節では順序 $1$ 組を $(a) = a$ と定義しているため、たとえば $A = \{1, 2, (1, 2)\}$ のように順序対自体を元に含む集合では $(1, 2) \in A^1 \cap A^2$ となり、和集合 $\bigcup_{n \in \mathbb{N}} A^n$ では異なる長さの順序組が集合として一致して「列の長さ」が一意に復元できないことがある。

これに対し、写像表示 $w \in A^{I_n}$ を採用すると、異なる長さ $m \neq n$ に対して定義域 $I_m \neq I_n$ となるため、集合 $A$ の構造によらず無条件に $A^{I_m} \cap A^{I_n} = \emptyset$（対ごとに互いに素）が保証されて列の長さ $n$ が厳密に保存される。さらに、長さ $0$ の空列（空写像 $(\emptyset, A, \emptyset)$）ただ1元からなる単元集合 $A^{I_0} = A^\emptyset = \{(\emptyset, A, \emptyset)\}$ も統一的に併せて $\bigcup_{n \in \mathbb{N}_0} A^{I_n}$ として扱えるという利点がある。
:::

---

### 具体例・反例

本節の諸定理が具体的な数学的対象でどのように働き、どこで有限の直感と食い違うかを確認しよう。

::: {#exm-05-01-cardinality-examples}
## 対等と可算集合の具体例および注意すべき反例

1. **ヒルベルトの無限ホテル（$\mathbb{N} \approx \mathbb{N} \setminus \{1\} \approx 2\mathbb{N} \approx \mathbb{N}_0$）:**
   無限に多くの客室（$1$ 号室、$2$ 号室、$3$ 号室、……）が満室のホテルを考える。
   * **新たな客が1人到着したとき（$\mathbb{N} \approx \mathbb{N}_0$）:** $k$ 号室の客を $k + 1$ 号室へ移せば $1$ 号室が空き、新客（$0$ 番）を $1$ 号室へ案内できる。数学的には全単射 $\mathbb{N}_0 \to \mathbb{N},\; n \mapsto n + 1$ に対応する。
   * **新たな客が可算無限人到着したとき（$\mathbb{N} \approx 2\mathbb{N}$）:** $k$ 号室の客を $2k$ 号室へ移せば、偶数号室全体 $2\mathbb{N} = \{2, 4, 6, \dots\}$ が既存の客で埋まり、奇数号室全体 $2\mathbb{N} - 1 = \{1, 3, 5, \dots\}$ がすべて空く。これは全単射 $\mathbb{N} \to 2\mathbb{N},\; n \mapsto 2n$ および $\mathbb{N} \approx \mathbb{N} \cup \mathbb{N}'$（2つの可算無限集合の互いに素な和集合が再び $\mathbb{N}$ と対等）に対応する。
   * **可算無限台のバスそれぞれに可算無限人の客が乗って到着したとき:** 既存の客と新規の客すべてに $(m, n) \in \mathbb{N} \times \mathbb{N}$ の番号を振り、カントールの対関数 $\varphi(m, n)$（@prp-05-01-Z-and-NxN-countable の (2)）で部屋を割り当てれば全員を収容できる。

2. **幾何学的な「長さ」と「対等」の決定的違い（$(0, 1) \approx \mathbb{R}$）:**
   実数の開区間 $(0, 1) = \{x \in \mathbb{R} \mid 0 < x < 1\}$ は長さが $1$ の有界な区間であり、$\mathbb{R}$ のごく一部の真部分集合にすぎない。しかし、写像
   $$f: (0, 1) \to \mathbb{R}, \qquad f(x) = \ln\frac{x}{1 - x}$$
   および
   $$g: \mathbb{R} \to (0, 1), \qquad g(y) = \frac{e^y}{1 + e^y}$$
   を考えると、任意の $x \in (0, 1)$ に対し $\frac{x}{1 - x} > 0$ ゆえ $f(x) \in \mathbb{R}$ が定まり、任意の $y \in \mathbb{R}$ に対し $0 < e^y < 1 + e^y$ ゆえ $0 < g(y) < 1$（すなわち $g(y) \in (0, 1)$）が定まる。さらに合成を計算すると、
   $$(f \circ g)(y) = \ln\frac{\frac{e^y}{1 + e^y}}{1 - \frac{e^y}{1 + e^y}} = \ln\frac{e^y}{1} = y, \qquad (g \circ f)(x) = \frac{\frac{x}{1 - x}}{1 + \frac{x}{1 - x}} = \frac{\frac{x}{1 - x}}{\frac{1}{1 - x}} = x$$
   が成り立つため、@thm-03-03-inverse-existence-uniqueness により $f$ は全単射であり、**$(0, 1) \approx \mathbb{R}$** である（@fig-05-01-countable-union-and-interval の (b)）。この事実は、次節 5.2 節で「$(0, 1)$ の非可算性」から直ちに「$\mathbb{R}$ の非可算性」を導く際の重要な橋渡しとなる。

3. **格子点集合 $\mathbb{Z}^n$ および整数係数多項式全体 $\mathbb{Z}[x]$ の可算無限性:**
   * 任意の次元 $n \in \mathbb{N}$ に対し、$\mathbb{Z} \approx \mathbb{N}$ と @thm-05-01-finite-ops-and-Q の (1) より、$n$ 次元格子点集合 $\mathbb{Z}^n$ は可算無限集合である。
   * 整数係数の1変数多項式全体 $\mathbb{Z}[x] = \{a_0 + a_1 x + \dots + a_d x^d \mid d \in \mathbb{N}_0,\; a_0, \dots, a_d \in \mathbb{Z}\}$ を考える。零多項式には長さ $1$ の写像 $w_0 \in \mathbb{Z}^{I_1}$（$w_0(1) = 0$）を、非零多項式 $p(x) = a_0 + a_1 x + \dots + a_d x^d$（$d = \deg(p) \in \mathbb{N}_0,\; a_d \neq 0$）には長さ $d + 1$ の係数列を表す写像 $w_p \in \mathbb{Z}^{I_{d+1}}$（$w_p(k) = a_{k-1}$）を対応させると、多項式の相等（各次数の係数の一致）より $\mathbb{Z}[x]$ から $\bigcup_{n \in \mathbb{N}} \mathbb{Z}^{I_n}$ への単射が得られる（詳細検証は演習問題 6 の (1)）。@cor-05-01-finite-sequences-and-subsets と @thm-05-01-countable-characterizations より、$\mathbb{Z}[x]$ は可算無限集合である（同様にして有理係数多項式全体 $\mathbb{Q}[x]$ も可算無限集合となる）。

4. **注意：有限直積は可算だが「無限直積」は可算とは限らない（5.2 節への予告）:**
   @thm-05-01-finite-ops-and-Q の (1) では、任意の $n \in \mathbb{N}$ に対して有限直積 $\{0, 1\}^n$ や $\mathbb{N}^n$ が可算集合であることを数学的帰納法で証明した。しかし数学的帰納法が保証するのは「すべての**有限な** $n \in \mathbb{N}$」に対する成立のみであり、無限個への極限までは保証しない。実際、2元集合 $\{0, 1\}$ の**可算無限個の直積** $\{0, 1\}^{\mathbb{N}}$（$0$ と $1$ からなる無限列全体）は、次節 5.2 節でカントールの対角線論法によって証明するとおり**非可算集合**になる。「有限個で成り立つ性質が無限個でもそのまま成り立つとは限らない」という好例である。
:::

可算和の $\mathbb{N} \times \mathbb{N}$ への埋め込み構造（@thm-05-01-countable-union）および開区間 $(0, 1)$ と実数直線 $\mathbb{R}$ の全単射（@exm-05-01-cardinality-examples の (2)）を @fig-05-01-countable-union-and-interval に示す。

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

---

### 演習問題

1. （具体的な全単射の構成）以下の各組の集合が対等であることを、具体的な全単射 $f$ を構成し（逆写像の確認または単射・全射の検証によって）証明せよ。
   1. $\mathbb{N}_0 \approx \mathbb{N}$、および任意の実数 $a < b$、$c < d$ に対する開区間 $(a, b) \approx (c, d)$。
   2. 閉区間 $[0, 1]$ と開区間 $(0, 1)$（すなわち **$[0, 1] \approx (0, 1)$**）。（ヒント：ヒルベルトの無限ホテルの手法を可算列 $\{\frac{1}{n} \mid n \in \mathbb{N},\; n \ge 2\} \subseteq (0, 1)$ に適用し、端点 $0, 1$ をこの列の先頭に押し込めよ。）

2. （有限集合の演算と元の個数の公式）$A, B$ を有限集合とする。本節の定理（@thm-05-01-finite-set-properties 等）と数学的帰納法を用いて、以下の公式をすべて厳密に証明せよ（特に $A = \emptyset$ や $B = \emptyset$ の境界条件も確認すること）。
   1. **包除原理（2集合版）:** $|A \cup B| = |A| + |B| - |A \cap B|$（すなわち $|A \cup B| + |A \cap B| = |A| + |B|$）。
   2. **直積集合の元の個数:** $A \times B$ は有限集合であり、$|A \times B| = |A| \cdot |B|$。
   3. **配置集合の元の個数:** $B^A$ は有限集合であり、$|B^A| = |B|^{|A|}$（ただし $0^0 = 1$ と約束する：@prp-03-01-boundary-maps の (1) と整合することを確認せよ）。
   4. **べき集合の元の個数:** $\mathcal{P}(A)$ は有限集合であり、$|\mathcal{P}(A)| = 2^{|A|}$（ヒント：特性関数 $\chi_S \in \{0, 1\}^A$（@def-03-01-basic-maps の (5)）を用いて $\mathcal{P}(A) \approx \{0, 1\}^A$ を示し、(3) を適用せよ）。

3. （$\mathbb{N} \times \mathbb{N}$ の可算無限性の別証）初等整数論の既知の事実（素因数分解の一意性）を用いて、以下を証明せよ。
   1. 写像 $f: \mathbb{N} \times \mathbb{N} \to \mathbb{N},\; f(m, n) = 2^m 3^n$ が単射であることを示し、@thm-05-01-countable-characterizations を用いて $\mathbb{N} \times \mathbb{N} \approx \mathbb{N}$ の別証を与えよ。
   2. 写像 $\psi: \mathbb{N} \times \mathbb{N} \to \mathbb{N},\; \psi(m, n) = 2^{m - 1}(2n - 1)$ が**全単射**であることを証明せよ。

4. （有理数集合の単射による別証と開区間内の有理数）以下を証明せよ。
   1. 任意の有理数 $r \in \mathbb{Q}$ が「$r = 0$ のときは $(0, 1)$、$r \neq 0$ のときは互いに素な整数 $p \in \mathbb{Z} \setminus \{0\}$ と正の整数 $q \in \mathbb{N}$ による既約分数表示 $r = \frac{p}{q}$」として一意に表されることを用いて、単射 $\iota_{\mathbb{Q}}: \mathbb{Q} \to \mathbb{Z} \times \mathbb{N}$ を構成し、$\mathbb{Q} \approx \mathbb{N}$ の別証を与えよ。
   2. 開区間 $(0, 1)$ に含まれる有理数全体の集合 $\mathbb{Q} \cap (0, 1)$ は可算無限集合であることを証明せよ。

5. （可算無限集合への元の追加・除去）$A$ を可算無限集合（$A \approx \mathbb{N}$）とする。このとき以下を証明せよ。
   1. 任意の可算集合 $B$ に対し、和集合 $A \cup B$ は可算無限集合である（すなわち $A \cup B \approx A$）。
   2. 任意の有限部分集合 $F \subseteq A$ に対し、差集合 $A \setminus F$ は可算無限集合である（すなわち $A \setminus F \approx A$）。
   3. 一方、$B \subseteq A$ が**可算無限部分集合**のときは、$A \setminus B$ は有限集合（空集合を含む）にも可算無限集合にもなり得ることを具体例で示せ。

6. （多項式集合および互いに素な開区間族の可算性）以下を（選択公理を使わずに）証明せよ。
   1. 整数係数多項式全体の集合 $\mathbb{Z}[x]$（@exm-05-01-cardinality-examples の (3)）は可算無限集合であることを、単射 $\mathbb{Z}[x] \to \bigcup_{n \in \mathbb{N}} \mathbb{Z}^{I_n}$ を明示して厳密に証明せよ。
   2. 実数直線 $\mathbb{R}$ 上の空でない開区間 $(a, b)$（$a, b \in \mathbb{R},\; a < b$）からなる集合族 $\mathcal{I} \subseteq \mathcal{P}(\mathbb{R})$ が**対ごとに互いに素**（@def-02-04-pairwise-disjoint、すなわち任意の $J_1, J_2 \in \mathcal{I}$ に対し $J_1 \neq J_2 \Rightarrow J_1 \cap J_2 = \emptyset$）であると仮定する。このとき、$\mathcal{I}$ は必ず**可算集合**であることを証明せよ。（ヒント：$\mathbb{Q} \approx \mathbb{N}$ の全単射 $\alpha: \mathbb{Q} \to \mathbb{N}$ を1つ固定し、各開区間 $J \in \mathcal{I}$ が有理数を含むことから $J \cap \mathbb{Q} \neq \emptyset$ となることを用いて、$\mathbb{N}$ の整列性により $\mathcal{I} \to \mathbb{N}$ の単射を構成せよ。）

::: {.callout-tip collapse="true"}
## ヒント・解答方針

**問1**

* **(1)**
  * $\mathbb{N}_0 \approx \mathbb{N}$：$f: \mathbb{N}_0 \to \mathbb{N},\; n \mapsto n + 1$ と $g: \mathbb{N} \to \mathbb{N}_0,\; k \mapsto k - 1$ が互いに逆写像（$g \circ f = \mathrm{id}_{\mathbb{N}_0},\; f \circ g = \mathrm{id}_{\mathbb{N}}$）であるから全単射。
  * $(a, b) \approx (c, d)$：1次関数 $f: (a, b) \to (c, d),\; x \mapsto c + \frac{d - c}{b - a}(x - a)$ を考える。$b - a > 0,\; d - c > 0$ より $a < x < b \Leftrightarrow 0 < \frac{x - a}{b - a} < 1 \Leftrightarrow c < f(x) < d$ ゆえ well-defined であり、逆写像 $g(y) = a + \frac{b - a}{d - c}(y - c)$ をもつため全単射である。
* **(2)** 可算列の集合 $E = \bigl\{\frac{1}{n} \;\big|\; n \in \mathbb{N},\; n \ge 2\bigr\} = \bigl\{\frac{1}{2}, \frac{1}{3}, \frac{1}{4}, \dots\bigr\} \subseteq (0, 1)$ をとり、写像 $f: [0, 1] \to (0, 1)$ を
  $$f(x) = \begin{cases} \dfrac{1}{2} & (x = 0) \\[6pt] \dfrac{1}{3} & (x = 1) \\[6pt] \dfrac{1}{n + 2} & \left(x = \dfrac{1}{n},\; n \in \mathbb{N},\; n \ge 2\right) \\[6pt] x & \bigl(x \in (0, 1) \setminus E\bigr) \end{cases}$$
  と定める。$f$ は $\{0, 1\} \cup E$ を $E$ へ一対一に対応させ（$0 \mapsto \frac{1}{2},\; 1 \mapsto \frac{1}{3},\; \frac{1}{2} \mapsto \frac{1}{4},\; \frac{1}{3} \mapsto \frac{1}{5}, \dots$）、残りの点 $(0, 1) \setminus E$ を恒等的に写す。逆写像 $g: (0, 1) \to [0, 1]$ は $g(\frac{1}{2}) = 0,\; g(\frac{1}{3}) = 1,\; g(\frac{1}{m}) = \frac{1}{m - 2}$ ($m \ge 4$)、その他の $y \in (0, 1) \setminus E$ で $g(y) = y$ と明示でき、$g \circ f = \mathrm{id}_{[0, 1]}$ かつ $f \circ g = \mathrm{id}_{(0, 1)}$ より $f$ は全単射である。

**問2**

* **(1)** $A \cup B = A \cup (B \setminus A)$（互いに素）かつ $B = (A \cap B) \cup (B \setminus A)$（互いに素）である。@thm-05-01-finite-set-properties の (2)・(3) より、$|A \cup B| = |A| + |B \setminus A|$ および $|B| = |A \cap B| + |B \setminus A|$ が成り立つ。後者より $|B \setminus A| = |B| - |A \cap B|$ を前者に代入すれば $|A \cup B| = |A| + |B| - |A \cap B|$ を得る（$A = \emptyset$ や $B = \emptyset$ でも $|A \cap B| = 0$ となりそのまま成立）。
* **(2)** $m = |A|,\; n = |B|$ とおくと $A \times B \approx I_m \times I_n$（@prp-05-01-equinumerosity-properties の (3)-(ii)）であるから、$|I_m \times I_n| = m \cdot n$ を $m \in \mathbb{N}_0$ に関する数学的帰納法で示せばよい。
  * $m = 0$：$I_0 \times I_n = \emptyset \times I_n = \emptyset$ ゆえ $|\emptyset| = 0 = 0 \cdot n$。
  * $m \to m + 1$：$I_{m+1} \times I_n = (I_m \times I_n) \cup (\{m + 1\} \times I_n)$ は互いに素な和集合であり（@thm-02-03-cartesian-product-operations）、$\{m + 1\} \times I_n \approx I_n$（$(m + 1, j) \mapsto j$ が全単射）ゆえ、帰納法の仮定と @thm-05-01-finite-set-properties の (3) より $|I_{m+1} \times I_n| = m \cdot n + n = (m + 1) \cdot n$。
* **(3)** $m = |A|,\; n = |B|$ とおくと $B^A \approx I_n^{I_m}$（@prp-05-01-equinumerosity-properties の (3)-(iii)）であるから、$|I_n^{I_m}| = n^m$ を $m \in \mathbb{N}_0$ に関する数学的帰納法で示せばよい。
  * $m = 0$：$I_0 = \emptyset$ ゆえ、@prp-03-01-boundary-maps の (1) より $I_n^\emptyset = \{(\emptyset, I_n, \emptyset)\}$ は空写像ただ1元からなる単元集合であり、$|I_n^\emptyset| = 1 = n^0$（$n = 0$ でも空写像がただ1つ存在するため $0^0 = 1$ と完全に整合する！）。
  * $m \to m + 1$：写像の制限と値への対応 $\Phi: I_n^{I_{m+1}} \to I_n^{I_m} \times I_n,\; u \mapsto (u|_{I_m}, u(m + 1))$ を考える。$I_{m+1} = I_m \cup \{m + 1\}$（互いに素）であるから、写像の貼り合わせ（@prp-03-01-gluing-maps）により $\Phi$ は全単射である。したがって (2) と帰納法の仮定から $|I_n^{I_{m+1}}| = |I_n^{I_m}| \cdot |I_n| = n^m \cdot n = n^{m+1}$ を得る（$n = 0$ のときも $0^{m+1} = 0$ となり @prp-03-01-boundary-maps の (2) と整合する）。
* **(4)** 写像 $\Xi: \mathcal{P}(A) \to \{0, 1\}^A,\; S \mapsto \chi_S$（特性関数：@def-03-01-basic-maps の (5)）と、逆向き写像 $\Upsilon: \{0, 1\}^A \to \mathcal{P}(A),\; u \mapsto u^{-1}(\{1\})$ を考える。任意の $S \in \mathcal{P}(A)$ で $\chi_S^{-1}(\{1\}) = \{a \in A \mid \chi_S(a) = 1\} = S$ である。また任意の $u \in \{0, 1\}^A$ と任意の $a \in A$ に対し、$u$ の終域が $\{0, 1\}$ であるため $u(a) \in \{0, 1\}$ であり、$\chi_{u^{-1}(\{1\})}(a) = 1 \Leftrightarrow a \in u^{-1}(\{1\}) \Leftrightarrow u(a) = 1$（したがって $\chi_{u^{-1}(\{1\})}(a) = 0 \Leftrightarrow u(a) = 0$）より $\chi_{u^{-1}(\{1\})} = u$ が成り立つ。よって $\Xi$ は全単射であり $\mathcal{P}(A) \approx \{0, 1\}^A$ を得、(3) より $|\mathcal{P}(A)| = |\{0, 1\}|^{|A|} = 2^{|A|}$ である。

**問3**

* **(1)** $f(m_1, n_1) = f(m_2, n_2)$ すなわち $2^{m_1} 3^{n_1} = 2^{m_2} 3^{n_2}$ と仮定する。素因数分解の一意性により、素因数 $2$ の指数と素因数 $3$ の指数がそれぞれ一致するため $m_1 = m_2$ かつ $n_1 = n_2$、すなわち $(m_1, n_1) = (m_2, n_2)$ である。よって $f$ は単射であり、@thm-05-01-countable-characterizations の (1) より $\mathbb{N} \times \mathbb{N}$ は可算集合である。さらに $k \mapsto (k, 1)$ は単射 $\mathbb{N} \to \mathbb{N} \times \mathbb{N}$ であるから、@thm-05-01-countable-characterizations の (3)-(iii) より $\mathbb{N} \times \mathbb{N} \approx \mathbb{N}$ である。
* **(2)** **単射性:** $2^{m_1 - 1}(2n_1 - 1) = 2^{m_2 - 1}(2n_2 - 1)$ と仮定する。$2n_1 - 1$ と $2n_2 - 1$ はともに奇数であるから素因数 $2$ をもたない。素因数分解の一意性（あるいは $m_1 < m_2$ と仮定して両辺を $2^{m_1 - 1}$ で割ると左辺が奇数・右辺が偶数となり矛盾する議論）より $m_1 - 1 = m_2 - 1$、すなわち $m_1 = m_2$ を得る。両辺を $2^{m_1 - 1} > 0$ で割れば $2n_1 - 1 = 2n_2 - 1$ ゆえ $n_1 = n_2$ となる。
  **全射性:** 任意の $k \in \mathbb{N}$ をとる。集合 $E_k = \{r \in \mathbb{N}_0 \mid 2^r \text{ が } k \text{ を割り切る}\}$ を考えると、$0 \in E_k$ かつ任意の $r \in E_k$ で $r < 2^r \le k$ ゆえ $E_k$ は空でない有限部分集合であり、最大元 $r_0 = \max E_k \in \mathbb{N}_0$ をもつ。$q = k / 2^{r_0} \in \mathbb{N}$ とおくと、$r_0$ の最大性より $q$ は $2$ で割り切れない（すなわち奇数である）。よってある $n \in \mathbb{N}$ が存在して $q = 2n - 1$ と書け、$m = r_0 + 1 \in \mathbb{N}$ とおけば $\psi(m, n) = 2^{r_0}(2n - 1) = k$ を得る。

**問4**

* **(1)** 各 $r \in \mathbb{Q}$ に対し、$r = 0$ なら $\iota_{\mathbb{Q}}(0) = (0, 1)$、$r \neq 0$ なら一意な既約分数表示 $r = \frac{p}{q}$（$p \in \mathbb{Z} \setminus \{0\},\; q \in \mathbb{N},\; \gcd(|p|, q) = 1$）に対して $\iota_{\mathbb{Q}}(r) = (p, q)$ と定める。もし $\iota_{\mathbb{Q}}(r_1) = \iota_{\mathbb{Q}}(r_2) = (p, q)$ ならば $r_1 = \frac{p}{q} = r_2$（$p = 0, q = 1$ の場合も $r_1 = 0 = r_2$）であるから、$\iota_{\mathbb{Q}}: \mathbb{Q} \to \mathbb{Z} \times \mathbb{N}$ は単射である。$\mathbb{Z} \times \mathbb{N} \approx \mathbb{N}$ との合成により単射 $\mathbb{Q} \to \mathbb{N}$ を得るので $\mathbb{Q}$ は可算集合であり、$\mathbb{N} \subseteq \mathbb{Q}$ より可算無限集合である。
* **(2)** $\mathbb{Q} \cap (0, 1) \subseteq \mathbb{Q}$ は可算集合の部分集合であるから可算集合である（@thm-05-01-countable-characterizations の (3)-(i)）。一方、写像 $j: \mathbb{N} \to \mathbb{Q} \cap (0, 1),\; n \mapsto \frac{1}{n + 1}$ は任意の $n \in \mathbb{N}$ で $0 < \frac{1}{n + 1} < 1$ かつ $\frac{1}{n_1 + 1} = \frac{1}{n_2 + 1} \Rightarrow n_1 = n_2$ より単射である。したがって @thm-05-01-countable-characterizations の (3)-(iii) により $\mathbb{Q} \cap (0, 1)$ は可算無限集合である。

**問5**

* **(1)** $A, B$ がともに可算集合であるから、@thm-05-01-finite-ops-and-Q の (2) により $A \cup B$ は可算集合である。また無限集合 $A$ が部分集合 $A \subseteq A \cup B$ をなすから、@thm-05-01-countable-characterizations の (3)-(iii) により $A \cup B$ は可算無限集合（$A \cup B \approx \mathbb{N} \approx A$）である。
* **(2)** $A \setminus F \subseteq A$ は可算集合の部分集合であるから可算集合である。ここで背理法のため $A \setminus F$ が有限集合であると仮定すると、$A = (A \setminus F) \cup F$ は2つの有限集合の和集合となるから、@thm-05-01-finite-set-properties の (3) により $A$ が有限集合となり $A \approx \mathbb{N}$ に矛盾する。よって $A \setminus F$ は無限集合であり、可算かつ無限ゆえ可算無限集合（$A \setminus F \approx \mathbb{N} \approx A$）である。
* **(3)** $A = \mathbb{N}$ とする。
  * $B = \mathbb{N}$（可算無限）なら $A \setminus B = \emptyset$（元の個数 $0$ の有限集合）。
  * $B = \{n \in \mathbb{N} \mid n \ge 4\}$（可算無限）なら $A \setminus B = \{1, 2, 3\}$（元の個数 $3$ の有限集合）。
  * $B = 2\mathbb{N} = \{2, 4, 6, \dots\}$（可算無限）なら $A \setminus B = \{1, 3, 5, \dots\}$（$k \mapsto 2k - 1$ により $\mathbb{N}$ と対等な可算無限集合）。

**問6**

* **(1)** 整数係数多項式 $p(x) \in \mathbb{Z}[x]$ に対し、写像 $\Phi: \mathbb{Z}[x] \to \bigcup_{n \in \mathbb{N}} \mathbb{Z}^{I_n}$ を次のように定める。
  * $p(x) = 0$（零多項式）のとき：長さ $1$ の写像 $w_0 \in \mathbb{Z}^{I_1}$（$w_0(1) = 0$）に対応させる。
  * $p(x) \neq 0$ のとき：$p(x) = a_0 + a_1 x + \dots + a_d x^d$（$d = \deg(p) \in \mathbb{N}_0,\; a_d \neq 0$）に対し、長さ $d + 1$ の写像 $w_p \in \mathbb{Z}^{I_{d+1}}$ を $w_p(k) = a_{k - 1}$（$1 \le k \le d + 1$）で定め、$\Phi(p) = w_p$ とする。

  $\Phi(p) = \Phi(q)$ と仮定する。まず $p = 0$ のとき、$\Phi(q) = \Phi(0) = w_0 \in \mathbb{Z}^{I_1}$ であるから、写像の相等条件（@prp-03-01-map-equality）より $\operatorname{dom}(\Phi(q)) = I_1$ かつ $(\Phi(q))(1) = w_0(1) = 0$ である。一方、非零の $0$ 次多項式 $q = a_0 \neq 0$ では $(\Phi(q))(1) = a_0 \neq 0$、正の次数の多項式 $q$ では定義域が $I_{\deg(q)+1} \neq I_1$ であるから、$q = 0 = p$ でなければならない。対称に $q = 0$ のときも $p = 0 = q$ である。次に $p \neq 0$ かつ $q \neq 0$ のときは、それぞれの次数 $d_p = \deg(p),\; d_q = \deg(q) \in \mathbb{N}_0$ に対し、定義域の一致 $I_{d_p + 1} = I_{d_q + 1}$ より $d_p = d_q$（@thm-05-01-finite-set-properties の (1)）を得、さらにすべての $k \in I_{d_p + 1}$ で値 $w_p(k) = w_q(k)$（すなわち全係数）が一致するから $p = q$ である。よって $\Phi$ は単射である。@cor-05-01-finite-sequences-and-subsets より $\bigcup_{n \in \mathbb{N}_0} \mathbb{Z}^{I_n}$ は可算集合であり、その部分集合 $\bigcup_{n \in \mathbb{N}} \mathbb{Z}^{I_n}$ も @thm-05-01-countable-characterizations の (3)-(i) より可算集合であるから、@thm-05-01-countable-characterizations の (1) により $\mathbb{Z}[x]$ は可算集合である。また定数多項式として $\mathbb{Z} \subseteq \mathbb{Z}[x]$（あるいは単射 $n \mapsto n x$）を含むため無限集合であり、したがって $\mathbb{Z}[x]$ は可算無限集合である。
* **(2)** $\mathbb{Q} \approx \mathbb{N}$（@thm-05-01-finite-ops-and-Q の (3)）であるから、全単射 $\alpha: \mathbb{Q} \to \mathbb{N}$ を1つ固定する。任意の開区間 $J = (a, b) \in \mathcal{I}$（$a < b$）に対し、有理数の稠密性より $a < q < b$ を満たす有理数 $q \in \mathbb{Q}$ が少なくとも1つ存在する（実際、$b - a > 0$ より $n > \frac{1}{b - a}$ なる $n \in \mathbb{N}$ をとれば、$na < m < nb$ を満たす整数 $m \in \mathbb{Z}$ が存在して $q = \frac{m}{n} \in (a, b) \cap \mathbb{Q}$ となる）。よって $J \cap \mathbb{Q} \neq \emptyset$ であり、像 $\alpha(J \cap \mathbb{Q}) \subseteq \mathbb{N}$ は空でない。$(\mathbb{N}, \le)$ の整列性（@thm-04-04-natural-numbers-well-ordering）により最小元 $\min \alpha(J \cap \mathbb{Q}) \in \mathbb{N}$ がただ一つ定まるから、写像
  $$F: \mathcal{I} \to \mathbb{N}, \qquad F(J) = \min \alpha(J \cap \mathbb{Q})$$
  が（選択公理を一切使わずに）well-defined に定まる。ここで $F(J_1) = F(J_2) = k$ と仮定すると、$q_0 = \alpha^{-1}(k) \in \mathbb{Q}$ は $q_0 \in J_1 \cap \mathbb{Q}$ かつ $q_0 \in J_2 \cap \mathbb{Q}$ を満たすため、$q_0 \in J_1 \cap J_2$ すなわち $J_1 \cap J_2 \neq \emptyset$ である。$\mathcal{I}$ は対ごとに互いに素であるから、対偶より $J_1 = J_2$ を得る。したがって $F: \mathcal{I} \to \mathbb{N}$ は単射であり、@thm-05-01-countable-characterizations の (1) により $\mathcal{I}$ は可算集合である。
:::
