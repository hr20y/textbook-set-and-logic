## 数学的証明の基本構造

### 導入

1.1 節から 1.3 節にかけて、命題論理の結合子と基本法則、および述語論理の量化子と[否定法則](@thm-01-03-quantifier-negation)を学んだ。これにより、数学的[命題](@def-01-01-proposition)を曖昧さなく記号で書き表し、その[否定](@def-01-01-negation)や[同値](@def-01-01-biconditional)な言い換えを機械的に導けるようになった。

しかし、大学数学の核心は、[命題](@def-01-01-proposition)を正確に記述することにとどまらず、その[命題](@def-01-01-proposition)が真であることを定義・公理・既知の定理から論理の飛躍なく導き出す**証明**（proof）にある。本節では、第2章以降のすべての議論の土台となる基本的な証明技法——**直接証明**、**対偶証明法**、**背理法**、**場合分け**、および**数学的帰納法・累積帰納法**——について、それぞれの論理的根拠と標準的な運用手順を厳密に整理する。なお、1.2 節で予告した対偶証明法と背理法の厳密な構造もここで回収する。

---

### 推論の基本法則と直接証明

数学の証明では、仮定や既知の真な[命題](@def-01-01-proposition)から新しい真な[命題](@def-01-01-proposition)を段階的に導く。その各ステップを保証するのが、次の命題論理の法則である。

::: {#thm-01-04-inference-laws}
## 推論の基本法則
任意の[命題](@def-01-01-proposition) $P, Q, R, P_1, P_2$ および[矛盾](@def-01-02-tautology-contradiction) $\bot$ に対し、以下が成り立つ。

1. **肯定前件（三段論法の基本、modus ponens）:** 複合命題
   $$\bigl(P \land (P \Rightarrow Q)\bigr) \Rightarrow Q$$
   は[恒真命題](@def-01-02-tautology-contradiction)である。
2. **推移律（仮言三段論法）:** 複合命題
   $$\bigl((P \Rightarrow Q) \land (Q \Rightarrow R)\bigr) \Rightarrow (P \Rightarrow R)$$
   は[恒真命題](@def-01-02-tautology-contradiction)である。
3. **場合分けの原理:** 次の[論理的同値](@def-01-02-logical-equivalence)が成り立つ。
   $$\bigl((P_1 \lor P_2) \Rightarrow Q\bigr) \equiv \bigl((P_1 \Rightarrow Q) \land (P_2 \Rightarrow Q)\bigr)$$ {#eq-01-04-proof-by-cases}
   特に、[排中律](@thm-01-02-basic-laws) $P \lor \neg P \equiv \top$ と組み合わせると、
   $$\bigl((P \Rightarrow Q) \land (\neg P \Rightarrow Q)\bigr) \equiv Q$$
   が成り立つ。
4. **背理法の原理:** 次の[論理的同値](@def-01-02-logical-equivalence)が成り立つ。
   $$(\neg P \Rightarrow \bot) \equiv P$$ {#eq-01-04-reductio}
   $$\bigl((P \land \neg Q) \Rightarrow \bot\bigr) \equiv (P \Rightarrow Q)$$ {#eq-01-04-reductio-implication}
:::

::: {.proof}
**(1)** $(P, Q)$ の全4通りの[真理値](@def-01-01-proposition)の割当てを直接確認する。[連言の定義](@def-01-01-conjunction)および[含意の定義](@def-01-01-implication)により、前件 $P \land (P \Rightarrow Q)$ が真（$T$）となるのは $(P, Q) = (T, T)$ のみであり、このとき後件 $Q$ も $T$ であるため全体の[含意](@def-01-01-implication)は $T$ である。残りの3通り（$(T, F), (F, T), (F, F)$）では前件が偽（$F$）であるため、[含意の定義](@def-01-01-implication)により全体の[含意](@def-01-01-implication)はいずれも $T$ である。したがって、どの割当てに対してもこの複合命題は $T$ であり、[恒真命題の定義](@def-01-02-tautology-contradiction)により[恒真命題](@def-01-02-tautology-contradiction)である。

**(2)** $(P, Q, R)$ の全8通りの[真理値](@def-01-01-proposition)の割当てを確認する。[含意の定義](@def-01-01-implication)により、後件 $P \Rightarrow R$ が $F$ となるのは $(P, R) = (T, F)$ の2通り（$Q = T$ と $Q = F$）のみである。この2通りについて調べると、$Q = T$ のときは $Q \Rightarrow R$ が $F$、$Q = F$ のときは $P \Rightarrow Q$ が $F$ となるため、いずれの場合も[連言の定義](@def-01-01-conjunction)により前件 $(P \Rightarrow Q) \land (Q \Rightarrow R)$ は $F$ となり、全体の[含意](@def-01-01-implication)は $T$ である。また、残りの6通りでは後件 $P \Rightarrow R$ が $T$ であるため、全体の[含意](@def-01-01-implication)はやはり $T$ である。よってすべての割当てで[真理値](@def-01-01-proposition)は $T$ であり、[恒真命題](@def-01-02-tautology-contradiction)である。

**(3)** [含意の書き換え](@thm-01-02-implication-laws)、[ド・モルガンの法則](@thm-01-02-basic-laws)と[分配法則](@thm-01-02-basic-laws)、および[論理的同値の基本性質](@prp-01-02-equivalence-properties)を順に適用すると、
$$\begin{aligned}
(P_1 \lor P_2) \Rightarrow Q
&\equiv \neg(P_1 \lor P_2) \lor Q && \text{（含意の書き換え）} \\
&\equiv (\neg P_1 \land \neg P_2) \lor Q && \text{（ド・モルガンの法則）} \\
&\equiv (\neg P_1 \lor Q) \land (\neg P_2 \lor Q) && \text{（分配法則）} \\
&\equiv (P_1 \Rightarrow Q) \land (P_2 \Rightarrow Q) && \text{（含意の書き換え）}
\end{aligned}$$
となり、@eq-01-04-proof-by-cases が成り立つ。さらに $P_1$ に $P$、$P_2$ に $\neg P$ を代入すると、[排中律](@thm-01-02-basic-laws) $P \lor \neg P \equiv \top$、[含意の書き換え](@thm-01-02-implication-laws)、[否定の定義](@def-01-01-negation)および[恒真命題と矛盾の定義](@def-01-02-tautology-contradiction)（つねに $T$ である $\top$ の[否定](@def-01-01-negation) $\neg \top$ はつねに $F$ ゆえ $\neg \top \equiv \bot$）、さらに[交換法則](@thm-01-02-basic-laws)・[同一律](@thm-01-02-basic-laws)により
$$\begin{aligned}
(P \Rightarrow Q) \land (\neg P \Rightarrow Q)
&\equiv (P \lor \neg P) \Rightarrow Q \\
&\equiv \top \Rightarrow Q \\
&\equiv \neg \top \lor Q \equiv \bot \lor Q \equiv Q \lor \bot \equiv Q
\end{aligned}$$
を得る。

**(4)** [含意の書き換え](@thm-01-02-implication-laws)および[二重否定の法則](@thm-01-02-basic-laws)・[同一律](@thm-01-02-basic-laws)を用いると、
$$\neg P \Rightarrow \bot \equiv \neg(\neg P) \lor \bot \equiv P \lor \bot \equiv P$$
となり @eq-01-04-reductio が成り立つ。また、@eq-01-04-reductio の $P$ に $P \Rightarrow Q$ を代入し、[含意の否定](@thm-01-02-implication-laws) $\neg(P \Rightarrow Q) \equiv P \land \neg Q$ と[論理的同値の基本性質](@prp-01-02-equivalence-properties)を適用すれば、
$$(P \land \neg Q) \Rightarrow \bot \equiv \neg(P \Rightarrow Q) \Rightarrow \bot \equiv (P \Rightarrow Q)$$
となり @eq-01-04-reductio-implication が成り立つ。
:::

#### 直接証明の構造

数学の定理の多くは、全称量化された[含意](@def-01-01-implication)
$$\forall x \in X,\; \bigl(P(x) \Rightarrow Q(x)\bigr)$$
の形をとる。これを最も素直に示す方法が**直接証明**（direct proof）であり、次の手順をとる。

1. **任意の元の固定:** [変域](@def-01-03-predicate) $X$ から任意の元 $x$ を1つ固定する（$x$ に特別な性質を勝手に仮定してはならない）。
2. **仮定の導入:** $P(x)$ が真であると仮定する（[含意の定義](@def-01-01-implication)により、$P(x)$ が偽の場合は[含意](@def-01-01-implication) $P(x) \Rightarrow Q(x)$ は自動的に真となるため確認不要である）。
3. **演繹の連鎖:** 定義・仮定・既知の定理と、[肯定前件](@thm-01-04-inference-laws)・[推移律](@thm-01-04-inference-laws)を有限回適用して、$Q(x)$ が真であることを導く。
4. **結論:** $x \in X$ は任意であったから、$\forall x \in X,\; \bigl(P(x) \Rightarrow Q(x)\bigr)$ が真であると結論づける。

また、[含意](@def-01-01-implication)以外の基本形に対する直接的な証明構造もあわせて押さえておく。

* **[存在命題](@def-01-03-quantifiers) $\exists x \in X,\; P(x)$ の証明:** [変域](@def-01-03-predicate) $X$ に属する具体的な元 $a \in X$ を1つ構成（または提示）し、その $a$ に対して $P(a)$ が真であることを確かめる（[存在命題の定義](@def-01-03-quantifiers)）。
* **同値命題 $P \Leftrightarrow Q$ の証明:** [同値と双方向の含意の一致](@prp-01-01-biconditional-decomposition)により $(P \Leftrightarrow Q) \equiv (P \Rightarrow Q) \land (Q \Rightarrow P)$ であるから、**「$P \Rightarrow Q$」（十分性／順方向）**と**「$Q \Rightarrow P$」（必要性／逆方向）**の2つの[含意](@def-01-01-implication)をそれぞれ証明する。
* **[一意存在命題](@def-01-03-unique-existence) $\exists! x \in X,\; P(x)$ の証明:** [一意存在量化子の定義](@def-01-03-unique-existence)に従い、**存在**（$P(a)$ を満たす $a \in X$ が少なくとも1つあること）と**一意性**（$P(x_1)$ かつ $P(x_2)$ ならば $x_1 = x_2$ であること）の2段階に分けて証明する。

::: {#exm-01-04-direct-proof}
## 直接証明と同値証明の例
1. **[命題](@def-01-01-proposition)（直接証明）:** 任意の整数 $m, n \in \mathbb{Z}$ に対し、$m$ と $n$ がともに奇数ならば、積 $mn$ は奇数である。
   * **証明:** 任意の整数 $m, n \in \mathbb{Z}$ をとり、$m$ と $n$ はともに奇数であると仮定する。奇数の定義により、$m = 2k + 1$、$n = 2\ell + 1$ を満たす整数 $k, \ell \in \mathbb{Z}$ が存在する。このとき積 $mn$ を計算すると、
     $$mn = (2k + 1)(2\ell + 1) = 4k\ell + 2k + 2\ell + 1 = 2(2k\ell + k + \ell) + 1$$
     となる。$k, \ell \in \mathbb{Z}$ より $2k\ell + k + \ell \in \mathbb{Z}$ であるから、奇数の定義により $mn$ は奇数である。
2. **[命題](@def-01-01-proposition)（同値証明）:** 任意の整数 $n \in \mathbb{Z}$ に対し、$n$ が偶数であることと $n + 1$ が奇数であることは[同値](@def-01-01-biconditional)である。
   * **証明:** 任意の整数 $n \in \mathbb{Z}$ をとる。[同値と双方向の含意の一致](@prp-01-01-biconditional-decomposition)により、両方向の[含意](@def-01-01-implication)を示す。
     * （$\Rightarrow$）$n$ が偶数であると仮定すると、ある $k \in \mathbb{Z}$ が存在して $n = 2k$ と書ける。よって $n + 1 = 2k + 1$ となり、$n + 1$ は奇数である。
     * （$\Leftarrow$）$n + 1$ が奇数であると仮定すると、ある $k \in \mathbb{Z}$ が存在して $n + 1 = 2k + 1$ と書ける。両辺から $1$ を引くと $n = 2k$ となり、$n$ は偶数である。

     以上より両方向の[含意](@def-01-01-implication)が成り立つため、2つの条件は[同値](@def-01-01-biconditional)である。
:::

---

### 対偶証明法と背理法

仮定 $P$ から結論 $Q$ へ直接進みにくい場合には、1.2 節および[推論の基本法則](@thm-01-04-inference-laws)で確立した[論理的同値](@def-01-02-logical-equivalence)を用いて、証明すべき形を言い換える**間接証明**が有効である。

#### 対偶証明法

[対偶の同値性](@thm-01-02-contrapositive)によれば、任意の[命題](@def-01-01-proposition) $P, Q$ に対して
$$(P \Rightarrow Q) \equiv (\neg Q \Rightarrow \neg P)$$
が成り立つ。したがって、全称含意 $\forall x \in X,\; \bigl(P(x) \Rightarrow Q(x)\bigr)$ を示す代わりに、その**[対偶](@def-01-02-converse-inverse-contrapositive)**
$$\forall x \in X,\; \bigl(\neg Q(x) \Rightarrow \neg P(x)\bigr)$$
を直接証明してもよい。この手法を**対偶証明法**（proof by contrapositive）という。特に、「$n^2$ が偶数ならば $n$ は偶数である」のように、仮定よりも結論の[否定](@def-01-01-negation)のほうが具体的な式で扱いやすい場合に威力を発揮する。

::: {#exm-01-04-contrapositive}
## 対偶証明法の例
**[命題](@def-01-01-proposition):** 任意の整数 $n \in \mathbb{Z}$ に対し、$n^2$ が偶数ならば $n$ は偶数である。

**証明:** 任意の $n \in \mathbb{Z}$ に対し、[対偶の同値性](@thm-01-02-contrapositive)により元の[含意](@def-01-01-implication)の[対偶](@def-01-02-converse-inverse-contrapositive)「$n$ が偶数でない（すなわち奇数である）ならば、$n^2$ は偶数でない（すなわち奇数である）」を示す。

$n \in \mathbb{Z}$ が奇数であると仮定する。@exm-01-04-direct-proof の (1) において $m = n$ として適用すると（あるいは $n = 2k + 1$ とおいて直接計算すると $n^2 = 2(2k^2 + 2k) + 1$ となり）、$n^2$ は奇数である。よって[対偶](@def-01-02-converse-inverse-contrapositive)が真であるため、元の[命題](@def-01-01-proposition)も真である。
:::

#### 背理法

[背理法の原理](@thm-01-04-inference-laws)（@eq-01-04-reductio および @eq-01-04-reductio-implication）に基づく証明法を**背理法**（proof by contradiction、帰謬法）という。

* **[命題](@def-01-01-proposition) $P$ の[背理法](@thm-01-04-inference-laws)による証明:** $\neg P$ が真であると仮定し、論理的推論によって何らかの[矛盾](@def-01-02-tautology-contradiction) $\bot$（たとえば、ある[命題](@def-01-01-proposition) $C$ に対して $C \land \neg C$ が成り立つこと、あるいは既知の真な[命題](@def-01-01-proposition)に反する結論）を導く。@eq-01-04-reductio により $(\neg P \Rightarrow \bot) \equiv P$ であるから、$P$ は真であると結論づける。
* **[含意](@def-01-01-implication) $P \Rightarrow Q$ の[背理法](@thm-01-04-inference-laws)による証明:** [含意の否定](@thm-01-02-implication-laws) $\neg(P \Rightarrow Q) \equiv P \land \neg Q$ が真であると仮定し、すなわち **$P$ と $\neg Q$ をともに仮定して**[矛盾](@def-01-02-tautology-contradiction) $\bot$ を導く。@eq-01-04-reductio-implication により $P \Rightarrow Q$ は真であると結論づける。

[背理法](@thm-01-04-inference-laws)は、存在しないこと（「〜は有理数でない」「〜は存在しない」）や、[否定](@def-01-01-negation)を仮定することで初めて具体的な対象・等式が手に取れる主張の証明に極めて有効である。

::: {#exm-01-04-contradiction}
## 背理法の例
1. **[命題](@def-01-01-proposition):** $\sqrt{2}$ は無理数である（すなわち $\sqrt{2} \in \mathbb{Q}$ ではない）。
   * **証明:** [背理法](@thm-01-04-inference-laws)を用いる。$\sqrt{2}$ が有理数であると仮定する。$\sqrt{2} > 0$ であるから、$\sqrt{2}$ は正の有理数であり、既約分数表示により共通の素因数をもたない（特に両方同時には偶数でない）自然数 $p, q \in \mathbb{N}$ を用いて
     $$\sqrt{2} = \frac{p}{q}$$
     と表せる。両辺を2乗して分母を払うと、
     $$p^2 = 2q^2$$
     を得る。$q^2 \in \mathbb{Z}$ より $p^2$ は偶数であるから、@exm-01-04-contrapositive により $p$ は偶数である。したがって、ある整数 $k \in \mathbb{Z}$ が存在して $p = 2k$ と書ける。これを $p^2 = 2q^2$ に代入すると、
     $$4k^2 = 2q^2 \Rightarrow q^2 = 2k^2$$
     を得る。$k^2 \in \mathbb{Z}$ より $q^2$ も偶数であるから、再び @exm-01-04-contrapositive により $q$ も偶数である。すると $p$ と $q$ はともに偶数（共通の約数 $2$ をもつ）となり、$p, q$ の選び方（両方同時には偶数でないこと）に[矛盾](@def-01-02-tautology-contradiction)する。よって @eq-01-04-reductio により、$\sqrt{2}$ は無理数である。
2. **[命題](@def-01-01-proposition):** 任意の有理数 $x \in \mathbb{Q}$ と任意の無理数 $y \in \mathbb{R}$ に対し、$x + y$ は無理数である。
   * **証明:** 任意の $x \in \mathbb{Q}$ と任意の無理数 $y \in \mathbb{R}$ をとる。[背理法](@thm-01-04-inference-laws)により、$x + y$ が有理数であると仮定する（[含意](@def-01-01-implication)の前件と結論の[否定](@def-01-01-negation)を仮定している）。すると $r = x + y \in \mathbb{Q}$ とおけるから、
     $$y = r - x$$
     が成り立つ。有理数どうしの差は有理数であるから $r - x \in \mathbb{Q}$ であり、したがって $y$ は有理数となる。これは「$y$ は無理数である」という仮定に[矛盾](@def-01-02-tautology-contradiction)する。よって @eq-01-04-reductio-implication により、$x + y$ は無理数である。
:::

::: {.callout-note}
## 対偶証明法と背理法の使い分け
[含意](@def-01-01-implication) $P \Rightarrow Q$ を証明するとき、対偶証明法と[背理法](@thm-01-04-inference-laws)はよく似ているが、次のように異なる。

* **対偶証明法**では、$\neg Q$ のみを仮定して、明確な目標である $\neg P$ を導く。推論の行き先がはっきりしており、証明の見通しがよい。
* **[背理法](@thm-01-04-inference-laws)**では、$P$ と $\neg Q$ の**両方**を仮定として使える代わりに、どの[命題](@def-01-01-proposition)で[矛盾](@def-01-02-tautology-contradiction) $C \land \neg C$ が起きるかを自ら見つける必要がある。

一般に、対偶証明法で素直に示せる[命題](@def-01-01-proposition)は対偶証明法（あるいは直接証明）で書くほうが読みやすく、[矛盾](@def-01-02-tautology-contradiction)の発生源をわざわざ[背理法](@thm-01-04-inference-laws)で遠回りして書く必要はない。実際、$P$ と $\neg Q$ を仮定して $\neg P$ を導き「$P \land \neg P$ で[矛盾](@def-01-02-tautology-contradiction)」とする[背理法](@thm-01-04-inference-laws)は、実質的に対偶証明法と同じである。
:::

ここまでに導入した3つの証明戦略（直接証明・対偶証明法・[背理法](@thm-01-04-inference-laws)）の論理の流れを比較すると @fig-01-04-proof-strategies のようになる。

![含意 P ⇒ Q に対する3つの証明構造（直接証明・対偶証明法・背理法）の比較](../../assets/figures/fig-01-04-proof-strategies.svg){#fig-01-04-proof-strategies}

<!-- FIGURE_SPEC
id: fig-01-04-proof-strategies
output: assets/figures/fig-01-04-proof-strategies.svg
type: svg
size: 860x380
description: |
  左・中央・右の3カラムのフロー図で、含意「P ⇒ Q」を証明する3つの基本戦略の出発点（仮定）と到達点（目標）を視覚的に比較する。
  左カラム「直接証明」: 上部に青枠「仮定: P」→ 下向き矢印（演繹）→ 下部に緑枠「目標: Q」。下部に根拠「定義より直ちに P ⇒ Q」。
  中央カラム「対偶証明法」: 上部に青枠「仮定: ¬Q」→ 下向き矢印（演繹）→ 下部に緑枠「目標: ¬P」。下部に根拠「(¬Q ⇒ ¬P) ≡ (P ⇒ Q)」。
  右カラム「背理法」: 上部に青枠「仮定: P かつ ¬Q」→ 下向き矢印（演繹）→ 下部に赤/橙枠「目標: 矛盾 ⊥（C ∧ ¬C）」。下部に根拠「((P ∧ ¬Q) ⇒ ⊥) ≡ (P ⇒ Q)」。
labels:
  - "直接証明"
  - "対偶証明法"
  - "背理法"
  - "仮定: P"
  - "目標: Q"
  - "仮定: ¬Q"
  - "目標: ¬P"
  - "仮定: P ∧ ¬Q"
  - "目標: 矛盾 ⊥"
  - "(¬Q ⇒ ¬P) ≡ (P ⇒ Q)"
  - "((P ∧ ¬Q) ⇒ ⊥) ≡ (P ⇒ Q)"
style_notes: "白背景、クリーンな学術図表スタイル。3カラムを均等に配置し、仮定ボックスは淡い青、通常の目標ボックスは淡い緑、矛盾ボックスは淡い赤橙で区別する。数式記号（¬, ∧, ⇒, ≡, ⊥）と日本語ラベルが重ならない十分な余白を確保する。"
-->

---

### 場合分けによる証明

仮定 $P$ が複数の状況の[選言](@def-01-01-disjunction) $P_1 \lor P_2 \lor \dots \lor P_k$ に分解できるとき、あるいは対象 $x \in X$ の性質によって処理を分けたいときには、**[場合分け](@thm-01-04-inference-laws)**（proof by cases）を用いる。

論理的根拠は[場合分けの原理](@thm-01-04-inference-laws)（@eq-01-04-proof-by-cases）である。すなわち、2つの場合については
$$\bigl((P_1 \lor P_2) \Rightarrow Q\bigr) \equiv \bigl((P_1 \Rightarrow Q) \land (P_2 \Rightarrow Q)\bigr)$$
であり、これを繰り返し適用することで任意の有限個 $k$ の場合についても
$$\bigl((P_1 \lor P_2 \lor \dots \lor P_k) \Rightarrow Q\bigr) \equiv \bigl((P_1 \Rightarrow Q) \land (P_2 \Rightarrow Q) \land \dots \land (P_k \Rightarrow Q)\bigr)$$
が成り立つ。

[場合分け](@thm-01-04-inference-laws)による証明で最も重要なのは、**網羅性（exhaustiveness）の確認**である。すなわち、列挙した場合 $P_1, P_2, \dots, P_k$ の[選言](@def-01-01-disjunction) $P_1 \lor P_2 \lor \dots \lor P_k$ が仮定のもとで（あるいは常に）真であることを確認しなければならない。1つでも漏れがある場合、論理は成立しない。なお、場合どうしに重複があっても（たとえば $x \ge 0$ と $x \le 0$ のように $x = 0$ が両方に含まれても）論理的な誤りにはならないが、通常は互いに排反になるように分けると見通しがよい。

::: {#exm-01-04-proof-by-cases}
## 場合分けによる証明の例
1. **[命題](@def-01-01-proposition)（2通りの[場合分け](@thm-01-04-inference-laws)）:** 任意の整数 $n \in \mathbb{Z}$ に対し、$n^2 + n$ は偶数である。
   * **証明:** 任意の $n \in \mathbb{Z}$ は偶数であるか奇数であるかのいずれかである（[排中律](@thm-01-02-basic-laws)により網羅されている）。
     * **場合1（$n$ が偶数のとき）:** ある $k \in \mathbb{Z}$ が存在して $n = 2k$ と書ける。このとき
       $$n^2 + n = (2k)^2 + 2k = 4k^2 + 2k = 2(2k^2 + k)$$
       であり、$2k^2 + k \in \mathbb{Z}$ より $n^2 + n$ は偶数である。
     * **場合2（$n$ が奇数のとき）:** ある $k \in \mathbb{Z}$ が存在して $n = 2k + 1$ と書ける。このとき
       $$n^2 + n = (2k + 1)^2 + (2k + 1) = (4k^2 + 4k + 1) + (2k + 1) = 2(2k^2 + 3k + 1)$$
       であり、$2k^2 + 3k + 1 \in \mathbb{Z}$ より $n^2 + n$ は偶数である。

     以上より、いずれの場合も $n^2 + n$ は偶数であるから、@eq-01-04-proof-by-cases により[命題](@def-01-01-proposition)が成り立つ。
2. **[命題](@def-01-01-proposition)（3通りの[場合分け](@thm-01-04-inference-laws)）:** 任意の整数 $n \in \mathbb{Z}$ に対し、$n^2$ を $3$ で割った余りは $0$ または $1$ である（すなわち、ある整数 $m \in \mathbb{Z}$ が存在して $n^2 = 3m$ または $n^2 = 3m + 1$ と表せる）。
   * **証明:** 任意の整数 $n \in \mathbb{Z}$ は、$3$ で割った余りによって $n = 3k$、$n = 3k + 1$、$n = 3k + 2$（$k \in \mathbb{Z}$）の3通りのいずれかに分類される。
     * **場合1（$n = 3k$ のとき）:** $n^2 = 9k^2 = 3(3k^2)$ であり、$3k^2 \in \mathbb{Z}$ より余りは $0$ である。
     * **場合2（$n = 3k + 1$ のとき）:** $n^2 = 9k^2 + 6k + 1 = 3(3k^2 + 2k) + 1$ であり、$3k^2 + 2k \in \mathbb{Z}$ より余りは $1$ である。
     * **場合3（$n = 3k + 2$ のとき）:** $n^2 = 9k^2 + 12k + 4 = 3(3k^2 + 4k + 1) + 1$ であり、$3k^2 + 4k + 1 \in \mathbb{Z}$ より余りは $1$ である。

     以上、3通りすべての場合において $n^2$ を $3$ で割った余りは $0$ または $1$ である。
:::

---

### 数学的帰納法と累積帰納法

すべての自然数 $n \in \mathbb{N} = \{1, 2, 3, \dots\}$ に関する[全称命題](@def-01-03-quantifiers)
$$\forall n \in \mathbb{N},\; P(n)$$
を証明したいとき、自然数 $1, 2, 3, \dots$ を個別に確認し尽くすことはできない。しかし、自然数全体 $\mathbb{N}$ がもつ「$1$ から出発して $+1$ を繰り返すことであらゆる自然数に到達する」という構造を利用すれば、有限の手続きで無限個の[命題](@def-01-01-proposition) $P(1), P(2), P(3), \dots$ を一挙に証明できる。

本書ではペアノの公理による $\mathbb{N}$ の構成には立ち入らず、次の**数学的帰納法の原理**を自然数 $\mathbb{N}$ の基本原理として用いる。

::: {#prp-01-04-mathematical-induction}
## 数学的帰納法の原理
自然数 $\mathbb{N}$ 上の[述語](@def-01-03-predicate) $P(n)$ が次の2条件をともに満たすならば、$\forall n \in \mathbb{N},\; P(n)$ が成り立つ。

1. **基底段階（base case）:** $P(1)$ が真である。
2. **帰納段階（inductive step）:** $\forall k \in \mathbb{N},\; \bigl(P(k) \Rightarrow P(k + 1)\bigr)$ が真である。
:::

帰納段階において $P(k) \Rightarrow P(k + 1)$ を証明するときに立てる仮定「$P(k)$ が真である」を**帰納法の仮定**（inductive hypothesis）という。

また、対象となる主張が「ある固定された整数 $n_0 \in \mathbb{Z}$ 以上のすべての整数 $n$ に対して $P(n)$ が成り立つ」（たとえば $n \ge 0$ や $n \ge 2$）という形をとる場合は、新しい[述語](@def-01-03-predicate) $\widetilde{P}(m) \colon P(m + n_0 - 1)$（$m \in \mathbb{N}$）に[数学的帰納法の原理](@prp-01-04-mathematical-induction)を適用すればよい。これは実質的に、基底段階を **$P(n_0)$** に、帰納段階を **$\forall k \in \mathbb{Z},\; \bigl((k \ge n_0 \land P(k)) \Rightarrow P(k + 1)\bigr)$** に置き換えた形と完全に一致する。

::: {#exm-01-04-induction}
## 数学的帰納法の例
**[命題](@def-01-01-proposition):** すべての自然数 $n \in \mathbb{N}$ に対し、次の等式が成り立つ。
$$\sum_{j=1}^{n} j = \frac{n(n + 1)}{2}$$

**証明:** 自然数 $n$ に関する[述語](@def-01-03-predicate) $P(n)$ を「$\sum_{j=1}^{n} j = \frac{n(n + 1)}{2}$」とおき、[数学的帰納法の原理](@prp-01-04-mathematical-induction)を適用する。

* **基底段階（$n = 1$）:** 左辺は $\sum_{j=1}^{1} j = 1$、右辺は $\frac{1 \cdot (1 + 1)}{2} = 1$ であり両辺が一致するため、$P(1)$ は真である。
* **帰納段階:** 任意の $k \in \mathbb{N}$ を固定し、$P(k)$ すなわち
  $$\sum_{j=1}^{k} j = \frac{k(k + 1)}{2}$$
  が成り立つと仮定する（帰納法の仮定）。このとき $n = k + 1$ に対する左辺を計算すると、帰納法の仮定より
  $$\begin{aligned}
  \sum_{j=1}^{k+1} j
  &= \left(\sum_{j=1}^{k} j\right) + (k + 1) \\
  &= \frac{k(k + 1)}{2} + (k + 1) \\
  &= (k + 1)\left(\frac{k}{2} + 1\right) \\
  &= \frac{(k + 1)(k + 2)}{2} = \frac{(k + 1)\bigl((k + 1) + 1\bigr)}{2}
  \end{aligned}$$
  となり、$P(k + 1)$ が成り立つ。

以上より、基底段階と帰納段階がともに確認されたので、[数学的帰納法の原理](@prp-01-04-mathematical-induction)によりすべての $n \in \mathbb{N}$ に対して等式が成り立つ。
:::

#### 累積帰納法（完全帰納法）

実際の証明では、$P(k + 1)$ を導くのに直前の $P(k)$ だけでは不足し、$P(1), P(2), \dots, P(k)$ のうちのさらに前の値（たとえば2つ前や、約数に対応するより小さい自然数）を使いたい場面が頻繁に現れる。これを可能にするのが**累積帰納法**（strong induction、または**完全帰納法**、complete induction）である。重要なことに、累積帰納法は新たな公理ではなく、通常の[数学的帰納法の原理](@prp-01-04-mathematical-induction)から定理として厳密に導かれる。

::: {#thm-01-04-strong-induction}
## 累積帰納法（完全帰納法）
自然数 $\mathbb{N}$ 上の[述語](@def-01-03-predicate) $P(n)$ が次の2条件をともに満たすならば、$\forall n \in \mathbb{N},\; P(n)$ が成り立つ。

1. **基底段階:** $P(1)$ が真である。
2. **累積帰納段階:** 任意の $k \in \mathbb{N}$ に対し、
   $$\Bigl(\forall m \in \mathbb{N},\; \bigl(m \le k \Rightarrow P(m)\bigr)\Bigr) \Rightarrow P(k + 1)$$
   が真である。
:::

::: {.proof}
$\mathbb{N}$ 上の新しい[述語](@def-01-03-predicate) $Q(n)$ を
$$Q(n) \colon \forall m \in \mathbb{N},\; \bigl(m \le n \Rightarrow P(m)\bigr)$$
と定める（直感的には $Q(n)$ は「$P(1) \land P(2) \land \dots \land P(n)$ がすべて真である」ことを意味する）。この $Q(n)$ に対して通常の[数学的帰納法の原理](@prp-01-04-mathematical-induction)を適用する。

* **基底段階（$Q(1)$）:** 任意の $m \in \mathbb{N}$ に対して $m \le 1$ ならば、$\mathbb{N} = \{1, 2, 3, \dots\}$ より $m = 1$ である。仮定の (1) より $P(1)$ は真であるから、$\forall m \in \mathbb{N},\; \bigl(m \le 1 \Rightarrow P(m)\bigr)$ すなわち $Q(1)$ が真である。
* **帰納段階（$Q(k) \Rightarrow Q(k + 1)$）:** 任意の $k \in \mathbb{N}$ を固定し、$Q(k)$ すなわち $\forall m \in \mathbb{N},\; \bigl(m \le k \Rightarrow P(m)\bigr)$ が真であると仮定する。すると仮定の (2)（累積帰納段階）と[肯定前件](@thm-01-04-inference-laws)により、$P(k + 1)$ が真である。

  ここで任意の $m \in \mathbb{N}$ をとり、$m \le k + 1$ と仮定する。$m$ は整数であるから、$m \le k$ であるか、または $m = k + 1$ であるかのいずれかである（[場合分け](@thm-01-04-inference-laws)）。
  * $m \le k$ のとき、仮定 $Q(k)$ より $P(m)$ が真である。
  * $m = k + 1$ のとき、上で導いた $P(k + 1)$ より $P(m)$ が真である。

  したがって @eq-01-04-proof-by-cases によりいずれの場合も $P(m)$ が真となり、$\forall m \in \mathbb{N},\; \bigl(m \le k + 1 \Rightarrow P(m)\bigr)$ すなわち $Q(k + 1)$ が真である。

以上より、[数学的帰納法の原理](@prp-01-04-mathematical-induction)によって $\forall n \in \mathbb{N},\; Q(n)$ が成り立つ。最後に任意の $n \in \mathbb{N}$ をとると、$Q(n)$ が真でありかつ $n \le n$ が成り立つから、$P(n)$ が真である。よって $\forall n \in \mathbb{N},\; P(n)$ が成り立つ。
:::

通常の[数学的帰納法](@prp-01-04-mathematical-induction)と[累積帰納法](@thm-01-04-strong-induction)における仮定の参照構造の違いを @fig-01-04-induction-comparison に示す。なお、[累積帰納法](@thm-01-04-strong-induction)でも同様に開始値 $n_0 \in \mathbb{Z}$ をずらすことができ、たとえば $n \ge 2$ に対しては基底段階 $P(2)$ と累積帰納段階「$2 \le m \le k$ なるすべての $m$ で $P(m)$ が真ならば $P(k + 1)$ が真」を示せばよい。

![通常の数学的帰納法と累積帰納法における依存構造の比較](../../assets/figures/fig-01-04-induction-comparison.svg){#fig-01-04-induction-comparison}

<!-- FIGURE_SPEC
id: fig-01-04-induction-comparison
output: assets/figures/fig-01-04-induction-comparison.svg
type: svg
size: 860x360
description: |
  上下2段の比較図で、通常の数学的帰納法と累積帰納法の推論の連鎖の違いを視覚化する。
  上段「通常の数学的帰納法」: 横一列に並んだノード P(1), P(2), ..., P(k), P(k+1) を描き、P(1) に「基底段階」のラベル、P(1) -> P(2) -> ... -> P(k) -> P(k+1) と直前の1つだけから次へ伸びる矢印を描く。P(k) -> P(k+1) の矢印を強調し「帰納段階: P(k) ⇒ P(k+1)」と注記する。
  下段「累積帰納法（完全帰納法）」: 同じく横一列に並んだノード P(1), P(2), ..., P(k), P(k+1) を描き、P(1) から P(k) までを破線枠「累積仮定: P(1) ∧ P(2) ∧ … ∧ P(k)」で囲み、その枠（および個々のノード群）から P(k+1) へまとめて矢印が伸びる様子を描く。「累積帰納段階: (∀m ∈ ℕ, m ≤ k ⇒ P(m)) ⇒ P(k+1)」と注記する。
labels:
  - "通常の数学的帰納法"
  - "累積帰納法（完全帰納法）"
  - "P(1)"
  - "P(2)"
  - "P(k)"
  - "P(k+1)"
  - "基底段階"
  - "帰納段階: P(k) ⇒ P(k+1)"
  - "累積仮定: P(1) ∧ P(2) ∧ … ∧ P(k)"
  - "累積帰納段階: (∀m ∈ ℕ, m ≤ k ⇒ P(m)) ⇒ P(k+1)"
style_notes: "白背景、クリーンな学術図表スタイル。基底ノード P(1) は淡い緑、帰納仮定のノードは淡い青、導かれるノード P(k+1) は淡い橙で強調する。矢印とラベルが重ならない十分な余白を確保する。"
-->

::: {#exm-01-04-strong-induction}
## 累積帰納法の例（素数の積への分解の存在）
**[命題](@def-01-01-proposition):** $2$ 以上の任意の自然数 $n$ は、素数であるか、または有限個の素数の積として表せる。

**証明:** $2$ 以上の自然数 $n$ に関する[述語](@def-01-03-predicate) $P(n)$ を「$n$ は素数であるか、または有限個の素数の積として表せる」とおき、開始値を $n_0 = 2$ とした[累積帰納法](@thm-01-04-strong-induction)を適用する。

* **基底段階（$n = 2$）:** $2$ は素数であるため、$P(2)$ は真である。
* **累積帰納段階:** $k \ge 2$ なる任意の自然数 $k$ を固定し、$2 \le m \le k$ を満たすすべての自然数 $m$ に対して $P(m)$ が真であると仮定する。$k \ge 2$ より $k + 1 \ge 3$ であるから、$k + 1$ は素数であるか合成数であるかのいずれかである（[場合分け](@thm-01-04-inference-laws)）。
  * **場合1（$k + 1$ が素数のとき）:** [述語](@def-01-03-predicate) $P(k + 1)$ の定義より、$P(k + 1)$ は直ちに真である。
  * **場合2（$k + 1$ が合成数のとき）:** 合成数の定義より、$k + 1 = ab$ かつ $2 \le a \le k$、$2 \le b \le k$ を満たす自然数 $a, b \in \mathbb{N}$ が存在する。$a, b$ はともに $2$ 以上 $k$ 以下であるから、累積帰納法の仮定により $P(a)$ と $P(b)$ はともに真である。すなわち、$a$ と $b$ はそれぞれ素数であるか有限個の素数の積として表せる。したがって、それらの積 $k + 1 = ab$ も有限個の素数の積として表せるため、$P(k + 1)$ は真である。

  いずれの場合も $P(k + 1)$ が成り立つ。

以上より、[累積帰納法](@thm-01-04-strong-induction)によって $2$ 以上のすべての自然数 $n$ に対して[命題](@def-01-01-proposition)が成り立つ。（この証明では $k + 1 = ab$ の約数 $a, b$ が $k$ に等しいとは限らず、$2$ 以上 $k$ 以下のどこに現れるかわからないため、通常の帰納法ではなく[累積帰納法](@thm-01-04-strong-induction)が自然に機能する。）
:::

[数学的帰納法](@prp-01-04-mathematical-induction)を用いる際は、基底段階と帰納段階の**両方**を隙間なく検証しなければならない。片方でも不備があると、偽の[命題](@def-01-01-proposition)を「証明」したように見えてしまう。

::: {#exm-01-04-induction-pitfall}
## 数学的帰納法におけるよくある誤り
1. **基底段階の確認漏れ:** [述語](@def-01-03-predicate) $P(n)$ を「$n = n + 1$」とする。帰納段階では「$k = k + 1$ を仮定すると両辺に $1$ を加えて $k + 1 = (k + 1) + 1$ が成り立つ」ため、$P(k) \Rightarrow P(k + 1)$ は任意の $k \in \mathbb{N}$ で真である。しかし基底段階 $P(1)$：「$1 = 2$」が偽であるため、$\forall n \in \mathbb{N},\; P(n)$ は成り立たない。
2. **帰納段階の適用範囲の穴:** [述語](@def-01-03-predicate) $P(n)$ を「$2^n > n^2$」とする。基底段階 $n = 1$ では $2^1 = 2 > 1 = 1^2$ で真である。また、$k \ge 3$ の範囲では $2k^2 - (k + 1)^2 = k^2 - 2k - 1 = (k - 1)^2 - 2 \ge 2 > 0$ より $2k^2 > (k + 1)^2$ となるため、$2^k > k^2$ から $2^{k+1} = 2 \cdot 2^k > 2k^2 > (k + 1)^2$ が導かれ、$P(k) \Rightarrow P(k + 1)$ が成り立つ。しかし $k = 1$ のとき、$P(1)$ は真であるにもかかわらず $P(2)$（$2^2 > 2^2$）は偽であるため、$k = 1$ から $k = 2$ へのステップで帰納段階 $P(k) \Rightarrow P(k + 1)$ が破綻している（実際 $n = 2, 3, 4$ は反例であり、この不等式は $n = 1$ および $n \ge 5$ でしか成り立たない）。帰納段階は「基底 $n_0$ 以上の**すべての** $k$」に対して隙間なく成立しなければならない。
:::

::: {.callout-note}
## 数学的帰納法と整列原理・継承的集合（後続章への見通し）
本節では[数学的帰納法の原理](@prp-01-04-mathematical-induction)を自然数 $\mathbb{N}$ の基本原理として受け入れたが、より進んだ集合論や順序論の立場からは、次の2つの重要な視点と深く結びついている。

* **整列原理との関係:** 「$\mathbb{N}$ の空でない部分集合は必ず最小元をもつ」という性質（自然数の整列原理）は、[数学的帰納法の原理](@prp-01-04-mathematical-induction)と[同値](@def-01-01-biconditional)であることが知られている。順序関係と整列集合の厳密な定義は第4章（4.4 節）で扱う。
* **継承的集合による特徴づけ:** 集合論の枠組みでは、「$1$ を含み、任意の元 $x$ に対して $x + 1$ も含む」ような集合（**継承的集合**または**帰納的集合**と呼ばれる）すべての共通部分として $\mathbb{N}$ を特徴づけることで、[数学的帰納法の原理](@prp-01-04-mathematical-induction)を定理として導くこともできる。一般の集合族の共通部分は第2章（2.4 節）で定義する。
:::

---

### 演習問題

1. 任意の整数 $n \in \mathbb{Z}$ に対し、「$n$ が奇数であること」と「$n^2$ が奇数であること」が[同値](@def-01-01-biconditional)であることを証明せよ（[同値と双方向の含意の一致](@prp-01-01-biconditional-decomposition)に従い両方向を示せ。必要なら対偶証明法を用いてよい）。

2. 対偶証明法を用いて、次の[命題](@def-01-01-proposition)を証明せよ。
   > 任意の整数 $n \in \mathbb{Z}$ に対し、$n^2$ が $3$ の倍数ならば、$n$ は $3$ の倍数である。

   （ヒント: @exm-01-04-proof-by-cases の (2) と同様に、$3$ で割った余りによる[場合分け](@thm-01-04-inference-laws)を[対偶](@def-01-02-converse-inverse-contrapositive)の証明に組み込むとよい。）

3. [背理法](@thm-01-04-inference-laws)を用いて、次の2つの[命題](@def-01-01-proposition)をそれぞれ証明せよ。
   1. $\sqrt{3}$ は無理数である（問2の結果を用いてよい）。
   2. 任意の $0$ でない有理数 $x \in \mathbb{Q}$（$x \neq 0$）と任意の無理数 $y \in \mathbb{R}$ に対し、積 $xy$ は無理数である。また、仮定「$x \neq 0$」を除くと[命題](@def-01-01-proposition)が偽となることを反例で示せ。

4. [場合分け](@thm-01-04-inference-laws)を用いて、任意の実数 $x, y \in \mathbb{R}$ に対して三角不等式
   $$|x + y| \le |x| + |y|$$
   が成り立つことを証明せよ。（絶対値の定義「$a \ge 0$ のとき $|a| = a$、$a < 0$ のとき $|a| = -a$」から、$-|a| \le a \le |a|$ を用いて示してもよいし、$x + y$ の符号で直接[場合分け](@thm-01-04-inference-laws)してもよい。）

5. [数学的帰納法](@prp-01-04-mathematical-induction)を用いて、すべての自然数 $n \in \mathbb{N}$ に対し次の2つの主張が成り立つことをそれぞれ証明せよ。
   1. $\displaystyle \sum_{j=1}^{n} (2j - 1) = n^2$
   2. $3^n \ge 2n + 1$

6. 実数の列 $a_1, a_2, a_3, \dots$ が $a_1 = 1$、$a_2 = 3$、および任意の $n \in \mathbb{N}$ に対する漸化式
   $$a_{n+2} = 2a_{n+1} - a_n$$
   によって定められているとする。[累積帰納法](@thm-01-04-strong-induction)を用いて、すべての自然数 $n \in \mathbb{N}$ に対し
   $$a_n = 2n - 1$$
   が成り立つことを証明せよ。（帰納段階で $k = 1$ の場合と $k \ge 2$ の場合を丁寧に区別すること。）

::: {.callout-tip collapse="true"}
## ヒント・解答方針

**問1**

* （$\Rightarrow$）$n$ が奇数ならば $n = 2k + 1$（$k \in \mathbb{Z}$）と書けるから、$n^2 = 4k^2 + 4k + 1 = 2(2k^2 + 2k) + 1$ より $n^2$ は奇数である。
* （$\Leftarrow$）[対偶](@def-01-02-converse-inverse-contrapositive)「$n$ が偶数ならば $n^2$ は偶数である」を示す。$n = 2k$（$k \in \mathbb{Z}$）とおくと $n^2 = 4k^2 = 2(2k^2)$ となり $n^2$ は偶数である。よって[対偶](@def-01-02-converse-inverse-contrapositive)が真であり、元の逆方向も成り立つ。

**問2**

* [対偶](@def-01-02-converse-inverse-contrapositive)は「$n$ が $3$ の倍数でないならば、$n^2$ は $3$ の倍数でない」である。$n$ が $3$ の倍数でないとき、ある整数 $k \in \mathbb{Z}$ により $n = 3k + 1$ または $n = 3k + 2$ と表せる。
* $n = 3k + 1$ のとき $n^2 = 3(3k^2 + 2k) + 1$、$n = 3k + 2$ のとき $n^2 = 3(3k^2 + 4k + 1) + 1$ となり、いずれの場合も $n^2$ は $3$ で割って $1$ 余るため $3$ の倍数ではない。よって[対偶](@def-01-02-converse-inverse-contrapositive)が真であり、元の[命題](@def-01-01-proposition)も真である。

**問3**

* (1) $\sqrt{3} = p/q$（$p, q \in \mathbb{N}$ は共通の素因数をもたない）と仮定すると $p^2 = 3q^2$。問2より $p = 3k$（$k \in \mathbb{Z}$）と書け、代入して $9k^2 = 3q^2 \Rightarrow q^2 = 3k^2$。再び問2より $q$ も $3$ の倍数となり、$p, q$ が共通の素因数をもたないことに[矛盾](@def-01-02-tautology-contradiction)する。
* (2) $xy = r \in \mathbb{Q}$ と仮定する。$x \neq 0$ より両辺を $x$ で割ることができ、$y = r/x \in \mathbb{Q}$ となる（$0$ でない有理数による商は有理数）。これは $y$ が無理数であることに[矛盾](@def-01-02-tautology-contradiction)する。仮定 $x \neq 0$ を除いた反例としては $x = 0 \in \mathbb{Q}$、$y = \sqrt{2}$ をとれば $xy = 0 \in \mathbb{Q}$ となる。

**問4**

* まず任意の実数 $a \in \mathbb{R}$ に対し $-|a| \le a \le |a|$ を[場合分け](@thm-01-04-inference-laws)（$a \ge 0$ と $a < 0$）で示す。$x, y$ について辺々加えると $-(|x| + |y|) \le x + y \le |x| + |y|$ を得る。
* 次に $x + y \ge 0$ のとき $|x + y| = x + y \le |x| + |y|$、$x + y < 0$ のとき $|x + y| = -(x + y) \le |x| + |y|$ となり、いずれの場合も $|x + y| \le |x| + |y|$ が成り立つ。

**問5**

* (1) 基底 $n = 1$：$2 \cdot 1 - 1 = 1 = 1^2$。帰納段階：$\sum_{j=1}^{k+1} (2j - 1) = k^2 + (2(k + 1) - 1) = k^2 + 2k + 1 = (k + 1)^2$。
* (2) 基底 $n = 1$：$3^1 = 3 \ge 2 \cdot 1 + 1 = 3$。帰納段階：$3^k \ge 2k + 1$ を仮定すると、$3^{k+1} = 3 \cdot 3^k \ge 3(2k + 1) = 6k + 3 = (2k + 3) + 4k > 2(k + 1) + 1$（$k \ge 1$ より $4k > 0$）。

**問6**

* [述語](@def-01-03-predicate) $P(n)$ を「$a_n = 2n - 1$」とする。
* **基底段階（$n = 1$）:** $a_1 = 1 = 2 \cdot 1 - 1$ より $P(1)$ は真。
* **累積帰納段階:** $k \in \mathbb{N}$ を固定し、$1 \le m \le k$ なるすべての $m$ で $a_m = 2m - 1$ と仮定する。
  * $k = 1$ のとき：$k + 1 = 2$ であり、条件より $a_2 = 3 = 2 \cdot 2 - 1$ なので $P(2)$ は真。
  * $k \ge 2$ のとき：$1 \le k - 1 < k$ より、累積帰納法の仮定を $m = k$ と $m = k - 1$ の両方に適用できる。漸化式（$n = k - 1$）より
    $$a_{k+1} = 2a_k - a_{k-1} = 2(2k - 1) - \bigl(2(k - 1) - 1\bigr) = (4k - 2) - (2k - 3) = 2k + 1 = 2(k + 1) - 1$$
    となり $P(k + 1)$ が真である。
* よって[累積帰納法](@thm-01-04-strong-induction)により、すべての $n \in \mathbb{N}$ で $a_n = 2n - 1$ が成り立つ。
:::
