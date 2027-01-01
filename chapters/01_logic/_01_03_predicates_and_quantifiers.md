## 述語と量化子

### 導入

1.1 節と 1.2 節では、真偽が定まった個々の[命題](@def-01-01-proposition)を論理結合子で組み合わせる**命題論理**を学んだ。しかし、実際の数学に現れる主張の多くは、「$x > 0$ である」のように変数を含んでいたり、「すべての実数 $x$ に対して $x^2 \ge 0$ である」「ある実数 $x$ が存在して $x^2 = 2$ である」のように、変数の動く範囲全体に対する主張になっていたりする（@exm-01-01-propositions）。また、1.2 節の @exm-01-02-necessary-sufficient で扱った「変数を含む[必要条件](@def-01-02-necessary-sufficient)・[十分条件](@def-01-02-necessary-sufficient)」も、命題論理の枠組みだけでは厳密に書き表せない。

本節では、変数を含む主張である**述語**（命題関数）と、変数を「すべて」「ある」で束縛して[命題](@def-01-01-proposition)を構成する**全称量化子** $\forall$・**存在量化子** $\exists$・**一意存在量化子** $\exists!$ を厳密に定義する。さらに、量化子を含む[命題](@def-01-01-proposition)の**[否定](@def-01-01-negation)法則**、複数の量化子が並ぶときの**順序と交換可能性**、および[連言](@def-01-01-conjunction)・[選言](@def-01-01-disjunction)との**分配関係**を証明し、大学数学の定理や証明を正確に読み書きするための論理的基盤を整える。

::: {.callout-note}
## 変域と記号 $\in$ の扱いについて
本節では、変数が動く範囲（**変域**）として、少なくとも1つの対象を含む集まり $X, Y, \dots$（主に既知の数体系 $\mathbb{N}, \mathbb{Z}, \mathbb{Q}, \mathbb{R}$）を考え、「対象 $x$ が $X$ に属する」ことを記号で $x \in X$ と表す。集合・帰属記号 $\in$・空集合 $\emptyset$ の厳密な定義や、空の変域における量化子の扱い、さらに述語と集合の包含関係（$\subseteq$）の対応については、第2章（2.1 節）で改めて厳密に導入する。
:::

---

### 述語と変域

「$x > 0$ である」のように、値が定まっていない変数を含む文は、そのままでは真偽が定まらないため[命題](@def-01-01-proposition)ではない。しかし、変数に具体的な値を代入すると[命題](@def-01-01-proposition)になる表現を数学では頻繁に扱う。

::: {#def-01-03-predicate}
## 述語と変域
空でない対象の集まり $X$ に対し、変数 $x$ を含み、$X$ に属する任意の対象 $a$（$a \in X$）を $x$ に代入することで[命題](@def-01-01-proposition) $P(a)$ が定まる表現 $P(x)$ を、$X$ 上の**1変数述語**（または単に**述語**、predicate、命題関数）といい、$X$ を変数 $x$ の**変域**（または**議論領域**、domain of discourse）という。

同様に、空でない変域 $X_1, X_2, \dots, X_n$ に対し、$n$ 個の変数 $x_1, x_2, \dots, x_n$ を含み、各 $a_i \in X_i$（$i = 1, \dots, n$）を代入することで[命題](@def-01-01-proposition) $P(a_1, a_2, \dots, a_n)$ が定まる表現 $P(x_1, x_2, \dots, x_n)$ を**$n$ 変数述語**という。
:::

同じ[変域](@def-01-03-predicate) $X$ 上の[述語](@def-01-03-predicate) $P(x), Q(x)$ に対して、1.1 節の論理結合子を用いて $\neg P(x)$、$P(x) \land Q(x)$、$P(x) \lor Q(x)$、$P(x) \Rightarrow Q(x)$、$P(x) \Leftrightarrow Q(x)$ といった新しい[述語](@def-01-03-predicate)を構成できる。たとえば[述語](@def-01-03-predicate) $P(x) \land Q(x)$ は、各 $a \in X$ を代入したときに複合命題 $P(a) \land Q(a)$ となる[述語](@def-01-03-predicate)である。多変数述語についても同様に論理結合子で新しい[述語](@def-01-03-predicate)を作れる。

::: {#exm-01-03-predicates}
## 述語の具体例
1. [変域](@def-01-03-predicate)を $\mathbb{R}$ とし、$P(x)$ を「$x > 0$ である」とすると、$P(x)$ は $\mathbb{R}$ 上の1変数述語である。$x = 3$ を代入した[命題](@def-01-01-proposition) $P(3)$：「$3 > 0$ である」は真（$T$）であり、$x = -2$ を代入した[命題](@def-01-01-proposition) $P(-2)$：「$-2 > 0$ である」は偽（$F$）である。
2. [変域](@def-01-03-predicate)をいずれも $\mathbb{Z}$ とし、$Q(x, y)$ を「$x + y = 5$ である」とすると、$Q(x, y)$ は2変数述語である。$Q(2, 3)$ は真であり、$Q(1, 1)$ は偽である。
3. [変域](@def-01-03-predicate)を $\mathbb{N}$ とし、$R(n)$ を「$n$ は素数である」とすると、$R(2)$ は真、$R(1)$ と $R(9)$ は偽である。
:::

---

### 全称量化子と存在量化子

[述語](@def-01-03-predicate) $P(x)$ から[命題](@def-01-01-proposition)を作る方法は、具体的な値 $a \in X$ を代入するだけではない。「[変域](@def-01-03-predicate) $X$ のすべての対象について成り立つ」「[変域](@def-01-03-predicate) $X$ のある対象について成り立つ」と述べることでも、客観的に真偽の定まる[命題](@def-01-01-proposition)が得られる。

::: {#def-01-03-quantifiers}
## 全称量化子と存在量化子
空でない[変域](@def-01-03-predicate) $X$ 上の[述語](@def-01-03-predicate) $P(x)$ に対し、次の2つの[命題](@def-01-01-proposition)を定める。

1. **全称命題（universal statement）:** 「$X$ に属するすべての $x$ に対して $P(x)$ が成り立つ」を表す[命題](@def-01-01-proposition)を
   $$\forall x \in X,\; P(x)$$
   と書き、記号 $\forall$ を**全称量化子**（universal quantifier）という。この[命題](@def-01-01-proposition)は、すべての $a \in X$ に対して $P(a)$ の[真理値](@def-01-01-proposition)が $T$ であるときに限り $T$ となり、$P(a)$ の[真理値](@def-01-01-proposition)が $F$ となる $a \in X$ が少なくとも1つ存在するとき $F$ となる。
2. **存在命題（existential statement）:** 「$X$ に属するある $x$ が存在して $P(x)$ が成り立つ」を表す[命題](@def-01-01-proposition)を
   $$\exists x \in X,\; P(x)$$
   と書き、記号 $\exists$ を**存在量化子**（existential quantifier）という。この[命題](@def-01-01-proposition)は、$P(a)$ の[真理値](@def-01-01-proposition)が $T$ となる $a \in X$ が少なくとも1つ存在するときに限り $T$ となり、すべての $a \in X$ に対して $P(a)$ の[真理値](@def-01-01-proposition)が $F$ であるとき $F$ となる。
:::

$\forall x \in X,\; P(x)$ は「任意の $x \in X$ に対して $P(x)$ が成り立つ」とも読み、$\exists x \in X,\; P(x)$ は「$P(x)$ を満たす $x \in X$ が（少なくとも1つ）存在する」とも読む。[変域](@def-01-03-predicate) $X$ が文脈から明らかな場合には、単に $\forall x,\; P(x)$ や $\exists x,\; P(x)$ と省略することがある。また、量化子が及ぶ範囲（**作用域**、scope）を明確にするため、必要に応じて $\forall x \in X,\; \bigl(P(x) \Rightarrow Q(x)\bigr)$ のように括弧を補う。

量化子を導入すると、論理式の中に現れる変数は次の2種類に区別される。

::: {#def-01-03-free-bound-variables}
## 自由変数と束縛変数
論理式の中に現れる変数 $x$ の各出現について、その出現が $x$ 自身に対する量化子（$\forall x$ や $\exists x$ など）の作用域の内側にあるとき、その $x$ の出現は**束縛されている**といい（その $x$ を**束縛変数**、bound variable という）、$x$ に対するどの量化子の作用域にも属さないとき、その $x$ の出現は**自由である**という（その $x$ を**自由変数**、free variable という）。
:::

たとえば、2変数述語 $Q(x, y)$：「$x + y = 5$」に対して $\exists y \in \mathbb{Z},\; (x + y = 5)$ を考えると、$y$ は $\exists y$ によって束縛された[束縛変数](@def-01-03-free-bound-variables)であり、$x$ は[自由変数](@def-01-03-free-bound-variables)である。この表現は[自由変数](@def-01-03-free-bound-variables) $x$ を1つ含むため、まだ $x$ に関する1変数述語である。さらに $x$ も量化して $\forall x \in \mathbb{Z},\; \exists y \in \mathbb{Z},\; (x + y = 5)$ とすると、[自由変数](@def-01-03-free-bound-variables)が1つもなくなり、真偽の定まる[命題](@def-01-01-proposition)となる。

また、[束縛変数](@def-01-03-free-bound-variables)は作用域内で他の未使用の変数記号に一斉に置き換えても[命題](@def-01-01-proposition)の意味や[真理値](@def-01-01-proposition)は変わらない。たとえば、$\forall x \in \mathbb{R},\; x^2 \ge 0$ と $\forall t \in \mathbb{R},\; t^2 \ge 0$ はまったく同じ[命題](@def-01-01-proposition)を表している。

::: {#exm-01-03-quantifier-truth}
## 全称命題・存在命題の真偽と変域の重要性
次の各[命題](@def-01-01-proposition)の[真理値](@def-01-01-proposition)を[全称量化子と存在量化子の定義](@def-01-03-quantifiers)に従って判定する。

1. $\forall x \in \mathbb{R},\; x^2 \ge 0$：任意の実数の2乗は $0$ 以上であるため、[真理値](@def-01-01-proposition)は $T$。
2. $\forall x \in \mathbb{R},\; x^2 > 0$：$a = 0 \in \mathbb{R}$ に対して $0^2 > 0$ は偽であるため、[真理値](@def-01-01-proposition)は $F$。
3. $\exists x \in \mathbb{Z},\; x^2 = 2$：$x^2 = 2$ を満たす整数 $x$ は存在しない（$x = 0, \pm 1$ のとき $x^2 \le 1 < 2$ であり、$|x| \ge 2$ のとき $x^2 \ge 4 > 2$ となる）ため、[真理値](@def-01-01-proposition)は $F$。
4. $\exists x \in \mathbb{R},\; x^2 = 2$：$a = \sqrt{2} \in \mathbb{R}$ に対して $(\sqrt{2})^2 = 2$ が真であるため、[真理値](@def-01-01-proposition)は $T$。

(3) と (4) が示すように、まったく同じ[述語](@def-01-03-predicate)「$x^2 = 2$」に[存在量化子](@def-01-03-quantifiers)をつけた場合でも、[変域](@def-01-03-predicate)が $\mathbb{Z}$ か $\mathbb{R}$ かによって[命題](@def-01-01-proposition)の[真理値](@def-01-01-proposition)は異なる。したがって、量化子を用いる際は[変域](@def-01-03-predicate)を明示することが不可欠である。
:::

数学では「少なくとも1つ存在する」だけでなく、「**ただ一つ**存在する」という主張も極めてよく現れる。

::: {#def-01-03-unique-existence}
## 一意存在量化子
空でない[変域](@def-01-03-predicate) $X$ 上の[述語](@def-01-03-predicate) $P(x)$ に対し、「$P(x)$ を満たす $x \in X$ がただ一つ存在する」を表す[命題](@def-01-01-proposition)を
$$\exists! x \in X,\; P(x)$$
と書き、記号 $\exists!$ を**一意存在量化子**（unique existential quantifier）という。これは $\forall, \exists$ を用いて次のように定義される。
$$\bigl(\exists x \in X,\; P(x)\bigr) \land \Bigl(\forall x_1 \in X,\; \forall x_2 \in X,\; \bigl((P(x_1) \land P(x_2)) \Rightarrow x_1 = x_2\bigr)\Bigr)$$ {#eq-01-03-unique-existence}
:::

@eq-01-03-unique-existence の前半 $\exists x \in X,\; P(x)$ が**存在**（少なくとも1つあること）を、後半 $\forall x_1 \in X,\; \forall x_2 \in X,\; \bigl((P(x_1) \land P(x_2)) \Rightarrow x_1 = x_2\bigr)$ が**一意性**（高々1つであること、すなわち条件を満たすものが2つあればそれらは等しいこと）を表している。

::: {#exm-01-03-unique-existence}
## 一意存在命題の例
1. $\exists! x \in \mathbb{R},\; 2x - 6 = 0$：[真理値](@def-01-01-proposition)は $T$。実際、$x = 3 \in \mathbb{R}$ が条件を満たすため存在が成り立ち、さらに $2x_1 - 6 = 0$ かつ $2x_2 - 6 = 0$ ならば $x_1 = 3 = x_2$ となるため一意性も成り立つ。
2. $\exists! x \in \mathbb{R},\; x^2 = 4$：[真理値](@def-01-01-proposition)は $F$。$x = 2 \in \mathbb{R}$ により存在は成り立つが、$x_1 = 2$、$x_2 = -2$ はともに条件を満たすのに $x_1 \neq x_2$ であるため、一意性が成り立たない。
3. $\exists! x \in \mathbb{N},\; x^2 = 4$：[変域](@def-01-03-predicate)を $\mathbb{N} = \{1, 2, 3, \dots\}$ に制限すると条件を満たすのは $x = 2$ のみとなるため、[真理値](@def-01-01-proposition)は $T$ となる。
:::

::: {.callout-note}
## 変数を含む必要条件・十分条件の厳密な表現
1.2 節の[必要条件・十分条件の定義](@def-01-02-necessary-sufficient)では[命題](@def-01-01-proposition) $P, Q$ に対して[必要条件](@def-01-02-necessary-sufficient)・[十分条件](@def-01-02-necessary-sufficient)を定義し、@exm-01-02-necessary-sufficient では変数を含む例を直感的に補足した。[全称量化子](@def-01-03-quantifiers)を用いれば、[変域](@def-01-03-predicate) $X$ 上の[述語](@def-01-03-predicate) $P(x), Q(x)$ に対する表現は次のように厳密に言い換えられる。

* 「$P(x)$ は $Q(x)$ であるための[十分条件](@def-01-02-necessary-sufficient)である（$Q(x)$ は $P(x)$ であるための[必要条件](@def-01-02-necessary-sufficient)である）」とは、[全称命題](@def-01-03-quantifiers) $\forall x \in X,\; \bigl(P(x) \Rightarrow Q(x)\bigr)$ が真であることを意味する。
* 「$P(x)$ は $Q(x)$ であるための[必要十分条件](@def-01-02-necessary-sufficient)である」とは、[全称命題](@def-01-03-quantifiers) $\forall x \in X,\; \bigl(P(x) \Leftrightarrow Q(x)\bigr)$ が真であることを意味する。
:::

---

### 量化子を含む命題の否定

1.2 節では、命題論理の複合命題に対して[論理的同値](@def-01-02-logical-equivalence) $\equiv$ を定義した。量化子を含む2つの[命題](@def-01-01-proposition)についても、空でない[変域](@def-01-03-predicate)と[述語](@def-01-03-predicate)の解釈をどのように選んでもつねに同じ[真理値](@def-01-01-proposition)をとるとき、**[論理的に同値](@def-01-02-logical-equivalence)**であるといい、同じく記号 $\equiv$ を用いて表す。

量化子を含む[命題](@def-01-01-proposition)を[否定](@def-01-01-negation)する際には、$\forall$ と $\exists$ が互いに入れ替わるという基本法則が成り立つ。

::: {#thm-01-03-quantifier-negation}
## 量化子の否定法則（述語論理におけるド・モルガンの法則）
任意の空でない[変域](@def-01-03-predicate) $X$ と $X$ 上の任意の[述語](@def-01-03-predicate) $P(x)$ に対し、以下の[論理的同値](@def-01-02-logical-equivalence)が成り立つ。

1. [全称命題](@def-01-03-quantifiers)の[否定](@def-01-01-negation):
   $$\neg\bigl(\forall x \in X,\; P(x)\bigr) \equiv \exists x \in X,\; \neg P(x)$$ {#eq-01-03-neg-forall}
2. [存在命題](@def-01-03-quantifiers)の[否定](@def-01-01-negation):
   $$\neg\bigl(\exists x \in X,\; P(x)\bigr) \equiv \forall x \in X,\; \neg P(x)$$ {#eq-01-03-neg-exists}
:::

::: {.proof}
空でない[変域](@def-01-03-predicate) $X$ と $X$ 上の[述語](@def-01-03-predicate) $P(x)$ を任意にとる。

**(1)** [否定の定義](@def-01-01-negation)より、$\neg\bigl(\forall x \in X,\; P(x)\bigr)$ が真（$T$）であることと、$\forall x \in X,\; P(x)$ が偽（$F$）であることは一致する。さらに[全称命題の定義](@def-01-03-quantifiers)により、$\forall x \in X,\; P(x)$ が偽であるのは、$P(a)$ が偽となる $a \in X$ が少なくとも1つ存在するときに限られる。ここで[否定の定義](@def-01-01-negation)により「$P(a)$ が偽である」ことと「$\neg P(a)$ が真である」ことは一致するから、これは「$\neg P(a)$ が真となる $a \in X$ が少なくとも1つ存在する」こと、すなわち[存在命題の定義](@def-01-03-quantifiers)により $\exists x \in X,\; \neg P(x)$ が真であることと一致する。したがって、両辺はつねに同じ[真理値](@def-01-01-proposition)をとり、@eq-01-03-neg-forall が成り立つ。

**(2)** [否定の定義](@def-01-01-negation)より、$\neg\bigl(\exists x \in X,\; P(x)\bigr)$ が真であることと、$\exists x \in X,\; P(x)$ が偽であることは一致する。[存在命題の定義](@def-01-03-quantifiers)により、$\exists x \in X,\; P(x)$ が偽であるのは、すべての $a \in X$ に対して $P(a)$ が偽であるときに限られる。[否定の定義](@def-01-01-negation)によりこれは「すべての $a \in X$ に対して $\neg P(a)$ が真である」こと、すなわち[全称命題の定義](@def-01-03-quantifiers)により $\forall x \in X,\; \neg P(x)$ が真であることと一致する。したがって @eq-01-03-neg-exists が成り立つ。
:::

::: {.callout-note}
## 命題論理のド・モルガンの法則との対応
もし[変域](@def-01-03-predicate) $X$ が有限個の対象 $a_1, a_2, \dots, a_n$ のみからなるならば、[全称命題](@def-01-03-quantifiers) $\forall x \in X,\; P(x)$ は[連言](@def-01-01-conjunction) $P(a_1) \land P(a_2) \land \dots \land P(a_n)$ に、[存在命題](@def-01-03-quantifiers) $\exists x \in X,\; P(x)$ は[選言](@def-01-01-disjunction) $P(a_1) \lor P(a_2) \lor \dots \lor P(a_n)$ にそれぞれ対応する。この観点からは、[量化子の否定法則](@thm-01-03-quantifier-negation)は 1.2 節の[ド・モルガンの法則](@thm-01-02-basic-laws)を一般の（無限を含む）[変域](@def-01-03-predicate)へ拡張したものと理解できる。
:::

[量化子の否定法則](@thm-01-03-quantifier-negation)と 1.2 節の[含意の否定](@thm-01-02-implication-laws)を組み合わせると、数学の定理の典型的な形である「[含意](@def-01-01-implication)を含む[全称命題](@def-01-03-quantifiers)」の[否定](@def-01-01-negation)が直ちに得られる。

::: {#cor-01-03-universal-implication-negation}
## 含意を含む全称命題の否定
任意の空でない[変域](@def-01-03-predicate) $X$ と $X$ 上の任意の[述語](@def-01-03-predicate) $P(x), Q(x)$ に対し、次の[論理的同値](@def-01-02-logical-equivalence)が成り立つ。
$$\neg\Bigl(\forall x \in X,\; \bigl(P(x) \Rightarrow Q(x)\bigr)\Bigr) \equiv \exists x \in X,\; \bigl(P(x) \land \neg Q(x)\bigr)$$ {#eq-01-03-neg-universal-implication}
:::

::: {.proof}
まず[全称命題の否定](@thm-01-03-quantifier-negation)を[述語](@def-01-03-predicate) $P(x) \Rightarrow Q(x)$ に適用すると、
$$\neg\Bigl(\forall x \in X,\; \bigl(P(x) \Rightarrow Q(x)\bigr)\Bigr) \equiv \exists x \in X,\; \neg\bigl(P(x) \Rightarrow Q(x)\bigr)$$
を得る。ここで各 $a \in X$ に対し、[含意の否定](@thm-01-02-implication-laws)により $\neg\bigl(P(a) \Rightarrow Q(a)\bigr)$ と $P(a) \land \neg Q(a)$ は同じ[真理値](@def-01-01-proposition)をとる。よって[存在命題の定義](@def-01-03-quantifiers)より、
$$\exists x \in X,\; \neg\bigl(P(x) \Rightarrow Q(x)\bigr) \equiv \exists x \in X,\; \bigl(P(x) \land \neg Q(x)\bigr)$$
が成り立つ。以上を合わせて @eq-01-03-neg-universal-implication を得る。
:::

[含意を含む全称命題の否定](@cor-01-03-universal-implication-negation)は、全称含意 $\forall x \in X,\; \bigl(P(x) \Rightarrow Q(x)\bigr)$ が偽であることを示す（反証する）には、$P(a)$ が真でありながら $Q(a)$ が偽となる対象 $a \in X$（**反例**、counterexample）が少なくとも1つ存在することを示せば十分であることを保証している。

::: {#exm-01-03-negation-examples}
## 量化子を含む命題の否定と反例
1. [命題](@def-01-01-proposition) $A$：「すべての素数は奇数である。」を[変域](@def-01-03-predicate) $\mathbb{N}$ 上の[述語](@def-01-03-predicate)を用いて書くと、
   $$A : \forall n \in \mathbb{N},\; \bigl(\text{「} n \text{ は素数である」} \Rightarrow \text{「} n \text{ は奇数である」}\bigr)$$
   となる。[含意を含む全称命題の否定](@cor-01-03-universal-implication-negation)により、その[否定](@def-01-01-negation)は
   $$\neg A \equiv \exists n \in \mathbb{N},\; \bigl(\text{「} n \text{ は素数である」} \land \text{「} n \text{ は奇数でない」}\bigr)$$
   すなわち「奇数でない（偶数の）素数が存在する」である。$n = 2 \in \mathbb{N}$ がこの条件を満たすため $\neg A$ は真であり、したがって元の[命題](@def-01-01-proposition) $A$ は偽である。
2. [命題](@def-01-01-proposition) $B$：$\forall x \in \mathbb{R},\; (x^2 > 1 \Rightarrow x > 1)$ の[否定](@def-01-01-negation)は、[含意を含む全称命題の否定](@cor-01-03-universal-implication-negation)より
   $$\neg B \equiv \exists x \in \mathbb{R},\; \bigl(x^2 > 1 \land \neg(x > 1)\bigr) \equiv \exists x \in \mathbb{R},\; (x^2 > 1 \land x \le 1)$$
   となる。$x = -2 \in \mathbb{R}$ は $(-2)^2 = 4 > 1$ かつ $-2 \le 1$ を満たす反例であるため、$\neg B$ は真、元の[命題](@def-01-01-proposition) $B$ は偽である。
:::

---

### 多重量化子と量化子の順序

2変数以上の[述語](@def-01-03-predicate)に複数の量化子を組み合わせた[命題](@def-01-01-proposition)（たとえば $\forall x \in X,\; \exists y \in Y,\; P(x, y)$）では、量化子は**左（外側）から右（内側）へ順に**解釈する。すなわち、$\forall x \in X,\; \exists y \in Y,\; P(x, y)$ は
$$\forall x \in X,\; \bigl(\exists y \in Y,\; P(x, y)\bigr)$$
を意味し、「$x \in X$ を1つ任意に選んだとき、その $x$ に応じて $P(x, y)$ を満たす $y \in Y$ が少なくとも1つ存在する」と読む。

ここで決定的に重要なのが、**量化子の順序を入れ替えたときに[命題](@def-01-01-proposition)の意味が変わるかどうか**である。

::: {#thm-01-03-quantifier-order}
## 量化子の交換と順序関係
任意の空でない[変域](@def-01-03-predicate) $X, Y$ と $X, Y$ 上の任意の2変数述語 $P(x, y)$ に対し、以下が成り立つ。

1. **同じ種類の量化子は交換できる:**
   $$\bigl(\forall x \in X,\; \forall y \in Y,\; P(x, y)\bigr) \equiv \bigl(\forall y \in Y,\; \forall x \in X,\; P(x, y)\bigr)$$
   $$\bigl(\exists x \in X,\; \exists y \in Y,\; P(x, y)\bigr) \equiv \bigl(\exists y \in Y,\; \exists x \in X,\; P(x, y)\bigr)$$
2. **異なる種類の量化子については、次の[含意](@def-01-01-implication)が常に真である:**
   $$\bigl(\exists y \in Y,\; \forall x \in X,\; P(x, y)\bigr) \Rightarrow \bigl(\forall x \in X,\; \exists y \in Y,\; P(x, y)\bigr)$$ {#eq-01-03-exists-forall-implies-forall-exists}
:::

::: {.proof}
空でない[変域](@def-01-03-predicate) $X, Y$ と2変数述語 $P(x, y)$ を任意にとる。

**(1)** [全称命題の定義](@def-01-03-quantifiers)を2回適用すると、$\forall x \in X,\; \forall y \in Y,\; P(x, y)$ が真であるのは「任意の $a \in X$ に対し、任意の $b \in Y$ について $P(a, b)$ が真である」とき、すなわち「すべての組 $(a, b)$（$a \in X, b \in Y$）に対して $P(a, b)$ が真である」ときに限られる。同様に $\forall y \in Y,\; \forall x \in X,\; P(x, y)$ もまったく同じ条件のもとで真となるため、両者は[論理的に同値](@def-01-02-logical-equivalence)である。

[存在量化子](@def-01-03-quantifiers)についても同様に、[存在命題の定義](@def-01-03-quantifiers)を2回適用すると、$\exists x \in X,\; \exists y \in Y,\; P(x, y)$ と $\exists y \in Y,\; \exists x \in X,\; P(x, y)$ はいずれも「$P(a, b)$ が真となる組 $(a, b)$（$a \in X, b \in Y$）が少なくとも1つ存在する」ときに限り真となるため、[論理的に同値](@def-01-02-logical-equivalence)である。

**(2)** [含意の定義](@def-01-01-implication)により、前件 $\exists y \in Y,\; \forall x \in X,\; P(x, y)$ が真であると仮定したときに後件 $\forall x \in X,\; \exists y \in Y,\; P(x, y)$ が真になることを示せばよい（前件が偽のときは[含意](@def-01-01-implication)は自動的に真である）。

前件が真であると仮定すると、[存在命題の定義](@def-01-03-quantifiers)により、$\forall x \in X,\; P(x, b_0)$ が真となるような $b_0 \in Y$ が少なくとも1つ存在する。ここで任意の $a \in X$ を1つとる。[全称命題の定義](@def-01-03-quantifiers)により、この $a$ に対して $P(a, b_0)$ は真である。したがって $y = b_0 \in Y$ を選ぶことで $P(a, y)$ が真となる $y \in Y$ が存在するため、[存在命題の定義](@def-01-03-quantifiers)により $\exists y \in Y,\; P(a, y)$ が真である。$a \in X$ は任意であったから、[全称命題の定義](@def-01-03-quantifiers)により後件 $\forall x \in X,\; \exists y \in Y,\; P(x, y)$ も真である。よって @eq-01-03-exists-forall-implies-forall-exists は常に真である。
:::

[異なる量化子の順序関係](@thm-01-03-quantifier-order)を図式的に捉えると @fig-01-03-quantifier-order のようになる。$\forall x \in X,\; \exists y \in Y,\; P(x, y)$ では各 $x$ ごとに別々の $y$ を選んでよいのに対し、$\exists y \in Y,\; \forall x \in X,\; P(x, y)$ ではすべての $x$ に対して**共通の1つの $y_0$** が機能しなければならない。

![多重量化子の順序による違い（∀x∃y と ∃y∀x の比較）](../../assets/figures/fig-01-03-quantifier-order.svg){#fig-01-03-quantifier-order}

<!-- FIGURE_SPEC
id: fig-01-03-quantifier-order
output: assets/figures/fig-01-03-quantifier-order.svg
type: svg
size: 840x400
description: |
  左右2パネルの比較図で、異なる量化子の順序による意味の違いを視覚化する。
  左パネルのタイトルは「∀x ∈ X, ∃y ∈ Y, P(x, y)（x ごとに y を選んでよい）」。
  左側に領域 X（中に点 x1, x2, x3）、右側に領域 Y（中に点 y1, y2, y3）を楕円で描き、
  x1 -> y1、x2 -> y2、x3 -> y3 へそれぞれ矢印を引く（各矢印は「P(x, y) が真」を表す）。
  右パネルのタイトルは「∃y ∈ Y, ∀x ∈ X, P(x, y)（すべての x に共通の y0 が存在）」。
  左側に領域 X（中に点 x1, x2, x3）、右側に領域 Y（中に強調された点 y0 と他の点）を楕円で描き、
  x1, x2, x3 のすべてから単一の点 y0 へ向かって矢印が集中する様子を描く。
  左右パネルの中央下部に「右 ⇒ 左 は常に真、逆（左 ⇒ 右）は一般には偽」の注記を配置する。
labels:
  - "∀x ∈ X, ∃y ∈ Y, P(x, y)"
  - "∃y ∈ Y, ∀x ∈ X, P(x, y)"
  - "X"
  - "Y"
  - "x1, x2, x3"
  - "y1, y2, y3"
  - "y0"
  - "右の主張が真ならば左の主張も真（逆は一般には偽）"
style_notes: "白背景、クリーンな学術図表スタイル。領域 X は淡い青系、領域 Y は淡い緑系の楕円とし、右パネルの共通点 y0 と集中する矢印は橙または濃青で強調する。文字が重ならない十分な余白を確保する。"
-->

したがって、@eq-01-03-exists-forall-implies-forall-exists の逆は一般には成り立たない。

::: {#exm-01-03-quantifier-order-counterexample}
## 異なる量化子の交換が成り立たない反例
[変域](@def-01-03-predicate)を $X = \mathbb{R}, Y = \mathbb{R}$ とし、2変数述語 $P(x, y)$ を「$x < y$」とする。

1. $\forall x \in \mathbb{R},\; \exists y \in \mathbb{R},\; (x < y)$ は**真**である。実際、任意の実数 $x$ を与えたとき、$y = x + 1 \in \mathbb{R}$ とおけば $x < x + 1$ が成り立つ（$y$ の選び方は $x$ に依存している）。
2. $\exists y \in \mathbb{R},\; \forall x \in \mathbb{R},\; (x < y)$ は**偽**である。実際、どんな実数 $y_0 \in \mathbb{R}$ を1つ固定しても、$x = y_0 \in \mathbb{R}$ をとれば $y_0 < y_0$ は偽となるため、すべての $x \in \mathbb{R}$ に対して $x < y_0$ が成り立つような $y_0$（すなわち「すべての実数より大きい実数」）は存在しない。

以上より、$\forall x \in X,\; \exists y \in Y,\; P(x, y)$ と $\exists y \in Y,\; \forall x \in X,\; P(x, y)$ は[論理的に同値](@def-01-02-logical-equivalence)ではない。
:::

複数の量化子が連なった[命題](@def-01-01-proposition)を[否定](@def-01-01-negation)する場合は、[量化子の否定法則](@thm-01-03-quantifier-negation)を**外側の量化子から1つずつ順に**適用すれば機械的に求められる。

::: {#exm-01-03-nested-negation}
## 多重量化子の否定
1. [命題](@def-01-01-proposition) $\forall x \in \mathbb{R},\; \exists y \in \mathbb{R},\; (x + y = 0)$ の[否定](@def-01-01-negation)を、[量化子の否定法則](@thm-01-03-quantifier-negation)を2回適用して求める。
   $$\begin{aligned}
   \neg\bigl(\forall x \in \mathbb{R},\; \exists y \in \mathbb{R},\; (x + y = 0)\bigr)
   &\equiv \exists x \in \mathbb{R},\; \neg\bigl(\exists y \in \mathbb{R},\; (x + y = 0)\bigr) && \text{（全称命題の否定）} \\
   &\equiv \exists x \in \mathbb{R},\; \forall y \in \mathbb{R},\; \neg(x + y = 0) && \text{（存在命題の否定）} \\
   &\equiv \exists x \in \mathbb{R},\; \forall y \in \mathbb{R},\; (x + y \neq 0)
   \end{aligned}$$
   なお、元の[命題](@def-01-01-proposition)は任意の実数 $x$ に対し $y = -x$ を選べば成り立つため真であり、その[否定](@def-01-01-negation)は偽である。
2. （解析学に現れる多重量化子の[否定](@thm-01-03-quantifier-negation)練習）実数の列 $a_1, a_2, a_3, \dots$ に対して、次の3重の量化子を含む[命題](@def-01-01-proposition)を考える（ここで正の実数全体の[変域](@def-01-03-predicate)を $\mathbb{R}_{>0}$ と書く。解析学における数列の極限の厳密な理論には立ち入らず、論理式の変形例として扱う）。
   $$\forall \varepsilon \in \mathbb{R}_{>0},\; \exists N \in \mathbb{N},\; \forall n \in \mathbb{N},\; \bigl(n \ge N \Rightarrow |a_n| < \varepsilon\bigr)$$
   この[命題](@def-01-01-proposition)の[否定](@def-01-01-negation)は、[量化子の否定法則](@thm-01-03-quantifier-negation)と[含意の否定](@thm-01-02-implication-laws)を外側から順に適用することで次のように得られる。
   $$\begin{aligned}
   &\neg\Bigl(\forall \varepsilon \in \mathbb{R}_{>0},\; \exists N \in \mathbb{N},\; \forall n \in \mathbb{N},\; \bigl(n \ge N \Rightarrow |a_n| < \varepsilon\bigr)\Bigr) \\
   &\equiv \exists \varepsilon \in \mathbb{R}_{>0},\; \neg\Bigl(\exists N \in \mathbb{N},\; \forall n \in \mathbb{N},\; \bigl(n \ge N \Rightarrow |a_n| < \varepsilon\bigr)\Bigr) \\
   &\equiv \exists \varepsilon \in \mathbb{R}_{>0},\; \forall N \in \mathbb{N},\; \neg\Bigl(\forall n \in \mathbb{N},\; \bigl(n \ge N \Rightarrow |a_n| < \varepsilon\bigr)\Bigr) \\
   &\equiv \exists \varepsilon \in \mathbb{R}_{>0},\; \forall N \in \mathbb{N},\; \exists n \in \mathbb{N},\; \neg\bigl(n \ge N \Rightarrow |a_n| < \varepsilon\bigr) \\
   &\equiv \exists \varepsilon \in \mathbb{R}_{>0},\; \forall N \in \mathbb{N},\; \exists n \in \mathbb{N},\; \bigl(n \ge N \land \neg(|a_n| < \varepsilon)\bigr) \\
   &\equiv \exists \varepsilon \in \mathbb{R}_{>0},\; \forall N \in \mathbb{N},\; \exists n \in \mathbb{N},\; \bigl(n \ge N \land |a_n| \ge \varepsilon\bigr)
   \end{aligned}$$
   （最後の変形では実数の大小関係の性質より $\neg(|a_n| < \varepsilon)$ を $|a_n| \ge \varepsilon$ に書き換えている。）直感に頼らず法則を順に適用するだけで、複雑な[命題](@def-01-01-proposition)の[否定](@def-01-01-negation)も誤りなく導ける。
:::

---

### 量化子と論理結合子の分配関係

最後に、量化子 $\forall, \exists$ と論理結合子 $\land, \lor$ の組み合わせにおいて、量化子を分配できる場合とできない場合を整理する。

::: {#thm-01-03-quantifier-distribution}
## 量化子と連言・選言の分配関係
任意の空でない[変域](@def-01-03-predicate) $X$ と $X$ 上の任意の[述語](@def-01-03-predicate) $P(x), Q(x)$ に対し、以下が成り立つ。

1. **$\forall$ と $\land$ の分配（[論理的同値](@def-01-02-logical-equivalence)）:**
   $$\forall x \in X,\; \bigl(P(x) \land Q(x)\bigr) \equiv \bigl(\forall x \in X,\; P(x)\bigr) \land \bigl(\forall x \in X,\; Q(x)\bigr)$$ {#eq-01-03-forall-and}
2. **$\exists$ と $\lor$ の分配（[論理的同値](@def-01-02-logical-equivalence)）:**
   $$\exists x \in X,\; \bigl(P(x) \lor Q(x)\bigr) \equiv \bigl(\exists x \in X,\; P(x)\bigr) \lor \bigl(\exists x \in X,\; Q(x)\bigr)$$ {#eq-01-03-exists-or}
3. **$\forall$ と $\lor$、および $\exists$ と $\land$（一方向の[含意](@def-01-01-implication)のみ常に真）:**
   $$\Bigl(\bigl(\forall x \in X,\; P(x)\bigr) \lor \bigl(\forall x \in X,\; Q(x)\bigr)\Bigr) \Rightarrow \Bigl(\forall x \in X,\; \bigl(P(x) \lor Q(x)\bigr)\Bigr)$$
   $$\Bigl(\exists x \in X,\; \bigl(P(x) \land Q(x)\bigr)\Bigr) \Rightarrow \Bigl(\bigl(\exists x \in X,\; P(x)\bigr) \land \bigl(\exists x \in X,\; Q(x)\bigr)\Bigr)$$
:::

::: {.proof}
空でない[変域](@def-01-03-predicate) $X$ と $X$ 上の[述語](@def-01-03-predicate) $P(x), Q(x)$ を任意にとる。

**(1)** [全称命題の定義](@def-01-03-quantifiers)と[連言の定義](@def-01-01-conjunction)により、左辺 $\forall x \in X,\; \bigl(P(x) \land Q(x)\bigr)$ が真であるのは「すべての $a \in X$ に対して $P(a)$ と $Q(a)$ がともに真である」ときに限られる。これは「すべての $a \in X$ に対して $P(a)$ が真であり、かつすべての $a \in X$ に対して $Q(a)$ が真である」ことと一致するから、[全称命題の定義](@def-01-03-quantifiers)と[連言の定義](@def-01-01-conjunction)により右辺が真であることと一致する。よって @eq-01-03-forall-and が成り立つ。

**(2)** [存在命題の定義](@def-01-03-quantifiers)と[選言の定義](@def-01-01-disjunction)により、左辺 $\exists x \in X,\; \bigl(P(x) \lor Q(x)\bigr)$ が真であるのは「$P(a)$ または $Q(a)$ の少なくとも一方が真となる $a \in X$ が存在する」ときに限られる。これは「$P(a)$ が真となる $a \in X$ が存在するか、または $Q(a)$ が真となる $a \in X$ が存在する」ことと一致するから、[存在命題の定義](@def-01-03-quantifiers)と[選言の定義](@def-01-01-disjunction)により右辺が真であることと一致する。よって @eq-01-03-exists-or が成り立つ。

**(3) の前半:** 前件 $\bigl(\forall x \in X,\; P(x)\bigr) \lor \bigl(\forall x \in X,\; Q(x)\bigr)$ が真であると仮定する。[選言の定義](@def-01-01-disjunction)より、$\forall x \in X,\; P(x)$ が真であるか、$\forall x \in X,\; Q(x)$ が真であるかの少なくとも一方が成り立つ。前者が真であれば、任意の $a \in X$ に対して $P(a)$ が真であるため[選言の定義](@def-01-01-disjunction)により $P(a) \lor Q(a)$ も真である。後者が真であっても同様に、任意の $a \in X$ に対して $Q(a)$ が真ゆえ $P(a) \lor Q(a)$ が真である。いずれの場合も $\forall x \in X,\; \bigl(P(x) \lor Q(x)\bigr)$ が真となるため、前半の[含意](@def-01-01-implication)は常に真である。

**(3) の後半:** 前件 $\exists x \in X,\; \bigl(P(x) \land Q(x)\bigr)$ が真であると仮定する。[存在命題の定義](@def-01-03-quantifiers)より、$P(a_0) \land Q(a_0)$ が真となる $a_0 \in X$ が存在する。[連言の定義](@def-01-01-conjunction)より $P(a_0)$ と $Q(a_0)$ はともに真である。したがって、この同じ $a_0$ によって $\exists x \in X,\; P(x)$ と $\exists x \in X,\; Q(x)$ がともに真となり、[連言の定義](@def-01-01-conjunction)により後件 $\bigl(\exists x \in X,\; P(x)\bigr) \land \bigl(\exists x \in X,\; Q(x)\bigr)$ も真である。よって後半の[含意](@def-01-01-implication)も常に真である。
:::

[量化子と連言・選言の分配関係](@thm-01-03-quantifier-distribution)の (3) について、逆の[含意](@def-01-01-implication)が一般には成り立たないことは次の反例で確かめられる。

::: {#exm-01-03-distribution-counterexample}
## $\forall$ と $\lor$、$\exists$ と $\land$ が分配できない反例
[変域](@def-01-03-predicate)を $X = \mathbb{Z}$ とし、[述語](@def-01-03-predicate) $P(x)$ を「$x$ は偶数である」、$Q(x)$ を「$x$ は奇数である」とする。

1. **$\forall$ と $\lor$:** $\forall x \in \mathbb{Z},\; \bigl(P(x) \lor Q(x)\bigr)$（「すべての整数は偶数または奇数である」）は**真**である。しかし、$\bigl(\forall x \in \mathbb{Z},\; P(x)\bigr) \lor \bigl(\forall x \in \mathbb{Z},\; Q(x)\bigr)$（「すべての整数が偶数であるか、またはすべての整数が奇数である」）は、どちらの選言肢も偽であるため**偽**である。
2. **$\exists$ と $\land$:** $\bigl(\exists x \in \mathbb{Z},\; P(x)\bigr) \land \bigl(\exists x \in \mathbb{Z},\; Q(x)\bigr)$（後ろの[束縛変数](@def-01-03-free-bound-variables)を書き換えて $\bigl(\exists x \in \mathbb{Z},\; P(x)\bigr) \land \bigl(\exists y \in \mathbb{Z},\; Q(y)\bigr)$ と見れば明確なように、「ある偶数 $x$ が存在し、かつある奇数 $y$ が存在する」）は、たとえば $2$（偶数）と $3$（奇数）が存在するため**真**である。しかし、$\exists x \in \mathbb{Z},\; \bigl(P(x) \land Q(x)\bigr)$（「偶数かつ奇数である整数が存在する」）は、同じ1つの整数が両方を同時に満たすことはないため**偽**である。
:::

---

### 演習問題

1. 次の各[命題](@def-01-01-proposition)の[真理値](@def-01-01-proposition)を求め、真であればその根拠（[存在命題](@def-01-03-quantifiers)なら具体例）を、偽であれば反例（[存在命題](@def-01-03-quantifiers)なら偽である理由）を述べよ。
   1. $\forall n \in \mathbb{N},\; n^2 \ge n$
   2. $\forall x \in \mathbb{R},\; x^2 \ge x$
   3. $\exists x \in \mathbb{Q},\; 3x - 2 = 0$
   4. $\exists x \in \mathbb{Z},\; 3x - 2 = 0$

2. 次の各[命題](@def-01-01-proposition)の[否定](@def-01-01-negation)を、$\neg$ が不等号・等号などの基本述語の直前にのみ現れる（または $\neq, \le, <$ などに書き換えた）形で表し、元の[命題](@def-01-01-proposition)と[否定](@def-01-01-negation)のどちらが真であるかを判定せよ。
   1. $\forall x \in \mathbb{R},\; (x^2 = 9 \Rightarrow x = 3)$
   2. $\exists x \in \mathbb{R},\; (x^2 + 1 = 0)$
   3. $\forall x \in \mathbb{R},\; \exists y \in \mathbb{R},\; (xy = 1)$
   4. $\exists y \in \mathbb{R},\; \forall x \in \mathbb{R},\; (xy = 0)$

3. [一意存在量化子](@def-01-03-unique-existence)について、以下の2つの問いに答えよ。
   1. 2つの[命題](@def-01-01-proposition) $\exists! x \in \mathbb{R},\; x^3 = 8$ および $\exists! x \in \mathbb{R},\; x^2 + 1 = 0$ の[真理値](@def-01-01-proposition)をそれぞれ求めよ。
   2. @eq-01-03-unique-existence に[ド・モルガンの法則](@thm-01-02-basic-laws)、[量化子の否定法則](@thm-01-03-quantifier-negation)、および[含意の否定](@thm-01-02-implication-laws)を適用して、$\neg\bigl(\exists! x \in X,\; P(x)\bigr)$ を $\neg$ が量化子の外側に残らない形に書き換え、その意味を日本語で説明せよ。

4. [変域](@def-01-03-predicate)を $X = \mathbb{N}, Y = \mathbb{N}$ とし、2変数述語 $P(x, y)$ を「$x$ は $y$ を割り切る（すなわちある $k \in \mathbb{N}$ が存在して $y = kx$ となる）」とする。次の4つの[命題](@def-01-01-proposition)の[真理値](@def-01-01-proposition)をすべて判定せよ。
   1. $\forall x \in \mathbb{N},\; \exists y \in \mathbb{N},\; P(x, y)$
   2. $\exists y \in \mathbb{N},\; \forall x \in \mathbb{N},\; P(x, y)$
   3. $\forall y \in \mathbb{N},\; \exists x \in \mathbb{N},\; P(x, y)$
   4. $\exists x \in \mathbb{N},\; \forall y \in \mathbb{N},\; P(x, y)$

5. 空でない[変域](@def-01-03-predicate) $X$ と $X$ 上の任意の[述語](@def-01-03-predicate) $P(x), Q(x)$ に対し、次の[含意](@def-01-01-implication)が常に真であることを[量化子の定義](@def-01-03-quantifiers)および 1.1 節の定義のみを用いて証明せよ。また、逆の[含意](@def-01-01-implication)が一般には成り立たないことを示す反例を1つ挙げよ。
   $$\Bigl(\forall x \in X,\; \bigl(P(x) \Rightarrow Q(x)\bigr)\Bigr) \Rightarrow \Bigl(\bigl(\forall x \in X,\; P(x)\bigr) \Rightarrow \bigl(\forall x \in X,\; Q(x)\bigr)\Bigr)$$

::: {.callout-tip collapse="true"}
## ヒント・解答方針

**問1**

* (1) **真**。任意の $n \in \mathbb{N}$ は $n \ge 1$ を満たすため、両辺に正の数 $n$ を掛けて $n^2 \ge n$。
* (2) **偽**。反例として $x = \frac{1}{2} \in \mathbb{R}$ をとると、$\left(\frac{1}{2}\right)^2 = \frac{1}{4} < \frac{1}{2}$。
* (3) **真**。$x = \frac{2}{3} \in \mathbb{Q}$ が $3x - 2 = 0$ を満たす。
* (4) **偽**。$3x - 2 = 0$ を満たす実数は $x = \frac{2}{3}$ のみであり、これは整数ではない。

**問2**

* (1) [否定](@def-01-01-negation)は $\exists x \in \mathbb{R},\; (x^2 = 9 \land x \neq 3)$。$x = -3 \in \mathbb{R}$ がこれを満たすため、**[否定](@def-01-01-negation)が真**（元の[命題](@def-01-01-proposition)は偽）。
* (2) [否定](@def-01-01-negation)は $\forall x \in \mathbb{R},\; (x^2 + 1 \neq 0)$。任意の実数 $x$ で $x^2 + 1 \ge 1 > 0$ なので、**[否定](@def-01-01-negation)が真**（元の[命題](@def-01-01-proposition)は偽）。
* (3) [否定](@def-01-01-negation)は $\exists x \in \mathbb{R},\; \forall y \in \mathbb{R},\; (xy \neq 1)$。$x = 0 \in \mathbb{R}$ をとると任意の $y \in \mathbb{R}$ で $0 \cdot y = 0 \neq 1$ なので、**[否定](@def-01-01-negation)が真**（元の[命題](@def-01-01-proposition)は偽）。
* (4) [否定](@def-01-01-negation)は $\forall y \in \mathbb{R},\; \exists x \in \mathbb{R},\; (xy \neq 0)$。元の[命題](@def-01-01-proposition)は $y = 0 \in \mathbb{R}$ を選べば任意の $x \in \mathbb{R}$ で $x \cdot 0 = 0$ が成り立つため、**元の[命題](@def-01-01-proposition)が真**（[否定](@def-01-01-negation)は偽）。

**問3**

* (1) $\exists! x \in \mathbb{R},\; x^3 = 8$ は実数解が $x = 2$ のみなので**真**。$\exists! x \in \mathbb{R},\; x^2 + 1 = 0$ はそもそも解が存在しないため**偽**。
* (2) @eq-01-03-unique-existence の[否定](@def-01-01-negation)に[ド・モルガンの法則](@thm-01-02-basic-laws)、[量化子の否定法則](@thm-01-03-quantifier-negation)、[含意の否定](@thm-01-02-implication-laws)を順に適用すると、
  $$\bigl(\forall x \in X,\; \neg P(x)\bigr) \lor \Bigl(\exists x_1 \in X,\; \exists x_2 \in X,\; \bigl(P(x_1) \land P(x_2) \land x_1 \neq x_2\bigr)\Bigr)$$
  を得る。これは「$P(x)$ を満たす $x \in X$ が1つも存在しないか、または異なる2つ以上の $x_1, x_2 \in X$ が $P(x)$ を満たす」ことを意味する。

**問4**

* (1) **真**。任意の $x \in \mathbb{N}$ に対し $y = x \in \mathbb{N}$ をとれば $y = 1 \cdot x$ なので $x$ は $y$ を割り切る。
* (2) **偽**。どの $y \in \mathbb{N}$ を固定しても、$x = y + 1 \in \mathbb{N}$ は $y$ より大きいため $y$ を割り切れない。
* (3) **真**。任意の $y \in \mathbb{N}$ に対し $x = 1 \in \mathbb{N}$ をとれば $y = y \cdot 1$ なので $1$ は $y$ を割り切る（実際、(4) が真なので[異なる量化子の順序関係](@thm-01-03-quantifier-order)からも直ちに真とわかる）。
* (4) **真**。$x = 1 \in \mathbb{N}$ をとれば、任意の $y \in \mathbb{N}$ を $1$ は割り切る。

**問5**

* **証明:** 前件 $\forall x \in X,\; \bigl(P(x) \Rightarrow Q(x)\bigr)$ が真であると仮定し、さらに $\forall x \in X,\; P(x)$ も真であると仮定する。任意の $a \in X$ を1つとると、両仮定より $P(a) \Rightarrow Q(a)$ と $P(a)$ がともに真である。[含意の定義](@def-01-01-implication)により、$P(a)$ が真かつ $P(a) \Rightarrow Q(a)$ が真ならば $Q(a)$ は真でなければならない。$a \in X$ は任意であったから $\forall x \in X,\; Q(x)$ が真となる。よって全体の[含意](@def-01-01-implication)は常に真である。
* **逆の反例:** $X = \mathbb{Z}$、$P(x)$：「$x$ は偶数である」、$Q(x)$：「$x$ は $4$ の倍数である」とする。このとき $\forall x \in \mathbb{Z},\; P(x)$ は偽であるため、[含意](@def-01-01-implication) $\bigl(\forall x \in \mathbb{Z},\; P(x)\bigr) \Rightarrow \bigl(\forall x \in \mathbb{Z},\; Q(x)\bigr)$ は前件が偽ゆえ真である。一方、$\forall x \in \mathbb{Z},\; \bigl(P(x) \Rightarrow Q(x)\bigr)$ は $x = 2$ を反例として偽である。したがって逆の[含意](@def-01-01-implication)は成り立たない。
:::
