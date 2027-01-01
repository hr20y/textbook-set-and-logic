## 集合の演算

### 導入

前節では、[集合](@def-02-01-set-and-membership)と元、[帰属関係](@def-02-01-set-and-membership) $\in$、[外延性の原理](@def-02-01-set-equality)、[部分集合と真部分集合](@def-02-01-subset)、および[空集合](@def-02-01-empty-set) $\emptyset$を厳密に導入した。また、[述語と部分集合の対応](@prp-02-01-predicate-and-subset)によって、[述語](@def-01-03-predicate)の間の[含意](@def-01-01-implication) $P(x) \Rightarrow Q(x)$ や[同値](@def-01-01-biconditional) $P(x) \Leftrightarrow Q(x)$ が、それぞれ[集合](@def-02-01-set-and-membership)の[包含関係](@def-02-01-subset) $A \subseteq B$ や相等 $A = B$ に対応することを確認した。

本節では、与えられた[集合](@def-02-01-set-and-membership)から新しい[集合](@def-02-01-set-and-membership)を構成するための4つの基本演算——**和集合**（$\cup$）、**共通部分**（$\cap$）、**差集合**（$\setminus$）、および**補集合**（$(\cdot)^c$）——を厳密に定義する。これらの演算は、第1章で学んだ命題論理の結合子（$\lor, \land, \neg$）および[恒真命題](@def-01-02-tautology-contradiction)・[矛盾](@def-01-02-tautology-contradiction)（$\top, \bot$）と鏡写しの対応関係にある。この対応関係と 2.1 節の[外延性の原理](@def-02-01-set-equality)・[双方向包含](@prp-02-01-inclusion-properties)を用いることで、**集合演算の基本法則**と**ド・モルガンの法則**を、直感的な図に頼ることなく論理の飛躍なしに証明できることを確かめる。

---

### 和集合・共通部分・差集合

まず、全体集合を固定せずに任意の2つの[集合](@def-02-01-set-and-membership) $A, B$ に対して定義できる3つの演算——和集合・共通部分・差集合——を導入する。

::: {#def-02-02-union-intersection}
## 和集合・共通部分・互いに素
2つの[集合](@def-02-01-set-and-membership) $A, B$ に対し、以下の[集合](@def-02-01-set-and-membership)を定義する。

1. **和集合（union、結び）:** $A$ または $B$ の少なくとも一方に属する元全体からなる[集合](@def-02-01-set-and-membership)を $A$ と $B$ の**和集合**といい、$A \cup B$ と書く。すなわち、任意の対象 $x$ に対して
   $$x \in A \cup B \;\Leftrightarrow\; (x \in A \lor x \in B)$$ {#eq-02-02-union}
   が成り立つ[集合](@def-02-01-set-and-membership)である。
2. **共通部分（intersection、交わり・積[集合](@def-02-01-set-and-membership)）:** $A$ と $B$ の双方に属する元全体からなる[集合](@def-02-01-set-and-membership)を $A$ と $B$ の**共通部分**といい、$A \cap B$ と書く。すなわち、任意の対象 $x$ に対して
   $$x \in A \cap B \;\Leftrightarrow\; (x \in A \land x \in B)$$ {#eq-02-02-intersection}
   が成り立つ[集合](@def-02-01-set-and-membership)である。
3. **互いに素（disjoint）:** $A \cap B = \emptyset$ であるとき、すなわち $A$ と $B$ が共通の元を1つももたないとき、$A$ と $B$ は**互いに素**であるという。
:::

[選言](@def-01-01-disjunction) $\lor$ は 1.1 節の[選言の定義](@def-01-01-disjunction)で定義した通り包括的選言であるため、$x \in A$ と $x \in B$ の**両方**を満たす元 $x$ も[和集合](@def-02-02-union-intersection) $A \cup B$ に属する。なお、[共通部分](@def-02-02-union-intersection) $A \cap B$ は内包的記法（@eq-02-01-set-builder）によって $A \cap B = \{x \in A \mid x \in B\}$ と表すことができる。一方、全体集合を固定しない任意の2つの[集合](@def-02-01-set-and-membership) $A, B$ に対して[和集合](@def-02-02-union-intersection) $A \cup B$ が1つの[集合](@def-02-01-set-and-membership)として存在することは、本書でも認める集合論の基本的な構成原理である（任意の集合族への一般化は 2.4 節で扱う）。また、2つの[集合](@def-02-01-set-and-membership) $A, B$ がともに既知の[集合](@def-02-01-set-and-membership) $U$ の[部分集合](@def-02-01-subset)であるときには、
$$A \cup B = \{x \in U \mid x \in A \lor x \in B\}, \qquad A \cap B = \{x \in U \mid x \in A \land x \in B\}$$
と書くこともできる。

::: {#def-02-02-difference}
## 差集合
2つの[集合](@def-02-01-set-and-membership) $A, B$ に対し、$A$ に属し、かつ $B$ には属さない元全体からなる[集合](@def-02-01-set-and-membership)を $A$ から $B$ を除いた**差集合**（set difference、相対補集合）といい、$A \setminus B$ と書く。すなわち、内包的記法で
$$A \setminus B = \{x \in A \mid x \notin B\}$$
と定め、任意の対象 $x$ に対して
$$x \in A \setminus B \;\Leftrightarrow\; (x \in A \land x \notin B)$$ {#eq-02-02-difference}
が成り立つ。
:::

[差集合](@def-02-02-difference) $A \setminus B$ の定義では、**$B \subseteq A$ であることは仮定していない**。$B$ の中に $A$ に属さない元が含まれていても差し支えなく、そのような元は $A \setminus B$ の構成に影響しない。なお、文献によっては[差集合](@def-02-02-difference)を $A - B$ と表記することもあるが、本書では数の減算や代数的演算との混同を避けるため $A \setminus B$ で統一する。

::: {#exm-02-02-basic-operations}
## 和集合・共通部分・差集合の具体例
1. **有限集合の演算:** $A = \{1, 2, 3, 4\}$、$B = \{3, 4, 5, 6\}$ とすると、各定義（@eq-02-02-union〜@eq-02-02-difference）より
   $$\begin{aligned}
   A \cup B &= \{1, 2, 3, 4, 5, 6\}, & A \cap B &= \{3, 4\}, \\
   A \setminus B &= \{1, 2\}, & B \setminus A &= \{5, 6\}
   \end{aligned}$$
   である。$1 \in A \setminus B$ かつ $1 \notin B \setminus A$ より $A \setminus B \neq B \setminus A$ であり、[差集合](@def-02-02-difference)については一般には交換法則が成り立たない。
2. **倍数の[集合](@def-02-01-set-and-membership)と[互いに素](@def-02-02-union-intersection)な[集合](@def-02-01-set-and-membership):** 整数全体の[集合](@def-02-01-set-and-membership) $\mathbb{Z}$ の[部分集合](@def-02-01-subset)として
   $$E = \{n \in \mathbb{Z} \mid n \text{ は偶数}\}, \quad O = \{n \in \mathbb{Z} \mid n \text{ は奇数}\}, \quad T = \{n \in \mathbb{Z} \mid n \text{ は } 3 \text{ の倍数}\}$$
   を考える。
   * 任意の整数は偶数または奇数のいずれか一方のみであるから、$E \cup O = \mathbb{Z}$ かつ $E \cap O = \emptyset$（すなわち $E$ と $O$ は[互いに素](@def-02-02-union-intersection)）である。また $E \setminus O = E$、$\mathbb{Z} \setminus E = O$ である。
   * $E \cap T = \{n \in \mathbb{Z} \mid n \text{ は偶数かつ } 3 \text{ の倍数}\} = \{n \in \mathbb{Z} \mid n \text{ は } 6 \text{ の倍数}\}$ である。
   * $E \setminus T = \{n \in \mathbb{Z} \mid n \text{ は偶数かつ } 3 \text{ の倍数でない}\}$ であり、たとえば $2, 4 \in E \setminus T$ だが $6 \notin E \setminus T$ である。
3. **数体系の[差集合](@def-02-02-difference):** $\mathbb{N}_0 \setminus \mathbb{N} = \{0\}$ である。また $\mathbb{R} \setminus \mathbb{Q}$ は無理数全体の[集合](@def-02-01-set-and-membership)である。
:::

---

### 全体集合と補集合

「$A$ に属さない元全体」を考えたいとき、対象の範囲をあらかじめ決めずに「$x \notin A$ を満たすすべての対象 $x$ の集まり」を無制限に[集合](@def-02-01-set-and-membership)とみなすことはできない。実際、2.1 節のコラムおよび演習問題 6 で確認したように、「すべての[集合](@def-02-01-set-and-membership)を元として含む[集合](@def-02-01-set-and-membership)」はラッセルのパラドックスにより存在せず、もし $A = \emptyset$ に対して制限なしの補集合が存在すれば、それがすべての対象を含む[集合](@def-02-01-set-and-membership)となって[矛盾](@def-01-02-tautology-contradiction)してしまう。

そのため、補集合は必ず**議論の土台となる[集合](@def-02-01-set-and-membership)（全体集合）を1つ固定したうえで**、その中での[差集合](@def-02-02-difference)として定義する。

::: {#def-02-02-universal-and-complement}
## 全体集合と補集合
ある議論において、考察の対象となる元すべてを含む[集合](@def-02-01-set-and-membership) $U$ をあらかじめ1つ固定するとき、この $U$ を**全体集合**（universal set）という。

全体集合 $U$ の[部分集合](@def-02-01-subset) $A \subseteq U$ に対し、[差集合](@def-02-02-difference) $U \setminus A$ を $U$ に関する $A$ の**補集合**（complement）といい、$A^c$ と書く。すなわち、
$$A^c = U \setminus A = \{x \in U \mid x \notin A\}$$ {#eq-02-02-complement}
である。任意の対象 $x$ に対しては
$$x \in A^c \;\Leftrightarrow\; (x \in U \land x \notin A)$$
が成り立ち、特に全体集合の元 $x \in U$ に限定すれば
$$x \in A^c \;\Leftrightarrow\; x \notin A$$ {#eq-02-02-complement-in-u}
が成り立つ。
:::

::: {.callout-note}
## 補集合の表記と全体集合への依存性
[補集合](@def-02-02-universal-and-complement)の記号としては、文献によって $\overline{A}$、$\complement_U A$、$A'$ なども用いられる。本書では、後の分野（位相空間論の閉包 $\overline{A}$ や複素共役など）との衝突を避けるため **$A^c$** を標準記号とし、どの[全体集合](@def-02-02-universal-and-complement)に対する[補集合](@def-02-02-universal-and-complement)であるかを明示したいときには **$U \setminus A$** と書く。

重要なのは、**[補集合](@def-02-02-universal-and-complement) $A^c$ は[集合](@def-02-01-set-and-membership) $A$ のみで決まるのではなく、[全体集合](@def-02-02-universal-and-complement) $U$ の選び方に本質的に依存する**という点である。したがって、$A^c$ という記号を用いる際には、議論の前提となる[全体集合](@def-02-02-universal-and-complement) $U$ が何であるかを常に明確にしておかなければならない。
:::

::: {#exm-02-02-complement-dependence}
## 全体集合の選び方による補集合の変化
1. 同じ[集合](@def-02-01-set-and-membership) $A = \{1, 2\}$ であっても、[全体集合](@def-02-02-universal-and-complement) $U$ の選び方によって $A^c = U \setminus A$ はまったく異なる[集合](@def-02-01-set-and-membership)になる。
   * $U = \{1, 2, 3, 4\}$ とすると、$A^c = U \setminus A = \{3, 4\}$ である。
   * $U = \mathbb{N} = \{1, 2, 3, \dots\}$ とすると、$A^c = \mathbb{N} \setminus A = \{3, 4, 5, \dots\}$ である。
   * $U = \mathbb{N}_0 = \{0, 1, 2, \dots\}$ とすると、$A^c = \mathbb{N}_0 \setminus A = \{0, 3, 4, 5, \dots\}$ である。
2. 偶数全体の[集合](@def-02-01-set-and-membership) $E = \{2k \mid k \in \mathbb{Z}\}$ についても同様である。
   * [全体集合](@def-02-02-universal-and-complement)を $U = \mathbb{Z}$ とすれば、$E^c = \mathbb{Z} \setminus E$ は奇数全体の[集合](@def-02-01-set-and-membership)である。
   * [全体集合](@def-02-02-universal-and-complement)を $U = \mathbb{R}$ とすれば、$E^c = \mathbb{R} \setminus E$ は奇数だけでなく $\frac{1}{2}$ や $\sqrt{2}$ などの非整数も含む[集合](@def-02-01-set-and-membership)となる。
:::

これまでに定義した4つの基本演算（$A \cup B, A \cap B, A \setminus B, A^c$）を、平面上の領域の重なりで表す**ベン図**（Venn diagram）と、対応する帰属条件の論理式とあわせて @fig-02-02-basic-operations に示す。

![4つの基本集合演算のベン図と対応する論理条件](../../assets/figures/fig-02-02-basic-operations.svg){#fig-02-02-basic-operations}

<!-- FIGURE_SPEC
id: fig-02-02-basic-operations
output: assets/figures/fig-02-02-basic-operations.svg
type: svg
size: 880x560
description: |
  2x2 の4パネル構成で、全体集合 U を表す長方形の枠内に集合 A, B のベン図（2つの重なり合う円、ただし補集合パネルは1つの円 A）を描き、4つの基本集合演算の塗りつぶし領域と対応する論理条件を対比する。
  左上パネル「和集合 A ∪ B」:
    枠 U 内に重なり合う円 A, B を描き、A と B の内部全体（重なり部分も含む）を淡い青で塗りつぶす。
    下部キャプション: "x ∈ A ∪ B  ⇔  x ∈ A ∨ x ∈ B"
  右上パネル「共通部分 A ∩ B」:
    枠 U 内に重なり合う円 A, B を描き、A と B の重なり部分のみを淡い緑で塗りつぶす。
    下部キャプション: "x ∈ A ∩ B  ⇔  x ∈ A ∧ x ∈ B"
  左下パネル「差集合 A \ B」:
    枠 U 内に重なり合う円 A, B を描き、A のうち B と重ならない三日月形部分のみを淡い橙で塗りつぶす。
    下部キャプション: "x ∈ A \ B  ⇔  x ∈ A ∧ x ∉ B"
  右下パネル「補集合 A^c = U \ A」:
    枠 U 内に円 A を描き、枠 U の内側で円 A の外側全体を淡い紫で塗りつぶす（円 A の内部は白抜き）。
    下部キャプション: "x ∈ A^c  ⇔  x ∈ U ∧ x ∉ A（U に依存）"
  各パネルの右上隅に全体集合ラベル "U"、各円に明確なラベル "A"（および "B"）を配置する。
labels:
  - "和集合 A ∪ B"
  - "共通部分 A ∩ B"
  - "差集合 A \\ B"
  - "補集合 A^c = U \\ A"
  - "U"
  - "A"
  - "B"
  - "x ∈ A ∪ B ⇔ x ∈ A ∨ x ∈ B"
  - "x ∈ A ∩ B ⇔ x ∈ A ∧ x ∈ B"
  - "x ∈ A \\ B ⇔ x ∈ A ∧ x ∉ B"
  - "x ∈ A^c ⇔ x ∈ U ∧ x ∉ A"
style_notes: "白背景、クリーンな学術図表スタイル。各パネルは角丸の薄い枠で区切り、塗りつぶしは視認性のよいパステル調（青・緑・橙・紫）、円の輪郭線は濃いグレーまたは黒でくっきり描く。数式記号と日本語ラベルが重ならないよう十分な余白を確保する。"
-->

::: {.callout-note}
## ベン図による直感的理解と数学的証明の区別
@fig-02-02-basic-operations のようなベン図は、集合演算の意味を視覚的に把握したり、ある等式や[包含関係](@def-02-01-subset)が成り立ちそうかどうかを予想したり、反例となる領域の配置を探したりするうえで非常に強力な道具である。

しかし、**ベン図はあくまで直感的理解のための補助であり、数学的証明そのものにはならない**。その理由は次の通りである。

1. 描いた図が特定の配置（たとえば $A$ と $B$ が必ず交わる場合など）に暗黙に依存している可能性があり、[空集合](@def-02-01-empty-set)を含む場合や一般の[集合](@def-02-01-set-and-membership)すべてを網羅した論理的根拠にはならない。
2. 関わる[集合](@def-02-01-set-and-membership)が 4 個以上になると、すべての領域の組み合わせを単純な円で平面上に描き分けること自体が困難になり、さらに 2.4 節で扱う無限個の[集合](@def-02-01-set-and-membership)の演算にはベン図を直接描くことすらできない。

したがって、[集合](@def-02-01-set-and-membership)の等式 $X = Y$ や[包含関係](@def-02-01-subset) $X \subseteq Y$ を**証明**するときは、必ず[外延性の原理](@def-02-01-set-equality)、[双方向包含](@prp-02-01-inclusion-properties)、および既知の定義と論理法則に基づいて論証する。
:::

---

### 命題論理との対応と集合演算の基本法則

ここまでの定義を第1章の命題論理と並べると、[全体集合](@def-02-02-universal-and-complement) $U$ を1つ固定したもとで、$U$ の[部分集合](@def-02-01-subset) $A, B$ と[述語](@def-01-03-predicate) $P(x)$：「$x \in A$」、$Q(x)$：「$x \in B$」の間には、@tbl-02-02-logic-set-correspondence に示す明確な対応関係が成立している。

| 命題論理（第1章） | 集合論（2.1〜2.2 節） | 帰属条件・意味の対応（$x \in U$） |
|:---:|:---:|:---|
| [選言](@def-01-01-disjunction) $P \lor Q$ | [和集合](@def-02-02-union-intersection) $A \cup B$ | $x \in A \cup B \Leftrightarrow (x \in A \lor x \in B)$ |
| [連言](@def-01-01-conjunction) $P \land Q$ | [共通部分](@def-02-02-union-intersection) $A \cap B$ | $x \in A \cap B \Leftrightarrow (x \in A \land x \in B)$ |
| [否定](@def-01-01-negation) $\neg P$ | [補集合](@def-02-02-universal-and-complement) $A^c$ | $x \in A^c \Leftrightarrow \neg(x \in A)$（$x \in U$） |
| [連言](@def-01-01-conjunction)と[否定](@def-01-01-negation) $P \land \neg Q$ | [差集合](@def-02-02-difference) $A \setminus B$ | $x \in A \setminus B \Leftrightarrow (x \in A \land \neg(x \in B))$ |
| [恒真命題](@def-01-02-tautology-contradiction) $\top$ | [全体集合](@def-02-02-universal-and-complement) $U$ | $x \in U$ は変域 $U$ 上でつねに真 |
| [矛盾](@def-01-02-tautology-contradiction) $\bot$ | [空集合](@def-02-01-empty-set) $\emptyset$ | $x \in \emptyset$ は任意の対象 $x$ に対してつねに偽 |
| [含意](@def-01-01-implication) $P \Rightarrow Q$ | [包含関係](@def-02-01-subset) $A \subseteq B$ | $A \subseteq B \Leftrightarrow \forall x \in U,\; (x \in A \Rightarrow x \in B)$ |
| [同値](@def-01-01-biconditional) $P \Leftrightarrow Q$ | 相等 $A = B$ | $A = B \Leftrightarrow \forall x \in U,\; (x \in A \Leftrightarrow x \in B)$ |

: 命題論理と集合演算・関係の対応表 {#tbl-02-02-logic-set-correspondence}

この対応関係により、第1章の[命題論理の基本法則](@thm-01-02-basic-laws)の各法則は、そのまま集合演算の基本法則へと翻訳される。

::: {#thm-02-02-basic-laws}
## 集合演算の基本法則
任意の[集合](@def-02-01-set-and-membership) $A, B, C$ に対し、以下の (1)〜(5) および (6)・(7) の[空集合](@def-02-01-empty-set) $\emptyset$ に関する等式が成り立つ。さらに、[全体集合](@def-02-02-universal-and-complement) $U$ を固定し $A \subseteq U$ とするとき、(6)・(7) の $U$ に関する等式および (8)・(9) も成り立つ。

1. **べき等律:** $A \cup A = A$、$A \cap A = A$
2. **交換法則:** $A \cup B = B \cup A$、$A \cap B = B \cap A$
3. **結合法則:** $(A \cup B) \cup C = A \cup (B \cup C)$、$(A \cap B) \cap C = A \cap (B \cap C)$
4. **分配法則:**
   $$A \cap (B \cup C) = (A \cap B) \cup (A \cap C), \qquad A \cup (B \cap C) = (A \cup B) \cap (A \cup C)$$
5. **吸収法則:** $A \cap (A \cup B) = A$、$A \cup (A \cap B) = A$
6. **同一律:** $A \cup \emptyset = A$、$A \cap U = A$（$A \subseteq U$）
7. **支配律:** $A \cap \emptyset = \emptyset$、$A \cup U = U$（$A \subseteq U$）
8. **補元法則（$A \subseteq U$）:** $A \cup A^c = U$、$A \cap A^c = \emptyset$、$\emptyset^c = U$、$U^c = \emptyset$
9. **二重補集合の法則（$A \subseteq U$）:** $(A^c)^c = A$
:::

::: {.proof}
任意の対象 $x$ を固定し、[外延性の原理](@def-02-01-set-equality)および[双方向包含](@prp-02-01-inclusion-properties)と、[命題論理の基本法則](@thm-01-02-basic-laws)・[論理的同値の基本性質](@prp-01-02-equivalence-properties)を用いて各法則を順に証明する。

**(1) べき等律:** 任意の対象 $x$ に対し、[和集合・共通部分の定義](@def-02-02-union-intersection)および[べき等律](@thm-01-02-basic-laws)より
$$\begin{aligned}
x \in A \cup A &\Leftrightarrow (x \in A \lor x \in A) \Leftrightarrow x \in A, \\
x \in A \cap A &\Leftrightarrow (x \in A \land x \in A) \Leftrightarrow x \in A
\end{aligned}$$
が成り立つ。よって[外延性の原理](@def-02-01-set-equality)により $A \cup A = A$ かつ $A \cap A = A$ である。

**(2) 交換法則:** 任意の対象 $x$ に対し、[和集合・共通部分の定義](@def-02-02-union-intersection)および[交換法則](@thm-01-02-basic-laws)より
$$\begin{aligned}
x \in A \cup B &\Leftrightarrow (x \in A \lor x \in B) \Leftrightarrow (x \in B \lor x \in A) \Leftrightarrow x \in B \cup A, \\
x \in A \cap B &\Leftrightarrow (x \in A \land x \in B) \Leftrightarrow (x \in B \land x \in A) \Leftrightarrow x \in B \cap A
\end{aligned}$$
が成り立つ。よって[外延性の原理](@def-02-01-set-equality)により $A \cup B = B \cup A$ かつ $A \cap B = B \cap A$ である。

**(3) 結合法則:** 任意の対象 $x$ に対し、[和集合・共通部分の定義](@def-02-02-union-intersection)を2回と[結合法則](@thm-01-02-basic-laws)を適用すると、
$$\begin{aligned}
x \in (A \cup B) \cup C
&\Leftrightarrow \bigl((x \in A \lor x \in B) \lor x \in C\bigr) \\
&\Leftrightarrow \bigl(x \in A \lor (x \in B \lor x \in C)\bigr) \\
&\Leftrightarrow x \in A \cup (B \cup C)
\end{aligned}$$
および
$$\begin{aligned}
x \in (A \cap B) \cap C
&\Leftrightarrow \bigl((x \in A \land x \in B) \land x \in C\bigr) \\
&\Leftrightarrow \bigl(x \in A \land (x \in B \land x \in C)\bigr) \\
&\Leftrightarrow x \in A \cap (B \cap C)
\end{aligned}$$
が成り立つ。よって[外延性の原理](@def-02-01-set-equality)により両式を得る。

**(4) 分配法則:** 前半の $A \cap (B \cup C) = (A \cap B) \cup (A \cap C)$ は、[双方向包含](@prp-02-01-inclusion-properties)で直接確かめてみよう。

* **$A \cap (B \cup C) \subseteq (A \cap B) \cup (A \cap C)$:** 任意の $x \in A \cap (B \cup C)$ をとる。[和集合・共通部分の定義](@def-02-02-union-intersection)より $x \in A$ かつ $x \in B \cup C$、すなわち $x \in B \lor x \in C$ である。[場合分けの原理](@thm-01-04-inference-laws)により2つの場合に分ける。
  * $x \in B$ のとき：$x \in A$ とあわせて $x \in A \cap B$ であるから、[選言の定義](@def-01-01-disjunction)および[和集合・共通部分の定義](@def-02-02-union-intersection)より $x \in (A \cap B) \cup (A \cap C)$ である。
  * $x \in C$ のとき：$x \in A$ とあわせて $x \in A \cap C$ であるから、同様に $x \in (A \cap B) \cup (A \cap C)$ である。

  いずれの場合も $x \in (A \cap B) \cup (A \cap C)$ となるため、$A \cap (B \cup C) \subseteq (A \cap B) \cup (A \cap C)$ が成り立つ。
* **$(A \cap B) \cup (A \cap C) \subseteq A \cap (B \cup C)$:** 任意の $x \in (A \cap B) \cup (A \cap C)$ をとる。[和集合・共通部分の定義](@def-02-02-union-intersection)より $x \in A \cap B$ または $x \in A \cap C$ である。再び[場合分け](@thm-01-04-inference-laws)を行う。
  * $x \in A \cap B$ のとき：$x \in A$ かつ $x \in B$ である。$x \in B$ より $x \in B \cup C$ が成り立つから、$x \in A \cap (B \cup C)$ である。
  * $x \in A \cap C$ のとき：$x \in A$ かつ $x \in C$ である。$x \in C$ より $x \in B \cup C$ が成り立つから、$x \in A \cap (B \cup C)$ である。

  いずれの場合も $x \in A \cap (B \cup C)$ となるため、$(A \cap B) \cup (A \cap C) \subseteq A \cap (B \cup C)$ が成り立つ。

以上より、[双方向包含](@prp-02-01-inclusion-properties)によって前半 $A \cap (B \cup C) = (A \cap B) \cup (A \cap C)$ が示された（なお、この前半も[分配法則](@thm-01-02-basic-laws)を用いた同値変形1本で示すことができる）。

後半の $A \cup (B \cap C) = (A \cup B) \cap (A \cup C)$ は、任意の対象 $x$ に対して[和集合・共通部分の定義](@def-02-02-union-intersection)と[分配法則の後半](@thm-01-02-basic-laws)を適用すれば、
$$\begin{aligned}
x \in A \cup (B \cap C)
&\Leftrightarrow x \in A \lor (x \in B \land x \in C) \\
&\Leftrightarrow (x \in A \lor x \in B) \land (x \in A \lor x \in C) \\
&\Leftrightarrow x \in (A \cup B) \cap (A \cup C)
\end{aligned}$$
となるため、[外延性の原理](@def-02-01-set-equality)により成り立つ。

**(5) 吸収法則:** 任意の対象 $x$ に対し、[和集合・共通部分の定義](@def-02-02-union-intersection)と[吸収法則](@thm-01-02-basic-laws)より
$$\begin{aligned}
x \in A \cap (A \cup B) &\Leftrightarrow x \in A \land (x \in A \lor x \in B) \Leftrightarrow x \in A, \\
x \in A \cup (A \cap B) &\Leftrightarrow x \in A \lor (x \in A \land x \in B) \Leftrightarrow x \in A
\end{aligned}$$
が成り立つ。よって[外延性の原理](@def-02-01-set-equality)により両式を得る。

**(6) 同一律・(7) 支配律の $\emptyset$ に関する等式:** 任意の対象 $x$ に対し、[空集合の定義](@def-02-01-empty-set)により[命題](@def-01-01-proposition) $x \in \emptyset$ はつねに偽（$\bot$ と[同値](@def-01-01-biconditional)）である。したがって[和集合・共通部分の定義](@def-02-02-union-intersection)と[同一律](@thm-01-02-basic-laws)・[支配律](@thm-01-02-basic-laws)より
$$\begin{aligned}
x \in A \cup \emptyset &\Leftrightarrow (x \in A \lor x \in \emptyset) \Leftrightarrow (x \in A \lor \bot) \Leftrightarrow x \in A, \\
x \in A \cap \emptyset &\Leftrightarrow (x \in A \land x \in \emptyset) \Leftrightarrow (x \in A \land \bot) \Leftrightarrow \bot \Leftrightarrow x \in \emptyset
\end{aligned}$$
が成り立つ。よって[外延性の原理](@def-02-01-set-equality)より $A \cup \emptyset = A$ および $A \cap \emptyset = \emptyset$ を得る。

以下、[全体集合](@def-02-02-universal-and-complement) $U$ を固定し $A \subseteq U$ と仮定する。

**(6) 同一律・(7) 支配律の $U$ に関する等式:** [双方向包含](@prp-02-01-inclusion-properties)を用いる。

* **$A \cap U = A$:** 任意の $x \in A \cap U$ をとると[和集合・共通部分の定義](@def-02-02-union-intersection)より $x \in A \land x \in U$、特に $x \in A$ であるから $A \cap U \subseteq A$。逆に任意の $x \in A$ をとると、仮定 $A \subseteq U$（[部分集合の定義](@def-02-01-subset)）と[肯定前件](@thm-01-04-inference-laws)より $x \in U$ も成り立つ。よって $x \in A \land x \in U$ すなわち $x \in A \cap U$ であり、$A \subseteq A \cap U$。したがって $A \cap U = A$ である。
* **$A \cup U = U$:** 任意の $x \in A \cup U$ をとると $x \in A \lor x \in U$ である。$x \in A$ のときは $A \subseteq U$ より $x \in U$ であり、$x \in U$ のときはそのまま $x \in U$ であるから、[場合分けの原理](@thm-01-04-inference-laws)より $x \in U$。よって $A \cup U \subseteq U$。逆に任意の $x \in U$ に対しては[選言の定義](@def-01-01-disjunction)より $x \in A \lor x \in U$ すなわち $x \in A \cup U$ が成り立つため $U \subseteq A \cup U$。したがって $A \cup U = U$ である。

**(8) [補元法則](@thm-02-02-basic-laws):** 任意の対象 $x$ に対し、[和集合・共通部分の定義](@def-02-02-union-intersection)・[補集合の定義](@def-02-02-universal-and-complement)および[命題論理の基本法則](@thm-01-02-basic-laws)を適用する。

* **$A \cup A^c = U$:**
  $$\begin{aligned}
  x \in A \cup A^c
  &\Leftrightarrow x \in A \lor (x \in U \land x \notin A) && \text{（和集合・補集合の定義）} \\
  &\Leftrightarrow (x \in A \lor x \in U) \land (x \in A \lor x \notin A) && \text{（分配法則）} \\
  &\Leftrightarrow (x \in A \lor x \in U) \land \top && \text{（排中律）} \\
  &\Leftrightarrow x \in A \lor x \in U && \text{（同一律）} \\
  &\Leftrightarrow x \in A \cup U
  \end{aligned}$$
  よって[外延性の原理](@def-02-01-set-equality)より $A \cup A^c = A \cup U$ であり、(7) で示した $A \cup U = U$ とあわせて $A \cup A^c = U$ を得る。
* **$A \cap A^c = \emptyset$:**
  $$\begin{aligned}
  x \in A \cap A^c
  &\Leftrightarrow x \in A \land (x \in U \land x \notin A) \\
  &\Leftrightarrow (x \in A \land x \notin A) \land x \in U && \text{（交換法則・結合法則）} \\
  &\Leftrightarrow \bot \land x \in U && \text{（無矛盾律）} \\
  &\Leftrightarrow \bot && \text{（交換法則・支配律）}
  \end{aligned}$$
  よってすべての対象 $x$ に対して $x \notin A \cap A^c$ が成り立つから、[空集合の定義](@def-02-01-empty-set)および[空集合の一意性](@prp-02-01-empty-set-properties)により $A \cap A^c = \emptyset$ である。
* **$\emptyset^c = U$ および $U^c = \emptyset$:** [空集合の包含性質](@prp-02-01-empty-set-properties)より $\emptyset \subseteq U$、[包含関係の反射律](@prp-02-01-inclusion-properties)より $U \subseteq U$ なので $\emptyset^c, U^c$ はともに定義される。任意の対象 $x$ に対し、$x \notin \emptyset$ はつねに真（$\top$）であるから
  $$x \in \emptyset^c \;\Leftrightarrow\; (x \in U \land x \notin \emptyset) \;\Leftrightarrow\; (x \in U \land \top) \;\Leftrightarrow\; x \in U$$
  （同一律）より $\emptyset^c = U$ である。また、
  $$x \in U^c \;\Leftrightarrow\; (x \in U \land x \notin U) \;\Leftrightarrow\; \bot$$
  （[無矛盾律](@thm-01-02-basic-laws)）より、すべての対象 $x$ に対して $x \notin U^c$ となるため $U^c = \emptyset$ である。

**(9) [二重補集合の法則](@thm-02-02-basic-laws):** まず、任意の $x \in A^c$ に対し[補集合の定義](@def-02-02-universal-and-complement)より $x \in U$ であるから $A^c \subseteq U$ であり、[補集合](@def-02-02-universal-and-complement) $(A^c)^c$ が定義される。任意の対象 $x$ に対して、[補集合の定義](@def-02-02-universal-and-complement)および[命題論理の基本法則](@thm-01-02-basic-laws)（ド・モルガンの法則・[二重否定](@thm-01-02-basic-laws)・分配法則・[無矛盾律](@thm-01-02-basic-laws)・交換法則・同一律）を順に適用すると、
$$\begin{aligned}
x \in (A^c)^c
&\Leftrightarrow x \in U \land \neg(x \in A^c) \\
&\Leftrightarrow x \in U \land \neg(x \in U \land x \notin A) \\
&\Leftrightarrow x \in U \land (x \notin U \lor x \in A) && \text{（ド・モルガンの法則・二重否定）} \\
&\Leftrightarrow (x \in U \land x \notin U) \lor (x \in U \land x \in A) && \text{（分配法則）} \\
&\Leftrightarrow \bot \lor (x \in A \land x \in U) && \text{（無矛盾律・交換法則）} \\
&\Leftrightarrow x \in A \cap U && \text{（交換法則・同一律）}
\end{aligned}$$
を得る。したがって[外延性の原理](@def-02-01-set-equality)より $(A^c)^c = A \cap U$ であり、(6) で示した $A \cap U = A$ とあわせて $(A^c)^c = A$ が成り立つ。
:::

[結合法則](@thm-02-02-basic-laws)により、3個以上の[集合](@def-02-01-set-and-membership)の[和集合](@def-02-02-union-intersection)・[共通部分](@def-02-02-union-intersection)では括弧のつけ方によらず同一の[集合](@def-02-01-set-and-membership)が定まる。そこで今後は $(A \cup B) \cup C = A \cup (B \cup C)$ を $A \cup B \cup C$、$(A \cap B) \cap C = A \cap (B \cap C)$ を $A \cap B \cap C$ のように括弧を省略して書くことがある（一般の添字で与えられた集合族の[和集合](@def-02-02-union-intersection)・[共通部分](@def-02-02-union-intersection)は 2.4 節で定義する）。

なお、(9) の証明の末尾に現れた等式 $(A^c)^c = A \cap U$ からも分かる通り、$A \subseteq U$ という仮定がなければ $U \setminus (U \setminus A) = A \cap U$ は一般には $A$ に一致しない。$A \subseteq U$ のもとで $A \cap U = A$ となるからこそ $(A^c)^c = A$ が成り立っている。

続いて、集合演算と[包含関係](@def-02-01-subset) $\subseteq$ および[差集合](@def-02-02-difference)を結びつける重要な基本性質を2つの[命題](@def-01-01-proposition)として整理する。

::: {#prp-02-02-inclusion-and-operations}
## 集合演算と包含関係・差集合の基本性質
任意の[集合](@def-02-01-set-and-membership) $A, B, C$ に対し、以下が成り立つ。

1. $A \cap B \subseteq A \subseteq A \cup B$、および $A \cap B \subseteq B \subseteq A \cup B$
2. $A \setminus B \subseteq A$
3. **単調性:** $A \subseteq B$ ならば、以下がすべて成り立つ。
   $$A \cup C \subseteq B \cup C, \qquad A \cap C \subseteq B \cap C, \qquad A \setminus C \subseteq B \setminus C, \qquad C \setminus B \subseteq C \setminus A$$
4. **[差集合](@def-02-02-difference)の[補集合](@def-02-02-universal-and-complement)による表現:** [全体集合](@def-02-02-universal-and-complement) $U$ に対し $A, B \subseteq U$ ならば、
   $$A \setminus B = A \cap B^c$$ {#eq-02-02-difference-as-intersection}
   が成り立つ。
:::

::: {.proof}
**(1)** 任意の対象 $x$ をとる。$x \in A \cap B$ と仮定すると[和集合・共通部分の定義](@def-02-02-union-intersection)より $x \in A \land x \in B$ であるから、[連言の定義](@def-01-01-conjunction)により $x \in A$ が成り立つ。よって $A \cap B \subseteq A$ である。また $x \in A$ と仮定すると[選言の定義](@def-01-01-disjunction)により $x \in A \lor x \in B$ が成り立つから、[和集合・共通部分の定義](@def-02-02-union-intersection)より $x \in A \cup B$ である。よって $A \subseteq A \cup B$ である。後半 $A \cap B \subseteq B \subseteq A \cup B$ も、$A$ と $B$ の役割を入れ替えて（あるいは[集合演算の交換法則](@thm-02-02-basic-laws)により）同様に成り立つ。

**(2)** 任意の $x \in A \setminus B$ をとると[差集合の定義](@def-02-02-difference)より $x \in A \land x \notin B$、特に $x \in A$ である。よって $A \setminus B \subseteq A$ である。

**(3)** $A \subseteq B$ と仮定する。任意の対象 $x$ を固定する。

* **$A \cup C \subseteq B \cup C$:** $x \in A \cup C$ と仮定すると $x \in A \lor x \in C$ である。$x \in A$ のときは仮定 $A \subseteq B$ と[肯定前件](@thm-01-04-inference-laws)より $x \in B$ ゆえ $x \in B \cup C$ であり、$x \in C$ のときはそのまま $x \in B \cup C$ である。[場合分けの原理](@thm-01-04-inference-laws)より $x \in B \cup C$ を得る。
* **$A \cap C \subseteq B \cap C$:** $x \in A \cap C$ と仮定すると $x \in A$ かつ $x \in C$ である。仮定 $A \subseteq B$ より $x \in B$ を得るから、$x \in B \land x \in C$ すなわち $x \in B \cap C$ である。
* **$A \setminus C \subseteq B \setminus C$:** $x \in A \setminus C$ と仮定すると $x \in A$ かつ $x \notin C$ である。仮定 $A \subseteq B$ より $x \in B$ を得るから、$x \in B \land x \notin C$ すなわち $x \in B \setminus C$ である。
* **$C \setminus B \subseteq C \setminus A$:** $x \in C \setminus B$ と仮定すると $x \in C$ かつ $x \notin B$ である。仮定 $A \subseteq B$ より $x \in A \Rightarrow x \in B$ が成り立ち、[対偶の同値性](@thm-01-02-contrapositive)より $x \notin B \Rightarrow x \notin A$ が成り立つ。$x \notin B$ と[肯定前件](@thm-01-04-inference-laws)から $x \notin A$ を得るから、$x \in C \land x \notin A$ すなわち $x \in C \setminus A$ である。

**(4)** [全体集合](@def-02-02-universal-and-complement) $U$ に対し $A, B \subseteq U$ と仮定する。任意の対象 $x$ に対し、[和集合・共通部分の定義](@def-02-02-union-intersection)・[補集合の定義](@def-02-02-universal-and-complement)・[結合法則](@thm-01-02-basic-laws)を用いると、
$$x \in A \cap B^c \;\Leftrightarrow\; x \in A \land (x \in U \land x \notin B) \;\Leftrightarrow\; (x \in A \land x \in U) \land x \notin B \;\Leftrightarrow\; x \in (A \cap U) \land x \notin B$$
となる。ここで $A \subseteq U$ より[集合演算の同一律](@thm-02-02-basic-laws)から $A \cap U = A$ であるから、右辺は $x \in A \land x \notin B$ すなわち $x \in A \setminus B$（[差集合の定義](@def-02-02-difference)）と[同値](@def-01-01-biconditional)である。よって[外延性の原理](@def-02-01-set-equality)により $A \setminus B = A \cap B^c$ を得る。
:::

[差集合の補集合による表現](@prp-02-02-inclusion-and-operations)（@eq-02-02-difference-as-intersection）を使うと、[差集合](@def-02-02-difference)を含む複雑な集合式を $\cap$ と[補集合](@def-02-02-universal-and-complement) $(\cdot)^c$ に書き換えて[集合演算の基本法則](@thm-02-02-basic-laws)の代数法則へ帰着させることができる。

次に、[包含関係](@def-02-01-subset) $A \subseteq B$ を集合演算の等式や[補集合](@def-02-02-universal-and-complement)の包含で言い換える重要な特徴づけを証明する。

::: {#prp-02-02-subset-equivalences}
## 包含関係の同値な特徴づけ
[全体集合](@def-02-02-universal-and-complement) $U$ の任意の[部分集合](@def-02-01-subset) $A, B \subseteq U$ に対し、以下の5つの条件は互いに[同値](@def-01-01-biconditional)である。

1. $A \subseteq B$
2. $A \cap B = A$
3. $A \cup B = B$
4. $A \setminus B = \emptyset$
5. $B^c \subseteq A^c$
:::

::: {.proof}
条件 (1) が (2)〜(5) のそれぞれと[同値](@def-01-01-biconditional)であることを示す（[論理的同値の対称性・推移性](@prp-01-02-equivalence-properties)により、これにより (1)〜(5) がすべて互いに[同値](@def-01-01-biconditional)となる）。

* **(1) $\Leftrightarrow$ (2):**
  * （$\Rightarrow$）$A \subseteq B$ と仮定する。[和・交と包含関係](@prp-02-02-inclusion-and-operations)より $A \cap B \subseteq A$ はつねに成り立つ。一方、任意の $x \in A$ をとると、仮定 $A \subseteq B$ と[肯定前件](@thm-01-04-inference-laws)より $x \in B$ であるから $x \in A \cap B$ となり、$A \subseteq A \cap B$ を得る。したがって[双方向包含](@prp-02-01-inclusion-properties)により $A \cap B = A$ である。
  * （$\Leftarrow$）$A \cap B = A$ と仮定する。[和・交と包含関係](@prp-02-02-inclusion-and-operations)より $A \cap B \subseteq B$ が成り立つから、$A \cap B = A$ を代入して $A \subseteq B$ を得る。
* **(1) $\Leftrightarrow$ (3):**
  * （$\Rightarrow$）$A \subseteq B$ と仮定する。[和・交と包含関係](@prp-02-02-inclusion-and-operations)より $B \subseteq A \cup B$ はつねに成り立つ。一方、任意の $x \in A \cup B$ をとると $x \in A \lor x \in B$ である。$x \in A$ のときは仮定 $A \subseteq B$ より $x \in B$ であり、$x \in B$ のときはそのまま $x \in B$ であるから、[場合分けの原理](@thm-01-04-inference-laws)より $x \in B$ を得る。よって $A \cup B \subseteq B$ であり、[双方向包含](@prp-02-01-inclusion-properties)により $A \cup B = B$ である。
  * （$\Leftarrow$）$A \cup B = B$ と仮定する。[和・交と包含関係](@prp-02-02-inclusion-and-operations)より $A \subseteq A \cup B = B$ である。
* **(1) $\Leftrightarrow$ (4):** [空集合の定義](@def-02-01-empty-set)、[空集合の一意性](@prp-02-01-empty-set-properties)、[差集合の定義](@def-02-02-difference)、[含意の否定](@thm-01-02-implication-laws)、[二重否定の法則](@thm-01-02-basic-laws)、および[部分集合の定義](@def-02-01-subset)を順に用いると、
  $$\begin{aligned}
  A \setminus B = \emptyset
  &\Leftrightarrow \forall x,\; \neg(x \in A \setminus B) \\
  &\Leftrightarrow \forall x,\; \neg(x \in A \land x \notin B) \\
  &\Leftrightarrow \forall x,\; \neg\bigl(\neg(x \in A \Rightarrow x \in B)\bigr) \\
  &\Leftrightarrow \forall x,\; (x \in A \Rightarrow x \in B) \\
  &\Leftrightarrow A \subseteq B
  \end{aligned}$$
  が成り立つ。
* **(1) $\Leftrightarrow$ (5):**
  * （$\Rightarrow$）$A \subseteq B$ と仮定する。[集合演算の単調性](@prp-02-02-inclusion-and-operations)において $C = U$ とすれば、$U \setminus B \subseteq U \setminus A$ すなわち $B^c \subseteq A^c$ を直ちに得る（これは[補集合の定義](@def-02-02-universal-and-complement)のもとで[対偶の同値性](@thm-01-02-contrapositive)に対応している）。
  * （$\Leftarrow$）$B^c \subseteq A^c$ と仮定する。[差集合の包含関係](@prp-02-02-inclusion-and-operations)より $B^c = U \setminus B \subseteq U$ かつ $A^c = U \setminus A \subseteq U$ であるから、直前に示した (1) $\Rightarrow$ (5) を[部分集合](@def-02-01-subset) $B^c, A^c \subseteq U$ に適用できる。すると $(A^c)^c \subseteq (B^c)^c$ を得る。ここで[二重補集合の法則](@thm-02-02-basic-laws)より $(A^c)^c = A$ かつ $(B^c)^c = B$ であるから、$A \subseteq B$ を得る。
:::

上の証明から分かるように、[包含関係の同値な特徴づけ](@prp-02-02-subset-equivalences)のうち (1) $\Leftrightarrow$ (2) $\Leftrightarrow$ (3) $\Leftrightarrow$ (4) の4条件の同値性は[全体集合](@def-02-02-universal-and-complement) $U$ をまったく用いていないため、任意の[集合](@def-02-01-set-and-membership) $A, B$ について成り立つ。一方、(5) の $B^c \subseteq A^c$ は[全体集合](@def-02-02-universal-and-complement) $U$ のもとで定義され、「$A \subseteq B$ ならば[補集合](@def-02-02-universal-and-complement)をとると包含の向きが逆転する」という、命題論理の[対偶の同値性](@thm-01-02-contrapositive)に直結した性質を表している。

---

### ド・モルガンの法則

第1章で学んだ[命題論理のド・モルガンの法則](@thm-01-02-basic-laws) $\neg(P \lor Q) \equiv \neg P \land \neg Q$ および $\neg(P \land Q) \equiv \neg P \lor \neg Q$ は、集合論において[和集合](@def-02-02-union-intersection)と[共通部分](@def-02-02-union-intersection)を[補集合](@def-02-02-universal-and-complement)・[差集合](@def-02-02-difference)で反転させる極めて重要な法則を与える。

::: {#thm-02-02-demorgan}
## 集合におけるド・モルガンの法則
1. **[差集合](@def-02-02-difference)形:** 任意の[集合](@def-02-01-set-and-membership) $X, A, B$ に対し、以下が成り立つ。
   $$X \setminus (A \cup B) = (X \setminus A) \cap (X \setminus B), \qquad X \setminus (A \cap B) = (X \setminus A) \cup (X \setminus B)$$ {#eq-02-02-demorgan-diff}
2. **[補集合](@def-02-02-universal-and-complement)形:** [全体集合](@def-02-02-universal-and-complement) $U$ の任意の[部分集合](@def-02-01-subset) $A, B \subseteq U$ に対し、以下が成り立つ。
   $$(A \cup B)^c = A^c \cap B^c, \qquad (A \cap B)^c = A^c \cup B^c$$ {#eq-02-02-demorgan-comp}
:::

::: {.proof}
**(1)** 任意の対象 $x$ を固定する。

前半の等式については、[差集合の定義](@def-02-02-difference)、[和集合・共通部分の定義](@def-02-02-union-intersection)、および[ド・モルガンの法則](@thm-01-02-basic-laws)・[べき等律](@thm-01-02-basic-laws)・[交換法則](@thm-01-02-basic-laws)・[結合法則](@thm-01-02-basic-laws)を順に適用すると、
$$\begin{aligned}
x \in X \setminus (A \cup B)
&\Leftrightarrow x \in X \land \neg(x \in A \cup B) && \text{（差集合の定義）} \\
&\Leftrightarrow x \in X \land \neg(x \in A \lor x \in B) && \text{（和集合の定義）} \\
&\Leftrightarrow x \in X \land (x \notin A \land x \notin B) && \text{（ド・モルガンの法則）} \\
&\Leftrightarrow (x \in X \land x \in X) \land (x \notin A \land x \notin B) && \text{（べき等律）} \\
&\Leftrightarrow (x \in X \land x \notin A) \land (x \in X \land x \notin B) && \text{（交換法則・結合法則）} \\
&\Leftrightarrow x \in (X \setminus A) \land x \in (X \setminus B) && \text{（差集合の定義）} \\
&\Leftrightarrow x \in (X \setminus A) \cap (X \setminus B) && \text{（共通部分の定義）}
\end{aligned}$$
が成り立つ。よって[外延性の原理](@def-02-01-set-equality)により $X \setminus (A \cup B) = (X \setminus A) \cap (X \setminus B)$ を得る。

後半の等式についても同様に、[差集合の定義](@def-02-02-difference)、[和集合・共通部分の定義](@def-02-02-union-intersection)、および[ド・モルガンの法則](@thm-01-02-basic-laws)と[分配法則](@thm-01-02-basic-laws)を用いると、
$$\begin{aligned}
x \in X \setminus (A \cap B)
&\Leftrightarrow x \in X \land \neg(x \in A \cap B) && \text{（差集合の定義）} \\
&\Leftrightarrow x \in X \land \neg(x \in A \land x \in B) && \text{（共通部分の定義）} \\
&\Leftrightarrow x \in X \land (x \notin A \lor x \notin B) && \text{（ド・モルガンの法則）} \\
&\Leftrightarrow (x \in X \land x \notin A) \lor (x \in X \land x \notin B) && \text{（分配法則）} \\
&\Leftrightarrow x \in (X \setminus A) \lor x \in (X \setminus B) && \text{（差集合の定義）} \\
&\Leftrightarrow x \in (X \setminus A) \cup (X \setminus B) && \text{（和集合の定義）}
\end{aligned}$$
が成り立つ。よって[外延性の原理](@def-02-01-set-equality)により $X \setminus (A \cap B) = (X \setminus A) \cup (X \setminus B)$ を得る。

**(2)** [全体集合](@def-02-02-universal-and-complement) $U$ に対し $A, B \subseteq U$ と仮定する。まず、任意の $x \in A \cup B$（すなわち $x \in A \lor x \in B$）に対し、$A \subseteq U$ と $B \subseteq U$ および[場合分けの原理](@thm-01-04-inference-laws)から $x \in U$ であるから $A \cup B \subseteq U$ である。また[和・交と包含関係](@prp-02-02-inclusion-and-operations)より $A \cap B \subseteq A$ であり、$A \subseteq U$ と[包含関係の推移律](@prp-02-01-inclusion-properties)より $A \cap B \subseteq U$ である。したがって[補集合の定義](@def-02-02-universal-and-complement)により $(A \cup B)^c = U \setminus (A \cup B)$ および $(A \cap B)^c = U \setminus (A \cap B)$ が定義される。

そこで (1) の @eq-02-02-demorgan-diff において $X = U$ とおくと、
$$\begin{aligned}
(A \cup B)^c &= U \setminus (A \cup B) = (U \setminus A) \cap (U \setminus B) = A^c \cap B^c, \\
(A \cap B)^c &= U \setminus (A \cap B) = (U \setminus A) \cup (U \setminus B) = A^c \cup B^c
\end{aligned}$$
が得られ、@eq-02-02-demorgan-comp が成り立つ。
:::

[補集合形](@thm-02-02-demorgan)をベン図で視覚的に確認したものが @fig-02-02-demorgan-venn である。先に述べた通り、厳密な証明は上の[集合におけるド・モルガンの法則](@thm-02-02-demorgan)の論理変形によって完了しており、@fig-02-02-demorgan-venn は「和の[補集合](@def-02-02-universal-and-complement)が[補集合](@def-02-02-universal-and-complement)の交わりに、交わりの[補集合](@def-02-02-universal-and-complement)が[補集合](@def-02-02-universal-and-complement)の和に一致する」という構造を直感的に捉えるための補助である。なお、ド・モルガンの法則および分配法則を任意の個数（無限個を含む）の集合族へと一般化した形は、2.4 節で学ぶ。

![集合におけるド・モルガンの法則のベン図による視覚的確認](../../assets/figures/fig-02-02-demorgan-venn.svg){#fig-02-02-demorgan-venn}

<!-- FIGURE_SPEC
id: fig-02-02-demorgan-venn
output: assets/figures/fig-02-02-demorgan-venn.svg
type: svg
size: 900x480
description: |
  上下2段の比較図で、集合におけるド・モルガンの法則（補集合形）の2つの等式をベン図により視覚的に確認する。
  上段「(A ∪ B)^c = A^c ∩ B^c」:
    左図「(A ∪ B)^c」: 枠 U 内に円 A, B を描き、A ∪ B（2つの円の内部全体）を白抜きにし、その外側全体を淡い青で塗りつぶす。
    中央に太字の等号 "=" を配置。
    右図「A^c ∩ B^c」: 枠 U 内に円 A, B を描き、A^c（A の外側）を右上がり斜線（青系）、B^c（B の外側）を左上がり斜線（橙系）でハッチングし、両方の斜線が交差する領域（2つの円の外側全体）が左図の塗りつぶし領域と完全に一致することを淡い青の下地とクロスハッチで強調する。
  下段「(A ∩ B)^c = A^c ∪ B^c」:
    左図「(A ∩ B)^c」: 枠 U 内に円 A, B を描き、中央の重なり A ∩ B のみを白抜きにし、それ以外の U 全体を淡い緑で塗りつぶす。
    中央に太字の等号 "=" を配置。
    右図「A^c ∪ B^c」: 枠 U 内に円 A, B を描き、A^c（A の外側）を右上がり斜線（青系）、B^c（B の外側）を左上がり斜線（橙系）でハッチングし、少なくとも一方の斜線が覆う領域（中央の A ∩ B を除く U 全体）が左図と完全に一致することを淡い緑の下地で強調する。
  最下部に小さな注記「※ ベン図は直感的確認のための図示であり、証明は定理の論理変形による。」を配置する。
labels:
  - "(A ∪ B)^c = A^c ∩ B^c"
  - "(A ∩ B)^c = A^c ∪ B^c"
  - "(A ∪ B)^c"
  - "A^c ∩ B^c"
  - "(A ∩ B)^c"
  - "A^c ∪ B^c"
  - "U"
  - "A"
  - "B"
  - "斜線凡例: A^c（青斜線）, B^c（橙斜線）"
style_notes: "白背景、クリーンな学術図表スタイル。斜線パターンは薄く見やすく描画し、ラベル A, B, U が斜線や輪郭線に埋もれないよう白背景の小さなラベルバッジを敷く。上下2段の間に十分な余白を設ける。"
-->

---

### 具体例と反例：集合等式の証明手法と成り立たない等式

[集合](@def-02-01-set-and-membership)の等式を証明する方法には、大きく分けて次の2つがある。

1. **元の帰属に戻る方法（定義＋[双方向包含](@prp-02-01-inclusion-properties)／[外延性の原理](@def-02-01-set-equality)）:** 任意の元 $x$ をとり、定義（@eq-02-02-union〜@eq-02-02-complement）と命題論理の法則を用いて両辺の帰属条件が一致すること、あるいは双方向の包含を示す。どんな集合式にも適用できる最も基本的で確実な方法である。
2. **集合演算の基本法則による代数変形:** [集合演算の基本法則](@thm-02-02-basic-laws)、[差集合の補集合による表現](@prp-02-02-inclusion-and-operations)、および[集合におけるド・モルガンの法則](@thm-02-02-demorgan)を用いて、元の帰属に戻らずに[集合](@def-02-01-set-and-membership)のまま式変形する。[補集合](@def-02-02-universal-and-complement)を含む変形を行う場合は、登場するすべての[集合](@def-02-01-set-and-membership)を含む[全体集合](@def-02-02-universal-and-complement) $U$（たとえば登場する[集合](@def-02-01-set-and-membership)すべての[和集合](@def-02-02-union-intersection)）を明示的に設定すると厳密である。

次の例で、この2通りの証明を比較してみよう。

::: {#exm-02-02-algebraic-proof}
## 集合等式の2通りの証明
任意の[集合](@def-02-01-set-and-membership) $A, B$ に対し、次の等式が成り立つことを2通りの方法で証明する。
$$A \setminus (A \setminus B) = A \cap B$$

**証明1（[双方向包含](@prp-02-01-inclusion-properties)による証明）:** [双方向包含](@prp-02-01-inclusion-properties)を用いる。

* **$A \setminus (A \setminus B) \subseteq A \cap B$:** 任意の $x \in A \setminus (A \setminus B)$ をとる。[差集合の定義](@def-02-02-difference)より $x \in A$ かつ $x \notin A \setminus B$ である。後者に対し、[差集合の定義](@def-02-02-difference)、[ド・モルガンの法則](@thm-01-02-basic-laws)および[二重否定の法則](@thm-01-02-basic-laws)を適用すると、
  $$x \notin A \setminus B \;\Leftrightarrow\; \neg(x \in A \land x \notin B) \;\Leftrightarrow\; x \notin A \lor x \in B$$
  となる。いま $x \in A$ が成り立っているため $x \notin A$ は偽であり、[選言の定義](@def-01-01-disjunction)から $x \in B$ が成り立つ。よって $x \in A \land x \in B$、すなわち $x \in A \cap B$ である。
* **$A \cap B \subseteq A \setminus (A \setminus B)$:** 任意の $x \in A \cap B$ をとる。[和集合・共通部分の定義](@def-02-02-union-intersection)より $x \in A$ かつ $x \in B$ である。$x \in B$ であるから $x \notin B$ は偽であり、[連言](@def-01-01-conjunction) $x \in A \land x \notin B$ も偽となる。したがって[差集合の定義](@def-02-02-difference)より $x \notin A \setminus B$ である。$x \in A$ とあわせて $x \in A \setminus (A \setminus B)$ を得る。

以上より、[双方向包含](@prp-02-01-inclusion-properties)によって $A \setminus (A \setminus B) = A \cap B$ が成り立つ。

**証明2（集合演算の基本法則による代数変形）:** [全体集合](@def-02-02-universal-and-complement)として $U = A \cup B$ を固定する。[和・交と包含関係](@prp-02-02-inclusion-and-operations)より $A \subseteq U$ かつ $B \subseteq U$ であり、[差集合の包含関係](@prp-02-02-inclusion-and-operations)と推移律より $A \setminus B \subseteq A \subseteq U$ であるから、$U$ に関する[補集合](@def-02-02-universal-and-complement)がすべて定義される。[差集合の補集合による表現](@prp-02-02-inclusion-and-operations)、[ド・モルガンの法則（補集合形）](@thm-02-02-demorgan)、および[集合演算の基本法則](@thm-02-02-basic-laws)を順に適用すると、
$$\begin{aligned}
A \setminus (A \setminus B)
&= A \cap (A \setminus B)^c && \text{（差集合の補集合による表現）} \\
&= A \cap (A \cap B^c)^c && \text{（差集合の補集合による表現）} \\
&= A \cap \bigl(A^c \cup (B^c)^c\bigr) && \text{（ド・モルガンの法則）} \\
&= A \cap (A^c \cup B) && \text{（二重補集合の法則）} \\
&= (A \cap A^c) \cup (A \cap B) && \text{（分配法則）} \\
&= \emptyset \cup (A \cap B) && \text{（補元法則）} \\
&= A \cap B && \text{（交換法則・同一律）}
\end{aligned}$$
となり、同じ等式が導かれる。
:::

一方で、数の加法・乗法や論理式の類推から誤って成り立つと思い込みやすい等式も多い。[集合](@def-02-01-set-and-membership)の等式が一般には成り立たないことを示すには、具体的な[集合](@def-02-01-set-and-membership)の組を1つ挙げて両辺が異なる元をもつこと（[外延性の原理](@def-02-01-set-equality)の[否定](@def-01-01-negation)）を確かめれば十分である。

::: {#exm-02-02-counterexamples}
## 集合演算において成り立たない等式の反例
以下の (1)・(2) では、「等式が一般には成り立たない」（両辺が異なる[集合](@def-02-01-set-and-membership)の組が存在する）ことを具体的な反例によって示す。これは「どのような[集合](@def-02-01-set-and-membership)をとっても等号が成り立たない」という意味ではなく、特殊な場合（たとえば $C = \emptyset$ や $A = \emptyset$ の場合など）には等号が成り立つこともある点に注意せよ。

1. **[差集合](@def-02-02-difference)は結合法則を満たさない:** 等式 $(A \setminus B) \setminus C = A \setminus (B \setminus C)$ は一般には成り立たない。
   * **反例:** $A = \{1, 2\}$、$B = \{2\}$、$C = \{2\}$ とする。すると
     $$(A \setminus B) \setminus C = \{1\} \setminus \{2\} = \{1\}, \qquad A \setminus (B \setminus C) = \{1, 2\} \setminus \emptyset = \{1, 2\}$$
     となり、$2 \in A \setminus (B \setminus C)$ かつ $2 \notin (A \setminus B) \setminus C$ であるため両辺は等しくない。
2. **[和集合](@def-02-02-union-intersection)と[共通部分](@def-02-02-union-intersection)の混在では括弧を省略できない:** 等式 $(A \cup B) \cap C = A \cup (B \cap C)$ は一般には成り立たない。
   * **反例:** $A = \{1\}$、$B = \{2\}$、$C = \{2\}$ とする。すると
     $$(A \cup B) \cap C = \{1, 2\} \cap \{2\} = \{2\}, \qquad A \cup (B \cap C) = \{1\} \cup \{2\} = \{1, 2\}$$
     となり、$1$ は右辺に属するが左辺には属さないため両辺は等しくない。
3. **消去律は一般には成り立たない:**
   * $A \cup B = A \cup C$ であっても $B = C$ とは限らない。たとえば $A = \{1, 2\}$、$B = \{1\}$、$C = \{2\}$ とすると $A \cup B = \{1, 2\} = A \cup C$ であるが $B \neq C$ である。
   * $A \cap B = A \cap C$ であっても $B = C$ とは限らない。たとえば $A = \{1\}$、$B = \{1, 2\}$、$C = \{1, 3\}$ とすると $A \cap B = \{1\} = A \cap C$ であるが $B \neq C$ である。
   * （ただし、$A \cup B = A \cup C$ と $A \cap B = A \cap C$ の**両方**が同時に成り立つならば $B = C$ となる。これは本節の演習問題 3 で証明する。）
:::

---

### 演習問題

1. [集合](@def-02-01-set-and-membership) $A = \{1, 2, 3, 4\}$、$B = \{3, 4, 5, 6\}$、$C = \{2, 4, 6\}$ について、以下の問いに答えよ。
   1. $A \cup B$、$A \cap B$、$A \setminus B$、$B \setminus A$、$(A \cup B) \setminus C$、$A \cup (B \setminus C)$ をそれぞれ外延的記法で表せ。
   2. [全体集合](@def-02-02-universal-and-complement)を $U_1 = \{1, 2, 3, 4, 5, 6\}$ とした場合と、$U_2 = \{n \in \mathbb{N} \mid n \le 8\}$ とした場合のそれぞれについて、$A^c$ および $(A \cup B)^c$ を求め、[全体集合](@def-02-02-universal-and-complement)の選び方による違いを確認せよ。

2. 任意の[集合](@def-02-01-set-and-membership) $A, B, C$ に対し、次の2つの等式を[双方向包含](@prp-02-01-inclusion-properties)を用いて証明せよ。
   1. $A \setminus (B \setminus C) = (A \setminus B) \cup (A \cap C)$
   2. $(A \cup B) \setminus C = (A \setminus C) \cup (B \setminus C)$

3. 任意の[集合](@def-02-01-set-and-membership) $A, B, C$ に対し、$A \cup B = A \cup C$ かつ $A \cap B = A \cap C$ がともに成り立つならば $B = C$ であることを、元の帰属に戻らずに[集合演算の基本法則](@thm-02-02-basic-laws)のみを用いて証明せよ。各ステップで用いた法則を明記すること。

4. [互いに素](@def-02-02-union-intersection)・[差集合](@def-02-02-difference)・[補集合](@def-02-02-universal-and-complement)に関する次の2つの同値性を証明せよ。
   1. 任意の[集合](@def-02-01-set-and-membership) $A, B$ に対し、$A \setminus B = A \;\Leftrightarrow\; A \cap B = \emptyset$
   2. [全体集合](@def-02-02-universal-and-complement) $U$ の任意の[部分集合](@def-02-01-subset) $A, B \subseteq U$ に対し、$A \cap B = \emptyset \;\Leftrightarrow\; A \subseteq B^c$

5. 任意の[集合](@def-02-01-set-and-membership) $A, B, C$ について、次の各等式がつねに成り立つか否か（真偽）を判定し、真ならば証明を与え、偽ならば具体的な反例を挙げよ。
   1. $(A \setminus B) \setminus C = A \setminus (B \cup C)$
   2. $A \cup (B \setminus C) = (A \cup B) \setminus C$
   3. $A \cap (B \setminus C) = (A \cap B) \setminus C$

6. （応用：対称差）2つの[集合](@def-02-01-set-and-membership) $A, B$ に対し、**対称差**（symmetric difference）$A \triangle B$ を
   $$A \triangle B = (A \setminus B) \cup (B \setminus A)$$
   と定義する。任意の[集合](@def-02-01-set-and-membership) $A, B$ に対し、以下を証明せよ。
   1. $A \triangle B = (A \cup B) \setminus (A \cap B)$
   2. $A \triangle B = B \triangle A$、$A \triangle \emptyset = A$、$A \triangle A = \emptyset$
   3. $A \triangle B = \emptyset \;\Leftrightarrow\; A = B$

::: {.callout-tip collapse="true"}
## ヒント・解答方針

**問1**

* (1)
  * $A \cup B = \{1, 2, 3, 4, 5, 6\}$、$A \cap B = \{3, 4\}$
  * $A \setminus B = \{1, 2\}$、$B \setminus A = \{5, 6\}$
  * $(A \cup B) \setminus C = \{1, 2, 3, 4, 5, 6\} \setminus \{2, 4, 6\} = \{1, 3, 5\}$
  * $B \setminus C = \{3, 5\}$ より $A \cup (B \setminus C) = \{1, 2, 3, 4, 5\}$
* (2)
  * $U_1 = \{1, 2, 3, 4, 5, 6\}$ のとき：$A^c = U_1 \setminus A = \{5, 6\}$、$(A \cup B)^c = U_1 \setminus (A \cup B) = \emptyset$。
  * $U_2 = \{1, 2, 3, 4, 5, 6, 7, 8\}$ のとき：$A^c = U_2 \setminus A = \{5, 6, 7, 8\}$、$(A \cup B)^c = U_2 \setminus (A \cup B) = \{7, 8\}$。

**問2**

* (1)
  * **$A \setminus (B \setminus C) \subseteq (A \setminus B) \cup (A \cap C)$:** 任意の $x \in A \setminus (B \setminus C)$ をとると、$x \in A$ かつ $x \notin B \setminus C$。[差集合の定義](@def-02-02-difference)と[ド・モルガンの法則・二重否定](@thm-01-02-basic-laws)より $x \notin B \setminus C \Leftrightarrow \neg(x \in B \land x \notin C) \Leftrightarrow (x \notin B \lor x \in C)$ である。[場合分けの原理](@thm-01-04-inference-laws)を行う。$x \notin B$ ならば $x \in A$ とあわせて $x \in A \setminus B$、$x \in C$ ならば $x \in A$ とあわせて $x \in A \cap C$。いずれにせよ $x \in (A \setminus B) \cup (A \cap C)$ である。
  * **$(A \setminus B) \cup (A \cap C) \subseteq A \setminus (B \setminus C)$:** 任意の $x \in (A \setminus B) \cup (A \cap C)$ をとり[場合分け](@thm-01-04-inference-laws)する。$x \in A \setminus B$ ならば $x \in A$ かつ $x \notin B$ なので、$x \in B \land x \notin C$ は偽すなわち $x \notin B \setminus C$ であり $x \in A \setminus (B \setminus C)$。$x \in A \cap C$ ならば $x \in A$ かつ $x \in C$ なので、$x \notin C$ は偽ゆえやはり $x \notin B \setminus C$ であり $x \in A \setminus (B \setminus C)$。
  * 以上より[双方向包含](@prp-02-01-inclusion-properties)で等式が成り立つ。
* (2)
  * **$(A \cup B) \setminus C \subseteq (A \setminus C) \cup (B \setminus C)$:** 任意の $x \in (A \cup B) \setminus C$ をとると $(x \in A \lor x \in B)$ かつ $x \notin C$。$x \in A$ ならば $x \in A \setminus C$、$x \in B$ ならば $x \in B \setminus C$ なので、[場合分け](@thm-01-04-inference-laws)により $x \in (A \setminus C) \cup (B \setminus C)$。
  * **$(A \setminus C) \cup (B \setminus C) \subseteq (A \cup B) \setminus C$:** 任意の $x \in (A \setminus C) \cup (B \setminus C)$ をとる。$x \in A \setminus C$ ならば $x \in A \subseteq A \cup B$ かつ $x \notin C$ より $x \in (A \cup B) \setminus C$。$x \in B \setminus C$ ならば $x \in B \subseteq A \cup B$ かつ $x \notin C$ より $x \in (A \cup B) \setminus C$。[場合分け](@thm-01-04-inference-laws)により結論を得る。

**問3**

[集合演算の基本法則](@thm-02-02-basic-laws)の吸収法則・交換法則・分配法則と2つの仮定 $A \cup B = A \cup C$、$A \cap B = A \cap C$ を次のように組み合わせる。
$$\begin{aligned}
B
&= B \cap (B \cup A) && \text{（(5) 吸収法則）} \\
&= B \cap (A \cup B) && \text{（(2) 交換法則）} \\
&= B \cap (A \cup C) && \text{（仮定 } A \cup B = A \cup C \text{）} \\
&= (B \cap A) \cup (B \cap C) && \text{（(4) 分配法則）} \\
&= (A \cap B) \cup (B \cap C) && \text{（(2) 交換法則）} \\
&= (A \cap C) \cup (B \cap C) && \text{（仮定 } A \cap B = A \cap C \text{）} \\
&= (C \cap A) \cup (C \cap B) && \text{（(2) 交換法則）} \\
&= C \cap (A \cup B) && \text{（(4) 分配法則）} \\
&= C \cap (A \cup C) && \text{（仮定 } A \cup B = A \cup C \text{）} \\
&= C \cap (C \cup A) && \text{（(2) 交換法則）} \\
&= C && \text{（(5) 吸収法則）}
\end{aligned}$$

**問4**

* (1)
  * （$\Rightarrow$）$A \setminus B = A$ と仮定し、[背理法](@thm-01-04-inference-laws)で $A \cap B = \emptyset$ を示す。もし $A \cap B \neq \emptyset$ なら、ある $x \in A \cap B$ が存在する。すると $x \in A$ かつ $x \in B$ であるが、$x \in A = A \setminus B$ より $x \notin B$ となり[矛盾](@def-01-02-tautology-contradiction)する。よって $A \cap B = \emptyset$ である。
  * （$\Leftarrow$）$A \cap B = \emptyset$ と仮定する。[差集合の包含関係](@prp-02-02-inclusion-and-operations)より $A \setminus B \subseteq A$ はつねに成り立つ。逆に任意の $x \in A$ をとる。もし $x \in B$ と仮定すると $x \in A \cap B = \emptyset$ となり[矛盾](@def-01-02-tautology-contradiction)するから、[背理法](@thm-01-04-inference-laws)より $x \notin B$ である。よって $x \in A \setminus B$ となり $A \subseteq A \setminus B$。[双方向包含](@prp-02-01-inclusion-properties)により $A \setminus B = A$ である。
* (2)
  * （$\Rightarrow$）$A \cap B = \emptyset$ と仮定する。任意の $x \in A$ をとると、$A \subseteq U$ より $x \in U$ である。また、もし $x \in B$ と仮定すると $x \in A \cap B = \emptyset$ となり[矛盾](@def-01-02-tautology-contradiction)するから $x \notin B$ である。したがって $x \in U \land x \notin B$ すなわち $x \in B^c$ を得る。よって $A \subseteq B^c$ である。
  * （$\Leftarrow$）$A \subseteq B^c$ と仮定する。任意の $x$ に対し、もし $x \in A \cap B$ と仮定すると $x \in A$ かつ $x \in B$ となるが、$x \in A \subseteq B^c$ より $x \notin B$ となり[矛盾](@def-01-02-tautology-contradiction)する。よってすべての $x$ に対して $x \notin A \cap B$ であるから $A \cap B = \emptyset$ である。
  * （別解：[包含関係の差集合による特徴づけ](@prp-02-02-subset-equivalences)、[差集合の補集合による表現](@prp-02-02-inclusion-and-operations)、および[二重補集合の法則](@thm-02-02-basic-laws)より、$A \subseteq B^c \Leftrightarrow A \setminus B^c = \emptyset \Leftrightarrow A \cap (B^c)^c = \emptyset \Leftrightarrow A \cap B = \emptyset$ としても一挙に示せる。）

**問5**

* (1) **真。** 任意の対象 $x$ に対し、[差集合の定義](@def-02-02-difference)、[命題論理の基本法則](@thm-01-02-basic-laws)（結合法則・ド・モルガンの法則）、および[和集合・共通部分の定義](@def-02-02-union-intersection)を順に用いると、
  $$\begin{aligned}
  x \in (A \setminus B) \setminus C
  &\Leftrightarrow (x \in A \land x \notin B) \land x \notin C \\
  &\Leftrightarrow x \in A \land (x \notin B \land x \notin C) \\
  &\Leftrightarrow x \in A \land \neg(x \in B \lor x \in C) \\
  &\Leftrightarrow x \in A \setminus (B \cup C)
  \end{aligned}$$
  となるため、[外延性の原理](@def-02-01-set-equality)より $(A \setminus B) \setminus C = A \setminus (B \cup C)$ が成り立つ。
* (2) **偽。** 反例として $A = \{1\}$、$B = \emptyset$、$C = \{1\}$ をとる。すると左辺は $A \cup (B \setminus C) = \{1\} \cup \emptyset = \{1\}$ であるのに対し、右辺は $(A \cup B) \setminus C = \{1\} \setminus \{1\} = \emptyset$ となり一致しない（問1の (1) で得た $(A \cup B) \setminus C = \{1, 3, 5\}$ と $A \cup (B \setminus C) = \{1, 2, 3, 4, 5\}$ も反例になっている）。
* (3) **真。** 任意の対象 $x$ に対し、[和集合・共通部分の定義](@def-02-02-union-intersection)、[差集合の定義](@def-02-02-difference)、および[結合法則](@thm-01-02-basic-laws)より
  $$\begin{aligned}
  x \in A \cap (B \setminus C)
  &\Leftrightarrow x \in A \land (x \in B \land x \notin C) \\
  &\Leftrightarrow (x \in A \land x \in B) \land x \notin C \\
  &\Leftrightarrow x \in (A \cap B) \setminus C
  \end{aligned}$$
  となるため、[外延性の原理](@def-02-01-set-equality)より $A \cap (B \setminus C) = (A \cap B) \setminus C$ が成り立つ。

**問6**

* (1) 任意の対象 $x$ に対し、[和集合・共通部分の定義](@def-02-02-union-intersection)・[差集合の定義](@def-02-02-difference)および[命題論理の基本法則](@thm-01-02-basic-laws)（ド・モルガンの法則・分配法則・[無矛盾律](@thm-01-02-basic-laws)・交換法則・同一律）を用いると、
  $$\begin{aligned}
  x \in (A \cup B) \setminus (A \cap B)
  &\Leftrightarrow (x \in A \lor x \in B) \land \neg(x \in A \land x \in B) \\
  &\Leftrightarrow (x \in A \lor x \in B) \land (x \notin A \lor x \notin B) \\
  &\Leftrightarrow \bigl((x \in A \lor x \in B) \land x \notin A\bigr) \lor \bigl((x \in A \lor x \in B) \land x \notin B\bigr) \\
  &\Leftrightarrow \bigl((x \in A \land x \notin A) \lor (x \in B \land x \notin A)\bigr) \lor \bigl((x \in A \land x \notin B) \lor (x \in B \land x \notin B)\bigr) \\
  &\Leftrightarrow \bigl(\bot \lor (x \in B \land x \notin A)\bigr) \lor \bigl((x \in A \land x \notin B) \lor \bot\bigr) \\
  &\Leftrightarrow (x \in A \land x \notin B) \lor (x \in B \land x \notin A) \\
  &\Leftrightarrow x \in (A \setminus B) \cup (B \setminus A) = A \triangle B
  \end{aligned}$$
  を得る。よって[外延性の原理](@def-02-01-set-equality)より $A \triangle B = (A \cup B) \setminus (A \cap B)$ である。
* (2)
  * $A \triangle B = (A \setminus B) \cup (B \setminus A) = (B \setminus A) \cup (A \setminus B) = B \triangle A$（[和集合](@def-02-02-union-intersection)の交換法則）。
  * $A \setminus \emptyset = A$（$x \in A \land x \notin \emptyset \Leftrightarrow x \in A \land \top \Leftrightarrow x \in A$）および $\emptyset \setminus A = \emptyset$（[差集合の包含関係](@prp-02-02-inclusion-and-operations)より $\emptyset \setminus A \subseteq \emptyset$ かつ[空集合の包含性質](@prp-02-01-empty-set-properties)より $\emptyset \subseteq \emptyset \setminus A$ ゆえ反対称律から）なので、$A \triangle \emptyset = A \cup \emptyset = A$（同一律）。
  * $A \setminus A = \emptyset$（[包含関係の同値な特徴づけ](@prp-02-02-subset-equivalences)と $A \subseteq A$ より）なので、$A \triangle A = \emptyset \cup \emptyset = \emptyset$（べき等律）。
* (3) まず任意の[集合](@def-02-01-set-and-membership) $X, Y$ に対し $X \cup Y = \emptyset \Leftrightarrow (X = \emptyset \land Y = \emptyset)$ が成り立つことを確認する（$X \cup Y = \emptyset$ なら $X \subseteq X \cup Y = \emptyset$ と $\emptyset \subseteq X$ より $X = \emptyset$、同様に $Y = \emptyset$；逆は $\emptyset \cup \emptyset = \emptyset$）。これを $X = A \setminus B, Y = B \setminus A$ に適用し、[包含関係の差集合による特徴づけ](@prp-02-02-subset-equivalences)および[双方向包含](@prp-02-01-inclusion-properties)を用いると、
  $$A \triangle B = \emptyset \;\Leftrightarrow\; (A \setminus B = \emptyset \land B \setminus A = \emptyset) \;\Leftrightarrow\; (A \subseteq B \land B \subseteq A) \;\Leftrightarrow\; A = B$$
  を得る。
:::
