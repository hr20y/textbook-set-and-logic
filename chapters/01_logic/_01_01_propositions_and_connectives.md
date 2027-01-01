## 命題と論理結合子

### 導入

数学における議論は、定義や仮定から出発して、厳密な推論の積み重ねによって結論を導く営みである。日常言語には文脈依存や多義性が伴うため、数学の議論を曖昧さなく記述し検証するには、文の「真偽」と、複数の文を結びつける規則を明確に定めておく必要がある。

本節では、論理の最も基本的な対象である**命題**と**真理値**を定義し、既存の命題から新しい命題を組み立てるための5つの**論理結合子**（否定・連言・選言・含意・同値）を真理値表によって厳密に定める。

---

### 命題と真理値

::: {#def-01-01-proposition}
## 命題と真理値
客観的に**真**（true）または**偽**（false）のいずれか一方のみに定まる平叙文（または数式で表された主張）を**命題**（proposition）という。命題が真であるか偽であるかの区別を、その命題の**真理値**（truth value）といい、本書の真理値表では真を $T$、偽を $F$ で表す。
:::

[命題](@def-01-01-proposition)は通常 $P, Q, R$ などの大文字で表す。[命題の定義](@def-01-01-proposition)において重要なのは、「真と偽の両方が同時に成り立つことはない」こと、および「真でも偽でもない第三の値は考えない」ことである。また、現時点で人類が真偽を証明できていない数学的主張であっても、数学的な内容として客観的に真または偽の一方に定まるものは[命題](@def-01-01-proposition)とみなす。

::: {#exm-01-01-propositions}
## 命題である文と命題でない文
以下の (1)〜(3) はいずれも[命題](@def-01-01-proposition)である。

1. 「$2$ は素数である。」（[真理値](@def-01-01-proposition)は $T$）
2. 「$3 + 5 = 9$ である。」（[真理値](@def-01-01-proposition)は $F$）
3. 「$2$ より大きいすべての偶数は、2つの素数の和として表せる。」（ゴールドバッハの予想。現時点で真偽は未解決であるが、客観的に真または偽の一方に定まる主張であるため[命題](@def-01-01-proposition)である）

一方、以下の (4)〜(6) は[命題](@def-01-01-proposition)ではない。

4. 「$100$ は大きい数である。」（「大きい」の基準が主観的であり、客観的に真偽が定まらない）
5. 「方程式 $x^2 - 1 = 0$ を解け。」（命令文であり、真偽を問う主張ではない）
6. 「$x > 0$ である。」（変数 $x$ の値が指定されていないため、そのままでは真偽が定まらない）
:::

::: {.callout-note}
## 変数を含む文と「すべての〜」について
@exm-01-01-propositions の (6) のように、変数を含み、変数に具体的な値を代入して初めて[命題](@def-01-01-proposition)となる主張は**述語**と呼ばれる。また (3) のように「すべての〜」という表現を伴う主張が[命題](@def-01-01-proposition)として真偽を持つ仕組みも、述語と量化子（$\forall, \exists$）を用いて 1.3 節で改めて厳密に定義する。
:::

---

### 論理結合子

与えられた[命題](@def-01-01-proposition) $P, Q$ から新しい[命題](@def-01-01-proposition)（**複合命題**という）を構成する記号を**論理結合子**（logical connective）という。以下では、5つの基本的な論理結合子を、元の[命題](@def-01-01-proposition)の[真理値](@def-01-01-proposition)の組に対して複合命題の[真理値](@def-01-01-proposition)を対応づける表（**真理値表**、truth table）によって定義する。

#### 否定

::: {#def-01-01-negation}
## 否定
[命題](@def-01-01-proposition) $P$ に対し、「$P$ でない」を表す[命題](@def-01-01-proposition)を $P$ の**否定**（negation）といい、$\neg P$ と書く。$\neg P$ の[真理値](@def-01-01-proposition)は @tbl-01-01-negation によって定める。
:::

| $P$ | $\neg P$ |
|:---:|:---:|
| $T$ | $F$ |
| $F$ | $T$ |

: 否定 $\neg P$ の真理値表 {#tbl-01-01-negation}

すなわち、$\neg P$ は $P$ が偽のときに限り真となる[命題](@def-01-01-proposition)である。

#### 連言（かつ）

::: {#def-01-01-conjunction}
## 連言
[命題](@def-01-01-proposition) $P, Q$ に対し、「$P$ かつ $Q$」を表す[命題](@def-01-01-proposition)を $P$ と $Q$ の**連言**（conjunction、論理積）といい、$P \land Q$ と書く。$P \land Q$ の[真理値](@def-01-01-proposition)は @tbl-01-01-conjunction によって定める。
:::

| $P$ | $Q$ | $P \land Q$ |
|:---:|:---:|:---:|
| $T$ | $T$ | $T$ |
| $T$ | $F$ | $F$ |
| $F$ | $T$ | $F$ |
| $F$ | $F$ | $F$ |

: 連言 $P \land Q$ の真理値表 {#tbl-01-01-conjunction}

すなわち、$P \land Q$ は $P$ と $Q$ がともに真であるときに限り真となり、少なくとも一方が偽であれば偽となる。

#### 選言（または）

::: {#def-01-01-disjunction}
## 選言
[命題](@def-01-01-proposition) $P, Q$ に対し、「$P$ または $Q$」を表す[命題](@def-01-01-proposition)を $P$ と $Q$ の**選言**（disjunction、論理和）といい、$P \lor Q$ と書く。$P \lor Q$ の[真理値](@def-01-01-proposition)は @tbl-01-01-disjunction によって定める。
:::

| $P$ | $Q$ | $P \lor Q$ |
|:---:|:---:|:---:|
| $T$ | $T$ | $T$ |
| $T$ | $F$ | $T$ |
| $F$ | $T$ | $T$ |
| $F$ | $F$ | $F$ |

: 選言 $P \lor Q$ の真理値表 {#tbl-01-01-disjunction}

すなわち、$P \lor Q$ は $P$ と $Q$ の少なくとも一方が真であれば真となり、両方とも偽であるときに限り偽となる。

::: {.callout-note}
## 数学における「または」と日常語の「または」
日常言語の「コーヒーまたは紅茶をお選びください」は、どちらか一方のみを選ぶ**排他的選言**を意味することが多い。しかし数学における[選言](@def-01-01-disjunction) $P \lor Q$ は、@tbl-01-01-disjunction の第1行が示す通り、**$P$ と $Q$ が両方とも真である場合も真とする（包括的選言）**。たとえば「$2 \le 2$」は「$2 < 2$ または $2 = 2$」を意味し、後者が真であるため全体として真である。
:::

#### 含意（ならば）

::: {#def-01-01-implication}
## 含意
[命題](@def-01-01-proposition) $P, Q$ に対し、「$P$ ならば $Q$」を表す[命題](@def-01-01-proposition)を $P$ から $Q$ への**含意**（implication）といい、$P \Rightarrow Q$ と書く。このとき $P$ を**前件**（仮定）、$Q$ を**後件**（結論）という。$P \Rightarrow Q$ の[真理値](@def-01-01-proposition)は @tbl-01-01-implication によって定める。
:::

| $P$ | $Q$ | $P \Rightarrow Q$ |
|:---:|:---:|:---:|
| $T$ | $T$ | $T$ |
| $T$ | $F$ | $F$ |
| $F$ | $T$ | $T$ |
| $F$ | $F$ | $T$ |

: 含意 $P \Rightarrow Q$ の真理値表 {#tbl-01-01-implication}

すなわち、$P \Rightarrow Q$ は**前件 $P$ が真かつ後件 $Q$ が偽であるときに限り偽**となり、それ以外のすべての組（特に前件 $P$ が偽であるとき）に対して真となる。

::: {.callout-note}
## なぜ前件が偽のとき $P \Rightarrow Q$ を真とするのか
日常の感覚では「$1 = 2$ ならば $3 = 5$」のような前件が偽の文を真とすることに違和感を覚えやすい。しかし、数学における[含意](@def-01-01-implication) $P \Rightarrow Q$ は「$P$ と $Q$ の間の因果関係」ではなく、「**$P$ が成り立っているのに $Q$ が成り立たないという反例が存在しないこと**」を表すと理解すると自然である。

たとえば、「任意の整数 $n$ について、$n$ が $4$ の倍数ならば $n$ は偶数である」という主張を考える（「任意の $n$ について」の厳密な定義は 1.3 節に譲り、ここでは直感的な動機づけとして用いる）。この主張が正しいかどうかを各整数 $n$ で確かめるとき、

* $n = 4$ のとき：前件 $T$、後件 $T$ → 主張に合致（$T$）
* $n = 2$ のとき：前件 $F$、後件 $T$ → 反例ではない（$T$）
* $n = 3$ のとき：前件 $F$、後件 $F$ → 反例ではない（$T$）

このように、前件を満たさない $n = 2, 3$ は主張の反例にならないため、前件が $F$ の行をすべて $T$ と定めておくことで、数学の定理や普遍的な主張の真偽と整合する。前件が偽であることにより[含意](@def-01-01-implication)が真となることを、**空虚な真**（vacuous truth）と呼ぶことがある。
:::

#### 同値

::: {#def-01-01-biconditional}
## 同値
[命題](@def-01-01-proposition) $P, Q$ に対し、「$P$ であることと $Q$ であることは同値である」を表す[命題](@def-01-01-proposition)を $P$ と $Q$ の**同値**（biconditional、双条件）といい、$P \Leftrightarrow Q$ と書く。$P \Leftrightarrow Q$ の[真理値](@def-01-01-proposition)は @tbl-01-01-biconditional によって定める。
:::

| $P$ | $Q$ | $P \Leftrightarrow Q$ |
|:---:|:---:|:---:|
| $T$ | $T$ | $T$ |
| $T$ | $F$ | $F$ |
| $F$ | $T$ | $F$ |
| $F$ | $F$ | $T$ |

: 同値 $P \Leftrightarrow Q$ の真理値表 {#tbl-01-01-biconditional}

すなわち、$P \Leftrightarrow Q$ は $P$ と $Q$ の[真理値](@def-01-01-proposition)が一致するとき（ともに真、またはともに偽のとき）に限り真となり、異なるときに偽となる。

---

### 結合子の優先順位と複合命題の真理値表

複数の論理結合子を組み合わせて複合命題を書くとき、括弧の過多を避けるため、以下の順序で結合の強さ（優先順位）を定める。

1. $\neg$（最も強く結合する）
2. $\land, \lor$
3. $\Rightarrow$
4. $\Leftrightarrow$（最も弱く結合する）

たとえば、$\neg P \lor Q$ は $(\neg P) \lor Q$ を意味し、$P \land Q \Rightarrow R$ は $(P \land Q) \Rightarrow R$ を意味する。なお、$\land$ と $\lor$ が混在する場合（例：$P \land Q \lor R$）や $\Rightarrow$ が連続する場合（例：$P \Rightarrow Q \Rightarrow R$）は解釈の曖昧さを防ぐため、原則として括弧を明示する。

定義した論理結合子の性質を一つ確認しよう。[同値](@def-01-01-biconditional) $P \Leftrightarrow Q$ は、双方向の[含意](@def-01-01-implication)を[連言](@def-01-01-conjunction)で結んだ $(P \Rightarrow Q) \land (Q \Rightarrow P)$ と真理値表の上で完全に一致する。

::: {#prp-01-01-biconditional-decomposition}
## 同値と双方向の含意の一致
任意の[命題](@def-01-01-proposition) $P, Q$ に対し、複合命題 $P \Leftrightarrow Q$ と $(P \Rightarrow Q) \land (Q \Rightarrow P)$ は、$P, Q$ へのすべての[真理値](@def-01-01-proposition)の割当てに対して同じ[真理値](@def-01-01-proposition)をとる。
:::

::: {.proof}
$P, Q$ の[真理値](@def-01-01-proposition)の組は $(T, T), (T, F), (F, T), (F, F)$ の4通りである。それぞれの組について、[含意の定義](@def-01-01-implication)に従い $P \Rightarrow Q$ と $Q \Rightarrow P$ の[真理値](@def-01-01-proposition)を求め、続いて[連言の定義](@def-01-01-conjunction)に従い $(P \Rightarrow Q) \land (Q \Rightarrow P)$ の[真理値](@def-01-01-proposition)を求めると、@tbl-01-01-biconditional-proof のようになる。

| $P$ | $Q$ | $P \Rightarrow Q$ | $Q \Rightarrow P$ | $(P \Rightarrow Q) \land (Q \Rightarrow P)$ | $P \Leftrightarrow Q$ |
|:---:|:---:|:---:|:---:|:---:|:---:|
| $T$ | $T$ | $T$ | $T$ | $T$ | $T$ |
| $T$ | $F$ | $F$ | $T$ | $F$ | $F$ |
| $F$ | $T$ | $T$ | $F$ | $F$ | $F$ |
| $F$ | $F$ | $T$ | $T$ | $T$ | $T$ |

: $P \Leftrightarrow Q$ と $(P \Rightarrow Q) \land (Q \Rightarrow P)$ の真理値表 {#tbl-01-01-biconditional-proof}

[同値の定義](@def-01-01-biconditional)による $P \Leftrightarrow Q$ の列（第6列）と $(P \Rightarrow Q) \land (Q \Rightarrow P)$ の列（第5列）を比較すると、全4行にわたって[真理値](@def-01-01-proposition)が完全に一致している。したがって[命題](@def-01-01-proposition)が成り立つ。
:::

---

### 具体例

::: {#exm-01-01-connectives}
## 論理結合子を用いた真偽判定
次の2つの[命題](@def-01-01-proposition)を考える。

* $P$：「$6$ は $3$ の倍数である。」（[真理値](@def-01-01-proposition)は $T$）
* $Q$：「$6$ は $4$ の倍数である。」（[真理値](@def-01-01-proposition)は $F$）

このとき、各複合命題の[真理値](@def-01-01-proposition)は定義に従って次のように定まる。

1. $\neg Q$：「$6$ は $4$ の倍数ではない。」— $Q$ が $F$ なので[否定の定義](@def-01-01-negation)より $T$。
2. $P \land Q$：$P$ が $T$、$Q$ が $F$ なので[連言の定義](@def-01-01-conjunction)より $F$。
3. $P \lor Q$：$P$ が $T$、$Q$ が $F$ なので[選言の定義](@def-01-01-disjunction)より $T$。
4. $P \Rightarrow Q$：前件 $P$ が $T$、後件 $Q$ が $F$ なので[含意の定義](@def-01-01-implication)より $F$。
5. $Q \Rightarrow P$：前件 $Q$ が $F$、後件 $P$ が $T$ なので[含意の定義](@def-01-01-implication)より $T$。
6. $P \Leftrightarrow Q$：$P$ と $Q$ の[真理値](@def-01-01-proposition)が異なるため[同値の定義](@def-01-01-biconditional)より $F$。
:::

::: {#exm-01-01-truth-table}
## 複合命題の真理値表の作成
[命題](@def-01-01-proposition) $P, Q$ に対して、複合命題 $\neg P \lor Q$ の真理値表を作成する。優先順位の規約より $\neg P \lor Q$ は $(\neg P) \lor Q$ を表すため、まず $\neg P$ の列を[否定の定義](@def-01-01-negation)によって求め、次に $\neg P$ と $Q$ の[選言](@def-01-01-disjunction)を[選言の定義](@def-01-01-disjunction)によって計算する。結果に $P \Rightarrow Q$ の列を併記すると @tbl-01-01-compound-example となる。

| $P$ | $Q$ | $\neg P$ | $\neg P \lor Q$ | $P \Rightarrow Q$ |
|:---:|:---:|:---:|:---:|:---:|
| $T$ | $T$ | $F$ | $T$ | $T$ |
| $T$ | $F$ | $F$ | $F$ | $F$ |
| $F$ | $T$ | $T$ | $T$ | $T$ |
| $F$ | $F$ | $T$ | $T$ | $T$ |

: $\neg P \lor Q$ と $P \Rightarrow Q$ の真理値表 {#tbl-01-01-compound-example}

@tbl-01-01-compound-example より、$\neg P \lor Q$ と $P \Rightarrow Q$ はすべての[真理値](@def-01-01-proposition)の割当てに対して一致することがわかる。このような「真理値表が完全に一致する2つの複合命題の関係」は、次節（1.2 節）で**論理的同値**として体系的に扱う。
:::

---

### 演習問題

1. 以下の文のうち、[命題の定義](@def-01-01-proposition)の意味で[命題](@def-01-01-proposition)であるものをすべて選び、[命題](@def-01-01-proposition)であるものについてはその[真理値](@def-01-01-proposition)を答えよ。
   1. 「$\sqrt{2}$ は有理数である。」
   2. 「$n$ は偶数である。」
   3. 「$29$ は素数である。」
   4. 「この証明はとても美しい。」

2. [命題](@def-01-01-proposition) $P, Q$ に対し、次の各複合命題の真理値表を作成せよ。
   1. $\neg(P \land Q)$
   2. $(\neg P) \lor (\neg Q)$
   3. $\neg Q \Rightarrow \neg P$
   4. $(P \Rightarrow Q) \land P$

3. [命題](@def-01-01-proposition) $P, Q, R$ に対し、$(P \Rightarrow Q) \Rightarrow R$ と $P \Rightarrow (Q \Rightarrow R)$ の真理値表（全8行）をそれぞれ作成し、両者の[真理値](@def-01-01-proposition)が一致しない割当て $(P, Q, R)$ をすべて挙げよ。

::: {.callout-tip collapse="true"}
## ヒント・解答方針

**問1**

* (1) [命題](@def-01-01-proposition)であり、[真理値](@def-01-01-proposition)は $F$（$\sqrt{2}$ は無理数である）。
* (2) 変数 $n$ の値が指定されていないため[命題](@def-01-01-proposition)ではない。
* (3) [命題](@def-01-01-proposition)であり、[真理値](@def-01-01-proposition)は $T$（$29$ の正の約数は $1$ と $29$ のみである）。
* (4) 「美しい」は主観的評価であり[命題](@def-01-01-proposition)ではない。

**問2**

* (1) と (2) の真理値列は $(P, Q) = (T, T), (T, F), (F, T), (F, F)$ の順にいずれも $F, T, T, T$ となり一致する（1.2 節でド・モルガンの法則として定式化する）。
* (3) の真理値列は上から $T, F, T, T$ となり、$P \Rightarrow Q$ と一致する（1.2 節で「対偶」として定式化する）。
* (4) の真理値列は上から $T, F, F, F$ となり、$P \land Q$ と一致する。

**問3**

$(P, Q, R)$ の8通りの組をすべて調べると、次の2通りで両者の[真理値](@def-01-01-proposition)が異なる。

* $(P, Q, R) = (F, T, F)$ のとき：$(P \Rightarrow Q) \Rightarrow R$ は $T \Rightarrow F$ すなわち $F$ であるのに対し、$P \Rightarrow (Q \Rightarrow R)$ は $F \Rightarrow F$ すなわち $T$。
* $(P, Q, R) = (F, F, F)$ のとき：$(P \Rightarrow Q) \Rightarrow R$ は $T \Rightarrow F$ すなわち $F$ であるのに対し、$P \Rightarrow (Q \Rightarrow R)$ は $F \Rightarrow T$ すなわち $T$。

この結果から、[含意](@def-01-01-implication) $\Rightarrow$ には結合法則が成り立たず、$P \Rightarrow Q \Rightarrow R$ のように括弧を省略してはならないことが確認できる。
:::
