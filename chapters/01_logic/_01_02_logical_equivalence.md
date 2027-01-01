## 論理的同値と基本法則

### 導入

前節では、[命題](@def-01-01-proposition)と[真理値](@def-01-01-proposition)、および5つの論理結合子（$\neg, \land, \lor, \Rightarrow, \Leftrightarrow$）を真理値表によって定義した。その過程で、[同値と双方向の含意の一致](@prp-01-01-biconditional-decomposition)において $P \Leftrightarrow Q$ と $(P \Rightarrow Q) \land (Q \Rightarrow P)$ が、また @exm-01-01-truth-table において $P \Rightarrow Q$ と $\neg P \lor Q$ が、それぞれすべての[真理値](@def-01-01-proposition)の割当てに対して完全に同じ[真理値](@def-01-01-proposition)をとることを見た。

このように、見た目の形が異なる複合命題であっても、論理的な意味が完全に一致する組は数多く存在する。本節では、つねに真となる**恒真命題**とつねに偽となる**矛盾**を定義したうえで、2つの複合命題が同じ真理値表をもつ関係である**論理的同値**を定式化する。さらに、ド・モルガンの法則をはじめとする**命題論理の基本法則**、[含意](@def-01-01-implication)の**逆・裏・対偶**、および**必要条件・十分条件**を厳密に定義し、論理式を自在に変形するための基礎を固める。

---

### 恒真命題と矛盾

複合命題の[真理値](@def-01-01-proposition)は、一般に構成要素となる[命題](@def-01-01-proposition)（**命題変数** $P, Q, R, \dots$）への[真理値](@def-01-01-proposition) $T, F$ の割当てに応じて変化する。しかし、特殊な複合命題の中には、どの割当てを選んでも[真理値](@def-01-01-proposition)が一定になるものがある。

::: {#def-01-02-tautology-contradiction}
## 恒真命題と矛盾
構成要素となるすべての命題変数へのあらゆる[真理値](@def-01-01-proposition)の割当てに対して、

1. つねに[真理値](@def-01-01-proposition)が $T$ となる複合命題を**恒真命題**（tautology、トートロジー）という。
2. つねに[真理値](@def-01-01-proposition)が $F$ となる複合命題を**矛盾**（contradiction、恒偽命題）という。

本書では、代表的な恒真命題を $\top$、代表的な矛盾を $\bot$ で表す。
:::

::: {#exm-01-02-tautology-contradiction}
## 恒真命題・矛盾・どちらでもない命題
[命題](@def-01-01-proposition) $P$ に対し、複合命題 $P \lor \neg P$ と $P \land \neg P$ の真理値表を作成すると @tbl-01-02-tautology-example のようになる。

| $P$ | $\neg P$ | $P \lor \neg P$ | $P \land \neg P$ |
|:---:|:---:|:---:|:---:|
| $T$ | $F$ | $T$ | $F$ |
| $F$ | $T$ | $T$ | $F$ |

: $P \lor \neg P$ と $P \land \neg P$ の真理値表 {#tbl-01-02-tautology-example}

@tbl-01-02-tautology-example より、$P \lor \neg P$ はすべての行で $T$ となるため[恒真命題](@def-01-02-tautology-contradiction)（**排中律**）であり、$P \land \neg P$ はすべての行で $F$ となるため[矛盾](@def-01-02-tautology-contradiction)（**無矛盾律**）である。

一方、たとえば $P \Rightarrow Q$ は $(P, Q) = (T, T)$ のとき $T$、$(P, Q) = (T, F)$ のとき $F$ をとるため、[恒真命題](@def-01-02-tautology-contradiction)でも[矛盾](@def-01-02-tautology-contradiction)でもない。
:::

::: {.callout-note}
## 矛盾と背理法の関係
[恒真命題と矛盾の定義](@def-01-02-tautology-contradiction)で導入した[矛盾](@def-01-02-tautology-contradiction)の概念は、ある仮定から[矛盾](@def-01-02-tautology-contradiction) $\bot$（たとえば $Q \land \neg Q$ の形の[命題](@def-01-01-proposition)）が導かれたときにその仮定が偽であると結論づける**背理法**の基盤となる。背理法の厳密な構造は 1.4 節で改めて扱う。
:::

---

### 論理的同値

次に、2つの複合命題が真理値表の上で完全に一致することを記号で定式化する。

::: {#def-01-02-logical-equivalence}
## 論理的同値
2つの複合命題 $A, B$ が、それらに含まれるすべての命題変数へのあらゆる[真理値](@def-01-01-proposition)の割当てに対してつねに同じ[真理値](@def-01-01-proposition)をとるとき、$A$ と $B$ は**論理的に同値**（logically equivalent）であるといい、
$$A \equiv B$$
と書く。$A$ と $B$ が論理的に同値でないとき、$A \not\equiv B$ と書く。
:::

[論理的同値](@def-01-02-logical-equivalence) $\equiv$ は、前節で定義した論理結合子 $\Leftrightarrow$ および[恒真命題](@def-01-02-tautology-contradiction)と次のように結びついている。

::: {#prp-01-02-equivalence-and-tautology}
## 論理的同値と恒真命題の関係
任意の複合命題 $A, B$ に対し、$A \equiv B$ が成り立つことと、複合命題 $A \Leftrightarrow B$ が[恒真命題](@def-01-02-tautology-contradiction)であることは一致する。
:::

::: {.proof}
まず、$A \equiv B$ が成り立つと仮定する。[論理的同値の定義](@def-01-02-logical-equivalence)により、すべての命題変数への任意の[真理値](@def-01-01-proposition)の割当てにおいて $A$ と $B$ の[真理値](@def-01-01-proposition)は一致する。よって[同値の定義](@def-01-01-biconditional)により、どの割当てに対しても $A \Leftrightarrow B$ の[真理値](@def-01-01-proposition)は $T$ である。したがって[恒真命題の定義](@def-01-02-tautology-contradiction)により、$A \Leftrightarrow B$ は[恒真命題](@def-01-02-tautology-contradiction)である。

逆に、$A \Leftrightarrow B$ が[恒真命題](@def-01-02-tautology-contradiction)であると仮定する。[恒真命題の定義](@def-01-02-tautology-contradiction)により、すべての[真理値](@def-01-01-proposition)の割当てに対して $A \Leftrightarrow B$ の[真理値](@def-01-01-proposition)は $T$ である。[同値の定義](@def-01-01-biconditional)によれば、$A \Leftrightarrow B$ が $T$ となるのは $A$ と $B$ の[真理値](@def-01-01-proposition)が一致する場合に限られるから、すべての割当てに対して $A$ と $B$ は同じ[真理値](@def-01-01-proposition)をとる。したがって[論理的同値の定義](@def-01-02-logical-equivalence)により $A \equiv B$ が成り立つ。
:::

::: {.callout-note}
## 記号 $\Leftrightarrow$ と $\equiv$ の違い
$A \Leftrightarrow B$ は論理結合子を用いて作られた1つの**複合命題**であり、割当てに応じて $T$ または $F$ の[真理値](@def-01-01-proposition)をとる。これに対し、$A \equiv B$ は「$A$ と $B$ の真理値表が全行一致する」という2つの複合命題の間の**関係**を述べる記号である。

たとえば、前節の[同値と双方向の含意の一致](@prp-01-01-biconditional-decomposition)は
$$P \Leftrightarrow Q \equiv (P \Rightarrow Q) \land (Q \Rightarrow P)$$
を示しており、@exm-01-01-truth-table は
$$P \Rightarrow Q \equiv \neg P \lor Q$$
を示していたと表現できる。
:::

[論理的同値](@def-01-02-logical-equivalence)を用いて複合命題を段階的に書き換えるためには、次の基本性質が根拠となる。

::: {#prp-01-02-equivalence-properties}
## 論理的同値の基本性質
任意の複合命題 $A, B, C$ に対し、以下が成り立つ。

1. $A \equiv A$
2. $A \equiv B$ ならば $B \equiv A$
3. $A \equiv B$ かつ $B \equiv C$ ならば $A \equiv C$
4. $A \equiv B$ ならば、任意の複合命題の中に現れる部分命題 $A$ を $B$ で置き換えて得られる複合命題は、元の複合命題と[論理的に同値](@def-01-02-logical-equivalence)である。
:::

::: {.proof}
すべての命題変数への[真理値](@def-01-01-proposition)の割当てを1つ固定する。

(1) 同じ[命題](@def-01-01-proposition) $A$ の[真理値](@def-01-01-proposition)は自身と一致するため $A \equiv A$ である。

(2) $A \equiv B$ ならば、任意の割当てで $A$ の[真理値](@def-01-01-proposition)と $B$ の[真理値](@def-01-01-proposition)が等しいため、$B$ の[真理値](@def-01-01-proposition)と $A$ の[真理値](@def-01-01-proposition)も等しく、$B \equiv A$ が成り立つ。

(3) $A \equiv B$ かつ $B \equiv C$ ならば、任意の割当てで $A$ と $B$ の[真理値](@def-01-01-proposition)が等しく、かつ $B$ と $C$ の[真理値](@def-01-01-proposition)が等しいため、$A$ と $C$ の[真理値](@def-01-01-proposition)も等しい。よって $A \equiv C$ が成り立つ。

(4) 5つの論理結合子の定義（[否定](@def-01-01-negation)・[連言](@def-01-01-conjunction)・[選言](@def-01-01-disjunction)・[含意](@def-01-01-implication)・[同値](@def-01-01-biconditional)）によれば、任意の複合命題の[真理値](@def-01-01-proposition)は、その部分命題の[真理値](@def-01-01-proposition)のみによって一意に定まる。$A \equiv B$ のとき、すべての[真理値](@def-01-01-proposition)の割当てにおいて $A$ と $B$ の[真理値](@def-01-01-proposition)は等しいため、複合命題中の $A$ を $B$ に置き換えても外側の論理結合子による計算結果はどの割当てでも変化しない。したがって、置き換え後の複合命題は元の複合命題と[論理的に同値](@def-01-02-logical-equivalence)である。
:::

---

### 命題論理の基本法則

真理値表は命題変数の個数 $k$ に対して $2^k$ 行を必要とするため、変数が多くなると計算が煩雑になる。そこで、基本的な[論理的同値](@def-01-02-logical-equivalence)の法則を一度証明しておけば、[論理的同値の基本性質](@prp-01-02-equivalence-properties)によって代数計算のように論理式を変形できるようになる。

::: {#thm-01-02-basic-laws}
## 命題論理の基本法則
任意の[命題](@def-01-01-proposition) $P, Q, R$ および[恒真命題](@def-01-02-tautology-contradiction) $\top$、[矛盾](@def-01-02-tautology-contradiction) $\bot$ に対し、以下の[論理的同値](@def-01-02-logical-equivalence)が成り立つ。

1. **二重否定の法則:** $\neg(\neg P) \equiv P$
2. **べき等律:** $P \land P \equiv P$、$P \lor P \equiv P$
3. **交換法則:** $P \land Q \equiv Q \land P$、$P \lor Q \equiv Q \lor P$
4. **結合法則:** $(P \land Q) \land R \equiv P \land (Q \land R)$、$(P \lor Q) \lor R \equiv P \lor (Q \lor R)$
5. **分配法則:**
   $$P \land (Q \lor R) \equiv (P \land Q) \lor (P \land R), \qquad P \lor (Q \land R) \equiv (P \lor Q) \land (P \lor R)$$
6. **吸収法則:** $P \land (P \lor Q) \equiv P$、$P \lor (P \land Q) \equiv P$
7. **排中律・無矛盾律:** $P \lor \neg P \equiv \top$、$P \land \neg P \equiv \bot$
8. **同一律:** $P \land \top \equiv P$、$P \lor \bot \equiv P$
9. **支配律:** $P \lor \top \equiv \top$、$P \land \bot \equiv \bot$
10. **ド・モルガンの法則（De Morgan's laws）:**
    $$\neg(P \land Q) \equiv (\neg P) \lor (\neg Q), \qquad \neg(P \lor Q) \equiv (\neg P) \land (\neg Q)$$ {#eq-01-02-demorgan}
:::

::: {.proof}
各法則を順に検証する。

**(1) [二重否定の法則](@thm-01-02-basic-laws):** [否定の定義](@def-01-01-negation)より、$P$ が $T$ のとき $\neg P$ は $F$ ゆえ $\neg(\neg P)$ は $T$ であり、$P$ が $F$ のとき $\neg P$ は $T$ ゆえ $\neg(\neg P)$ は $F$ である。よって $\neg(\neg P) \equiv P$。

**(2) [べき等律](@thm-01-02-basic-laws):** [連言の定義](@def-01-01-conjunction)と[選言の定義](@def-01-01-disjunction)より、$P$ が $T$ のとき $P \land P, P \lor P$ はともに $T$、$P$ が $F$ のときともに $F$ である。よって $P \land P \equiv P$ および $P \lor P \equiv P$。

**(3) [交換法則](@thm-01-02-basic-laws):** [連言の定義](@def-01-01-conjunction)より $P \land Q$ と $Q \land P$ はともに「$P, Q$ が両方 $T$ のときに限り $T$」であり、[選言の定義](@def-01-01-disjunction)より $P \lor Q$ と $Q \lor P$ はともに「$P, Q$ が両方 $F$ のときに限り $F$」である。よって両式が成り立つ。

**(4) [結合法則](@thm-01-02-basic-laws):** [連言の定義](@def-01-01-conjunction)を2回適用すると、$(P \land Q) \land R$ と $P \land (Q \land R)$ はいずれも「$P, Q, R$ の3つすべてが $T$ であるときに限り $T$、それ以外は $F$」となる。同様に[選言の定義](@def-01-01-disjunction)を2回適用すると、$(P \lor Q) \lor R$ と $P \lor (Q \lor R)$ はいずれも「$P, Q, R$ の3つすべてが $F$ であるときに限り $F$、それ以外は $T$」となる。よって両式が成り立つ。

**(7) [排中律](@thm-01-02-basic-laws)・[無矛盾律](@thm-01-02-basic-laws):** @exm-01-02-tautology-contradiction の @tbl-01-02-tautology-example より、$P \lor \neg P$ はつねに $T$、$P \land \neg P$ はつねに $F$ である。よって[恒真命題と矛盾の定義](@def-01-02-tautology-contradiction)と[論理的同値の定義](@def-01-02-logical-equivalence)により $P \lor \neg P \equiv \top$、$P \land \neg P \equiv \bot$ が成り立つ。

**(8) [同一律](@thm-01-02-basic-laws)・(9) [支配律](@thm-01-02-basic-laws):** $\top$ はつねに $T$、$\bot$ はつねに $F$ である。[連言の定義](@def-01-01-conjunction)より、$P \land \top$ は $P$ が $T$ のとき $T$、$F$ のとき $F$ となるため $P \land \top \equiv P$ であり、$P \land \bot$ は $P$ の[真理値](@def-01-01-proposition)にかかわらず $F$ となるため $P \land \bot \equiv \bot$ である。同様に[選言の定義](@def-01-01-disjunction)より、$P \lor \bot$ は $P$ と同じ[真理値](@def-01-01-proposition)をとるため $P \lor \bot \equiv P$、$P \lor \top$ はつねに $T$ となるため $P \lor \top \equiv \top$ である。

**(10) [ド・モルガンの法則](@thm-01-02-basic-laws):** $P, Q$ の全4通りの割当てに対する真理値表を作成すると @tbl-01-02-demorgan となる。

| $P$ | $Q$ | $\neg P$ | $\neg Q$ | $P \land Q$ | $\neg(P \land Q)$ | $(\neg P) \lor (\neg Q)$ | $P \lor Q$ | $\neg(P \lor Q)$ | $(\neg P) \land (\neg Q)$ |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| $T$ | $T$ | $F$ | $F$ | $T$ | $F$ | $F$ | $T$ | $F$ | $F$ |
| $T$ | $F$ | $F$ | $T$ | $F$ | $T$ | $T$ | $T$ | $F$ | $F$ |
| $F$ | $T$ | $T$ | $F$ | $F$ | $T$ | $T$ | $T$ | $F$ | $F$ |
| $F$ | $F$ | $T$ | $T$ | $F$ | $T$ | $T$ | $F$ | $T$ | $T$ |

: ド・モルガンの法則の真理値表 {#tbl-01-02-demorgan}

@tbl-01-02-demorgan の第6列と第7列が全行一致することから $\neg(P \land Q) \equiv (\neg P) \lor (\neg Q)$ が、第9列と第10列が全行一致することから $\neg(P \lor Q) \equiv (\neg P) \land (\neg Q)$ が成り立つ。

**(5) [分配法則](@thm-01-02-basic-laws):** まず前半の $P \land (Q \lor R) \equiv (P \land Q) \lor (P \land R)$ を、$(P, Q, R)$ の全8通りの割当てに対する真理値表（@tbl-01-02-distributive）で確かめる。

| $P$ | $Q$ | $R$ | $Q \lor R$ | $P \land (Q \lor R)$ | $P \land Q$ | $P \land R$ | $(P \land Q) \lor (P \land R)$ |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| $T$ | $T$ | $T$ | $T$ | $T$ | $T$ | $T$ | $T$ |
| $T$ | $T$ | $F$ | $T$ | $T$ | $T$ | $F$ | $T$ |
| $T$ | $F$ | $T$ | $T$ | $T$ | $F$ | $T$ | $T$ |
| $T$ | $F$ | $F$ | $F$ | $F$ | $F$ | $F$ | $F$ |
| $F$ | $T$ | $T$ | $T$ | $F$ | $F$ | $F$ | $F$ |
| $F$ | $T$ | $F$ | $T$ | $F$ | $F$ | $F$ | $F$ |
| $F$ | $F$ | $T$ | $T$ | $F$ | $F$ | $F$ | $F$ |
| $F$ | $F$ | $F$ | $F$ | $F$ | $F$ | $F$ | $F$ |

: 分配法則 $P \land (Q \lor R) \equiv (P \land Q) \lor (P \land R)$ の真理値表 {#tbl-01-02-distributive}

第5列と第8列が全8行にわたって一致するため、前半が成り立つ。後半の $P \lor (Q \land R) \equiv (P \lor Q) \land (P \lor R)$ は、証明済みの (1), (10), (5) 前半および[論理的同値の基本性質](@prp-01-02-equivalence-properties)を用いて次のように導ける。
$$\begin{aligned}
\neg\bigl(P \lor (Q \land R)\bigr)
&\equiv (\neg P) \land \neg(Q \land R) && \text{（(10) ド・モルガンの法則）} \\
&\equiv (\neg P) \land \bigl((\neg Q) \lor (\neg R)\bigr) && \text{（(10) ド・モルガンの法則）} \\
&\equiv \bigl((\neg P) \land (\neg Q)\bigr) \lor \bigl((\neg P) \land (\neg R)\bigr) && \text{（(5) 分配法則の前半）} \\
&\equiv \neg(P \lor Q) \lor \neg(P \lor R) && \text{（(10) ド・モルガンの法則）} \\
&\equiv \neg\bigl((P \lor Q) \land (P \lor R)\bigr) && \text{（(10) ド・モルガンの法則）}
\end{aligned}$$
この両辺の[否定](@def-01-01-negation)をとり、(1) [二重否定の法則](@thm-01-02-basic-laws)を適用すると $P \lor (Q \land R) \equiv (P \lor Q) \land (P \lor R)$ を得る。

**(6) [吸収法則](@thm-01-02-basic-laws):** 証明済みの (5), (8), (9) と[論理的同値の基本性質](@prp-01-02-equivalence-properties)を用いる。前半は
$$\begin{aligned}
P \land (P \lor Q)
&\equiv (P \lor \bot) \land (P \lor Q) && \text{（(8) 同一律）} \\
&\equiv P \lor (\bot \land Q) && \text{（(5) 分配法則の後半）} \\
&\equiv P \lor \bot && \text{（(3) 交換法則・(9) 支配律）} \\
&\equiv P && \text{（(8) 同一律）}
\end{aligned}$$
であり、後半も同様に
$$\begin{aligned}
P \lor (P \land Q)
&\equiv (P \land \top) \lor (P \land Q) && \text{（(8) 同一律）} \\
&\equiv P \land (\top \lor Q) && \text{（(5) 分配法則の前半）} \\
&\equiv P \land \top && \text{（(3) 交換法則・(9) 支配律）} \\
&\equiv P && \text{（(8) 同一律）}
\end{aligned}$$
となる。以上ですべての法則が証明された。
:::

[結合法則](@thm-01-02-basic-laws)により、[連言](@def-01-01-conjunction)のみ、あるいは[選言](@def-01-01-disjunction)のみを3つ以上並べる場合には括弧のつけ方で[真理値](@def-01-01-proposition)が変わらないため、今後は $P \land Q \land R$ や $P \lor Q \lor R$ のように括弧を省略して書くことがある。

続いて、[含意](@def-01-01-implication) $\Rightarrow$ を $\neg, \land, \lor$ に書き換える法則と、含意の否定を与える法則を示す。

::: {#thm-01-02-implication-laws}
## 含意の書き換えと否定
任意の[命題](@def-01-01-proposition) $P, Q$ に対し、以下の[論理的同値](@def-01-02-logical-equivalence)が成り立つ。

1. **含意の書き換え:**
   $$P \Rightarrow Q \equiv \neg P \lor Q$$ {#eq-01-02-implication-rewrite}
2. **含意の否定:**
   $$\neg(P \Rightarrow Q) \equiv P \land \neg Q$$ {#eq-01-02-implication-negation}
:::

::: {.proof}
**(1)** @exm-01-01-truth-table の @tbl-01-01-compound-example で確認した通り、$(P, Q) = (T, T), (T, F), (F, T), (F, F)$ の4通りすべてについて $P \Rightarrow Q$ と $\neg P \lor Q$ の[真理値](@def-01-01-proposition)はそれぞれ $T, F, T, T$ となり一致する。よって[論理的同値の定義](@def-01-02-logical-equivalence)により $P \Rightarrow Q \equiv \neg P \lor Q$ が成り立つ。

**(2)** (1) および[論理的同値の基本性質](@prp-01-02-equivalence-properties)、[命題論理の基本法則](@thm-01-02-basic-laws)を用いて次のように変形できる。
$$\begin{aligned}
\neg(P \Rightarrow Q)
&\equiv \neg(\neg P \lor Q) && \text{（(1) 含意の書き換え）} \\
&\equiv \neg(\neg P) \land \neg Q && \text{（ド・モルガンの法則）} \\
&\equiv P \land \neg Q && \text{（二重否定の法則）}
\end{aligned}$$
したがって $\neg(P \Rightarrow Q) \equiv P \land \neg Q$ が成り立つ。
:::

::: {.callout-note}
## 含意の否定に関する注意
[含意の否定](@thm-01-02-implication-laws)は数学の証明で極めて重要である。「$P \Rightarrow Q$ の[否定](@def-01-01-negation)は $P \Rightarrow \neg Q$ である」という誤解が多いが、両者は[論理的に同値](@def-01-02-logical-equivalence)ではない。実際、$P$ が $F$ のとき、$P \land \neg Q$ は $F$ であるのに対し、$P \Rightarrow \neg Q$ は前件が偽であるため $T$ となる。

「$P$ ならば $Q$」を[否定](@def-01-01-negation)するとは、「**$P$ が成り立っているのに $Q$ は成り立たない**（すなわち反例が存在する）」と主張することにほかならない。
:::

---

### 逆・裏・対偶

[含意](@def-01-01-implication) $P \Rightarrow Q$ に対して、前件と後件の入れ替えや[否定](@def-01-01-negation)の組み合わせによって得られる3つの[含意](@def-01-01-implication)に特別な名称を与える。

::: {#def-01-02-converse-inverse-contrapositive}
## 逆・裏・対偶
[命題](@def-01-01-proposition) $P, Q$ による[含意](@def-01-01-implication) $P \Rightarrow Q$ に対し、以下の3つの[命題](@def-01-01-proposition)をそれぞれ次のように呼ぶ。

1. $Q \Rightarrow P$：$P \Rightarrow Q$ の**逆**（converse）
2. $\neg P \Rightarrow \neg Q$：$P \Rightarrow Q$ の**裏**（inverse）
3. $\neg Q \Rightarrow \neg P$：$P \Rightarrow Q$ の**対偶**（contrapositive）
:::

元の[命題](@def-01-01-proposition)と逆・裏・[対偶](@def-01-02-converse-inverse-contrapositive)の相互関係を図示すると @fig-01-02-converse-inverse-contrapositive のようになる。

![元の命題と逆・裏・対偶の関係図](../../assets/figures/fig-01-02-converse-inverse-contrapositive.svg){#fig-01-02-converse-inverse-contrapositive}

<!-- FIGURE_SPEC
id: fig-01-02-converse-inverse-contrapositive
output: assets/figures/fig-01-02-converse-inverse-contrapositive.svg
type: svg
size: 760x440
description: |
  元の命題と逆・裏・対偶の4つの命題を長方形の4頂点に配置した関係図。
  左上ボックスに「元の命題 $P \Rightarrow Q$」、右上ボックスに「逆 $Q \Rightarrow P$」、
  左下ボックスに「裏 $\neg P \Rightarrow \neg Q$」、右下ボックスに「対偶 $\neg Q \Rightarrow \neg P$」を配置する。
  辺の両方向矢印で、横方向（左上↔右上、左下↔右下）に「逆」、縦方向（左上↔左下、右上↔右下）に「裏」のラベルを付ける。
  対角線には強調色の太い両方向矢印を描き、左上↔右下と右上↔左下の両方に「対偶（論理的同値 $\equiv$）」と明記する。
labels:
  - "元の命題: P ⇒ Q"
  - "逆: Q ⇒ P"
  - "裏: ¬P ⇒ ¬Q"
  - "対偶: ¬Q ⇒ ¬P"
  - "逆"
  - "裏"
  - "対偶（論理的同値 ≡）"
style_notes: "白背景に角丸ボックス。対角線の同値関係は青系（左上↔右下）と橙系（右上↔左下）などで視覚的に区別し、横・縦の辺はグレー系の細線とする。日本語テキストが重ならないよう十分な余白を確保する。"
-->

次の定理が示すように、対角線上に位置する2組（元の[命題](@def-01-01-proposition)と[対偶](@def-01-02-converse-inverse-contrapositive)、逆と裏）はそれぞれ[論理的に同値](@def-01-02-logical-equivalence)である。

::: {#thm-01-02-contrapositive}
## 対偶の同値性
任意の[命題](@def-01-01-proposition) $P, Q$ に対し、次の[論理的同値](@def-01-02-logical-equivalence)が成り立つ。
$$(P \Rightarrow Q) \equiv (\neg Q \Rightarrow \neg P), \qquad (Q \Rightarrow P) \equiv (\neg P \Rightarrow \neg Q)$$ {#eq-01-02-contrapositive}
:::

::: {.proof}
前半は[含意の書き換え](@thm-01-02-implication-laws)、[二重否定の法則](@thm-01-02-basic-laws)・[交換法則](@thm-01-02-basic-laws)、および[論理的同値の基本性質](@prp-01-02-equivalence-properties)を用いて次のように示される。
$$\begin{aligned}
\neg Q \Rightarrow \neg P
&\equiv \neg(\neg Q) \lor \neg P && \text{（含意の書き換え）} \\
&\equiv Q \lor \neg P && \text{（二重否定の法則）} \\
&\equiv \neg P \lor Q && \text{（交換法則）} \\
&\equiv P \Rightarrow Q && \text{（含意の書き換え）}
\end{aligned}$$
よって[論理的同値の対称性](@prp-01-02-equivalence-properties)より $(P \Rightarrow Q) \equiv (\neg Q \Rightarrow \neg P)$ が成り立つ。

後半は、前半の同値式において $P$ と $Q$ の役割を入れ替えることで直ちに得られる（$Q \Rightarrow P$ の[対偶](@def-01-02-converse-inverse-contrapositive)は $\neg P \Rightarrow \neg Q$ である）。
:::

一方、元の[命題](@def-01-01-proposition) $P \Rightarrow Q$ とその逆 $Q \Rightarrow P$（および裏 $\neg P \Rightarrow \neg Q$）は、一般には[論理的に同値](@def-01-02-logical-equivalence)ではない。

::: {#exm-01-02-converse-counterexample}
## 元の命題と逆・裏が同値でない反例
次の2つの[命題](@def-01-01-proposition)を考える。

* $P$：「$2$ は $4$ の倍数である。」（[真理値](@def-01-01-proposition)は $F$）
* $Q$：「$2$ は偶数である。」（[真理値](@def-01-01-proposition)は $T$）

このとき、各[命題](@def-01-01-proposition)の[真理値](@def-01-01-proposition)は[否定の定義](@def-01-01-negation)および[含意の定義](@def-01-01-implication)により次のようになる。

* **元の[命題](@def-01-01-proposition)** $P \Rightarrow Q$：$F \Rightarrow T$ なので $T$。
* **[対偶](@def-01-02-converse-inverse-contrapositive)** $\neg Q \Rightarrow \neg P$：$F \Rightarrow T$ なので $T$（[対偶の同値性](@thm-01-02-contrapositive)と一致）。
* **逆** $Q \Rightarrow P$：$T \Rightarrow F$ なので $F$。
* **裏** $\neg P \Rightarrow \neg Q$：$T \Rightarrow F$ なので $F$（逆と一致）。

したがって、$(P \Rightarrow Q) \not\equiv (Q \Rightarrow P)$ かつ $(P \Rightarrow Q) \not\equiv (\neg P \Rightarrow \neg Q)$ である。
:::

::: {.callout-note}
## 対偶証明法へのつながり
[対偶の同値性](@thm-01-02-contrapositive)より、$P \Rightarrow Q$ が真であることを示す代わりに、その[対偶](@def-01-02-converse-inverse-contrapositive) $\neg Q \Rightarrow \neg P$ が真であることを示してもよい。この手法は**対偶証明法**と呼ばれ、1.4 節で具体的な証明とともに詳しく扱う。
:::

---

### 必要条件と十分条件

数学の定理や議論では、[含意](@def-01-01-implication)や[同値](@def-01-01-biconditional)の関係を「必要条件」「十分条件」という言葉で表すことが極めて多い。

::: {#def-01-02-necessary-sufficient}
## 必要条件・十分条件・必要十分条件
2つの[命題](@def-01-01-proposition) $P, Q$ に対し、

1. [含意](@def-01-01-implication) $P \Rightarrow Q$ が真であるとき、$P$ は $Q$ であるための**十分条件**（sufficient condition）であるといい、$Q$ は $P$ であるための**必要条件**（necessary condition）であるという。
2. [同値](@def-01-01-biconditional) $P \Leftrightarrow Q$ が真であるとき（すなわち[同値と双方向の含意の一致](@prp-01-01-biconditional-decomposition)により $P \Rightarrow Q$ と $Q \Rightarrow P$ がともに真であるとき）、$P$ は $Q$ であるための**必要十分条件**（necessary and sufficient condition）であるという（このとき $Q$ も $P$ であるための必要十分条件である）。
:::

::: {.callout-note}
## 「必要」「十分」の語感と変数を含む主張について
$P \Rightarrow Q$ が真であるとき、それぞれの呼び方は次のように理解すると混同しにくい。

* **$P$ は $Q$ であるための[十分条件](@def-01-02-necessary-sufficient):** $Q$ が成り立つことを保証するには、$P$ が成り立てば**十分**である。
* **$Q$ は $P$ であるための[必要条件](@def-01-02-necessary-sufficient):** $P$ が成り立つならば、$Q$ が成り立つことが**必要**である（実際、[対偶](@def-01-02-converse-inverse-contrapositive) $\neg Q \Rightarrow \neg P$ より、$Q$ が成り立たなければ $P$ も成り立たない）。

なお、数学の実際では「$x = 2$ は $x^2 = 4$ であるための[十分条件](@def-01-02-necessary-sufficient)である」のように変数を含む主張に対してこの用語を使うことが多い。これは「任意の実数 $x$ に対して $x = 2 \Rightarrow x^2 = 4$ が真である」という意味であり、全称量化子による厳密な定式化は次節（1.3 節）で行う。以下の @exm-01-02-necessary-sufficient では、この直感的な意味を補足として用いて典型例を確認する。
:::

::: {#exm-01-02-necessary-sufficient}
## 必要条件・十分条件の具体例
以下では、$n$ を任意の整数、$x$ を任意の実数とする（変数を含む主張の厳密な扱いは 1.3 節に譲る）。

1. **[十分条件](@def-01-02-necessary-sufficient)だが[必要条件](@def-01-02-necessary-sufficient)ではない例:** 「$n$ は $6$ の倍数である」は「$n$ は偶数である」ための[十分条件](@def-01-02-necessary-sufficient)であるが、[必要条件](@def-01-02-necessary-sufficient)ではない。実際、$6$ の倍数であれば必ず偶数であるが、逆は $n = 2$ を反例として成り立たない。
2. **[必要条件](@def-01-02-necessary-sufficient)だが[十分条件](@def-01-02-necessary-sufficient)ではない例:** 「$x^2 = 9$ である」は「$x = 3$ である」ための[必要条件](@def-01-02-necessary-sufficient)であるが、[十分条件](@def-01-02-necessary-sufficient)ではない。実際、$x = 3$ ならば $x^2 = 9$ であるが、逆は $x = -3$ を反例として成り立たない。
3. **[必要十分条件](@def-01-02-necessary-sufficient)の例:** 「$x - 1 = 0$ である」は「$x = 1$ である」ための[必要十分条件](@def-01-02-necessary-sufficient)である。実際、$x - 1 = 0 \Rightarrow x = 1$ と $x = 1 \Rightarrow x - 1 = 0$ の双方がすべての実数 $x$ に対して成り立つ。
:::

---

### 具体例：基本法則を用いた同値変形

[命題論理の基本法則](@thm-01-02-basic-laws)および[含意の書き換えと否定](@thm-01-02-implication-laws)を使うと、真理値表を書かずに複合命題を簡約できる。

::: {#exm-01-02-algebraic-simplification}
## 含意を含む複合命題の簡約
任意の[命題](@def-01-01-proposition) $P, Q$ に対し、複合命題 $(P \Rightarrow Q) \land (P \Rightarrow \neg Q)$ が $\neg P$ と[論理的に同値](@def-01-02-logical-equivalence)であることを、基本法則のみを用いて示す。

[論理的同値の基本性質](@prp-01-02-equivalence-properties)により、[含意の書き換え](@thm-01-02-implication-laws)および[命題論理の基本法則](@thm-01-02-basic-laws)を用いて部分命題を順次置き換えると、
$$\begin{aligned}
(P \Rightarrow Q) \land (P \Rightarrow \neg Q)
&\equiv (\neg P \lor Q) \land (\neg P \lor \neg Q) && \text{（含意の書き換え）} \\
&\equiv \neg P \lor (Q \land \neg Q) && \text{（分配法則の後半）} \\
&\equiv \neg P \lor \bot && \text{（無矛盾律）} \\
&\equiv \neg P && \text{（同一律）}
\end{aligned}$$
を得る。この結果は、「$P$ から $Q$ と $\neg Q$ の両方が導かれるならば、$P$ は偽である（$\neg P$ が成り立つ）」という背理法の基本構造を命題論理のレベルで表現している。
:::

---

### 演習問題

1. 真理値表を作成し、次の各複合命題が[恒真命題](@def-01-02-tautology-contradiction)・[矛盾](@def-01-02-tautology-contradiction)・どちらでもないもののいずれであるかを判定せよ。
   1. $\bigl(P \land (P \Rightarrow Q)\bigr) \Rightarrow Q$
   2. $(P \Rightarrow Q) \land P \land \neg Q$
   3. $(P \Rightarrow Q) \lor (Q \Rightarrow P)$
   4. $(P \Rightarrow Q) \Rightarrow (Q \Rightarrow P)$

2. 真理値表を用いず、[命題論理の基本法則](@thm-01-02-basic-laws)、[含意の書き換えと否定](@thm-01-02-implication-laws)、[同値と双方向の含意の一致](@prp-01-01-biconditional-decomposition)、および[論理的同値の基本性質](@prp-01-02-equivalence-properties)のみを用いて、次の[論理的同値](@def-01-02-logical-equivalence)を証明せよ。各変形で用いた法則を明記すること。
   1. $\bigl((P \Rightarrow Q) \land \neg Q\bigr) \Rightarrow \neg P \equiv \top$
   2. $P \Rightarrow (Q \Rightarrow R) \equiv (P \land Q) \Rightarrow R$
   3. $\neg(P \Leftrightarrow Q) \equiv (P \land \neg Q) \lor (\neg P \land Q)$

3. 以下の2つの問いに答えよ。
   1. 2つの[命題](@def-01-01-proposition) $P$：「$15$ は $6$ の倍数である」、$Q$：「$15$ は $3$ の倍数である」に対し、[含意](@def-01-01-implication) $P \Rightarrow Q$ の逆・裏・[対偶](@def-01-02-converse-inverse-contrapositive)および[否定](@def-01-01-negation) $\neg(P \Rightarrow Q)$ を日本語の文として書き、それぞれの[真理値](@def-01-01-proposition)を求めよ。
   2. 任意の[命題](@def-01-01-proposition) $P, Q, R$ に対し、$(P \land Q) \Rightarrow R$ の[対偶](@def-01-02-converse-inverse-contrapositive)および[否定](@def-01-01-negation)を、[ド・モルガンの法則](@thm-01-02-basic-laws)を用いて $\neg$ が $P, Q, R$ の直前にのみ現れる形に変形せよ。

4. 命題変数 $A, B$ から作られる以下の各組 $(P, Q)$ について、$P \Rightarrow Q$ が[恒真命題](@def-01-02-tautology-contradiction)になるか、および $Q \Rightarrow P$ が[恒真命題](@def-01-02-tautology-contradiction)になるかを調べ、その意味で $P$ が $Q$ であるための[十分条件](@def-01-02-necessary-sufficient)・[必要条件](@def-01-02-necessary-sufficient)・[必要十分条件](@def-01-02-necessary-sufficient)のいずれにあたるかを答えよ。
   1. $P$：$A \land B$、$Q$：$A \lor B$
   2. $P$：$A \lor B$、$Q$：$A$
   3. $P$：$\neg(A \lor B)$、$Q$：$\neg A \land \neg B$

::: {.callout-tip collapse="true"}
## ヒント・解答方針

**問1**

$(P, Q) = (T, T), (T, F), (F, T), (F, F)$ の順に[真理値](@def-01-01-proposition)を調べる。

* (1) すべての行で $T$ となるため**[恒真命題](@def-01-02-tautology-contradiction)**（モーダス・ポネンスの論理法則）。
* (2) すべての行で $F$ となるため**[矛盾](@def-01-02-tautology-contradiction)**（実際、$(P \Rightarrow Q) \land \neg(P \Rightarrow Q)$ と[論理的に同値](@def-01-02-logical-equivalence)）。
* (3) $P \Rightarrow Q$ が $F$ となるのは $(T, F)$ の行のみだが、その行では $Q \Rightarrow P$ が $T$ となるため全行 $T$。よって**[恒真命題](@def-01-02-tautology-contradiction)**。
* (4) $(P, Q) = (F, T)$ のとき $P \Rightarrow Q$ は $T$、$Q \Rightarrow P$ は $F$ なので全体は $F$。一方 $(T, T)$ のときは $T$。よって**どちらでもない**。

**問2**

* (1) [含意の書き換え](@thm-01-02-implication-laws)と[ド・モルガンの法則](@thm-01-02-basic-laws)で左辺を変形する：
  $$\begin{aligned}
  \bigl((P \Rightarrow Q) \land \neg Q\bigr) \Rightarrow \neg P
  &\equiv \neg\bigl((\neg P \lor Q) \land \neg Q\bigr) \lor \neg P && \text{（含意の書き換え）} \\
  &\equiv \bigl(\neg(\neg P \lor Q) \lor \neg(\neg Q)\bigr) \lor \neg P && \text{（ド・モルガンの法則）} \\
  &\equiv \bigl((P \land \neg Q) \lor Q\bigr) \lor \neg P && \text{（ド・モルガンの法則・二重否定）} \\
  &\equiv \bigl((P \lor Q) \land (\neg Q \lor Q)\bigr) \lor \neg P && \text{（分配法則・交換法則）} \\
  &\equiv \bigl((P \lor Q) \land \top\bigr) \lor \neg P && \text{（交換法則・排中律）} \\
  &\equiv (P \lor Q) \lor \neg P && \text{（同一律）} \\
  &\equiv (P \lor \neg P) \lor Q \equiv \top \lor Q \equiv \top && \text{（交換・結合法則、排中律、支配律）}
  \end{aligned}$$
* (2) 左辺に[含意の書き換え](@thm-01-02-implication-laws)を2回適用すると、
  $$P \Rightarrow (Q \Rightarrow R) \equiv \neg P \lor (\neg Q \lor R) \equiv (\neg P \lor \neg Q) \lor R \equiv \neg(P \land Q) \lor R \equiv (P \land Q) \Rightarrow R$$
  （順に、[含意の書き換え](@thm-01-02-implication-laws)、[結合法則](@thm-01-02-basic-laws)、[ド・モルガンの法則](@thm-01-02-basic-laws)、[含意の書き換え](@thm-01-02-implication-laws)）。
* (3) [同値と双方向の含意の一致](@prp-01-01-biconditional-decomposition)より $P \Leftrightarrow Q \equiv (P \Rightarrow Q) \land (Q \Rightarrow P)$ であるから、[ド・モルガンの法則](@thm-01-02-basic-laws)と[含意の否定](@thm-01-02-implication-laws)により
  $$\neg(P \Leftrightarrow Q) \equiv \neg\bigl((P \Rightarrow Q) \land (Q \Rightarrow P)\bigr) \equiv \neg(P \Rightarrow Q) \lor \neg(Q \Rightarrow P) \equiv (P \land \neg Q) \lor (Q \land \neg P) \equiv (P \land \neg Q) \lor (\neg P \land Q)$$
  （最後は[交換法則](@thm-01-02-basic-laws)）。

**問3**

* (1) $P$ の[真理値](@def-01-01-proposition)は $F$、$Q$ の[真理値](@def-01-01-proposition)は $T$ である。
  * 逆 $Q \Rightarrow P$：「$15$ が $3$ の倍数ならば、$15$ は $6$ の倍数である。」（[真理値](@def-01-01-proposition)は $F$）
  * 裏 $\neg P \Rightarrow \neg Q$：「$15$ が $6$ の倍数でないならば、$15$ は $3$ の倍数でない。」（[真理値](@def-01-01-proposition)は $F$）
  * [対偶](@def-01-02-converse-inverse-contrapositive) $\neg Q \Rightarrow \neg P$：「$15$ が $3$ の倍数でないならば、$15$ は $6$ の倍数でない。」（[真理値](@def-01-01-proposition)は $T$）
  * [否定](@def-01-01-negation) $\neg(P \Rightarrow Q) \equiv P \land \neg Q$：「$15$ は $6$ の倍数であり、かつ $3$ の倍数でない。」（[真理値](@def-01-01-proposition)は $F$）
* (2) [対偶](@def-01-02-converse-inverse-contrapositive)は $\neg R \Rightarrow \neg(P \land Q) \equiv \neg R \Rightarrow (\neg P \lor \neg Q)$。[否定](@def-01-01-negation)は[含意の否定](@thm-01-02-implication-laws)より $(P \land Q) \land \neg R$（[結合法則](@thm-01-02-basic-laws)より $P \land Q \land \neg R$）。

**問4**

* (1) $(A \land B) \Rightarrow (A \lor B)$ は[恒真命題](@def-01-02-tautology-contradiction)だが、逆 $(A \lor B) \Rightarrow (A \land B)$ は $(A, B) = (T, F)$ で $F$ となるため恒真ではない。よって $P$ は $Q$ であるための**[十分条件](@def-01-02-necessary-sufficient)だが[必要条件](@def-01-02-necessary-sufficient)ではない**。
* (2) $A \Rightarrow (A \lor B)$ は[恒真命題](@def-01-02-tautology-contradiction)だが、$(A \lor B) \Rightarrow A$ は $(A, B) = (F, T)$ で $F$ となるため恒真ではない。よって $P$ は $Q$ であるための**[必要条件](@def-01-02-necessary-sufficient)だが[十分条件](@def-01-02-necessary-sufficient)ではない**。
* (3) [ド・モルガンの法則](@thm-01-02-basic-laws)より $\neg(A \lor B) \equiv \neg A \land \neg B$ なので、[論理的同値と恒真命題の関係](@prp-01-02-equivalence-and-tautology)により $P \Leftrightarrow Q$ は[恒真命題](@def-01-02-tautology-contradiction)である。よって $P$ は $Q$ であるための**[必要十分条件](@def-01-02-necessary-sufficient)**である。
:::
