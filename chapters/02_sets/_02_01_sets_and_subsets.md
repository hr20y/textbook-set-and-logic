## 集合の定義と包含関係

### 導入

第1章では、命題論理の結合子と基本法則、述語論理の量化子と[否定](@def-01-01-negation)法則、および数学的証明の基本技法を学んだ。これにより、任意の数学的主張を論理記号で厳密に記述し、その真偽を証明するための枠組みが整った。

本章からは、現代数学のあらゆる分野（線形代数・解析学・代数学・位相空間論など）で共通言語として用いられる**集合**（set）の基礎理論を展開する。第1章の 1.3 節では、量化子の変域 $X$ と帰属記号 $x \in X$ を直感的に先取りして用いたが、本節では**集合・元・帰属関係**、**外延的・内包的記法**、**外延性の原理**、**部分集合と真部分集合**、そして**空集合**を厳密に導入する。あわせて、1.3 節の補足枠で予告した「空集合上の量化子（空虚な真）」と「[述語](@def-01-03-predicate)と包含関係 $\subseteq$ の対応」を回収し、最後に集合を元とする集合における $\in$ と $\subseteq$ の区別を整理する。

---

### 集合と元、および集合の記法

数学では、特定の条件を満たす数や図形などの対象をひとまとまりとして扱うことが極めて多い。この「ものの集まり」を厳密な議論の出発点として次のように位置づける。

::: {#def-02-01-set-and-membership}
## 集合・元・帰属関係
範囲が明確に定まった対象の集まりを**集合**（set）といい、集合を構成する個々の対象をその集合の**元**（element、または**要素**）という。

対象 $x$ が集合 $A$ の元であるとき、「$x$ は $A$ に**属する**（belong to）」といい、
$$x \in A$$
と書く（$A \ni x$ と書くこともある）。また、$x$ が $A$ の元でないこと、すなわち $\neg(x \in A)$ を
$$x \notin A$$
と書く。
:::

本書は素朴集合論の立場をとるため、「[集合](@def-02-01-set-and-membership)」および「属する（$\in$）」自体はそれ以上単純な概念へ還元しない基本概念（無定義概念）として出発する。重要なのは、与えられた[集合](@def-02-01-set-and-membership) $A$ と任意の対象 $x$ に対し、「$x \in A$ である」か「$x \notin A$ である」かのいずれか一方が客観的に定まること（すなわち[命題](@def-01-01-proposition) $x \in A$ の[真理値](@def-01-01-proposition)が定まること）である。慣習として[集合](@def-02-01-set-and-membership)を大文字 $A, B, X, U$、元を小文字 $a, b, x, y$ で表すことが多いが、後述のように[集合](@def-02-01-set-and-membership)自身が別の[集合](@def-02-01-set-and-membership)の元になる場合もある。

[集合](@def-02-01-set-and-membership)を具体的に記述するには、主に次の2つの方法を用いる。

1. **外延的記法（extensional notation）:** [集合](@def-02-01-set-and-membership)に属する元を波括弧 $\{\,\}$ の中にカンマ区切りで列挙する記法である。たとえば、$1, 2, 3$ の3つのみを元とする[集合](@def-02-01-set-and-membership)を $\{1, 2, 3\}$ と書く。元が無限個ある場合でも、規則が明確なときは $\{2, 4, 6, \dots\}$ や $\mathbb{N} = \{1, 2, 3, \dots\}$ のように省略記号を用いて書くことがある。特に、元をただ一つだけもつ[集合](@def-02-01-set-and-membership) $\{a\}$ を**単元集合**（singleton、または一点集合）という。
2. **内包的記法（intensional notation / set-builder notation）:** すでに定まった[集合](@def-02-01-set-and-membership) $U$ と $U$ 上の[1変数述語](@def-01-03-predicate) $P(x)$を用いて、$P(x)$ を真にする $U$ の元全体からなる[集合](@def-02-01-set-and-membership)を
   $$\{x \in U \mid P(x)\}$$
   と表す（縦棒 $\mid$ は「〜を満たす」と読む）。この記法の意味は、任意の対象 $a$ に対して
   $$a \in \{x \in U \mid P(x)\} \;\Leftrightarrow\; \bigl(a \in U \land P(a)\bigr)$$ {#eq-02-01-set-builder}
   が成り立つことである。なお、[集合](@def-02-01-set-and-membership)の元を式で表す慣用表現として、たとえば $\{2k \mid k \in \mathbb{Z}\}$ のように書くことがあるが、これは「ある $k \in \mathbb{Z}$ が存在して $n = 2k$ と表せる整数 $n$ 全体」、すなわち $\{n \in \mathbb{Z} \mid \exists k \in \mathbb{Z},\; n = 2k\}$ の略記である。

::: {#exm-02-01-set-notations}
## 外延的記法と内包的記法の具体例
1. $6$ の正の約数全体の[集合](@def-02-01-set-and-membership) $A$ は、外延的記法では $A = \{1, 2, 3, 6\}$、内包的記法では $A = \{n \in \mathbb{N} \mid n \text{ は } 6 \text{ を割り切る}\}$ と表せる。このとき $3 \in A$ であり、$4 \notin A$ である。
2. 偶数全体の[集合](@def-02-01-set-and-membership) $E$ は、内包的記法で $E = \{n \in \mathbb{Z} \mid \exists k \in \mathbb{Z},\; n = 2k\}$（略記して $\{2k \mid k \in \mathbb{Z}\}$）と表せる。外延的記法では $E = \{\dots, -4, -2, 0, 2, 4, \dots\}$ である。
3. 同じ[述語](@def-01-03-predicate) $P(x)$：「$x^2 - 4 = 0$」であっても、元の切り出し元となる[集合](@def-02-01-set-and-membership) $U$ によって定まる[集合](@def-02-01-set-and-membership)は異なる。実際、
   $$\{x \in \mathbb{R} \mid x^2 - 4 = 0\} = \{-2, 2\}, \qquad \{x \in \mathbb{N} \mid x^2 - 4 = 0\} = \{2\}$$
   である（$\mathbb{N} = \{1, 2, 3, \dots\}$ より $-2 \notin \mathbb{N}$）。
:::

---

### 集合の相等と外延性の原理

2つの[集合](@def-02-01-set-and-membership)が「同じ[集合](@def-02-01-set-and-membership)である」とは、記法や元の並べ方が一致することではなく、**属する元が完全に一致すること**を意味する。この基本原則を明確に定める。

::: {#def-02-01-set-equality}
## 集合の相等（外延性の原理）
2つの[集合](@def-02-01-set-and-membership) $A, B$ がまったく同じ元をもつとき、すなわち任意の対象 $x$ に対して
$$\forall x,\; (x \in A \Leftrightarrow x \in B)$$ {#eq-02-01-extensionality}
が成り立つとき、$A$ と $B$ は**等しい**（equal）といい、$A = B$ と書く。$A = B$ が成り立たないこと（$\neg(A = B)$）を $A \neq B$ と書く。
:::

[集合](@def-02-01-set-and-membership)は「どのような条件で記述したか」ではなく「どの元が属するか」のみによって一意に定まる。この原則を**[外延性の原理](@def-02-01-set-equality)**（principle of extensionality、公理的集合論では外延性の公理）という。

なお、$A \neq B$ の条件を論理記号で書き換えておくと、2つの[集合](@def-02-01-set-and-membership)が異なることを示す際に役立つ。[外延性の原理](@def-02-01-set-equality)に[量化子の否定法則](@thm-01-03-quantifier-negation)、[同値と双方向の含意の一致](@prp-01-01-biconditional-decomposition)、[ド・モルガンの法則](@thm-01-02-basic-laws)、および[含意の否定](@thm-01-02-implication-laws)を順に適用すれば、
$$\begin{aligned}
A \neq B
&\Leftrightarrow \neg\bigl(\forall x,\; (x \in A \Leftrightarrow x \in B)\bigr) \\
&\Leftrightarrow \exists x,\; \neg\bigl((x \in A \Rightarrow x \in B) \land (x \in B \Rightarrow x \in A)\bigr) \\
&\Leftrightarrow \exists x,\; \bigl((x \in A \land x \notin B) \lor (x \in B \land x \notin A)\bigr)
\end{aligned}$$
を得る。すなわち、$A \neq B$ を示すには「一方に属するが他方には属さない元 $x$」を少なくとも1つ挙げればよい。

::: {#exm-02-01-set-equality}
## 集合の相等と相違の例
1. **順序と重複の無関係性:** $\{1, 2, 3\} = \{3, 1, 2\} = \{1, 1, 2, 3, 2\}$ である。どの表記についても、属する元は $1, 2, 3$ の3つのみであるため、任意の対象 $x$ に対して帰属の真偽が一致し、@eq-02-01-extensionality よりすべて等しい[集合](@def-02-01-set-and-membership)である。
2. **異なる条件が定める同一[集合](@def-02-01-set-and-membership):** $A = \{x \in \mathbb{R} \mid x^2 = 1\}$ と $B = \{x \in \mathbb{R} \mid |x| = 1\}$ について考える。任意の対象 $x$ に対し、$x \notin \mathbb{R}$ ならば $x \notin A$ かつ $x \notin B$ であり、$x \in \mathbb{R}$ ならば $x^2 = 1 \Leftrightarrow |x| = 1$ が成り立つため $x \in A \Leftrightarrow x \in B$ である。よって $A = B$（ともに $\{-1, 1\}$）である。
3. **異なる[集合](@def-02-01-set-and-membership)の例:** $C = \{x \in \mathbb{Z} \mid x^2 = 2\}$ と $D = \{x \in \mathbb{R} \mid x^2 = 2\}$ について、$\sqrt{2} \in D$ であるが $\sqrt{2} \notin \mathbb{Z}$ ゆえ $\sqrt{2} \notin C$ である。したがって $C \neq D$ である。
:::

::: {.callout-note}
## コラム：ラッセルのパラドックスと内包的記法の制限
内包的記法で切り出し元の[集合](@def-02-01-set-and-membership) $U$ を指定せず、「任意の[述語](@def-01-03-predicate) $P(x)$ に対して、$P(x)$ を満たす対象 $x$ 全体からなる[集合](@def-02-01-set-and-membership) $\{x \mid P(x)\}$ が常に存在する」（無制限な内包公理）と素朴に仮定すると、深刻な[矛盾](@def-01-02-tautology-contradiction)が生じる。これを指摘したのがイギリスの哲学者・数学者バートランド・ラッセル（Bertrand Russell, 1901年）による**ラッセルのパラドックス**（Russell's paradox）である。

[述語](@def-01-03-predicate) $P(x)$ を「$x$ は自分自身を元として含まない（$x \notin x$）」とし、無制限な内包により
$$R = \{x \mid x \notin x\}$$
が[集合](@def-02-01-set-and-membership)として存在すると仮定する。すると任意の[集合](@def-02-01-set-and-membership) $x$ に対して
$$x \in R \;\Leftrightarrow\; x \notin x$$
が成り立つ。ここで $R$ 自身が[集合](@def-02-01-set-and-membership)であるから、$x = R$ を代入できる。すると
$$R \in R \;\Leftrightarrow\; R \notin R$$
を得る。しかし、[命題](@def-01-01-proposition) $Q$ に対して $Q \Leftrightarrow \neg Q$ は $Q$ が真でも偽でもつねに偽（[矛盾](@def-01-02-tautology-contradiction) $\bot$）である（[否定の定義](@def-01-01-negation)・[同値の定義](@def-01-01-biconditional)）。したがって、$R$ が[集合](@def-02-01-set-and-membership)として存在するという仮定は[矛盾](@def-01-02-tautology-contradiction)を導く。

現代の公理的集合論（ZFC 公理系）では、無制限な $\{x \mid P(x)\}$ の構成を禁止し、**すでに存在する[集合](@def-02-01-set-and-membership) $U$ から**[述語](@def-01-03-predicate) $P(x)$ によって部分集合 $\{x \in U \mid P(x)\}$ を切り出すことのみを許す**分出公理図式**（axiom schema of separation）を採用することで、このパラドックスを回避している。本書では ZFC 公理系の厳密な展開には立ち入らないが、この背景を踏まえ、内包的記法では既存の[集合](@def-02-01-set-and-membership) $U$ を明示する $\{x \in U \mid P(x)\}$ の形を基本とする（なお、分出の立場から「すべての[集合](@def-02-01-set-and-membership)を元として含む[集合](@def-02-01-set-and-membership)」が存在しないことも、本節の演習問題 6 で証明できる）。
:::

---

### 部分集合と真部分集合

次に、[集合](@def-02-01-set-and-membership)どうしの「大小・含み含まれ」を表す包含関係を定義する。

::: {#def-02-01-subset}
## 部分集合と真部分集合
2つの[集合](@def-02-01-set-and-membership) $A, B$ に対し、任意の対象 $x$ について
$$\forall x,\; (x \in A \Rightarrow x \in B)$$ {#eq-02-01-subset}
が成り立つとき、$A$ は $B$ の**部分集合**（subset）である（または $A$ は $B$ に**含まれる**、$B$ は $A$ を**含む**）といい、
$$A \subseteq B$$
と書く（$B \supseteq A$ と書くこともある）。

また、$A \subseteq B$ が成り立たないこと（$\neg(A \subseteq B)$）を $A \nsubseteq B$ と書く。[量化子の否定法則](@thm-01-03-quantifier-negation)および[含意の否定](@thm-01-02-implication-laws)により、これは
$$A \nsubseteq B \;\Leftrightarrow\; \exists x,\; (x \in A \land x \notin B)$$ {#eq-02-01-not-subset}
と[同値](@def-01-01-biconditional)である。

さらに、$A \subseteq B$ かつ $A \neq B$ が成り立つとき、$A$ は $B$ の**真部分集合**（proper subset）であるといい、
$$A \subsetneq B$$
と書く（$B \supsetneq A$ と書くこともある）。
:::

なお、$A \subseteq B$ が成り立っているもとでは $A \neq B$ は「$B \nsubseteq A$」、すなわち @eq-02-01-not-subset により $\exists y,\; (y \in B \land y \notin A)$ と[同値](@def-01-01-biconditional)である（このことは直後の[双方向包含](@prp-02-01-inclusion-properties)から直ちに確認できる）。したがって、$A \subsetneq B$ を示すには「$A \subseteq B$ であること」と「$y \in B$ かつ $y \notin A$ なる元 $y$ が存在すること」の2つを示せばよい。

::: {.callout-note}
## 記号 $\subseteq$ と $\subsetneq$ の統一について
数学の文献によっては、[部分集合](@def-02-01-subset)を $\subset$ で表し、[真部分集合](@def-02-01-subset)を $\subsetneq$（あるいは $\subsetneqq$）で表す流儀と、$\subset$ を[真部分集合](@def-02-01-subset)の意味で用いる流儀の双方が存在する。本書では曖昧さを防ぐため、[部分集合](@def-02-01-subset)（$A = B$ の場合を含む）にはつねに **$\subseteq$**、[真部分集合](@def-02-01-subset)（$A \neq B$ の場合）にはつねに **$\subsetneq$** を用いる。
:::

[包含関係](@def-02-01-subset) $\subseteq$ は、次の3つの基本性質を満たす。

::: {#prp-02-01-inclusion-properties}
## 包含関係の基本性質
任意の[集合](@def-02-01-set-and-membership) $A, B, C$ に対し、以下が成り立つ。

1. **反射律:** $A \subseteq A$
2. **反対称律（双方向包含による相等の特徴づけ）:**
   $$A = B \;\Leftrightarrow\; (A \subseteq B \land B \subseteq A)$$ {#eq-02-01-double-inclusion}
3. **推移律:**
   $$(A \subseteq B \land B \subseteq C) \Rightarrow A \subseteq C$$
:::

::: {.proof}
任意の[集合](@def-02-01-set-and-membership) $A, B, C$ をとる。

**(1)** 任意の対象 $x$ をとる。[命題](@def-01-01-proposition) $x \in A \Rightarrow x \in A$ は、[含意の定義](@def-01-01-implication)により $x \in A$ が真ならば後件も真、$x \in A$ が偽ならば前件が偽であるため、いずれにせよ真である。$x$ は任意であったから $\forall x,\; (x \in A \Rightarrow x \in A)$ が成り立ち、[部分集合の定義](@def-02-01-subset)より $A \subseteq A$ である。

**(2)** [外延性の原理](@def-02-01-set-equality)（@eq-02-01-extensionality）、[同値と双方向の含意の一致](@prp-01-01-biconditional-decomposition)、[全称量化子と連言の分配](@thm-01-03-quantifier-distribution)、および[部分集合の定義](@def-02-01-subset)（@eq-02-01-subset）を順に用いると、
$$\begin{aligned}
A = B
&\Leftrightarrow \forall x,\; (x \in A \Leftrightarrow x \in B) \\
&\Leftrightarrow \forall x,\; \bigl((x \in A \Rightarrow x \in B) \land (x \in B \Rightarrow x \in A)\bigr) \\
&\Leftrightarrow \bigl(\forall x,\; (x \in A \Rightarrow x \in B)\bigr) \land \bigl(\forall x,\; (x \in B \Rightarrow x \in A)\bigr) \\
&\Leftrightarrow (A \subseteq B \land B \subseteq A)
\end{aligned}$$
が成り立つ。よって @eq-02-01-double-inclusion を得る。

**(3)** $A \subseteq B$ かつ $B \subseteq C$ であると仮定する。任意の対象 $x$ をとり、$x \in A$ と仮定する。$A \subseteq B$（[部分集合の定義](@def-02-01-subset)）より $x \in A \Rightarrow x \in B$ が成り立つから、[肯定前件](@thm-01-04-inference-laws)によって $x \in B$ を得る。さらに $B \subseteq C$ より $x \in B \Rightarrow x \in C$ が成り立つから、再び同じ推論規則によって $x \in C$ を得る。したがって $\forall x,\; (x \in A \Rightarrow x \in C)$ が成り立ち、[部分集合の定義](@def-02-01-subset)により $A \subseteq C$ である。
:::

[双方向包含](@prp-02-01-inclusion-properties)（@eq-02-01-double-inclusion）は、数学の証明において極めて重要な実用的意味をもつ。2つの[集合](@def-02-01-set-and-membership)の相等 $A = B$ を証明するときは、直接 $x \in A \Leftrightarrow x \in B$ を追う代わりに、**「$A \subseteq B$（任意の $x \in A$ が $x \in B$ を満たすこと）」と「$B \subseteq A$（任意の $x \in B$ が $x \in A$ を満たすこと）」の2段階に分けて証明する（[双方向包含](@prp-02-01-inclusion-properties)の手法）**のが最も標準的である。なお、「反射律・反対称律・推移律」という性質の一般的な枠組み（順序関係）については、第4章（4.4 節）で体系的に扱う。

次に、1.3 節で予告した「[述語](@def-01-03-predicate)の[含意](@def-01-01-implication)・[同値](@def-01-01-biconditional)」と「[集合](@def-02-01-set-and-membership)の包含・相等」の厳密な対応を確認する。

::: {#prp-02-01-predicate-and-subset}
## 述語と部分集合の対応
空でない[集合](@def-02-01-set-and-membership) $U$ 上の任意の[述語](@def-01-03-predicate) $P(x), Q(x)$ に対し、
$$A = \{x \in U \mid P(x)\}, \qquad B = \{x \in U \mid Q(x)\}$$
とおく。このとき、以下が成り立つ。

1. $A \subseteq B \;\Leftrightarrow\; \forall x \in U,\; \bigl(P(x) \Rightarrow Q(x)\bigr)$
2. $A = B \;\Leftrightarrow\; \forall x \in U,\; \bigl(P(x) \Leftrightarrow Q(x)\bigr)$
:::

::: {.proof}
**(1)** [同値と双方向の含意の一致](@prp-01-01-biconditional-decomposition)に従い両方向の[含意](@def-01-01-implication)を示す。

* （$\Rightarrow$）$A \subseteq B$ と仮定する。任意の $a \in U$ をとり、$P(a)$ が真であると仮定する。このとき $a \in U \land P(a)$ が真であるから、内包的記法の定義（@eq-02-01-set-builder）により $a \in A$ を得る。仮定 $A \subseteq B$（[部分集合の定義](@def-02-01-subset)）と[肯定前件](@thm-01-04-inference-laws)より $a \in B$ である。再び @eq-02-01-set-builder を用いると $a \in U \land Q(a)$、特に $Q(a)$ が真である。$a \in U$ は任意であったから、$\forall x \in U,\; \bigl(P(x) \Rightarrow Q(x)\bigr)$ が成り立つ。
* （$\Leftarrow$）$\forall x \in U,\; \bigl(P(x) \Rightarrow Q(x)\bigr)$ と仮定する。任意の対象 $a$ をとり、$a \in A$ と仮定する。@eq-02-01-set-builder により $a \in U$ かつ $P(a)$ が真である。仮定より $P(a) \Rightarrow Q(a)$ が真であるから、[肯定前件](@thm-01-04-inference-laws)により $Q(a)$ も真である。よって $a \in U \land Q(a)$ が真となり、@eq-02-01-set-builder により $a \in B$ である。$a$ は任意であったから、[部分集合の定義](@def-02-01-subset)より $A \subseteq B$ が成り立つ。

**(2)** [双方向包含](@prp-02-01-inclusion-properties)、上で示した (1)（および $P, Q$ を入れ替えた主張）、[全称量化子と連言の分配](@thm-01-03-quantifier-distribution)、ならびに[同値と双方向の含意の一致](@prp-01-01-biconditional-decomposition)を順に適用すると、
$$\begin{aligned}
A = B
&\Leftrightarrow (A \subseteq B \land B \subseteq A) \\
&\Leftrightarrow \Bigl(\forall x \in U,\; \bigl(P(x) \Rightarrow Q(x)\bigr)\Bigr) \land \Bigl(\forall x \in U,\; \bigl(Q(x) \Rightarrow P(x)\bigr)\Bigr) \\
&\Leftrightarrow \forall x \in U,\; \Bigl(\bigl(P(x) \Rightarrow Q(x)\bigr) \land \bigl(Q(x) \Rightarrow P(x)\bigr)\Bigr) \\
&\Leftrightarrow \forall x \in U,\; \bigl(P(x) \Leftrightarrow Q(x)\bigr)
\end{aligned}$$
を得る。
:::

[述語と部分集合の対応](@prp-02-01-predicate-and-subset)により、1.2 節の[必要条件・十分条件の定義](@def-01-02-necessary-sufficient)および 1.3 節の補足枠で述べた[必要条件](@def-01-02-necessary-sufficient)・[十分条件](@def-01-02-necessary-sufficient)は、[集合](@def-02-01-set-and-membership)の[包含関係](@def-02-01-subset)として次のように言い換えられる。

* 「$P(x)$ は $Q(x)$ であるための[十分条件](@def-01-02-necessary-sufficient)（$Q(x)$ は $P(x)$ であるための[必要条件](@def-01-02-necessary-sufficient)）」 $\Leftrightarrow$ $\{x \in U \mid P(x)\} \subseteq \{x \in U \mid Q(x)\}$
* 「$P(x)$ は $Q(x)$ であるための[必要十分条件](@def-01-02-necessary-sufficient)」 $\Leftrightarrow$ $\{x \in U \mid P(x)\} = \{x \in U \mid Q(x)\}$

すなわち、[述語](@def-01-03-predicate)の「[十分条件](@def-01-02-necessary-sufficient) $\Rightarrow$ [必要条件](@def-01-02-necessary-sufficient)」という論理関係は、それらを満たす元の[集合](@def-02-01-set-and-membership)（真理集合）の「小さい[集合](@def-02-01-set-and-membership) $\subseteq$ 大きい[集合](@def-02-01-set-and-membership)」という[包含関係](@def-02-01-subset)にぴったり対応する。

::: {#exm-02-01-subsets}
## 部分集合・真部分集合および非包含の例
1. **既知の数体系の包含列:** 既知の数体系の間には次の[真部分集合](@def-02-01-subset)の列が成り立つ。
   $$\mathbb{N} \subsetneq \mathbb{N}_0 \subsetneq \mathbb{Z} \subsetneq \mathbb{Q} \subsetneq \mathbb{R}$$
   実際、各隣り合う組で包含が成り立ち、さらに $0 \in \mathbb{N}_0$ かつ $0 \notin \mathbb{N}$、$-1 \in \mathbb{Z}$ かつ $-1 \notin \mathbb{N}_0$、$\frac{1}{2} \in \mathbb{Q}$ かつ $\frac{1}{2} \notin \mathbb{Z}$、$\sqrt{2} \in \mathbb{R}$ かつ $\sqrt{2} \notin \mathbb{Q}$（1.4 節 @exm-01-04-contradiction の (1)）であるため、すべて[真部分集合](@def-02-01-subset)である。
2. **倍数の[集合](@def-02-01-set-and-membership)の包含:** $A = \{n \in \mathbb{Z} \mid n \text{ は } 6 \text{ の倍数}\}$、$B = \{n \in \mathbb{Z} \mid n \text{ は偶数}\}$ とすると、$A \subsetneq B$ である。実際、任意の $n \in A$ はある整数 $k \in \mathbb{Z}$ を用いて $n = 6k = 2(3k)$ と書け、$3k \in \mathbb{Z}$ より $n$ は偶数すなわち $n \in B$ であるから $A \subseteq B$。さらに $2 \in B$ かつ $2 \notin A$ なので $A \neq B$ である。
3. **互いに[包含関係](@def-02-01-subset)にない[集合](@def-02-01-set-and-membership):** $C = \{n \in \mathbb{Z} \mid n \text{ は } 4 \text{ の倍数}\}$ と上の $A$ を比べると、$4 \in C$ かつ $4 \notin A$ より @eq-02-01-not-subset から $C \nsubseteq A$ である。一方 $6 \in A$ かつ $6 \notin C$ より $A \nsubseteq C$ でもある。このように、2つの[集合](@def-02-01-set-and-membership) $A, C$ の間には必ずしも $A \subseteq C$ または $C \subseteq A$ の一方が成り立つわけではない。
:::

---

### 空集合と空の変域上の量化子

内包的記法 $\{x \in U \mid P(x)\}$ を用いると、たとえば $\{x \in \mathbb{R} \mid x^2 + 1 = 0\}$ のように、条件を満たす元が1つも存在しない[集合](@def-02-01-set-and-membership)が自然に現れる。これを扱うために空集合を厳密に定義する。

::: {#def-02-01-empty-set}
## 空集合
元を1つももたない[集合](@def-02-01-set-and-membership)、すなわち任意の対象 $x$ に対して
$$\forall x,\; x \notin E$$
を満たす[集合](@def-02-01-set-and-membership) $E$ を**空集合**（empty set）といい、記号 $\emptyset$（または $\{\}$）で表す。
:::

[空集合](@def-02-01-empty-set)は次の2つの基本性質を満たす。特に (2) の存在と一意性によって、「**[空集合](@def-02-01-empty-set) $\emptyset$**」と単一の記号で表すことの正当性が保証される。

::: {#prp-02-01-empty-set-properties}
## 空集合の基本性質と一意性
1. 元をもたない任意の[集合](@def-02-01-set-and-membership) $E$ と任意の[集合](@def-02-01-set-and-membership) $A$ に対し、$E \subseteq A$ が成り立つ（特に $\emptyset \subseteq A$ である）。
2. [空集合](@def-02-01-empty-set)はただ一つ存在する。すなわち、元をもたない[集合](@def-02-01-set-and-membership)は少なくとも1つ存在し、さらに2つの[集合](@def-02-01-set-and-membership) $E_1, E_2$ がともに元をもたないならば $E_1 = E_2$ である。
:::

::: {.proof}
**(1)** 元をもたない任意の[集合](@def-02-01-set-and-membership) $E$ と任意の[集合](@def-02-01-set-and-membership) $A$、および任意の対象 $x$ をとる。[空集合の定義](@def-02-01-empty-set)により[命題](@def-01-01-proposition) $x \in E$ の[真理値](@def-01-01-proposition)は偽（$F$）である。[含意の定義](@def-01-01-implication)によれば、前件が偽である[含意](@def-01-01-implication)は後件の真偽にかかわらず真（$T$）であるから、$x \in E \Rightarrow x \in A$ は真である。$x$ は任意であったから $\forall x,\; (x \in E \Rightarrow x \in A)$ が成り立ち、[部分集合の定義](@def-02-01-subset)により $E \subseteq A$ を得る。

（同じ結論は[背理法](@thm-01-04-inference-laws)でも確かめられる。もし $E \nsubseteq A$ であると仮定すると、@eq-02-01-not-subset より $x \in E \land x \notin A$ を満たす対象 $x$ が存在するが、特に $x \in E$ となり[空集合の定義](@def-02-01-empty-set)に[矛盾](@def-01-02-tautology-contradiction)する。よって[背理法の原理](@eq-01-04-reductio)により $E \subseteq A$ である。）

**(2)** 一意存在の証明手順（1.4 節）に従い、存在と一意性の2段階に分けて示す。

* **存在:** 既知の[集合](@def-02-01-set-and-membership) $\mathbb{R}$ と[述語](@def-01-03-predicate) $x^2 + 1 = 0$ を用い、内包的記法（@eq-02-01-set-builder）によって[集合](@def-02-01-set-and-membership) $E = \{x \in \mathbb{R} \mid x^2 + 1 = 0\}$ を定める。任意の対象 $x$ に対し、$x \notin \mathbb{R}$ ならば $x \notin E$ であり、$x \in \mathbb{R}$ ならば $x^2 + 1 \ge 1 > 0$ より $x^2 + 1 = 0$ は偽であるためやはり $x \notin E$ である。したがって $\forall x,\; x \notin E$ が成り立ち、元をもたない[集合](@def-02-01-set-and-membership)は少なくとも1つ存在する。
* **一意性:** $E_1, E_2$ がともに元をもたない[集合](@def-02-01-set-and-membership)であると仮定する。(1) を $E = E_1, A = E_2$ に適用すると $E_1 \subseteq E_2$ を得、同様に $E = E_2, A = E_1$ に適用すると $E_2 \subseteq E_1$ を得る。したがって、[双方向包含](@prp-02-01-inclusion-properties)により $E_1 = E_2$ である。
:::

ここで、1.3 節で保留していた「[空集合](@def-02-01-empty-set)を変域とする量化子」の扱いを厳密に回収しよう。1.3 節の[量化子の定義](@def-01-03-quantifiers)では変域 $X$ を空でない集まりに限定して[全称命題](@def-01-03-quantifiers) $\forall x \in X,\; P(x)$ と[存在命題](@def-01-03-quantifiers) $\exists x \in X,\; P(x)$ を定義した。[集合](@def-02-01-set-and-membership)と帰属記号 $\in$ が導入された今、**任意の[集合](@def-02-01-set-and-membership) $X$（[空集合](@def-02-01-empty-set) $X = \emptyset$ を含む）**に対し、変域を制限した量化子（限定量化子）を次のように定義する。
$$\bigl(\forall x \in X,\; P(x)\bigr) \;\overset{\text{def}}{\Longleftrightarrow}\; \forall x,\; \bigl(x \in X \Rightarrow P(x)\bigr)$$ {#eq-02-01-bounded-forall}
$$\bigl(\exists x \in X,\; P(x)\bigr) \;\overset{\text{def}}{\Longleftrightarrow}\; \exists x,\; \bigl(x \in X \land P(x)\bigr)$$ {#eq-02-01-bounded-exists}

$X$ が空でない[集合](@def-02-01-set-and-membership)であるとき、@eq-02-01-bounded-forall と @eq-02-01-bounded-exists の[真理値](@def-01-01-proposition)は 1.3 節の[量化子の定義](@def-01-03-quantifiers)と完全に一致する。そして $X = \emptyset$ の場合にこれらを適用すると、次の[命題](@def-01-01-proposition)が直ちに得られる。

::: {#prp-02-01-vacuous-quantifiers}
## 空集合上の量化子
任意の[述語](@def-01-03-predicate) $P(x)$ に対し、以下が成り立つ。

1. [全称命題](@def-01-03-quantifiers) $\forall x \in \emptyset,\; P(x)$ はつねに**真**（$T$）である。
2. [存在命題](@def-01-03-quantifiers) $\exists x \in \emptyset,\; P(x)$ はつねに**偽**（$F$）である。
:::

::: {.proof}
**(1)** @eq-02-01-bounded-forall より、$\forall x \in \emptyset,\; P(x)$ は $\forall x,\; \bigl(x \in \emptyset \Rightarrow P(x)\bigr)$ である。任意の対象 $x$ に対して $x \in \emptyset$ は偽であるから、[含意の定義](@def-01-01-implication)により $x \in \emptyset \Rightarrow P(x)$ はつねに真である。したがって $\forall x \in \emptyset,\; P(x)$ は真である。

**(2)** @eq-02-01-bounded-exists より、$\exists x \in \emptyset,\; P(x)$ は $\exists x,\; \bigl(x \in \emptyset \land P(x)\bigr)$ である。任意の対象 $x$ に対して $x \in \emptyset$ は偽であるから、[連言の定義](@def-01-01-conjunction)により $x \in \emptyset \land P(x)$ はつねに偽である。よって $x \in \emptyset \land P(x)$ を真にする対象 $x$ は存在せず、$\exists x \in \emptyset,\; P(x)$ は偽である。
:::

[空虚な真](@prp-02-01-vacuous-quantifiers)のように、条件を満たす対象が1つも存在せず反例を挙げることができないために[全称命題](@def-01-03-quantifiers)が自動的に真となることを**空虚な真**（vacuous truth）という。[空集合の包含性質](@prp-02-01-empty-set-properties)で示した $\emptyset \subseteq A$ も、$P(x)$ を「$x \in A$」とした[空虚な真](@prp-02-01-vacuous-quantifiers)の代表例である。また、@eq-02-01-bounded-forall・@eq-02-01-bounded-exists の定義によって、第1章で示した[量化子の否定法則](@thm-01-03-quantifier-negation)や[分配法則](@thm-01-03-quantifier-distribution)、さらには[述語と部分集合の対応](@prp-02-01-predicate-and-subset)も、$U = \emptyset$ を含む任意の[集合](@def-02-01-set-and-membership)上で例外なく成り立つことが確認できる。

一方で、変域 $X$ が[空集合](@def-02-01-empty-set)のときには、[空集合上の量化子](@prp-02-01-vacuous-quantifiers)により $\forall x \in \emptyset,\; P(x)$ が真であるのに $\exists x \in \emptyset,\; P(x)$ は偽となるため、[含意](@def-01-01-implication)
$$\bigl(\forall x \in X,\; P(x)\bigr) \Rightarrow \bigl(\exists x \in X,\; P(x)\bigr)$$
は成り立たない。したがって、証明の中で「すべての $x \in X$ で $P(x)$ が成り立つから、$P(x)$ を満たす元 $x_0 \in X$ を1つとる」という推論を行う際には、**$X \neq \emptyset$（$X$ が空でないこと）の確認が不可欠**である。

::: {#exm-02-01-empty-set}
## 空集合と空集合上の量化子の例
1. 次の[集合](@def-02-01-set-and-membership)はいずれも元を1つももたないため、[空集合の一意性](@prp-02-01-empty-set-properties)によりすべて同一の[空集合](@def-02-01-empty-set) $\emptyset$ に等しい。
   $$\{x \in \mathbb{R} \mid x^2 + 1 = 0\} = \{x \in \mathbb{Z} \mid x^2 = 2\} = \{x \in \mathbb{N} \mid x < 0\} = \emptyset$$
2. [命題](@def-01-01-proposition)「$\forall x \in \emptyset,\; x > 0$」および「$\forall x \in \emptyset,\; x < 0$」は、[空虚な真](@prp-02-01-vacuous-quantifiers)により**ともに真**である（$x > 0$ と $x < 0$ を同時に満たす数は存在しないが、変域 $\emptyset$ にはそもそも元がないため[矛盾](@def-01-02-tautology-contradiction)しない）。
3. [命題](@def-01-01-proposition)「$\exists x \in \emptyset,\; x = x$」は、どんな対象についても成り立つ恒真な条件 $x = x$ が書かれていても、変域 $\emptyset$ に属する元自体が存在しないため、[空集合上の存在命題の偽](@prp-02-01-vacuous-quantifiers)により**偽**である。
:::

---

### 集合を元とする集合と帰属・包含の区別

[集合](@def-02-01-set-and-membership)それ自体も1つの数学的対象であるため、**[集合](@def-02-01-set-and-membership)を元として含む[集合](@def-02-01-set-and-membership)**を考えることができる（このような[集合](@def-02-01-set-and-membership)を**集合族**と呼ぶこともある。ある[集合](@def-02-01-set-and-membership)の[部分集合](@def-02-01-subset)全体からなる「べき集合」は 2.3 節、添字で整理された「添字付き集合族」は 2.4 節で詳しく学ぶ）。

[集合](@def-02-01-set-and-membership)を元とする[集合](@def-02-01-set-and-membership)を扱うとき、初学者が最も混同しやすいのが**[帰属関係](@def-02-01-set-and-membership) $\in$**（「元として属する」）と**[包含関係](@def-02-01-subset) $\subseteq$**（「[部分集合](@def-02-01-subset)として含まれる」）の違いである。両者の関係は、任意の対象 $a$ と[集合](@def-02-01-set-and-membership) $A$ に対して成り立つ次の同値性で明確に整理できる。
$$a \in A \;\Leftrightarrow\; \{a\} \subseteq A$$ {#eq-02-01-singleton-subset}
実際、$\{a\} \subseteq A$ は[部分集合の定義](@def-02-01-subset)により $\forall x,\; (x \in \{a\} \Rightarrow x \in A)$ を意味し、$x \in \{a\}$ が真になるのは $x = a$ のときに限られるから、これは $a \in A$ と[同値](@def-01-01-biconditional)である。

とりわけ注意すべきなのが、**[空集合](@def-02-01-empty-set) $\emptyset$** と **[空集合](@def-02-01-empty-set)のみを元とする単元集合 $\{\emptyset\}$** の違いである。

* $\emptyset$ は元を $0$ 個もつ[集合](@def-02-01-set-and-membership)（[空集合](@def-02-01-empty-set)）である。したがって $\emptyset \notin \emptyset$ である。
* $\{\emptyset\}$ は「[空集合](@def-02-01-empty-set) $\emptyset$」という対象を $1$ 個だけ元としてもつ[集合](@def-02-01-set-and-membership)である。したがって $\emptyset \in \{\emptyset\}$ である。
* [外延性の原理](@def-02-01-set-equality)により、$\emptyset$ には属さず $\{\emptyset\}$ にのみ属する元（すなわち $\emptyset$ 自身）が存在するため、**$\emptyset \neq \{\emptyset\}$** である。
* 一方、[空集合の包含性質](@prp-02-01-empty-set-properties)により $\emptyset \subseteq \{\emptyset\}$ も成り立つ。よって $\emptyset$ と $\{\emptyset\}$ の間には、**$\emptyset \in \{\emptyset\}$** と **$\emptyset \subsetneq \{\emptyset\}$** の両方が同時に成り立っている。

[包含関係](@def-02-01-subset)（$\subseteq, \subsetneq$）と[帰属関係](@def-02-01-set-and-membership)（$\in$）の役割の違い、および[集合](@def-02-01-set-and-membership)を元とする[集合](@def-02-01-set-and-membership)の階層構造を @fig-02-01-subset-and-membership に示す。

![包含関係（⊆・⊊）と帰属関係（∈）の違いおよび集合の階層構造](../../assets/figures/fig-02-01-subset-and-membership.svg){#fig-02-01-subset-and-membership}

<!-- FIGURE_SPEC
id: fig-02-01-subset-and-membership
output: assets/figures/fig-02-01-subset-and-membership.svg
type: svg
size: 880x400
description: |
  左右2パネル構成の図で、包含関係（⊆, ⊊）と帰属関係（∈）の視覚的・構造的な違いを比較する。
  左パネル「包含関係 A ⊊ B（すべての元が受け継がれる）」:
  大きい楕円 B の内側に小さい楕円 A を描く。A の内側に点 x を置き「x ∈ A ⇒ x ∈ B」と注記。B の内側かつ A の外側に点 y を置き「y ∈ B かつ y ∉ A（ゆえに A ⊊ B）」と注記する。
  右パネル「帰属関係 ∈ と包含関係 ⊆ の階層の違い」:
  集合 S = {1, {2}} を大きな外枠（角丸四角形）で描き、その中に2つの元を並べて配置する: 左側に値「1」、右側に内枠（小さい角丸四角形）で囲まれた集合「{2}」（その中に値「2」がある）。
  下部に矢印または箇条書きボックスで以下を整理して明示する:
  ・1 ∈ S（元として属する） ⇔ {1} ⊆ S（部分集合）
  ・{2} ∈ S（内枠ごと1つの元として属する） ⇔ {{2}} ⊆ S
  ・2 ∉ S（内枠の中にあるだけで S の直接の元ではない） かつ {2} ⊈ S
  さらに右下枠に補足として「空集合の階層: ∅ ≠ {∅}（元の数は 0 個 vs 1 個）」を添える。
labels:
  - "包含関係 A ⊊ B"
  - "x ∈ A ⇒ x ∈ B"
  - "y ∈ B, y ∉ A"
  - "集合を元とする集合 S = {1, {2}}"
  - "1 ∈ S  ⇔  {1} ⊆ S"
  - "{2} ∈ S  ⇔  {{2}} ⊆ S"
  - "2 ∉ S,  {2} ⊈ S"
  - "∅ ≠ {∅}"
style_notes: "白背景、クリーンな学術図表スタイル。左パネルの楕円 B は淡い青、A は淡い緑。右パネルの外枠 S は淡い青、内枠 {2} は淡い橙で階層差を直感的に区別できるようにし、数式記号（∈, ∉, ⊆, ⊈, ⊊, ∅）と日本語ラベルが重ならない十分な余白を確保する。"
-->

もう一つ重要な対比として、[包含関係](@def-02-01-subset) $\subseteq$ は[推移的](@prp-02-01-inclusion-properties)であるのに対し、**[帰属関係](@def-02-01-set-and-membership) $\in$ は一般には推移的ではない**（すなわち $x \in A$ かつ $A \in B$ であっても $x \in B$ とは限らない）。この点も含め、次の具体例で $\in$ と $\subseteq$ の判定を確かめよう。

::: {#exm-02-01-set-of-sets}
## 集合を元とする集合における $\in$ と $\subseteq$ の判定
次の2つの[集合](@def-02-01-set-and-membership)を考える。
$$A = \{1, 2, \{1\}, \{2, 3\}\}, \qquad B = \{\emptyset, \{\emptyset\}\}$$
[集合](@def-02-01-set-and-membership) $A$ の元は $1$、$2$、$\{1\}$、$\{2, 3\}$ の4つであり、[集合](@def-02-01-set-and-membership) $B$ の元は $\emptyset$、$\{\emptyset\}$ の2つである。

1. $1 \in A$ は**真**（$1$ は $A$ の元）。したがって @eq-02-01-singleton-subset より $\{1\} \subseteq A$ も**真**。
2. $\{1\} \in A$ も**真**（$\{1\}$ 自身が $A$ の3番目の元として並んでいる）。したがって @eq-02-01-singleton-subset より $\{\{1\}\} \subseteq A$ も**真**。
3. $\{2, 3\} \in A$ は**真**であるが、$3 \in A$ は**偽**である（$3 \in \{2, 3\}$ かつ $\{2, 3\} \in A$ であるが $3 \notin A$ であり、$\in$ が推移的でない反例になっている）。したがって $\{2, 3\} \subseteq A$ も**偽**である（$3 \in \{2, 3\}$ かつ $3 \notin A$ より @eq-02-01-not-subset）。
4. $\emptyset \in B$ は**真**（$B$ の1番目の元）。また $\emptyset \subseteq B$ も**真**（[空集合の包含性質](@prp-02-01-empty-set-properties)）。
5. $\{\emptyset\} \in B$ は**真**（$B$ の2番目の元）。また $\emptyset \in B$ より @eq-02-01-singleton-subset から $\{\emptyset\} \subseteq B$ も**真**。
6. $\{\{\emptyset\}\} \in B$ は**偽**（$B$ の元は $\emptyset$ と $\{\emptyset\}$ のみであり、$\{\{\emptyset\}\}$ はそのどちらとも異なる）。一方、$\{\emptyset\} \in B$ であるから @eq-02-01-singleton-subset より $\{\{\emptyset\}\} \subseteq B$ は**真**である。
:::

---

### 演習問題

1. 次の5つの[集合](@def-02-01-set-and-membership)をそれぞれ外延的記法（[空集合](@def-02-01-empty-set)の場合は $\emptyset$）で書き表し、互いに等しい[集合](@def-02-01-set-and-membership)の組をすべて挙げよ。
   1. $A = \{n \in \mathbb{N} \mid n^2 \le 10\}$
   2. $B = \{x \in \mathbb{Z} \mid 0 < x < 4\}$
   3. $C = \{x \in \mathbb{R} \mid (x - 1)(x - 2)(x - 3) = 0\}$
   4. $D = \{n \in \mathbb{N}_0 \mid n \le 3\}$
   5. $E = \{x \in \mathbb{Z} \mid x^2 + 1 = 0\}$

2. [集合](@def-02-01-set-and-membership) $X = \{\emptyset, \{\emptyset\}, \{1, 2\}\}$ について、次の各[命題](@def-01-01-proposition)の真偽を判定し、その理由を簡潔に述べよ。
   1. $\emptyset \in X$
   2. $\emptyset \subseteq X$
   3. $\{\emptyset\} \in X$
   4. $\{\emptyset\} \subseteq X$
   5. $\{\{\emptyset\}\} \in X$
   6. $\{\{\emptyset\}\} \subseteq X$
   7. $1 \in X$
   8. $\{1, 2\} \subseteq X$

3. 次の2つの[集合](@def-02-01-set-and-membership) $A, B$ に対し、[双方向包含](@prp-02-01-inclusion-properties)を用いて $A = B$ であることを証明せよ。
   $$A = \{n \in \mathbb{Z} \mid \exists k \in \mathbb{Z},\; n = 2k + 1\}, \qquad B = \{n \in \mathbb{Z} \mid \exists m \in \mathbb{Z},\; n = 2m - 3\}$$

4. 任意の[集合](@def-02-01-set-and-membership) $A, B, C$ に対し、以下を[部分集合の定義](@def-02-01-subset)および[包含関係の基本性質](@prp-02-01-inclusion-properties)を用いて証明せよ。
   1. $A \subsetneq B$ かつ $B \subseteq C$ ならば、$A \subsetneq C$ である。
   2. $A \subseteq B$ かつ $B \subsetneq C$ ならば、$A \subsetneq C$ である。
   3. $A \subsetneq B$ かつ $B \subsetneq C$ ならば、$A \subsetneq C$ である。

5. [述語](@def-01-03-predicate)と[部分集合](@def-02-01-subset)の対応および[空集合](@def-02-01-empty-set)について、次の2つの問いに答えよ。
   1. $U = \mathbb{Z}$ 上の[集合](@def-02-01-set-and-membership) $A = \{n \in \mathbb{Z} \mid n \text{ は } 12 \text{ の倍数}\}$、$B = \{n \in \mathbb{Z} \mid n \text{ は } 4 \text{ の倍数}\}$ に対し、[述語と部分集合の対応](@prp-02-01-predicate-and-subset)を用いて $A \subseteq B$ であることを示し、さらに $A \subsetneq B$ であることを確かめよ。
   2. 任意の[集合](@def-02-01-set-and-membership) $A$ に対し、$A \subseteq \emptyset \Leftrightarrow A = \emptyset$ が成り立つことを証明せよ。

6. （ラッセルのパラドックスの応用）本節のコラムで触れた分出の考え方（「任意の[集合](@def-02-01-set-and-membership) $U$ と[述語](@def-01-03-predicate) $P(x)$ に対して $\{x \in U \mid P(x)\}$ は[集合](@def-02-01-set-and-membership)である」）を前提としたとき、**「すべての[集合](@def-02-01-set-and-membership)を元として含む[集合](@def-02-01-set-and-membership) $U$ は存在しない」**ことを[背理法](@thm-01-04-inference-laws)によって証明せよ。
   （ヒント: そのような[集合](@def-02-01-set-and-membership) $U$ が存在すると仮定し、$R = \{x \in U \mid x \notin x\}$ という[集合](@def-02-01-set-and-membership)を考え、$R \in R$ の真偽を検討せよ。）

::: {.callout-tip collapse="true"}
## ヒント・解答方針

**問1**

* $A = \{1, 2, 3\}$（$\mathbb{N} = \{1, 2, 3, \dots\}$ より $1^2 = 1, 2^2 = 4, 3^2 = 9 \le 10$、$4^2 = 16 > 10$）。
* $B = \{1, 2, 3\}$。
* $C = \{1, 2, 3\}$。
* $D = \{0, 1, 2, 3\}$（$\mathbb{N}_0 = \{0, 1, 2, \dots\}$ より $0 \in D$）。
* $E = \emptyset$（任意の整数 $x$ で $x^2 + 1 \ge 1 > 0$）。
* よって等しい[集合](@def-02-01-set-and-membership)は $A = B = C$ のみ（$D, E$ はこれらと異なる）。

**問2**

$X$ の元は $\emptyset$、$\{\emptyset\}$、$\{1, 2\}$ の3つである。

* (1) **真**: $\emptyset$ は $X$ の1番目の元である。
* (2) **真**: [空集合の包含性質](@prp-02-01-empty-set-properties)より任意の[集合](@def-02-01-set-and-membership)に対し[空集合](@def-02-01-empty-set)は[部分集合](@def-02-01-subset)である。
* (3) **真**: $\{\emptyset\}$ は $X$ の2番目の元である。
* (4) **真**: $\emptyset \in X$ であるから @eq-02-01-singleton-subset より $\{\emptyset\} \subseteq X$ である。
* (5) **偽**: $X$ の3つの元 $\emptyset, \{\emptyset\}, \{1, 2\}$ のいずれも $\{\{\emptyset\}\}$ とは異なる。
* (6) **真**: $\{\emptyset\} \in X$ であるから @eq-02-01-singleton-subset より $\{\{\emptyset\}\} \subseteq X$ である。
* (7) **偽**: $1$ は $\{1, 2\}$ の元ではあるが、$X$ 自身の元ではない。
* (8) **偽**: $1 \in \{1, 2\}$ かつ $1 \notin X$ であるから、@eq-02-01-not-subset より $\{1, 2\} \nsubseteq X$ である（$\{1, 2\} \in X$ とは区別すること）。

**問3**

* **$A \subseteq B$:** 任意の $n \in A$ をとる。すると $n \in \mathbb{Z}$ かつある $k \in \mathbb{Z}$ が存在して $n = 2k + 1$ と書ける。$m = k + 2$ とおくと $m \in \mathbb{Z}$ であり、$2m - 3 = 2(k + 2) - 3 = 2k + 1 = n$ が成り立つ。よって $n \in B$ である。
* **$B \subseteq A$:** 任意の $n \in B$ をとる。すると $n \in \mathbb{Z}$ かつある $m \in \mathbb{Z}$ が存在して $n = 2m - 3$ と書ける。$k = m - 2$ とおくと $k \in \mathbb{Z}$ であり、$2k + 1 = 2(m - 2) + 1 = 2m - 3 = n$ が成り立つ。よって $n \in A$ である。
* 以上より $A \subseteq B$ かつ $B \subseteq A$ であるから、[双方向包含](@prp-02-01-inclusion-properties)により $A = B$ である。

**問4**

* (1) $A \subsetneq B$ より $A \subseteq B$ かつ $A \neq B$。$A \subseteq B$ と $B \subseteq C$ から[包含関係の推移律](@prp-02-01-inclusion-properties)により $A \subseteq C$ を得る。さらに $A \neq C$ を[背理法](@thm-01-04-inference-laws)で示す。もし $A = C$ と仮定すると $B \subseteq C = A$ となるから、$A \subseteq B$ とあわせて[双方向包含](@prp-02-01-inclusion-properties)により $A = B$ を得るが、これは $A \neq B$ に[矛盾](@def-01-02-tautology-contradiction)する。よって $A \neq C$ であり、$A \subsetneq C$ である。
* (2) (1) と同様に推移律より $A \subseteq C$。もし $A = C$ と仮定すると $C = A \subseteq B$ となり、$B \subseteq C$ とあわせて反対称律により $B = C$ となるが、$B \neq C$ に[矛盾](@def-01-02-tautology-contradiction)する。よって $A \neq C$ であり、$A \subsetneq C$ である。
* (3) $B \subsetneq C$ より特に $B \subseteq C$ であるから、(1) を適用すれば直ちに $A \subsetneq C$ を得る。

**問5**

* (1) 任意の $n \in \mathbb{Z}$ をとり、$n$ が $12$ の倍数であると仮定する。ある $k \in \mathbb{Z}$ が存在して $n = 12k = 4(3k)$ と書け、$3k \in \mathbb{Z}$ より $n$ は $4$ の倍数である。すなわち $\forall n \in \mathbb{Z},\; (n \text{ は } 12 \text{ の倍数} \Rightarrow n \text{ は } 4 \text{ の倍数})$ が成り立つため、[述語の含意と部分集合の対応](@prp-02-01-predicate-and-subset)より $A \subseteq B$ である。さらに $4 \in B$ かつ $4 \notin A$ であるから $A \neq B$ となり、$A \subsetneq B$ を得る。
* (2) （$\Rightarrow$）$A \subseteq \emptyset$ と仮定する。[空集合の包含性質](@prp-02-01-empty-set-properties)より $\emptyset \subseteq A$ は常に成り立つから、[双方向包含](@prp-02-01-inclusion-properties)より $A = \emptyset$ である。（$\Leftarrow$）$A = \emptyset$ と仮定すると、[包含関係の反射律](@prp-02-01-inclusion-properties)より $A \subseteq A = \emptyset$ である。

**問6**

* [背理法](@thm-01-04-inference-laws)を用いる。すべての[集合](@def-02-01-set-and-membership)を元として含む[集合](@def-02-01-set-and-membership) $U$ が存在すると仮定する。分出の前提により、$R = \{x \in U \mid x \notin x\}$ は1つの[集合](@def-02-01-set-and-membership)として定まる。
* $U$ はすべての[集合](@def-02-01-set-and-membership)を元として含むから、特に[集合](@def-02-01-set-and-membership) $R$ についても $R \in U$ である。
* 内包的記法の定義（@eq-02-01-set-builder）に $a = R$ を適用すると、
  $$R \in R \;\Leftrightarrow\; (R \in U \land R \notin R)$$
  となる。ここで $R \in U$ は真（$T$）であるから、[交換法則](@thm-01-02-basic-laws)・[同一律](@thm-01-02-basic-laws)により右辺は $R \notin R$ と[同値](@def-01-01-biconditional)であり、$R \in R \Leftrightarrow R \notin R$ を得る。
* これは[矛盾](@def-01-02-tautology-contradiction) $\bot$ である（[否定の定義](@def-01-01-negation)・[同値の定義](@def-01-01-biconditional)）。よって[背理法]([背理法の原理](@eq-01-04-reductio))により、すべての[集合](@def-02-01-set-and-membership)を元として含む[集合](@def-02-01-set-and-membership) $U$ は存在しない。
:::
