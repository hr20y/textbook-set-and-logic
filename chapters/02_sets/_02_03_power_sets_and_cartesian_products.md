## べき集合と直積集合

### 導入

2.1 節では[集合](@def-02-01-set-and-membership)・帰属・[包含関係](@def-02-01-subset)・[空集合](@def-02-01-empty-set)および[集合](@def-02-01-set-and-membership)を元とする[集合](@def-02-01-set-and-membership)における $\in$ と $\subseteq$ の区別を、2.2 節では[和集合](@def-02-02-union-intersection)・[共通部分](@def-02-02-union-intersection)・[差集合](@def-02-02-difference)・補集合という4つの基本演算とその法則を学んだ。これら4つの基本演算は、おおむね「与えられた[集合](@def-02-01-set-and-membership)の元を組み替えたり切り出したりして新しい[集合](@def-02-01-set-and-membership)を作る」操作であった。

本節では、与えられた[集合](@def-02-01-set-and-membership)から**より高階・多次元の新しい[集合](@def-02-01-set-and-membership)**を構成するための2つの基本構成法——**べき集合**（power set）と**直積集合**（Cartesian product）——を厳密に導入する。

* **べき集合 $\mathcal{P}(A)$** は、[集合](@def-02-01-set-and-membership) $A$ の[部分集合](@def-02-01-subset)すべてを元として集めた[集合](@def-02-01-set-and-membership)であり、2.1 節で学んだ「[集合](@def-02-01-set-and-membership)を元とする[集合](@def-02-01-set-and-membership)」の最も代表的な例である（第4章の順序集合や、第5章のカントールの定理で中心的な役割を果たす）。
* **直積集合 $A \times B$** は、順序と重複を区別する組である**順序対** $(a, b)$ 全体からなる[集合](@def-02-01-set-and-membership)であり、第3章の写像（グラフによる定義）および第4章の二項関係の直接の土台となる。さらに、順序対を帰納的に重ねることで**有限個の直積** $A_1 \times \dots \times A_n$ も定義する。

---

### べき集合

[集合](@def-02-01-set-and-membership) $A$ が与えられたとき、$A$ の[部分集合](@def-02-01-subset)全体を一つの新たな[集合](@def-02-01-set-and-membership)としてまとめたものを考えたくなる。2.1 節のコラムで見たように、任意の条件を満たす対象を無制限に集めて[集合](@def-02-01-set-and-membership)を作ることはできないが、与えられた[集合](@def-02-01-set-and-membership) $A$ の[部分集合](@def-02-01-subset)全体が1つの[集合](@def-02-01-set-and-membership)をなすことは、集合論の基本的な構成原理として認められる。

::: {#def-02-03-power-set}
## べき集合
任意の[集合](@def-02-01-set-and-membership) $A$ に対し、$A$ の[部分集合](@def-02-01-subset)すべてを元とする[集合](@def-02-01-set-and-membership)を $A$ の**べき集合**（power set、冪[集合](@def-02-01-set-and-membership)）といい、$\mathcal{P}(A)$ と書く。すなわち、任意の対象 $X$ に対して
$$X \in \mathcal{P}(A) \;\Leftrightarrow\; X \subseteq A$$ {#eq-02-03-power-set}
が成り立つ[集合](@def-02-01-set-and-membership)である（内包的記法にならって $\mathcal{P}(A) = \{X \mid X \subseteq A\}$ と書くこともある）。
:::

::: {.callout-note}
## べき集合の表記・存在および階層の注意
1. **表記の統一:** [べき集合](@def-02-03-power-set)を表す記号としては、文献によって $\mathfrak{P}(A)$ や $2^A$ なども用いられる。本書では可読性と後続章との整合性のため **$\mathcal{P}(A)$** で統一する（表記 $2^A$ は、後の @exm-02-03-power-sets および第5章で触れる「$n$ 個の元をもつ[集合](@def-02-01-set-and-membership)の[べき集合](@def-02-03-power-set)が $2^n$ 個の元をもつこと」、さらに第3章で扱う写像全体の[集合](@def-02-01-set-and-membership)の記法と結びついている）。
2. **[べき集合](@def-02-03-power-set)の存在について:** 2.1 節のコラムで触れたように、無制限な内包 $\{X \mid P(X)\}$ は一般には許されない。しかし、与えられた[集合](@def-02-01-set-and-membership) $A$ に対してその[部分集合](@def-02-01-subset)全体が1つの[集合](@def-02-01-set-and-membership) $\mathcal{P}(A)$ をなすことは、本書でも認める基本的な[集合](@def-02-01-set-and-membership)構成原理である（公理的集合論の ZFC 公理系では、これを**べき集合公理**として明示的に採用している）。
3. **$\in$ と $\subseteq$ の階層:** @eq-02-03-power-set が示す通り、$X \in \mathcal{P}(A)$ と $X \subseteq A$ は[同値](@def-01-01-biconditional)である。したがって、$a \in A$ に対しては @eq-02-01-singleton-subset より $\{a\} \subseteq A$ が従うため、常に **$\{a\} \in \mathcal{P}(A)$** が成り立つ。一方で、$a \in A$ だけから $a \in \mathcal{P}(A)$ を導くことは一般にはできない（たとえば $A = \{1\}$ のとき $1 \in A$ かつ $\{1\} \in \mathcal{P}(A)$ だが、$1 \notin \mathcal{P}(A)$ である）。なお、$a$ 自身が[集合](@def-02-01-set-and-membership)である場合には $a \in \mathcal{P}(A) \Leftrightarrow a \subseteq A$ となるため、たとえば $A = \{\emptyset\}$ における $a = \emptyset$ のように、$a \in \mathcal{P}(A)$ と $\{a\} \in \mathcal{P}(A)$ が同時に成り立つこともある（2.1 節で学んだ[集合](@def-02-01-set-and-membership)を元とする[集合](@def-02-01-set-and-membership)の階層に注意せよ）。
:::

まずは具体的な[集合](@def-02-01-set-and-membership)について、[べき集合](@def-02-03-power-set)の元をすべて書き並べて確認しよう。

::: {#exm-02-03-power-sets}
## べき集合の具体例
1. **[空集合](@def-02-01-empty-set)の[べき集合](@def-02-03-power-set):** [空集合](@def-02-01-empty-set) $\emptyset$ の[部分集合](@def-02-01-subset)は $\emptyset$ ただ1つである（実際、$X \subseteq \emptyset$ と仮定すると、[空集合の包含性質](@prp-02-01-empty-set-properties)より $\emptyset \subseteq X$ も成り立つため、[双方向包含](@prp-02-01-inclusion-properties)により $X = \emptyset$ を得る。逆に $X = \emptyset$ ならば[包含関係の反射律](@prp-02-01-inclusion-properties)より $X \subseteq \emptyset$ である）。よって
   $$\mathcal{P}(\emptyset) = \{\emptyset\}$$
   である。$\mathcal{P}(\emptyset)$ は[空集合](@def-02-01-empty-set)ではなく、$\emptyset$ という1つの元をもつ単元集合である。
2. **単元集合と入れ子の[べき集合](@def-02-03-power-set):** $A = \{a\}$ の[部分集合](@def-02-01-subset)は $\emptyset$ と $\{a\}$ の2つであるから、$\mathcal{P}(\{a\}) = \{\emptyset, \{a\}\}$ である。特に $a = \emptyset$ とすれば、
   $$\mathcal{P}(\mathcal{P}(\emptyset)) = \mathcal{P}(\{\emptyset\}) = \{\emptyset, \{\emptyset\}\}$$
   を得る。
3. **2元[集合](@def-02-01-set-and-membership)・3元[集合](@def-02-01-set-and-membership)の[べき集合](@def-02-03-power-set):**
   * $B = \{1, 2\}$ の[部分集合](@def-02-01-subset)は $\emptyset, \{1\}, \{2\}, \{1, 2\}$ の4個であり、
     $$\mathcal{P}(\{1, 2\}) = \bigl\{\emptyset,\; \{1\},\; \{2\},\; \{1, 2\}\bigr\}$$
     である。
   * $C = \{1, 2, 3\}$ の[部分集合](@def-02-01-subset)は、元の個数ごとに分類すると
     * $0$ 個: $\emptyset$
     * $1$ 個: $\{1\}, \{2\}, \{3\}$
     * $2$ 個: $\{1, 2\}, \{1, 3\}, \{2, 3\}$
     * $3$ 個: $\{1, 2, 3\}$

     の合計 $1 + 3 + 3 + 1 = 8$ 個である。すなわち
     $$\mathcal{P}(\{1, 2, 3\}) = \bigl\{\emptyset,\; \{1\},\; \{2\},\; \{3\},\; \{1, 2\},\; \{1, 3\},\; \{2, 3\},\; \{1, 2, 3\}\bigr\}$$
     である。
:::

上の例において、元の個数が $0, 1, 2, 3$ 個の[集合](@def-02-01-set-and-membership)に対する[べき集合](@def-02-03-power-set)の元の個数はそれぞれ $1 = 2^0, 2 = 2^1, 4 = 2^2, 8 = 2^3$ 個になっている。一般に、$n \in \mathbb{N}_0$ とし、相異なる $n$ 個の元からなる[集合](@def-02-01-set-and-membership) $A$（$n = 0$ のときは $A = \emptyset$）の[部分集合](@def-02-01-subset)は、各元を「含むか含まないか」の2通りの選択を独立に繰り返すことで $2^n$ 個生じる（この事実の[数学的帰納法](@prp-01-04-mathematical-induction)による確認は本節の演習問題 3 で扱う。なお、「有限集合」や「[集合](@def-02-01-set-and-membership)の元の個数（濃度）」の厳密な定義自体は第5章 5.1 節で導入する）。

[集合](@def-02-01-set-and-membership) $C = \{1, 2, 3\}$ の全8個の[部分集合](@def-02-01-subset)（すなわち $\mathcal{P}(C)$ の全8個の元）と、それらの間の[包含関係](@def-02-01-subset)による階層構造を @fig-02-03-power-set-lattice に示す。

![べき集合 P({1, 2, 3}) の包含関係による階層構造](../../assets/figures/fig-02-03-power-set-lattice.svg){#fig-02-03-power-set-lattice}

<!-- FIGURE_SPEC
id: fig-02-03-power-set-lattice
output: assets/figures/fig-02-03-power-set-lattice.svg
type: svg
size: 860x480
description: |
  集合 C = {1, 2, 3} の全8個の部分集合（べき集合 P(C) の全8個の元）を、元の個数（0個・1個・2個・3個）ごとに下から上へ4段に配置し、直上の真部分集合どうしを線分で結んだ包含関係グラフ（立方体状の階層図）を描く。
  最下段（0個）: ∅
  2段目（1個）: {1}, {2}, {3}（左から順に配置）
  3段目（2個）: {1, 2}, {1, 3}, {2, 3}（左から順に配置）
  最上段（3個）: {1, 2, 3}
  辺（下から上への包含関係）:
  ・∅ — {1}, {2}, {3}
  ・{1} — {1, 2}, {1, 3}
  ・{2} — {1, 2}, {2, 3}
  ・{3} — {1, 3}, {2, 3}
  ・{1, 2}, {1, 3}, {2, 3} — {1, 2, 3}
  左側に各段のガイド帯ラベルを配置する: 「3元 (1個)」「2元 (3個)」「1元 (3個)」「0元 (1個)」。
  右側の補足ボックスに以下をまとめる:
  「P({1, 2, 3}) の元の個数:
   各元 1, 2, 3 を「含む／含まない」の2択
   → 1 + 3 + 3 + 1 = 8 = 2^3 個
   下から上へたどると包含関係 ⊊ が成り立つ」
labels:
  - "{1, 2, 3}"
  - "{1, 2}"
  - "{1, 3}"
  - "{2, 3}"
  - "{1}"
  - "{2}"
  - "{3}"
  - "∅"
  - "3元 (1個)"
  - "2元 (3個)"
  - "1元 (3個)"
  - "0元 (1個)"
  - "合計 2^3 = 8 個"
style_notes: "白背景、クリーンな学術図表スタイル。各ノードは角丸四角形のバッジとし、段ごとに淡いグラデーション系パステル（0元: 淡灰、1元: 淡青、2元: 淡緑、3元: 淡紫）で視認性を高める。辺は濃いグレーの直線でノード背面に描き、ラベル文字が線と重ならないよう十分な余白を確保する。"
-->

次に、[べき集合](@def-02-03-power-set)に関する基本的な性質を2つの[命題](@def-01-01-proposition)として証明しよう。

::: {#prp-02-03-power-set-basic}
## べき集合の基本性質
任意の[集合](@def-02-01-set-and-membership) $A, B$ に対し、以下が成り立つ。

1. $\emptyset \in \mathcal{P}(A)$ かつ $A \in \mathcal{P}(A)$ である。特に、任意の[集合](@def-02-01-set-and-membership) $A$ に対して $\mathcal{P}(A) \neq \emptyset$ である。
2. $A \subseteq B \;\Leftrightarrow\; \mathcal{P}(A) \subseteq \mathcal{P}(B)$
3. $A = B \;\Leftrightarrow\; \mathcal{P}(A) = \mathcal{P}(B)$
:::

::: {.proof}
**(1)** [空集合の包含性質](@prp-02-01-empty-set-properties)より $\emptyset \subseteq A$ であり、[包含関係の反射律](@prp-02-01-inclusion-properties)より $A \subseteq A$ である。したがって[べき集合の定義](@def-02-03-power-set)（@eq-02-03-power-set）により $\emptyset \in \mathcal{P}(A)$ かつ $A \in \mathcal{P}(A)$ である。特に $\mathcal{P}(A)$ は少なくとも $\emptyset$ を元にもつため、[空集合の定義](@def-02-01-empty-set)および[外延性の原理](@def-02-01-set-equality)より $\mathcal{P}(A) \neq \emptyset$ である。

**(2)** [同値と双方向の含意の一致](@prp-01-01-biconditional-decomposition)に従い両方向の[含意](@def-01-01-implication)を示す。

* （$\Rightarrow$）$A \subseteq B$ と仮定する。任意の $X \in \mathcal{P}(A)$ をとると、[べき集合の定義](@def-02-03-power-set)より $X \subseteq A$ である。$X \subseteq A$ と $A \subseteq B$ に[包含関係の推移律](@prp-02-01-inclusion-properties)を適用すると $X \subseteq B$ を得る。再び[べき集合の定義](@def-02-03-power-set)より $X \in \mathcal{P}(B)$ である。$X \in \mathcal{P}(A)$ は任意であったから、[部分集合の定義](@def-02-01-subset)より $\mathcal{P}(A) \subseteq \mathcal{P}(B)$ を得る。
* （$\Leftarrow$）$\mathcal{P}(A) \subseteq \mathcal{P}(B)$ と仮定する。(1) より $A \in \mathcal{P}(A)$ である。仮定 $\mathcal{P}(A) \subseteq \mathcal{P}(B)$（[部分集合の定義](@def-02-01-subset)）と[肯定前件](@thm-01-04-inference-laws)により $A \in \mathcal{P}(B)$ を得る。したがって[べき集合の定義](@def-02-03-power-set)より $A \subseteq B$ である。

**(3)** [反対称律](@prp-02-01-inclusion-properties)および上で示した (2) を順に適用すると、
$$\begin{aligned}
A = B
&\Leftrightarrow (A \subseteq B \land B \subseteq A) \\
&\Leftrightarrow \bigl(\mathcal{P}(A) \subseteq \mathcal{P}(B) \land \mathcal{P}(B) \subseteq \mathcal{P}(A)\bigr) \\
&\Leftrightarrow \mathcal{P}(A) = \mathcal{P}(B)
\end{aligned}$$
を得る。
:::

続いて、[べき集合](@def-02-03-power-set)が[共通部分](@def-02-02-union-intersection) $\cap$ および[和集合](@def-02-02-union-intersection) $\cup$ とどのように振る舞うかを確認する。

::: {#prp-02-03-power-set-operations}
## べき集合と集合演算の関係
任意の[集合](@def-02-01-set-and-membership) $A, B$ に対し、以下が成り立つ。

1. $\mathcal{P}(A \cap B) = \mathcal{P}(A) \cap \mathcal{P}(B)$
2. $\mathcal{P}(A) \cup \mathcal{P}(B) \subseteq \mathcal{P}(A \cup B)$
:::

::: {.proof}
**(1)** [双方向包含](@prp-02-01-inclusion-properties)を用いる。

* **$\mathcal{P}(A \cap B) \subseteq \mathcal{P}(A) \cap \mathcal{P}(B)$:** 任意の $X \in \mathcal{P}(A \cap B)$ をとると、[べき集合の定義](@def-02-03-power-set)より $X \subseteq A \cap B$ である。[和・交と包含関係](@prp-02-02-inclusion-and-operations)より $A \cap B \subseteq A$ かつ $A \cap B \subseteq B$ であるから、[包含関係の推移律](@prp-02-01-inclusion-properties)より $X \subseteq A$ かつ $X \subseteq B$ を得る。よって[べき集合の定義](@def-02-03-power-set)より $X \in \mathcal{P}(A)$ かつ $X \in \mathcal{P}(B)$ であり、[和集合・共通部分の定義](@def-02-02-union-intersection)より $X \in \mathcal{P}(A) \cap \mathcal{P}(B)$ である。
* **$\mathcal{P}(A) \cap \mathcal{P}(B) \subseteq \mathcal{P}(A \cap B)$:** 任意の $X \in \mathcal{P}(A) \cap \mathcal{P}(B)$ をとると、[和集合・共通部分の定義](@def-02-02-union-intersection)および[べき集合の定義](@def-02-03-power-set)より $X \subseteq A$ かつ $X \subseteq B$ である。ここで任意の $x \in X$ をとると、$X \subseteq A$ と $X \subseteq B$ および[肯定前件](@thm-01-04-inference-laws)より $x \in A$ かつ $x \in B$、すなわち $x \in A \cap B$ を得る。$x \in X$ は任意であったから $X \subseteq A \cap B$ であり、[べき集合の定義](@def-02-03-power-set)より $X \in \mathcal{P}(A \cap B)$ である。

以上より $\mathcal{P}(A \cap B) = \mathcal{P}(A) \cap \mathcal{P}(B)$ が成り立つ。

**(2)** [和・交と包含関係](@prp-02-02-inclusion-and-operations)より $A \subseteq A \cup B$ かつ $B \subseteq A \cup B$ であるから、[べき集合の単調性](@prp-02-03-power-set-basic)より $\mathcal{P}(A) \subseteq \mathcal{P}(A \cup B)$ かつ $\mathcal{P}(B) \subseteq \mathcal{P}(A \cup B)$ が成り立つ。ここで任意の $X \in \mathcal{P}(A) \cup \mathcal{P}(B)$ をとると、[和集合・共通部分の定義](@def-02-02-union-intersection)より $X \in \mathcal{P}(A) \lor X \in \mathcal{P}(B)$ である。$X \in \mathcal{P}(A)$ のときは $\mathcal{P}(A) \subseteq \mathcal{P}(A \cup B)$ より $X \in \mathcal{P}(A \cup B)$、$X \in \mathcal{P}(B)$ のときは $\mathcal{P}(B) \subseteq \mathcal{P}(A \cup B)$ より $X \in \mathcal{P}(A \cup B)$ であるから、[場合分けの原理](@thm-01-04-inference-laws)より $X \in \mathcal{P}(A \cup B)$ を得る。よって $\mathcal{P}(A) \cup \mathcal{P}(B) \subseteq \mathcal{P}(A \cup B)$ である。
:::

[共通部分のべき集合](@prp-02-03-power-set-operations)では等号が成り立つが、(2) については**一般には等号 $\mathcal{P}(A \cup B) = \mathcal{P}(A) \cup \mathcal{P}(B)$ は成り立たない**（等号が成り立たない[集合](@def-02-01-set-and-membership)の組 $A, B$ が存在する）。次の反例で確かめよう。

::: {#exm-02-03-power-set-union-counterexample}
## 和集合のべき集合で等号が成り立たない反例
$A = \{1\}$、$B = \{2\}$ とおく。すると $A \cup B = \{1, 2\}$ であるから、
$$\begin{aligned}
\mathcal{P}(A) &= \{\emptyset, \{1\}\}, \qquad \mathcal{P}(B) = \{\emptyset, \{2\}\}, \\
\mathcal{P}(A) \cup \mathcal{P}(B) &= \{\emptyset, \{1\}, \{2\}\}, \\
\mathcal{P}(A \cup B) &= \{\emptyset, \{1\}, \{2\}, \{1, 2\}\}
\end{aligned}$$
となる。$X = \{1, 2\}$ は $X \subseteq A \cup B$ より $X \in \mathcal{P}(A \cup B)$ であるが、$2 \notin A$ より $X \nsubseteq A$、$1 \notin B$ より $X \nsubseteq B$ であるから $X \notin \mathcal{P}(A) \cup \mathcal{P}(B)$ である。

このように、「$A$ の元と $B$ の元をまたいで集めた[部分集合](@def-02-01-subset)」は $\mathcal{P}(A \cup B)$ には属するが、$\mathcal{P}(A)$ にも $\mathcal{P}(B)$ にも属さないため、$\mathcal{P}(A) \cup \mathcal{P}(B) \subsetneq \mathcal{P}(A \cup B)$ となる場合がある（等号 $\mathcal{P}(A \cup B) = \mathcal{P}(A) \cup \mathcal{P}(B)$ が成り立つための[必要十分条件](@def-01-02-necessary-sufficient)が $A \subseteq B \lor B \subseteq A$ であることは、本節の演習問題 2 の (1) で証明する）。
:::

---

### 順序対

平面上の点の座標 $(1, 2)$ と $(2, 1)$ を区別したいときや、2つの元の間に順序をもたせた組 $(a, b)$ を考えたいとき、通常の[集合](@def-02-01-set-and-membership) $\{a, b\}$ をそのまま使うことはできない。なぜなら、[外延性の原理](@def-02-01-set-equality)により
$$\{1, 2\} = \{2, 1\}, \qquad \{1, 1\} = \{1\}$$
が成り立ち、[集合](@def-02-01-set-and-membership)は元の**順序**も**重複**も区別しないからである。

私たちが「順序対 $(a, b)$」に求める本質的な性質は、任意の対象 $a, b, c, d$ に対して
$$(a, b) = (c, d) \;\Leftrightarrow\; (a = c \land b = d)$$
が成り立つこと——すなわち、**第1成分どうしと第2成分どうしがともに等しいときに限り、2つの順序対が等しい**という性質である。驚くべきことに、この「順序をもつ組」という概念は新たな無定義概念として付け加えなくても、**[集合](@def-02-01-set-and-membership)のみを用いて**厳密に構成できる。その最も標準的な構成法が、ポーランドの数学者カジミェシュ・クラトフスキー（Kazimierz Kuratowski, 1921年）による次の定義である。

::: {#def-02-03-ordered-pair}
## 順序対（クラトフスキーの定義）
任意の対象 $a, b$ に対し、[集合](@def-02-01-set-and-membership)
$$(a, b) = \bigl\{\{a\},\; \{a, b\}\bigr\}$$ {#eq-02-03-kuratowski}
を $a$ と $b$ の**順序対**（ordered pair）という。このとき、$a$ を順序対 $(a, b)$ の**第1成分**（first component、または第1座標）、$b$ を**第2成分**（second component、または第2座標）という。
:::

[順序対の定義](@def-02-03-ordered-pair)の仕組みを直感的に見れば、単元集合 $\{a\}$ が「どちらが第1成分か」という目印の役割を果たし、2元[集合](@def-02-01-set-and-membership) $\{a, b\}$ が「もう一方の成分（第2成分）が何か」という情報を保持している。実際、この構成が[順序対](@def-02-03-ordered-pair)に求められる相等条件を完全に満たすことを、[外延性の原理](@def-02-01-set-equality)のみから証明しよう。

::: {#thm-02-03-ordered-pair-equality}
## 順序対の相等条件
任意の対象 $a, b, c, d$ に対し、以下が成り立つ。
$$(a, b) = (c, d) \;\Leftrightarrow\; (a = c \land b = d)$$ {#eq-02-03-ordered-pair-equality}
:::

::: {.proof}
まず、準備として任意の対象 $x, y, z$ に対する次の2つの事実を[外延性の原理](@def-02-01-set-equality)から確認しておく。

* $\{x\} = \{y\} \Rightarrow x = y$: 実際、$x \in \{x\} = \{y\}$ であるから $x = y$ である。
* $\{x\} = \{y, z\} \Rightarrow (x = y \land x = z)$: 実際、$y \in \{y, z\} = \{x\}$ より $y = x$、かつ $z \in \{y, z\} = \{x\}$ より $z = x$ である。

これらを用いて[同値と双方向の含意の一致](@prp-01-01-biconditional-decomposition)に従い @eq-02-03-ordered-pair-equality の両方向を示す。

* **（$\Leftarrow$）:** $a = c$ かつ $b = d$ と仮定する。このとき $\{a\} = \{c\}$ かつ $\{a, b\} = \{c, d\}$ が成り立つから、[順序対の定義](@def-02-03-ordered-pair)により
  $$(a, b) = \bigl\{\{a\}, \{a, b\}\bigr\} = \bigl\{\{c\}, \{c, d\}\bigr\} = (c, d)$$
  を得る。
* **（$\Rightarrow$）:** $(a, b) = (c, d)$、すなわち
  $$\bigl\{\{a\}, \{a, b\}\bigr\} = \bigl\{\{c\}, \{c, d\}\bigr\}$$
  が成り立つと仮定する。[排中律](@thm-01-02-basic-laws)と[場合分けの原理](@thm-01-04-inference-laws)により、$a = b$ の場合と $a \neq b$ の場合に分けて証明する。

  * **場合1（$a = b$ のとき）:** $\{a, b\} = \{a, a\} = \{a\}$ であるから、$(a, b) = \{\{a\}, \{a\}\} = \{\{a\}\}$ である。よって仮定より
    $$\{\{a\}\} = \bigl\{\{c\}, \{c, d\}\bigr\}$$
    となる。冒頭の2つ目の事実を $x = \{a\}, y = \{c\}, z = \{c, d\}$ に適用すると、$\{a\} = \{c\}$ かつ $\{a\} = \{c, d\}$ を得る。$\{a\} = \{c\}$ から $a = c$ であり、$\{a\} = \{c, d\}$ から $a = c$ かつ $a = d$ を得る。いま $a = b$ であったから $b = a = d$ である。したがって $a = c \land b = d$ が成り立つ。
  * **場合2（$a \neq b$ のとき）:** $b \in \{a, b\}$ かつ $b \notin \{a\}$ であるから、[外延性の原理](@def-02-01-set-equality)より $\{a\} \neq \{a, b\}$ である。

    まず $c \neq d$ を[背理法](@thm-01-04-inference-laws)で示す。もし $c = d$ と仮定すると、$(c, d) = \{\{c\}, \{c, c\}\} = \{\{c\}\}$ となるから、仮定より $\{\{c\}\} = \{\{a\}, \{a, b\}\}$ を得る。冒頭の2つ目の事実より $\{c\} = \{a\}$ かつ $\{c\} = \{a, b\}$ となるため、$\{a\} = \{a, b\}$ となって $\{a\} \neq \{a, b\}$ に[矛盾](@def-01-02-tautology-contradiction)する。よって $c \neq d$ である。

    次に、$\{a\} \in \{\{a\}, \{a, b\}\} = \{\{c\}, \{c, d\}\}$ であるから、$\{a\} = \{c\}$ または $\{a\} = \{c, d\}$ が成り立つ。もし $\{a\} = \{c, d\}$ と仮定すると、冒頭の2つ目の事実より $a = c$ かつ $a = d$、ゆえに $c = d$ となり $c \neq d$ に[矛盾](@def-01-02-tautology-contradiction)する。したがって $\{a\} = \{c\}$ であり、冒頭の1つ目の事実から **$a = c$** を得る。

    さらに、$\{a, b\} \in \{\{a\}, \{a, b\}\} = \{\{c\}, \{c, d\}\}$ であるから、$\{a, b\} = \{c\}$ または $\{a, b\} = \{c, d\}$ が成り立つ。もし $\{a, b\} = \{c\}$ と仮定すると、$\{a\} = \{c\}$ であったから $\{a, b\} = \{a\}$ となり $\{a\} \neq \{a, b\}$ に[矛盾](@def-01-02-tautology-contradiction)する。したがって $\{a, b\} = \{c, d\}$ である。

    最後に、$b \in \{a, b\} = \{c, d\}$ より $b = c$ または $b = d$ である。ここで $a = c$ かつ $a \neq b$ であるから $b \neq c$ である。よって **$b = d$** を得る。以上より $a = c \land b = d$ が成り立つ。

いずれの場合も $a = c \land b = d$ が導かれたため、@eq-02-03-ordered-pair-equality が証明された。
:::

::: {.callout-note}
## 順序対の構成と抽象的性質の切り離し
[クラトフスキーの順序対の定義](@def-02-03-ordered-pair)の役割は、**「順序対という概念が集合論の枠組みの中だけで[矛盾](@def-01-02-tautology-contradiction)なく構成できること」を保証する点**にある。一度[順序対の相等条件](@thm-02-03-ordered-pair-equality)が証明された後は、特別な場面（たとえば $A \times B$ の[集合](@def-02-01-set-and-membership)としての構成や非結合性の厳密な確認）を除き、$(a, b) = \{\{a\}, \{a, b\}\}$ という内部構造を展開して使う必要はない。以後の議論では、もっぱら基本性質 @eq-02-03-ordered-pair-equality を用いて[順序対](@def-02-03-ordered-pair)を扱う。
:::

---

### 直積集合とその性質

[順序対](@def-02-03-ordered-pair)の概念を用いて、2つの[集合](@def-02-01-set-and-membership)の直積集合を定義する。2.1 節で述べた内包的記法（既知の[集合](@def-02-01-set-and-membership)からの切り出し）の枠内で直積集合を循環なく構成するため、まず個々の[順序対](@def-02-03-ordered-pair)がどの既知の[集合](@def-02-01-set-and-membership)に属するかを補題として確認しておこう。

::: {#lem-02-03-ordered-pair-in-double-power-set}
## 順序対の所在
任意の[集合](@def-02-01-set-and-membership) $A, B$ と任意の $a \in A$、$b \in B$ に対し、[順序対](@def-02-03-ordered-pair) $(a, b)$ は $\mathcal{P}\bigl(\mathcal{P}(A \cup B)\bigr)$ の元である。
:::

::: {.proof}
任意の $a \in A$ と $b \in B$ をとる。[和・交と包含関係](@prp-02-02-inclusion-and-operations)より $A \subseteq A \cup B$ かつ $B \subseteq A \cup B$ であるから、$a \in A \cup B$ かつ $b \in A \cup B$ が成り立つ。したがって $\{a\} \subseteq A \cup B$ および $\{a, b\} \subseteq A \cup B$ であるから、[べき集合の定義](@def-02-03-power-set)より $\{a\} \in \mathcal{P}(A \cup B)$ かつ $\{a, b\} \in \mathcal{P}(A \cup B)$ を得る。よって[順序対の定義](@def-02-03-ordered-pair)による[順序対](@def-02-03-ordered-pair) $(a, b) = \{\{a\}, \{a, b\}\}$ の元はすべて $\mathcal{P}(A \cup B)$ に属するため、$(a, b) \subseteq \mathcal{P}(A \cup B)$ である。再び[べき集合の定義](@def-02-03-power-set)を適用すると、$(a, b) \in \mathcal{P}\bigl(\mathcal{P}(A \cup B)\bigr)$ を得る。
:::

[順序対の所在](@lem-02-03-ordered-pair-in-double-power-set)により、$a \in A, b \in B$ から作られる[順序対](@def-02-03-ordered-pair) $(a, b)$ はすべて既知の[集合](@def-02-01-set-and-membership) $\mathcal{P}\bigl(\mathcal{P}(A \cup B)\bigr)$ に収まることが保証される。これを用いて直積集合を厳密に定義する。

::: {#def-02-03-cartesian-product}
## 直積集合
2つの[集合](@def-02-01-set-and-membership) $A, B$ に対し、第1成分が $A$ に属し、第2成分が $B$ に属する[順序対](@def-02-03-ordered-pair)全体からなる[集合](@def-02-01-set-and-membership)を $A$ と $B$ の**直積集合**（Cartesian product、または単に**直積**）といい、$A \times B$ と書く。すなわち、内包的記法（@eq-02-01-set-builder）により
$$A \times B = \bigl\{p \in \mathcal{P}\bigl(\mathcal{P}(A \cup B)\bigr) \;\big|\; \exists a \in A,\; \exists b \in B,\; p = (a, b)\bigr\}$$
と定義する（慣用的に $\{(a, b) \mid a \in A \land b \in B\}$ と略記する）。
:::

[直積集合の定義](@def-02-03-cartesian-product)、@eq-02-01-set-builder、および[順序対の所在](@lem-02-03-ordered-pair-in-double-power-set)より、任意の対象 $p$ に対して
$$p \in A \times B \;\Leftrightarrow\; \exists a \in A,\; \exists b \in B,\; p = (a, b)$$ {#eq-02-03-cartesian-product}
が成り立つ（実際、右辺が成り立つならば[順序対の所在](@lem-02-03-ordered-pair-in-double-power-set)より $p \in \mathcal{P}(\mathcal{P}(A \cup B))$ も自動的に満たされるため、左辺が従う）。

さらに @eq-02-03-cartesian-product と[順序対の相等条件](@thm-02-03-ordered-pair-equality)を組み合わせると、任意の対象 $a, b$ について次の極めて実用的な帰属判定条件が得られる。
$$(a, b) \in A \times B \;\Leftrightarrow\; (a \in A \land b \in B)$$ {#eq-02-03-pair-membership}
実際、（$\Leftarrow$）は @eq-02-03-cartesian-product において $p = (a, b)$ とすれば直ちに成り立つ。逆に（$\Rightarrow$）$(a, b) \in A \times B$ と仮定すると、@eq-02-03-cartesian-product よりある $a' \in A$ と $b' \in B$ が存在して $(a, b) = (a', b')$ となる。このとき[順序対の相等条件](@thm-02-03-ordered-pair-equality)により $a = a'$ かつ $b = b'$ であるから、$a \in A$ かつ $b \in B$ が成り立つ。

::: {#exm-02-03-cartesian-products}
## 直積集合の具体例と非可換性
1. **有限集合の[直積](@def-02-03-cartesian-product)と非可換性:** $A = \{1, 2, 3\}$ とし、$a, b$ は互いに異なり、かついずれも $1, 2, 3$ とは異なる対象として $B = \{a, b\}$ とおく。すると、
   $$\begin{aligned}
   A \times B &= \bigl\{(1, a),\; (1, b),\; (2, a),\; (2, b),\; (3, a),\; (3, b)\bigr\}, \\
   B \times A &= \bigl\{(a, 1),\; (a, 2),\; (a, 3),\; (b, 1),\; (b, 2),\; (b, 3)\bigr\}
   \end{aligned}$$
   であり、いずれも相異なる $6$ 個の元からなる（[順序対の相等条件](@thm-02-03-ordered-pair-equality)より成分が異なれば[順序対](@def-02-03-ordered-pair)も異なる）。ここで $(1, a) \in A \times B$ である一方、仮定より $1 \neq a$ かつ $1 \neq b$ すなわち $1 \notin B$ であるから、@eq-02-03-pair-membership より $(1, a) \notin B \times A$ である。よって $A \times B \neq B \times A$ であり、**[直積集合](@def-02-03-cartesian-product)については交換法則 $A \times B = B \times A$ は一般には成り立たない**（$A \times B = B \times A$ となる[必要十分条件](@def-01-02-necessary-sufficient)は本節の演習問題 4 で証明する）。
2. **座標平面と長方形領域:** 実数全体の[集合](@def-02-01-set-and-membership) $\mathbb{R}$ 自身の[直積](@def-02-03-cartesian-product) $\mathbb{R} \times \mathbb{R} = \{(x, y) \mid x \in \mathbb{R} \land y \in \mathbb{R}\}$ は、高校数学でおなじみの直交座標平面（デカルト平面）を[集合](@def-02-01-set-and-membership)として厳密に表したものである（「Cartesian product」の名称は座標幾何学を創始したデカルト René Descartes に由来する）。また、実数の閉区間 $I = [1, 3] = \{x \in \mathbb{R} \mid 1 \le x \le 3\}$ と $J = [0, 2] = \{y \in \mathbb{R} \mid 0 \le y \le 2\}$ に対し、[直積](@def-02-03-cartesian-product)
   $$I \times J = \{(x, y) \in \mathbb{R} \times \mathbb{R} \mid 1 \le x \le 3 \land 0 \le y \le 2\}$$
   は座標平面上の周および内部を含む長方形領域を表す。
:::

[直積集合](@def-02-03-cartesian-product)と[空集合](@def-02-01-empty-set)・[包含関係](@def-02-01-subset)との結びつきを、次の[命題](@def-01-01-proposition)で整理する。

::: {#prp-02-03-cartesian-product-empty-and-subset}
## 直積集合と空集合・包含関係
任意の[集合](@def-02-01-set-and-membership) $A, B, C, D$ に対し、以下が成り立つ。

1. $A \times B = \emptyset \;\Leftrightarrow\; (A = \emptyset \lor B = \emptyset)$
2. $(A \subseteq C \land B \subseteq D) \;\Rightarrow\; A \times B \subseteq C \times D$
3. $A \neq \emptyset$ かつ $B \neq \emptyset$ であると仮定する。このとき、
   $$A \times B \subseteq C \times D \;\Leftrightarrow\; (A \subseteq C \land B \subseteq D)$$
   および
   $$A \times B = C \times D \;\Leftrightarrow\; (A = C \land B = D)$$
   が成り立つ。
:::

::: {.proof}
**(1)** [対偶の同値性](@thm-01-02-contrapositive)および[ド・モルガンの法則](@thm-01-02-basic-laws)により、主張は
$$A \times B \neq \emptyset \;\Leftrightarrow\; (A \neq \emptyset \land B \neq \emptyset)$$
と[同値](@def-01-01-biconditional)である。これを両方向の[含意](@def-01-01-implication)に分けて示す。

* （$\Rightarrow$）$A \times B \neq \emptyset$ と仮定すると、[空集合の定義](@def-02-01-empty-set)よりある元 $p \in A \times B$ が存在する。@eq-02-03-cartesian-product より、ある $a \in A$ と $b \in B$ が存在して $p = (a, b)$ と書ける。特に $A$ は元 $a$ をもち、$B$ は元 $b$ をもつため、$A \neq \emptyset$ かつ $B \neq \emptyset$ である。
* （$\Leftarrow$）$A \neq \emptyset$ かつ $B \neq \emptyset$ と仮定すると、ある元 $a \in A$ および $b \in B$ が存在する。このとき @eq-02-03-pair-membership より $(a, b) \in A \times B$ であるから、$A \times B$ は少なくとも1つの元をもち、$A \times B \neq \emptyset$ である。

**(2)** $A \subseteq C$ かつ $B \subseteq D$ と仮定する。任意の $p \in A \times B$ をとると、@eq-02-03-cartesian-product よりある $a \in A$ と $b \in B$ が存在して $p = (a, b)$ と書ける。仮定 $A \subseteq C$、$B \subseteq D$ と[肯定前件](@thm-01-04-inference-laws)により $a \in C$ かつ $b \in D$ であるから、@eq-02-03-pair-membership より $p = (a, b) \in C \times D$ を得る。$p \in A \times B$ は任意であったから $A \times B \subseteq C \times D$ である。

**(3)** $A \neq \emptyset$ かつ $B \neq \emptyset$ と仮定する。

まず前半の同値性 $A \times B \subseteq C \times D \Leftrightarrow (A \subseteq C \land B \subseteq D)$ を示す。（$\Leftarrow$）は (2) で証明済みである。（$\Rightarrow$）を示すため $A \times B \subseteq C \times D$ と仮定する。

* **$A \subseteq C$:** 任意の $a \in A$ をとる。仮定 $B \neq \emptyset$ より元 $b_0 \in B$ を1つとることができる。すると @eq-02-03-pair-membership より $(a, b_0) \in A \times B$ であり、仮定 $A \times B \subseteq C \times D$ から $(a, b_0) \in C \times D$ を得る。再び @eq-02-03-pair-membership を適用すると $a \in C \land b_0 \in D$、特に $a \in C$ を得る。$a \in A$ は任意であったから $A \subseteq C$ である。
* **$B \subseteq D$:** 同様に、仮定 $A \neq \emptyset$ より元 $a_0 \in A$ を1つ固定する。任意の $b \in B$ をとると $(a_0, b) \in A \times B \subseteq C \times D$ であるから、@eq-02-03-pair-membership より $b \in D$ を得る。よって $B \subseteq D$ である。

次に後半の同値性 $A \times B = C \times D \Leftrightarrow (A = C \land B = D)$ を示す。（$\Leftarrow$）は $A = C$ かつ $B = D$ ならば (2) を両方向に適用して[双方向包含](@prp-02-01-inclusion-properties)から直ちに成り立つ。（$\Rightarrow$）を示すため $A \times B = C \times D$ と仮定する。仮定 $A \neq \emptyset \land B \neq \emptyset$ と (1) の[対偶](@thm-01-02-contrapositive)により $C \times D = A \times B \neq \emptyset$ であり、再び (1) の[対偶](@thm-01-02-contrapositive)を $C \times D \neq \emptyset$ に適用して $C \neq \emptyset \land D \neq \emptyset$ を得る。したがって[双方向包含](@prp-02-01-inclusion-properties) $A \times B \subseteq C \times D$ と $C \times D \subseteq A \times B$ の双方に前半の同値性を適用でき、
$$(A \subseteq C \land B \subseteq D) \;\land\; (C \subseteq A \land D \subseteq B)$$
を得る。よって[反対称律](@prp-02-01-inclusion-properties)により $A = C \land B = D$ である。
:::

次に、[直積集合](@def-02-03-cartesian-product)が[和集合](@def-02-02-union-intersection)・[共通部分](@def-02-02-union-intersection)・[差集合](@def-02-02-difference)に対して分配法則を満たすことを証明する。

::: {#thm-02-03-cartesian-product-operations}
## 直積集合と集合演算の分配法則
任意の[集合](@def-02-01-set-and-membership) $A, B, C, D$ に対し、以下が成り立つ。

1. **[和集合](@def-02-02-union-intersection)に対する分配法則:**
   $$A \times (B \cup C) = (A \times B) \cup (A \times C), \qquad (A \cup B) \times C = (A \times C) \cup (B \times C)$$
2. **[共通部分](@def-02-02-union-intersection)に対する分配法則:**
   $$A \times (B \cap C) = (A \times B) \cap (A \times C), \qquad (A \cap B) \times C = (A \times C) \cap (B \times C)$$
3. **[差集合](@def-02-02-difference)に対する分配法則:**
   $$A \times (B \setminus C) = (A \times B) \setminus (A \times C), \qquad (A \setminus B) \times C = (A \times C) \setminus (B \times C)$$
4. **[直積](@def-02-03-cartesian-product)どうしの[共通部分](@def-02-02-union-intersection):**
   $$(A \times B) \cap (C \times D) = (A \cap C) \times (B \cap D)$$
:::

::: {.proof}
すべての等式は[外延性の原理](@def-02-01-set-equality)および[双方向包含](@prp-02-01-inclusion-properties)を用いて証明する。各 (1)〜(3) については前半の等式を詳しく示し、後半も第1成分と第2成分の役割を入れ替えてまったく同様に成り立つことを確認する。

**(1)** $A \times (B \cup C) = (A \times B) \cup (A \times C)$ を[双方向包含](@prp-02-01-inclusion-properties)で示す。

* **$A \times (B \cup C) \subseteq (A \times B) \cup (A \times C)$:** 任意の $p \in A \times (B \cup C)$ をとると、@eq-02-03-cartesian-product よりある $a \in A$ と $y \in B \cup C$ が存在して $p = (a, y)$ である。[和集合・共通部分の定義](@def-02-02-union-intersection)より $y \in B \lor y \in C$ であるから、[場合分けの原理](@thm-01-04-inference-laws)を用いる。$y \in B$ のときは $p = (a, y) \in A \times B$ ゆえ $p \in (A \times B) \cup (A \times C)$ であり、$y \in C$ のときは $p = (a, y) \in A \times C$ ゆえやはり $p \in (A \times B) \cup (A \times C)$ である。
* **$(A \times B) \cup (A \times C) \subseteq A \times (B \cup C)$:** 任意の $p \in (A \times B) \cup (A \times C)$ をとると、$p \in A \times B$ または $p \in A \times C$ である。$p \in A \times B$ のときは、ある $a \in A, b \in B$ が存在して $p = (a, b)$ であり、$b \in B \subseteq B \cup C$ より $p = (a, b) \in A \times (B \cup C)$ である。$p \in A \times C$ のときも同様に、ある $a \in A, c \in C$ が存在して $p = (a, c)$ であり、$c \in C \subseteq B \cup C$ より $p = (a, c) \in A \times (B \cup C)$ である。[場合分けの原理](@thm-01-04-inference-laws)より $p \in A \times (B \cup C)$ を得る。

後半 $(A \cup B) \times C = (A \times C) \cup (B \times C)$ も、第1成分 $x \in A \cup B$ について[場合分け](@thm-01-04-inference-laws)することでまったく同様に示される。

**(2)** まず (4) を示せば、(4) の $(A, B, C, D)$ に対して $(A, B, A, C)$ を適用して
$$(A \times B) \cap (A \times C) = (A \cap A) \times (B \cap C) = A \times (B \cap C)$$
（[集合演算のべき等律](@thm-02-02-basic-laws)）を得ることで前半が、また $(A, C, B, C)$ を適用して
$$(A \times C) \cap (B \times C) = (A \cap B) \times (C \cap C) = (A \cap B) \times C$$
を得ることで後半が直ちに従う。そこで (4) を先に証明する。

**(4)** $(A \times B) \cap (C \times D) = (A \cap C) \times (B \cap D)$ を[双方向包含](@prp-02-01-inclusion-properties)で示す。

* **$(A \times B) \cap (C \times D) \subseteq (A \cap C) \times (B \cap D)$:** 任意の $p \in (A \times B) \cap (C \times D)$ をとると、[和集合・共通部分の定義](@def-02-02-union-intersection)より $p \in A \times B$ かつ $p \in C \times D$ である。まず $p \in A \times B$ に @eq-02-03-cartesian-product を適用すると、ある $a \in A$ と $b \in B$ が存在して $p = (a, b)$ と書ける。すると $p = (a, b) \in C \times D$ であるから、@eq-02-03-pair-membership により $a \in C$ かつ $b \in D$ を得る。よって $a \in A \cap C$ かつ $b \in B \cap D$ となり、@eq-02-03-pair-membership より $p = (a, b) \in (A \cap C) \times (B \cap D)$ である。
* **$(A \cap C) \times (B \cap D) \subseteq (A \times B) \cap (C \times D)$:** 任意の $p \in (A \cap C) \times (B \cap D)$ をとると、ある $x \in A \cap C$ と $y \in B \cap D$ が存在して $p = (x, y)$ と書ける。[和集合・共通部分の定義](@def-02-02-union-intersection)より $x \in A \land x \in C$ かつ $y \in B \land y \in D$ であるから、@eq-02-03-pair-membership より $p = (x, y) \in A \times B$ かつ $p = (x, y) \in C \times D$ を得る。よって $p \in (A \times B) \cap (C \times D)$ である。

以上より (4) が成り立ち、上述の代入により (2) の2式もともに証明された。

**(3)** $A \times (B \setminus C) = (A \times B) \setminus (A \times C)$ を[双方向包含](@prp-02-01-inclusion-properties)で示す。

* **$A \times (B \setminus C) \subseteq (A \times B) \setminus (A \times C)$:** 任意の $p \in A \times (B \setminus C)$ をとると、ある $a \in A$ と $b \in B \setminus C$ が存在して $p = (a, b)$ である。[差集合の定義](@def-02-02-difference)より $b \in B$ かつ $b \notin C$ であるから、まず @eq-02-03-pair-membership より $p = (a, b) \in A \times B$ を得る。また、@eq-02-03-pair-membership の[否定](@def-01-01-negation)と[ド・モルガンの法則](@thm-01-02-basic-laws)より
  $$(a, b) \notin A \times C \;\Leftrightarrow\; \neg(a \in A \land b \in C) \;\Leftrightarrow\; (a \notin A \lor b \notin C)$$
  であり、いま $b \notin C$ が成り立つため $(a, b) \notin A \times C$ である。したがって $p \in (A \times B) \setminus (A \times C)$ を得る。
* **$(A \times B) \setminus (A \times C) \subseteq A \times (B \setminus C)$:** 任意の $p \in (A \times B) \setminus (A \times C)$ をとると、[差集合の定義](@def-02-02-difference)より $p \in A \times B$ かつ $p \notin A \times C$ である。$p \in A \times B$ よりある $a \in A$ と $b \in B$ が存在して $p = (a, b)$ と書ける。ここで $p = (a, b) \notin A \times C$ より上と同じく $a \notin A \lor b \notin C$ が成り立つが、$a \in A$ であるから $a \notin A$ は偽であり、[選言の定義](@def-01-01-disjunction)より $b \notin C$ を得る。よって $b \in B \setminus C$ であり、@eq-02-03-pair-membership より $p = (a, b) \in A \times (B \setminus C)$ である。

後半 $(A \setminus B) \times C = (A \times C) \setminus (B \times C)$ も、第1成分と第2成分の役割を入れ替えてまったく同様に証明できる。
:::

[直積集合](@def-02-03-cartesian-product)を扱う際に特に誤りやすいのが、**非空仮定の見落とし**と、**[直積](@def-02-03-cartesian-product)どうしの[和集合](@def-02-02-union-intersection)に関する誤った等式**である。次の反例と @fig-02-03-cartesian-product-geometry で両者をしっかり確認しておこう。

::: {#exm-02-03-cartesian-product-counterexamples}
## 直積集合における反例
1. **非空仮定を外すと包含の逆は成り立たない:** [非空直積の包含・相等条件](@prp-02-03-cartesian-product-empty-and-subset)において、$A \neq \emptyset$ および $B \neq \emptyset$ という仮定は不可欠である。実際、$A = \emptyset$、$B = \{1\}$、$C = \{2\}$、$D = \emptyset$ とすると、[直積の空集合条件](@prp-02-03-cartesian-product-empty-and-subset)より
   $$A \times B = \emptyset \times \{1\} = \emptyset, \qquad C \times D = \{2\} \times \emptyset = \emptyset$$
   であるから $A \times B = C \times D$（特に $A \times B \subseteq C \times D$）が成り立つ。しかし $1 \in B$ かつ $1 \notin D$ より $B \nsubseteq D$ であり、$A \neq C$ かつ $B \neq D$ である。
2. **[直積](@def-02-03-cartesian-product)どうしの[和集合](@def-02-02-union-intersection)は一般には等号が成り立たない:** [共通部分](@thm-02-03-cartesian-product-operations)と対照的に、[和集合](@def-02-02-union-intersection)については等式
   $$(A \times B) \cup (C \times D) = (A \cup C) \times (B \cup D)$$
   は一般には成り立たない（等号が成り立たない[集合](@def-02-01-set-and-membership)の組が存在する。なお、[包含関係](@def-02-01-subset) $(A \times B) \cup (C \times D) \subseteq (A \cup C) \times (B \cup D)$ はつねに成り立つ。証明は本節の演習問題 5 の (1)）。
   * **反例:** $A = \{1\}$、$B = \{1\}$、$C = \{2\}$、$D = \{2\}$ とする。すると
     $$\begin{aligned}
     (A \times B) \cup (C \times D) &= \{(1, 1)\} \cup \{(2, 2)\} = \{(1, 1),\, (2, 2)\}, \\
     (A \cup C) \times (B \cup D) &= \{1, 2\} \times \{1, 2\} = \{(1, 1),\, (1, 2),\, (2, 1),\, (2, 2)\}
     \end{aligned}$$
     となり、$(1, 2)$ や $(2, 1)$ は右辺に属するが左辺には属さないため両辺は等しくない。
:::

有限集合の[直積](@def-02-03-cartesian-product)の格子点表示（非可換性 $A \times B \neq B \times A$）および実数区間の[直積](@def-02-03-cartesian-product)による $(A \times B) \cup (C \times D) \subsetneq (A \cup C) \times (B \cup D)$ の幾何学的イメージを @fig-02-03-cartesian-product-geometry に示す。

![直積集合の格子点表示（非可換性）と和集合に関する包含関係の幾何学的イメージ](../../assets/figures/fig-02-03-cartesian-product-geometry.svg){#fig-02-03-cartesian-product-geometry}

<!-- FIGURE_SPEC
id: fig-02-03-cartesian-product-geometry
output: assets/figures/fig-02-03-cartesian-product-geometry.svg
type: svg
size: 920x440
description: |
  左右2パネル構成で、直積集合の基本的な幾何学的構造と注意点を可視化する。
  左パネル「有限集合の直積と非可換性（A = {1, 2, 3}, B = {a, b}；a, b は互いに異なり 1, 2, 3 とも異なる）」:
    上下に2つの小さな格子図（表形式または2軸格子点）を並べて比較する。
    上側「A × B（6個）」: 横軸に A = {1, 2, 3}、縦軸に B = {a, b} をとり、6つの格子点にラベル (1,a), (2,a), (3,a), (1,b), (2,b), (3,b) を表示。特に (1, a) を青の丸で強調。
    下側「B × A（6個）」: 横軸に B = {a, b}、縦軸に A = {1, 2, 3} をとり、6つの格子点に (a,1), (b,1), (a,2), (b,2), (a,3), (b,3) を表示。特に (a, 1) を橙の丸で強調。
    注記: "(1, a) ∈ A × B かつ (1, a) ∉ B × A  ⇒  A × B ≠ B × A"
  右パネル「和集合と直積の比較：(A × B) ∪ (C × D) ⊊ (A ∪ C) × (B ∪ D) の例」:
    直交座標平面（横軸 x、縦軸 y）を描き、横軸に互いに交わらない空でない閉区間 A（左）と C（右）、縦軸に互いに交わらない空でない閉区間 B（下）と D（上）をブラケットで示す。
    4つの長方形領域を配置する:
    ・左下 A × B を淡い青（実線枠）で塗りつぶしラベル "A × B"
    ・右上 C × D を淡い緑（実線枠）で塗りつぶしラベル "C × D"
    ・左上 A × D および右下 C × B を淡い赤/橙の破線枠・薄い斜線で示し、それぞれ "A × D", "C × B" とラベルし、「(A ∪ C) × (B ∪ D) にのみ含まれる余分な領域」と注記する。
    下部キャプション: "実線領域 = (A × B) ∪ (C × D)  ⊊  4領域全体 = (A ∪ C) × (B ∪ D)"
labels:
  - "A × B"
  - "B × A"
  - "(1, a) ∈ A × B, (1, a) ∉ B × A ⇒ A × B ≠ B × A"
  - "A × D"
  - "C × B"
  - "C × D"
  - "A"
  - "C"
  - "B"
  - "D"
  - "(A × B) ∪ (C × D) ⊊ (A ∪ C) × (B ∪ D)"
style_notes: "白背景、クリーンな学術図表スタイル。左パネルは格子点と座標ラベルが重ならない十分な間隔をとり、右パネルでは軸の区間ブラケット A, C, B, D と4つの長方形の対応が一目で分かるように整列させる。数式記号と日本語注記の余白を十分に確保する。"
-->

---

### 有限個の直積

2つの[集合](@def-02-01-set-and-membership)の[直積](@def-02-03-cartesian-product) $A \times B$ を拡張し、任意の自然数 $n \in \mathbb{N}$ に対して $n$ 個の[集合](@def-02-01-set-and-membership) $A_1, A_2, \dots, A_n$ の[直積集合](@def-02-03-cartesian-product)と順序 $n$ 組を帰納的に定義する。

::: {#def-02-03-finite-cartesian-product}
## 順序 $n$ 組と有限個の直積集合
任意の自然数 $n \in \mathbb{N}$ に対し、対象 $a_1, \dots, a_n$ の**順序 $n$ 組**（ordered $n$-tuple）$(a_1, \dots, a_n)$ を次のように $n$ に関して帰納的に定義する。

* $n = 1$ のとき: $(a_1) = a_1$
* $n = 2$ のとき: [順序対の定義](@def-02-03-ordered-pair)で定めた[順序対](@def-02-03-ordered-pair) $(a_1, a_2)$
* $n \ge 3$ のとき: 順序 $(n - 1)$ 組 $(a_1, \dots, a_{n-1})$ と $a_n$ の[順序対](@def-02-03-ordered-pair)として
  $$(a_1, \dots, a_{n-1}, a_n) = \bigl((a_1, \dots, a_{n-1}),\; a_n\bigr)$$ {#eq-02-03-n-tuple}

同様に、$n$ 個の[集合](@def-02-01-set-and-membership) $A_1, \dots, A_n$ に対し、その**[直積集合](@def-02-03-cartesian-product)** $A_1 \times \dots \times A_n$（$\prod_{i=1}^{n} A_i$ とも書く）を帰納的に次のように定義する。

* $n = 1$ のとき: $\displaystyle \prod_{i=1}^{1} A_i = A_1$
* $n \ge 2$ のとき:
  $$A_1 \times \dots \times A_n = \prod_{i=1}^{n} A_i = (A_1 \times \dots \times A_{n-1}) \times A_n$$ {#eq-02-03-finite-product}

特に、$A_1 = A_2 = \dots = A_n = A$ のとき、$A$ の $n$ 重[直積](@def-02-03-cartesian-product)を
$$A^n = \underbrace{A \times \dots \times A}_{n\text{個}}$$
と書く（$n = 1$ のときは $A^1 = A$）。また、順序 $n$ 組 $(a_1, \dots, a_n)$ の各 $a_i$ を**第 $i$ 成分**（または第 $i$ 座標）という。
:::

帰納的定義 @eq-02-03-n-tuple と @eq-02-03-finite-product より、$A_1 \times \dots \times A_n$ はちょうど $a_1 \in A_1, \dots, a_n \in A_n$ を満たす順序 $n$ 組 $(a_1, \dots, a_n)$ 全体の[集合](@def-02-01-set-and-membership)である。[順序対の相等条件](@thm-02-03-ordered-pair-equality)は、[数学的帰納法](@prp-01-04-mathematical-induction)によって任意の $n \in \mathbb{N}$ に拡張される。

::: {#prp-02-03-n-tuple-equality}
## 順序 $n$ 組の相等条件
任意の自然数 $n \in \mathbb{N}$ と任意の対象 $a_1, \dots, a_n, b_1, \dots, b_n$ に対し、以下が成り立つ。
$$(a_1, \dots, a_n) = (b_1, \dots, b_n) \;\Leftrightarrow\; \forall i \in \{1, \dots, n\},\; a_i = b_i$$ {#eq-02-03-n-tuple-equality}
:::

::: {.proof}
自然数 $n \in \mathbb{N}$ に関する[述語](@def-01-03-predicate) $P(n)$ を「任意の対象 $a_1, \dots, a_n, b_1, \dots, b_n$ に対し @eq-02-03-n-tuple-equality が成り立つ」と定め、[数学的帰納法](@prp-01-04-mathematical-induction)を用いる。

* **基底段階（$n = 1$）:** [有限個の直積集合の定義](@def-02-03-finite-cartesian-product)より $(a_1) = a_1$、$(b_1) = b_1$ であるから、$(a_1) = (b_1) \Leftrightarrow a_1 = b_1$ はそのまま成り立つ。よって $P(1)$ は真である。
* **帰納段階:** ある自然数 $k \in \mathbb{N}$ について $P(k)$ が真であると仮定する。任意の対象 $a_1, \dots, a_k, a_{k+1}$ および $b_1, \dots, b_k, b_{k+1}$ をとる。@eq-02-03-n-tuple（$k = 1$ のときは $(a_1, a_2)$ 自体が[順序対](@def-02-03-ordered-pair) $((a_1), a_2) = (a_1, a_2)$ であることに注意）、[順序対の相等条件](@thm-02-03-ordered-pair-equality)、および帰納法の仮定 $P(k)$ を順に適用すると、
  $$\begin{aligned}
  (a_1, \dots, a_k, a_{k+1}) = (b_1, \dots, b_k, b_{k+1})
  &\Leftrightarrow \bigl((a_1, \dots, a_k),\, a_{k+1}\bigr) = \bigl((b_1, \dots, b_k),\, b_{k+1}\bigr) \\
  &\Leftrightarrow (a_1, \dots, a_k) = (b_1, \dots, b_k) \;\land\; a_{k+1} = b_{k+1} \\
  &\Leftrightarrow \bigl(\forall i \in \{1, \dots, k\},\; a_i = b_i\bigr) \;\land\; a_{k+1} = b_{k+1} \\
  &\Leftrightarrow \forall i \in \{1, \dots, k + 1\},\; a_i = b_i
  \end{aligned}$$
  が成り立つ。よって $P(k + 1)$ も真である。

したがって、[数学的帰納法](@prp-01-04-mathematical-induction)によりすべての $n \in \mathbb{N}$ に対して @eq-02-03-n-tuple-equality が成り立つ。
:::

さらに、[直積の空集合条件](@prp-02-03-cartesian-product-empty-and-subset)も[数学的帰納法](@prp-01-04-mathematical-induction)によって有限個の[直積](@def-02-03-cartesian-product)へと拡張される。この性質は、後続の一般の[直積集合](@def-02-03-cartesian-product)（第3章 3.4 節）や選択公理（第6章）において「有限個の[直積](@def-02-03-cartesian-product)」と「無限個の[直積](@def-02-03-cartesian-product)」の違いを対比する際の重要な基準となる。

::: {#cor-02-03-finite-product-empty}
## 有限個の直積の空集合条件
任意の自然数 $n \in \mathbb{N}$ と任意の[集合](@def-02-01-set-and-membership) $A_1, \dots, A_n$ に対し、以下が成り立つ。
$$A_1 \times \dots \times A_n = \emptyset \;\Leftrightarrow\; \exists i \in \{1, \dots, n\},\; A_i = \emptyset$$ {#eq-02-03-finite-product-empty}
[対偶](@thm-01-02-contrapositive)をとれば、$A_1 \times \dots \times A_n \neq \emptyset \;\Leftrightarrow\; \forall i \in \{1, \dots, n\},\; A_i \neq \emptyset$（有限個の空でない[集合](@def-02-01-set-and-membership)の[直積](@def-02-03-cartesian-product)は必ず空でない）が成り立つ。
:::

::: {.proof}
自然数 $n \in \mathbb{N}$ に関する[数学的帰納法](@prp-01-04-mathematical-induction)を用いる。

* **基底段階（$n = 1$）:** [有限個の直積集合の定義](@def-02-03-finite-cartesian-product)より $\prod_{i=1}^{1} A_i = A_1$ であるから、$A_1 = \emptyset \Leftrightarrow \exists i \in \{1\},\; A_i = \emptyset$ はそのまま成り立つ。
* **帰納段階:** ある自然数 $k \in \mathbb{N}$ について主張が成り立つと仮定する。任意の[集合](@def-02-01-set-and-membership) $A_1, \dots, A_k, A_{k+1}$ に対し、@eq-02-03-finite-product、[直積の空集合条件](@prp-02-03-cartesian-product-empty-and-subset)、および帰納法の仮定を順に用いると、
  $$\begin{aligned}
  A_1 \times \dots \times A_k \times A_{k+1} = \emptyset
  &\Leftrightarrow (A_1 \times \dots \times A_k) \times A_{k+1} = \emptyset \\
  &\Leftrightarrow (A_1 \times \dots \times A_k = \emptyset) \lor (A_{k+1} = \emptyset) \\
  &\Leftrightarrow \bigl(\exists i \in \{1, \dots, k\},\; A_i = \emptyset\bigr) \lor (A_{k+1} = \emptyset) \\
  &\Leftrightarrow \exists i \in \{1, \dots, k + 1\},\; A_i = \emptyset
  \end{aligned}$$
  が成り立つ。よって $n = k + 1$ でも成り立つ。

以上より、すべての $n \in \mathbb{N}$ に対して @eq-02-03-finite-product-empty が成り立つ。また後半の主張は、[対偶の同値性](@thm-01-02-contrapositive)と[量化子の否定法則](@thm-01-03-quantifier-negation)により @eq-02-03-finite-product-empty と[同値](@def-01-01-biconditional)である。
:::

::: {.callout-note}
## 直積の非結合性と自然な同一視、および一般の直積への展望
[有限個の直積集合の定義](@def-02-03-finite-cartesian-product)では 3 個の[直積](@def-02-03-cartesian-product)を $A \times B \times C = (A \times B) \times C$ と左結合で定義した。ここで注意すべきは、**[集合](@def-02-01-set-and-membership)の相等としての結合法則 $(A \times B) \times C = A \times (B \times C)$ は一般には成り立たない**という点である。

なお、「結合法則が一般には成り立たない」（$\neg\forall A, B, C,\; \bigl((A \times B) \times C = A \times (B \times C)\bigr)$）ことと、「すべての[集合](@def-02-01-set-and-membership) $A, B, C$ で両辺が異なる」（$\forall A, B, C,\; \bigl((A \times B) \times C \neq A \times (B \times C)\bigr)$）ことは異なる主張である。実際、$A, B, C$ のいずれかが[空集合](@def-02-01-empty-set) $\emptyset$ のときは[直積の空集合条件](@prp-02-03-cartesian-product-empty-and-subset)より $(A \times B) \times C = \emptyset = A \times (B \times C)$ となり両辺は等しい。

一方、$A = B = C = \{\emptyset\}$ とすると、$(A \times B) \times C$ の唯一の元は $\bigl((\emptyset, \emptyset),\, \emptyset\bigr)$、$A \times (B \times C)$ の唯一の元は $\bigl(\emptyset,\, (\emptyset, \emptyset)\bigr)$ である。もし両者が等しいと仮定すると、[順序対の相等条件](@thm-02-03-ordered-pair-equality)より第1成分どうしが等しく $(\emptyset, \emptyset) = \emptyset$ となる。しかし[順序対の定義](@def-02-03-ordered-pair)より $(\emptyset, \emptyset) = \{\{\emptyset\}\}$ であり、$\{\emptyset\} \in (\emptyset, \emptyset)$ かつ $\{\emptyset\} \notin \emptyset$ であるため $(\emptyset, \emptyset) \neq \emptyset$ となり[矛盾](@def-01-02-tautology-contradiction)する。よって、この組に対して $(A \times B) \times C \neq A \times (B \times C)$ であり、[直積](@def-02-03-cartesian-product)の結合法則は一般には成立しない。

それでも、元 $((a, b), c) \in (A \times B) \times C$ と元 $(a, (b, c)) \in A \times (B \times C)$ は各成分の組 $(a, b, c)$ を通じて自然に一対一対応する。そのため、多くの数学の文脈では両者を同一視し、括弧を省いて $A \times B \times C$ と書く（この「自然な一対一対応」は第3章 3.3 節で学ぶ**全単射**によって厳密に定式化される）。なお、有限個に限らず無限個の集合族に対する「一般の[直積集合](@def-02-03-cartesian-product)」は、写像の概念を導入したのち第3章 3.4 節で定義する。
:::

::: {#exm-02-03-finite-products}
## 有限個の直積の具体例
1. **$n$ 次元実数空間 $\mathbb{R}^n$:**
   $$\mathbb{R}^3 = \{(x, y, z) \mid x, y, z \in \mathbb{R}\}, \qquad \mathbb{R}^n = \{(x_1, \dots, x_n) \mid \forall i \in \{1, \dots, n\},\; x_i \in \mathbb{R}\}$$
   は、それぞれ 3 次元ユークリッド空間および $n$ 次元数空間の基礎となる[集合](@def-02-01-set-and-membership)である。[順序 $n$ 組の相等条件](@prp-02-03-n-tuple-equality)により、2つの点 $(x_1, \dots, x_n), (y_1, \dots, y_n) \in \mathbb{R}^n$ はすべての座標 $x_i = y_i$（$i = 1, \dots, n$）が一致するときに限り等しい。
2. **長さ $3$ のビット列の[集合](@def-02-01-set-and-membership) $\{0, 1\}^3$:** $B = \{0, 1\}$ とすると、$3$ 重[直積](@def-02-03-cartesian-product) $B^3 = \{0, 1\}^3$ は
   $$\begin{aligned}
   \{0, 1\}^3 = \bigl\{&(0, 0, 0),\; (0, 0, 1),\; (0, 1, 0),\; (0, 1, 1), \\
   &(1, 0, 0),\; (1, 0, 1),\; (1, 1, 0),\; (1, 1, 1)\bigr\}
   \end{aligned}$$
   の $2^3 = 8$ 個の順序 $3$ 組からなる[集合](@def-02-01-set-and-membership)である。これは @exm-02-03-power-sets で見た $\{1, 2, 3\}$ の8個の[部分集合](@def-02-01-subset)（すなわち $\mathcal{P}(\{1, 2, 3\})$ の8個の元）と、「第 $i$ 成分が $1$ なら $i$ を含み、$0$ なら $i$ を含まない」という形でちょうど対応している。
:::

---

### 演習問題

1. 次の[集合](@def-02-01-set-and-membership)をそれぞれ外延的記法ですべて書き出せ。
   1. $\mathcal{P}(\emptyset)$、$\mathcal{P}(\{\emptyset\})$、$\mathcal{P}\bigl(\mathcal{P}(\{\emptyset\})\bigr)$
   2. $A = \{0, 1\}$、$B = \{1, 2\}$ としたときの $A \times B$、$B \times A$、および $(A \times B) \cap (B \times A)$

2. 任意の[集合](@def-02-01-set-and-membership) $A, B$ に対し、[べき集合](@def-02-03-power-set)と[和集合](@def-02-02-union-intersection)・[差集合](@def-02-02-difference)に関する次の2つの問いに答えよ。
   1. $\mathcal{P}(A \cup B) = \mathcal{P}(A) \cup \mathcal{P}(B) \;\Leftrightarrow\; (A \subseteq B \lor B \subseteq A)$ が成り立つことを証明せよ。
   2. $\mathcal{P}(A \setminus B) \subseteq \bigl(\mathcal{P}(A) \setminus \mathcal{P}(B)\bigr) \cup \{\emptyset\}$ が成り立つことを証明し、逆の包含が一般には成り立たないことを具体的な反例によって示せ。

3. （[べき集合](@def-02-03-power-set)の元の個数）$n \in \mathbb{N}_0$ とし、相異なる $n$ 個の元からなる[集合](@def-02-01-set-and-membership) $A$（$n = 0$ のときは $A = \emptyset$）を考える。このとき、$\mathcal{P}(A)$ に属する元の個数は $2^n$ 個であることを[数学的帰納法](@prp-01-04-mathematical-induction)を用いて示せ。（※「有限集合の元の個数」の厳密な定義は第5章に譲り、ここでは素朴な個数の数え上げとして確認してよい。）

4. 任意の[集合](@def-02-01-set-and-membership) $A, B$ に対し、次の同値性を証明せよ。
   $$A \times B = B \times A \;\Leftrightarrow\; (A = B \lor A = \emptyset \lor B = \emptyset)$$

5. 任意の[集合](@def-02-01-set-and-membership) $A, B, C, D$ に対し、次の2つの主張を証明せよ。
   1. $(A \times B) \cup (C \times D) \subseteq (A \cup C) \times (B \cup D)$
   2. $(A \times B) \setminus (C \times D) = \bigl((A \setminus C) \times B\bigr) \cup \bigl(A \times (B \setminus D)\bigr)$

6. （応用）次の2つの問いに答えよ。
   1. 任意の自然数 $n \in \mathbb{N}$ と任意の[集合](@def-02-01-set-and-membership) $A_1, \dots, A_n$、$B_1, \dots, B_n$ に対し、
      $$\bigl(\forall i \in \{1, \dots, n\},\; A_i \subseteq B_i\bigr) \;\Rightarrow\; A_1 \times \dots \times A_n \subseteq B_1 \times \dots \times B_n$$
      が成り立つことを、$n$ に関する[数学的帰納法](@prp-01-04-mathematical-induction)を用いて証明せよ。
   2. [クラトフスキーの順序対の定義](@def-02-03-ordered-pair)の代わりに、任意の対象 $a, b$ に対して $\langle a, b \rangle = \{a, \{b\}\}$ と定義したとする。この定義では[順序対](@def-02-03-ordered-pair)の相等条件「$\langle a, b \rangle = \langle c, d \rangle \Leftrightarrow (a = c \land b = d)$」が一般には成り立たないことを、具体的な反例を挙げて示せ。

::: {.callout-tip collapse="true"}
## ヒント・解答方針

**問1**

* (1)
  * $\mathcal{P}(\emptyset) = \{\emptyset\}$（元は 1 個）。
  * $\mathcal{P}(\{\emptyset\}) = \{\emptyset, \{\emptyset\}\}$（元は 2 個）。
  * $\mathcal{P}(\mathcal{P}(\{\emptyset\})) = \mathcal{P}(\{\emptyset, \{\emptyset\}\}) = \bigl\{\emptyset,\; \{\emptyset\},\; \{\{\emptyset\}\},\; \{\emptyset, \{\emptyset\}\}\bigr\}$（元は 4 個）。
* (2)
  * $A \times B = \{(0, 1),\, (0, 2),\, (1, 1),\, (1, 2)\}$
  * $B \times A = \{(1, 0),\, (1, 1),\, (2, 0),\, (2, 1)\}$
  * $(A \times B) \cap (B \times A) = \{(1, 1)\}$（[直積どうしの共通部分](@thm-02-03-cartesian-product-operations)より $(A \cap B) \times (B \cap A) = \{1\} \times \{1\} = \{(1, 1)\}$ とも一致する）。

**問2**

* (1)
  * **（$\Leftarrow$）:** $A \subseteq B \lor B \subseteq A$ と仮定し[場合分け](@thm-01-04-inference-laws)する。$A \subseteq B$ のとき、[包含関係の同値な特徴づけ](@prp-02-02-subset-equivalences)より $A \cup B = B$、また[べき集合の単調性](@prp-02-03-power-set-basic)より $\mathcal{P}(A) \subseteq \mathcal{P}(B)$ ゆえ再び[包含関係の同値な特徴づけ](@prp-02-02-subset-equivalences)より $\mathcal{P}(A) \cup \mathcal{P}(B) = \mathcal{P}(B) = \mathcal{P}(A \cup B)$ である。$B \subseteq A$ のときも同様に $\mathcal{P}(A) \cup \mathcal{P}(B) = \mathcal{P}(A) = \mathcal{P}(A \cup B)$ である。
  * **（$\Rightarrow$）:** $\mathcal{P}(A \cup B) = \mathcal{P}(A) \cup \mathcal{P}(B)$ と仮定する。[べき集合の非空性](@prp-02-03-power-set-basic)より $A \cup B \in \mathcal{P}(A \cup B)$ であるから、仮定より $A \cup B \in \mathcal{P}(A) \cup \mathcal{P}(B)$、すなわち $A \cup B \in \mathcal{P}(A)$ または $A \cup B \in \mathcal{P}(B)$ である。
    * $A \cup B \in \mathcal{P}(A)$ のとき：$A \cup B \subseteq A$ であり、$B \subseteq A \cup B$（[和・交と包含関係](@prp-02-02-inclusion-and-operations)）と推移律より $B \subseteq A$ を得る。
    * $A \cup B \in \mathcal{P}(B)$ のとき：$A \cup B \subseteq B$ であり、$A \subseteq A \cup B$ と推移律より $A \subseteq B$ を得る。
    いずれにせよ $A \subseteq B \lor B \subseteq A$ が成り立つ。
* (2)
  * **証明:** 任意の $X \in \mathcal{P}(A \setminus B)$ をとる。[べき集合の定義](@def-02-03-power-set)より $X \subseteq A \setminus B$ である。$X = \emptyset$ のときと $X \neq \emptyset$ のときに[場合分け](@thm-01-04-inference-laws)する。
    * $X = \emptyset$ のとき：$X \in \{\emptyset\}$ であるから $X \in (\mathcal{P}(A) \setminus \mathcal{P}(B)) \cup \{\emptyset\}$。
    * $X \neq \emptyset$ のとき：まず $A \setminus B \subseteq A$（[差集合の包含関係](@prp-02-02-inclusion-and-operations)）と推移律より $X \subseteq A$ すなわち $X \in \mathcal{P}(A)$ である。次に $X \notin \mathcal{P}(B)$ を[背理法](@thm-01-04-inference-laws)で示す。もし $X \in \mathcal{P}(B)$ すなわち $X \subseteq B$ と仮定すると、$X \neq \emptyset$ よりある元 $x_0 \in X$ が存在し、$X \subseteq A \setminus B$ より $x_0 \notin B$ となる一方、$X \subseteq B$ より $x_0 \in B$ となり[矛盾](@def-01-02-tautology-contradiction)する。よって $X \notin \mathcal{P}(B)$ である。したがって $X \in \mathcal{P}(A) \setminus \mathcal{P}(B) \subseteq (\mathcal{P}(A) \setminus \mathcal{P}(B)) \cup \{\emptyset\}$ を得る。
  * **逆の不成立反例:** $A = \{1, 2\}$、$B = \{2\}$ とする。すると $A \setminus B = \{1\}$ より $\mathcal{P}(A \setminus B) = \{\emptyset, \{1\}\}$ である。一方、$X = \{1, 2\}$ は $X \subseteq A$ かつ $X \nsubseteq B$（$1 \in X, 1 \notin B$）であるため $X \in \mathcal{P}(A) \setminus \mathcal{P}(B)$ であるが、$2 \in X$ かつ $2 \notin A \setminus B$ より $X \notin \mathcal{P}(A \setminus B)$ である。

**問3**

* $n = 0$ のとき $A = \emptyset$ であり、@exm-02-03-power-sets の (1) より $\mathcal{P}(\emptyset) = \{\emptyset\}$ の元の個数は $1 = 2^0$ 個である。
* 次に $n \in \mathbb{N}$ に対して帰納法を適用する（$n = 1$ のときは $A = \{a_1\}$ に対し $\mathcal{P}(A) = \{\emptyset, \{a_1\}\}$ で $2 = 2^1$ 個）。ある $k \in \mathbb{N}$ について相異なる $k$ 個の元からなる[集合](@def-02-01-set-and-membership)の[べき集合](@def-02-03-power-set)の元の個数が $2^k$ 個であると仮定し、相異なる $k + 1$ 個の元からなる[集合](@def-02-01-set-and-membership) $A = \{a_1, \dots, a_k, a_{k+1}\}$ を考える。
* $A' = \{a_1, \dots, a_k\}$ とおくと、$\mathcal{P}(A)$ の各元 $X \subseteq A$ は $a_{k+1} \notin X$ か $a_{k+1} \in X$ かのちょうど一方のみを満たす。よって $\mathcal{P}(A) = \mathcal{A}_0 \cup \mathcal{A}_1$ かつ $\mathcal{A}_0 \cap \mathcal{A}_1 = \emptyset$ と分解できる。ここで
  $$\mathcal{A}_0 = \{X \in \mathcal{P}(A) \mid a_{k+1} \notin X\} = \mathcal{P}(A'), \qquad \mathcal{A}_1 = \{X \in \mathcal{P}(A) \mid a_{k+1} \in X\}$$
  である。
* 帰納法の仮定より $\mathcal{A}_0 = \mathcal{P}(A')$ の元の個数は $2^k$ 個である。
* また、$\mathcal{A}_1$ の元 $X$ は $Y = X \setminus \{a_{k+1}\} \in \mathcal{P}(A')$ を用いて $X = Y \cup \{a_{k+1}\}$ と表せ、逆に任意の $Y \in \mathcal{P}(A')$ に対して $Y \cup \{a_{k+1}\} \in \mathcal{A}_1$ である。さらに $Y_1, Y_2 \in \mathcal{P}(A')$ に対し $Y_1 \cup \{a_{k+1}\} = Y_2 \cup \{a_{k+1}\}$ ならば、$a_{k+1} \notin Y_1, Y_2$ より両辺から $\{a_{k+1}\}$ を除いた[差集合](@def-02-02-difference)をとることで $Y_1 = Y_2$ を得る。したがって $\mathcal{A}_1$ の元は $\mathcal{P}(A')$ の元と過不足なく一対一に対応し、やはり $2^k$ 個である。
* $\mathcal{A}_0$ と $\mathcal{A}_1$ は[互いに素](@def-02-02-union-intersection)であるから、$\mathcal{P}(A)$ の元の個数は $2^k + 2^k = 2^{k+1}$ 個となる。

**問4**

* **（$\Leftarrow$）:** $A = B \lor A = \emptyset \lor B = \emptyset$ と仮定し[場合分け](@thm-01-04-inference-laws)する。
  * $A = B$ のとき：$A \times B = A \times A = B \times A$。
  * $A = \emptyset$ のとき：[直積の空集合条件](@prp-02-03-cartesian-product-empty-and-subset)より $A \times B = \emptyset = B \times A$。
  * $B = \emptyset$ のとき：同様に $A \times B = \emptyset = B \times A$。
* **（$\Rightarrow$）:** $A \times B = B \times A$ と仮定する。$A = \emptyset \lor B = \emptyset$ の場合と、その[否定](@def-01-01-negation)である $A \neq \emptyset \land B \neq \emptyset$ の場合（[排中律](@thm-01-02-basic-laws)とド・モルガンの法則）に分ける。
  * $A = \emptyset \lor B = \emptyset$ のときは結論が直ちに成り立つ。
  * $A \neq \emptyset \land B \neq \emptyset$ のときは、[非空直積の相等条件](@prp-02-03-cartesian-product-empty-and-subset)を $C = B, D = A$ として仮定 $A \times B = B \times A$ に適用すれば、$A = B \land B = A$、特に $A = B$ を得る。よって結論が成り立つ。

**問5**

* (1) [和・交と包含関係](@prp-02-02-inclusion-and-operations)より $A \subseteq A \cup C$、$B \subseteq B \cup D$、$C \subseteq A \cup C$、$D \subseteq B \cup D$ が成り立つ。したがって[直積の単調性](@prp-02-03-cartesian-product-empty-and-subset)より
  $$A \times B \subseteq (A \cup C) \times (B \cup D), \qquad C \times D \subseteq (A \cup C) \times (B \cup D)$$
  を得る。よって任意の $p \in (A \times B) \cup (C \times D)$ に対し、[場合分けの原理](@thm-01-04-inference-laws)から $p \in (A \cup C) \times (B \cup D)$ となり、包含が成り立つ。
* (2) [双方向包含](@prp-02-01-inclusion-properties)を用いる。
  * **（$\subseteq$）:** 任意の $p \in (A \times B) \setminus (C \times D)$ をとる。$p \in A \times B$ よりある $a \in A, b \in B$ が存在して $p = (a, b)$ であり、さらに $(a, b) \notin C \times D$ である。@eq-02-03-pair-membership の[否定](@def-01-01-negation)とド・モルガンの法則より $a \notin C \lor b \notin D$ を得る。[場合分け](@thm-01-04-inference-laws)を行う。
    * $a \notin C$ のとき：$a \in A \setminus C$ かつ $b \in B$ より $p = (a, b) \in (A \setminus C) \times B$。
    * $b \notin D$ のとき：$a \in A$ かつ $b \in B \setminus D$ より $p = (a, b) \in A \times (B \setminus D)$。
    いずれにせよ $p \in \bigl((A \setminus C) \times B\bigr) \cup \bigl(A \times (B \setminus D)\bigr)$ である。
  * **（$\supseteq$）:** 任意の $p \in \bigl((A \setminus C) \times B\bigr) \cup \bigl(A \times (B \setminus D)\bigr)$ をとり[場合分け](@thm-01-04-inference-laws)する。
    * $p \in (A \setminus C) \times B$ のとき：ある $a \in A \setminus C$ と $b \in B$ で $p = (a, b)$ と書ける。$a \in A, b \in B$ より $p \in A \times B$ であり、$a \notin C$ より @eq-02-03-pair-membership から $p \notin C \times D$ である。よって $p \in (A \times B) \setminus (C \times D)$。
    * $p \in A \times (B \setminus D)$ のとき：ある $a \in A$ と $b \in B \setminus D$ で $p = (a, b)$ と書ける。$a \in A, b \in B$ より $p \in A \times B$ であり、$b \notin D$ より $p \notin C \times D$ である。よって $p \in (A \times B) \setminus (C \times D)$。
  * （別解：任意の[集合](@def-02-01-set-and-membership) $X, Y$ で成り立つ $X \setminus Y = X \setminus (X \cap Y)$、[直積どうしの共通部分](@thm-02-03-cartesian-product-operations)および交換法則による $(A \times B) \cap (C \times D) = (A \cap C) \times (B \cap D) = (C \times B) \cap (A \times D)$、[ド・モルガンの法則（差集合形）](@thm-02-02-demorgan)、および[直積と差集合の分配法則](@thm-02-03-cartesian-product-operations)を順に適用すれば、
    $$\begin{aligned}
    (A \times B) \setminus (C \times D)
    &= (A \times B) \setminus \bigl((A \times B) \cap (C \times D)\bigr) \\
    &= (A \times B) \setminus \bigl((C \times B) \cap (A \times D)\bigr) \\
    &= \bigl((A \times B) \setminus (C \times B)\bigr) \cup \bigl((A \times B) \setminus (A \times D)\bigr) \\
    &= \bigl((A \setminus C) \times B\bigr) \cup \bigl(A \times (B \setminus D)\bigr)
    \end{aligned}$$
    と代数変形のみで導くこともできる。）

**問6**

* (1) $n \in \mathbb{N}$ に関する[数学的帰納法](@prp-01-04-mathematical-induction)を用いる。
  * **基底段階（$n = 1$）:** $\prod_{i=1}^{1} A_i = A_1$、$\prod_{i=1}^{1} B_i = B_1$ であるから、$A_1 \subseteq B_1 \Rightarrow A_1 \subseteq B_1$ はそのまま成り立つ。
  * **帰納段階:** ある $k \in \mathbb{N}$ で主張が成り立つと仮定する。$A_1, \dots, A_{k+1}$ および $B_1, \dots, B_{k+1}$ が $\forall i \in \{1, \dots, k + 1\},\; A_i \subseteq B_i$ を満たすとする。特に $\forall i \in \{1, \dots, k\},\; A_i \subseteq B_i$ であるから、帰納法の仮定より $A_1 \times \dots \times A_k \subseteq B_1 \times \dots \times B_k$ を得る。これと $A_{k+1} \subseteq B_{k+1}$ に[直積の単調性](@prp-02-03-cartesian-product-empty-and-subset)を適用し、@eq-02-03-finite-product を用いると、
    $$A_1 \times \dots \times A_{k+1} = (A_1 \times \dots \times A_k) \times A_{k+1} \subseteq (B_1 \times \dots \times B_k) \times B_{k+1} = B_1 \times \dots \times B_{k+1}$$
    を得る。よって $n = k + 1$ でも成り立ち、すべての $n \in \mathbb{N}$ で証明された。
* (2) 反例として $a = \{2\}$、$b = 1$、$c = \{1\}$、$d = 2$ をとる。すると[外延性の原理](@def-02-01-set-equality)より
  $$\langle a, b \rangle = \bigl\{\{2\},\; \{1\}\bigr\} = \bigl\{\{1\},\; \{2\}\bigr\} = \langle c, d \rangle$$
  が成り立つ。一方、$2 \in \{2\} = a$ かつ $2 \notin \{1\} = c$ であるから $a \neq c$（また $1 \neq 2$ より $b \neq d$）である。したがって $\langle a, b \rangle = \langle c, d \rangle$ であっても $a = c \land b = d$ は成り立たない。
:::
