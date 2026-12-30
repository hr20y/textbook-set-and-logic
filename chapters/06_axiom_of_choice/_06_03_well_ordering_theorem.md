## 整列可能定理と三者の同値性

### 導入

4.4 節で私たちは、自然数全体の集合 $(\mathbb{N}, \le)$ がもつ「空でない任意の部分集合が必ず最小元をもつ」という性質を一般化し、**整列集合**（@def-04-04-well-ordered-set）を定義した。整数 $\mathbb{Z}$ や実数 $\mathbb{R}$ は通常の大小関係 $\le$ に関しては整列集合ではないが、$\mathbb{Z}$ の場合は $0 \prec 1 \prec -1 \prec 2 \prec -2 \prec \cdots$ のように並べ替えることで整列順序を入れることができた。そこで 4.4 節の展望コラムにおいて、私たちは次の根源的な問いを掲げた。

> **任意の集合 $X$（たとえば実数全体 $\mathbb{R}$ やそのべき集合 $\mathcal{P}(\mathbb{R})$ のような巨大な非可算集合であっても）の上に、何らかの整列順序を入れることができるだろうか？**

この問いに肯定的な答えを与える命題こそが、1904 年にツェルメロが選択公理を導入して最初に証明した**整列可能定理**である。しかも驚くべきことに、6.1 節の**選択公理（$\mathrm{AC}$）**、6.2 節の**ツォルンの補題（$\mathrm{ZL}$）**、そして本節の**整列可能定理（$\mathrm{WO}$）**の3つは、選択公理を含まない通常の集合論の枠組みにおいて**互いに完全に同値**である。すでに 6.2 節で $\mathrm{AC} \Rightarrow \mathrm{ZL}$（@thm-06-02-ac-implies-zorn）を証明したため、本節で $\mathrm{ZL} \Rightarrow \mathrm{WO} \Rightarrow \mathrm{AC}$ を示せば、これら3大原理の同値性が完結する。

さらに、5.3 節のコラムから保留していたもう1つの大問題——**濃度の比較可能性**（「任意の2つの集合 $A, B$ に対し、$\lvert A \rvert \le \lvert B \rvert$ または $\lvert B \rvert \le \lvert A \rvert$ が成り立つか」）——も、整列集合の理論を通じてついに完全に決着がつく。

本節は本書『集合と論理』の最終節として、公理的集合論の順序数や超限再帰に頼らず、これまでの章で築いた道具のみを用いて以下の3つの柱を厳密に証明する。

1. **順序同型・始切片の整備と三者の同値性（$\mathrm{AC} \Leftrightarrow \mathrm{ZL} \Leftrightarrow \mathrm{WO}$）:** 順序同型と始切片の基本性質を本文中で自足的に確立したうえで、部分整列集合族 $(\mathcal{W}(X), \preceq)$ にツォルンの補題を適用して $\mathrm{ZL} \Rightarrow \mathrm{WO}$ を証明し、$\mathrm{WO} \Rightarrow \mathrm{AC}$ とあわせて三者の完全同値性を完結させる。
2. **整列集合の比較定理とハルトークスの定理（いずれも選択公理不要）:** 任意の2つの整列集合は「一方が他方の始切片と順序同型」になることを超限再帰なしで証明し、さらに任意の集合 $A$ に対し単射 $H(A) \to A$ が存在しない整列集合 $H(A) = \mathcal{W}(A) / {\cong}$ を構成する**ハルトークスの定理**を確立する（5.3 節コラムの予告の回収）。
3. **濃度の比較可能性定理と選択公理との同値性:** 整列可能定理と比較定理から濃度の比較可能性・三分律を導き、逆にハルトークスの定理から「濃度の比較可能性 $\Rightarrow$ 整列可能定理」を証明することで、**$\mathrm{AC} \Leftrightarrow \mathrm{ZL} \Leftrightarrow \mathrm{WO} \Leftrightarrow$ 濃度の比較可能性**という大統合を完成させる。

---

### 整列可能定理・順序同型・始切片

まず、本節の主役となる**整列可能定理**を正式に定式化しよう。

::: {#def-06-03-well-ordering-theorem}
## 整列可能定理（$\mathrm{WO}$）
次の主張を**整列可能定理**（Well-Ordering Theorem / Zermelo's Well-Ordering Theorem、略記 **$\mathrm{WO}$**）という。

> 任意の集合 $X$ に対して、$X$ 上の**整列順序** $\le$（@def-04-04-well-ordered-set）が少なくとも1つ存在する。すなわち、任意の集合 $X$ は整列集合 $(X, \le)$ にすることができる。
:::

::: {.callout-note}
## 補足：既存の順序とは別の順序を入れてよい
整列可能定理が主張するのは、「与えられた集合 $X$ の上に**何らかの**整列順序 $\le$ が存在する」ことである。$X$ がもともと別の順序（たとえば $\mathbb{R}$ の通常の大小関係）を備えている場合でも、新しく入れる整列順序が元の順序と一致する必要はない（実際、$\mathbb{R}$ の通常の大小関係は整列順序ではない）。
:::

次に、整列可能定理の証明（$\mathrm{ZL} \Rightarrow \mathrm{WO}$）および整列集合の比較定理・ハルトークスの定理の双方で中核的な役割を果たす**順序保存写像**・**順序同型**・**始切片**を厳密に定義しよう（4.4 節の演習問題 5 で扱った順序同型を、本節の定理証明の直接の論拠とするため、ここで正式に定義して必要な性質を自足的に確立する）。

::: {#def-06-03-order-isomorphism-and-segment}
## 順序保存写像・順序同型・始切片
$(X, \le_X)$ および $(Y, \le_Y)$ を半順序集合（@def-04-04-partial-order）とし、付随する狭義半順序をそれぞれ $<_X, <_Y$ と書く。

1. **順序保存写像・狭義順序保存写像:** 写像 $f: X \to Y$ が、
   * $\forall x_1, x_2 \in X,\; \bigl(x_1 \le_X x_2 \Rightarrow f(x_1) \le_Y f(x_2)\bigr)$ を満たすとき、$f$ を**順序保存写像**（order-preserving map）という。
   * $\forall x_1, x_2 \in X,\; \bigl(x_1 <_X x_2 \Rightarrow f(x_1) <_Y f(x_2)\bigr)$ を満たすとき、$f$ を**狭義順序保存写像**（strictly order-preserving map）という。
2. **順序同型:** 写像 $f: X \to Y$ が**全単射**であり、かつ
   $$\forall x_1, x_2 \in X,\; \bigl(x_1 \le_X x_2 \;\Longleftrightarrow\; f(x_1) \le_Y f(x_2)\bigr)$$ {#eq-06-03-order-isomorphism}
   を満たすとき、$f$ を $(X, \le_X)$ から $(Y, \le_Y)$ への**順序同型**（order isomorphism）という（同値に、$f$ が全単射であって $f$ と逆写像 $f^{-1}: Y \to X$ がともに順序保存写像であること）。$(X, \le_X)$ から $(Y, \le_Y)$ への順序同型が存在するとき、$(X, \le_X)$ と $(Y, \le_Y)$ は**順序同型である**といい、
   $$(X, \le_X) \cong (Y, \le_Y)$$ {#eq-06-03-order-iso-symbol}
   と表記する（否定は $(X, \le_X) \not\cong (Y, \le_Y)$ と書き、順序が文脈から明らかなときは $X \cong Y$ と略記する）。
3. **始切片（下向き閉部分集合）:** 半順序集合 $(X, \le_X)$ の部分集合 $S \subseteq X$ が
   $$\forall x \in S,\; \forall y \in X,\; \bigl(y \le_X x \;\Longrightarrow\; y \in S\bigr)$$ {#eq-06-03-initial-segment}
   を満たすとき、$S$ を $(X, \le_X)$ の**始切片**（initial segment / 下向き閉部分集合）という（反射律より、条件 $y \le_X x \Rightarrow y \in S$ は $y <_X x \Rightarrow y \in S$ と同値である）。とくに $S \subsetneq X$ を満たす始切片を**真の始切片**という。
4. **元 $a$ が定める真始切片:** 任意の元 $a \in X$ に対して、$a$ より真に小さい元全体からなる部分集合
   $$X_{< a} = \bigl\{x \in X \;\big|\; x <_X a\bigr\} \subseteq X$$ {#eq-06-03-strict-initial-segment}
   を、**元 $a$ が定める真始切片**（initial segment determined by $a$）という（順序 $R$ を明示するときは $(X, R)_{< a}$ とも表記する）。
:::

本節の後半で繰り返し使う整列集合の基本道具を、1つの補題にまとめて**選択公理を一切使わずに**証明しておこう。

::: {#lem-06-03-well-ordered-basic-tools}
## 整列集合の始切片・引き戻し・順序同型の剛性（選択公理不要）
選択公理を用いずに、以下が成り立つ。

1. **順序同型の基本性質:** 半順序集合 $(X, \le_X), (Y, \le_Y), (Z, \le_Z)$ について、
   * **同値律:** 恒等写像 $\mathrm{id}_X$ は順序同型（反射律）；$f: X \to Y$ が順序同型なら逆写像 $f^{-1}: Y \to X$ も順序同型（対称律）；$f: X \to Y$ と $g: Y \to Z$ が順序同型なら合成写像 $g \circ f: X \to Z$ も順序同型（推移律）。
   * **全順序上の特徴づけ:** $(X, \le_X)$ が**全順序集合**のとき、写像 $f: X \to Y$ が順序同型であるための必要十分条件は、$f$ が**全単射かつ狭義順序保存写像**であることである（また、全順序集合上の狭義順序保存写像はつねに単射である）。
   * **真始切片の保存:** $f: (X, \le_X) \to (Y, \le_Y)$ が順序同型ならば、任意の $a \in X$ に対して $f(X_{< a}) = Y_{< f(a)}$ であり、$f$ の定義域と終域をそれぞれ $X_{< a}, Y_{< f(a)}$ に絞った写像は順序同型 $(X_{< a}, \le_X\vert_{X_{< a}}) \to (Y_{< f(a)}, \le_Y\vert_{Y_{< f(a)}})$ を与える。
2. **整列集合における真の始切片の特徴づけ:** 整列集合 $(X, \le)$ の部分集合 $S \subseteq X$ に対して、$S$ が $(X, \le)$ の**真の始切片**（$S \subsetneq X$ かつ始切片）であるための必要十分条件は、ある元 $a \in X$ が存在して $S = X_{< a}$ となることである。さらにこのとき、$a$ は $a = \min(X \setminus S)$ として**ただ一つ**に定まる。
3. **単射による整列順序の引き戻し:** $(Y, \le_Y)$ を整列集合、$f: X \to Y$ を任意の**単射**とする。$X$ 上の二項関係 $\le_X$ を
   $$x_1 \le_X x_2 \;\overset{\text{def}}{\Longleftrightarrow}\; f(x_1) \le_Y f(x_2) \qquad (x_1, x_2 \in X)$$ {#eq-06-03-pullback-order}
   によって定めると、$(X, \le_X)$ は**整列集合**であり、$f$ の終域を値域 $\operatorname{Im}(f) \subseteq Y$ に絞った写像 $\tilde{f}: (X, \le_X) \to \bigl(\operatorname{Im}(f), \le_Y\vert_{\operatorname{Im}(f)}\bigr)$ は順序同型である。特に、整列集合と順序同型な半順序集合は再び整列集合である。
4. **狭義順序保存写像の膨張性:** $(X, \le)$ を整列集合とする。任意の狭義順序保存写像 $f: X \to X$ は、すべての $x \in X$ に対して
   $$x \le f(x)$$ {#eq-06-03-wo-inflationary}
   を満たす。
5. **真始切片との非同型性と順序同型の一意性（整列集合の剛性）:** $(X, \le_X), (Y, \le_Y)$ を整列集合とするとき、
   * どの元 $a \in X$ に対しても、$(X, \le_X) \not\cong (X_{< a}, \le_X\vert_{X_{< a}})$ である。
   * 相異なる2元 $a, b \in X$（$a \neq b$）に対して、$(X_{< a}, \le_X\vert_{X_{< a}}) \not\cong (X_{< b}, \le_X\vert_{X_{< b}})$ である。
   * $(X, \le_X) \cong (Y, \le_Y)$ であるとき、順序同型写像 $f: X \to Y$ は**ただ一つ**しか存在しない。
:::

::: {.proof}
**(1)**

* **同値律:** $\mathrm{id}_X$ は全単射かつ $x_1 \le_X x_2 \Leftrightarrow \mathrm{id}_X(x_1) \le_X \mathrm{id}_X(x_2)$ を満たすから順序同型である。$f: X \to Y$ が順序同型なら、@thm-03-03-inverse-existence-uniqueness より $f^{-1}: Y \to X$ は全単射であり、任意の $y_1, y_2 \in Y$ に対し $x_1 = f^{-1}(y_1),\; x_2 = f^{-1}(y_2)$ とおけば $y_1 \le_Y y_2 \Leftrightarrow f(x_1) \le_Y f(x_2) \Leftrightarrow x_1 \le_X x_2 \Leftrightarrow f^{-1}(y_1) \le_X f^{-1}(y_2)$ が成り立つから $f^{-1}$ も順序同型である。$f: X \to Y$ と $g: Y \to Z$ が順序同型なら、合成写像 $g \circ f: X \to Z$ は全単射（@thm-03-03-composition-inj-surj の (3)）かつ $x_1 \le_X x_2 \Leftrightarrow f(x_1) \le_Y f(x_2) \Leftrightarrow g(f(x_1)) \le_Z g(f(x_2))$ を満たすから順序同型である。
* **全順序上の特徴づけ:** まず $(X, \le_X)$ が全順序集合、$f: X \to Y$ が狭義順序保存写像とする。$x_1 \neq x_2$ ならば全順序性（@def-04-04-total-order-and-chain の (2)）より $x_1 <_X x_2$ または $x_2 <_X x_1$ であり、それぞれ $f(x_1) <_Y f(x_2)$ または $f(x_2) <_Y f(x_1)$、いずれにせよ $f(x_1) \neq f(x_2)$ を得るから、対偶（@thm-01-02-contrapositive）より $f$ は単射である。
  次に同値性を示す。($\Rightarrow$) $f$ が順序同型ならば全単射であり、$x_1 <_X x_2$（すなわち $x_1 \le_X x_2 \land x_1 \neq x_2$）に対し @eq-06-03-order-isomorphism と単射性から $f(x_1) \le_Y f(x_2) \land f(x_1) \neq f(x_2)$ すなわち $f(x_1) <_Y f(x_2)$ を得る。($\Leftarrow$) $f$ が全単射かつ狭義順序保存であると仮定する。任意の $x_1, x_2 \in X$ に対し、$x_1 \le_X x_2$ なら $x_1 = x_2$ または $x_1 <_X x_2$ より $f(x_1) = f(x_2)$ または $f(x_1) <_Y f(x_2)$、よって $f(x_1) \le_Y f(x_2)$ である。逆向き $f(x_1) \le_Y f(x_2) \Rightarrow x_1 \le_X x_2$ は背理法（@thm-01-04-inference-laws の (4)）で示す：$f(x_1) \le_Y f(x_2)$ かつ $x_1 \not\le_X x_2$ と仮定すると、$(X, \le_X)$ の全順序性より $x_2 <_X x_1$ となるから狭義順序保存性より $f(x_2) <_Y f(x_1)$ を得るが、これは $f(x_1) \le_Y f(x_2)$ と反対称律に矛盾する。よって @eq-06-03-order-isomorphism が成り立ち $f$ は順序同型である。
* **真始切片の保存:** $f: X \to Y$ が順序同型のとき、$f$ の全単射性と @eq-06-03-order-isomorphism より、任意の $x \in X$ に対し $x <_X a \Leftrightarrow f(x) <_Y f(a)$ が成り立つ。したがって任意の $y \in Y$ に対し、$y = f(x)$ なる唯一の $x = f^{-1}(y) \in X$ について
  $$y \in f(X_{< a}) \;\Longleftrightarrow\; x \in X_{< a} \;\Longleftrightarrow\; x <_X a \;\Longleftrightarrow\; f(x) <_Y f(a) \;\Longleftrightarrow\; y \in Y_{< f(a)}$$
  が成り立ち、外延性の原理（@def-02-01-set-equality）より $f(X_{< a}) = Y_{< f(a)}$ を得る。このとき $f$ の定義域を $X_{< a}$・終域を $Y_{< f(a)}$ に絞った写像は単射かつ全射（全単射）であり、誘導順序に関しても @eq-06-03-order-isomorphism をそのまま満たすから順序同型である。

**(2)**

* **($\Leftarrow$):** 任意の $a \in X$ に対し $S = X_{< a}$ とおく。非反射律より $a \not< a$ すなわち $a \notin X_{< a}$ であるから $X_{< a} \subsetneq X$ である。また任意の $x \in X_{< a}$ と $y \in X$ に対し $y \le x$ と仮定すると、$y \le x$ と $x < a$ から混合推移律（@eq-04-04-mixed-transitivity）より $y < a$、すなわち $y \in X_{< a}$ を得る。よって $X_{< a}$ は $(X, \le)$ の真の始切片である。
* **($\Rightarrow$):** $S \subsetneq X$ を $(X, \le)$ の真の始切片とする。$S \subsetneq X$ より差集合 $X \setminus S$ は空でない。$(X, \le)$ は整列集合であるから、$X \setminus S$ は最小元 $a = \min(X \setminus S) \in X \setminus S$ をもつ。$S = X_{< a}$ を双方向包含（@prp-02-01-inclusion-properties の (2)）で示す。
  * **$X_{< a} \subseteq S$:** 任意の $y \in X_{< a}$ をとると $y < a$ である。もし $y \in X \setminus S$ ならば $a = \min(X \setminus S)$ より $a \le y$ となり、$y < a$ と反対称律から矛盾する。よって $y \notin X \setminus S$ すなわち $y \in S$ である。
  * **$S \subseteq X_{< a}$:** 任意の $x \in S$ をとる。もし $a \le x$ であると仮定すると、$S$ が始切片であることから @eq-06-03-initial-segment より $a \in S$ となり $a \in X \setminus S$ に矛盾する。整列集合の全順序性（@prp-04-04-well-ordered-basic の (1)）より $a \not\le x$ から $x < a$ すなわち $x \in X_{< a}$ を得る。
  よって $S = X_{< a}$ である。さらに、もし $b \in X$ も $S = X_{< b}$ を満たすとすると、任意の $x \in X$ に対し $x \in X \setminus S \Leftrightarrow x \notin X_{< b} \Leftrightarrow b \le x$（全順序性より）が成り立つため $b = \min(X \setminus S) = a$ である（最小元の一意性 @thm-04-04-max-and-maximal-properties の (2)）。

**(3)** まず $(X, \le_X)$ が半順序集合であることを検証する。反射律と推移律は $(Y, \le_Y)$ の反射律・推移律から @eq-06-03-pullback-order により直ちに従う。反対称律は、$x_1 \le_X x_2 \land x_2 \le_X x_1$ ならば $f(x_1) \le_Y f(x_2) \land f(x_2) \le_Y f(x_1)$ より $(Y, \le_Y)$ の反対称律から $f(x_1) = f(x_2)$ を得、$f$ の単射性から $x_1 = x_2$ を得ることで成立する。また定義より $\tilde{f}: X \to \operatorname{Im}(f)$ は全単射であり、任意の $x_1, x_2 \in X$ で $x_1 \le_X x_2 \Leftrightarrow \tilde{f}(x_1) \le_Y \tilde{f}(x_2)$ を満たすから順序同型である。

次に $(X, \le_X)$ の整列性を示す。任意の空でない部分集合 $A \subseteq X$ をとると、像 $f(A) \subseteq Y$ も空でない（@prp-03-02-basic-properties の (4)）。$(Y, \le_Y)$ は整列集合であるから $f(A)$ は最小元 $y_0 = \min f(A) \in f(A)$ をもつ。像の定義よりある $x_0 \in A$ が存在して $f(x_0) = y_0$ である。すると任意の $a \in A$ に対し $f(a) \in f(A)$ ゆえ $f(x_0) = y_0 \le_Y f(a)$、すなわち @eq-06-03-pullback-order より $x_0 \le_X a$ が成り立つ。したがって $x_0 = \min A$ であり、$(X, \le_X)$ は整列集合である。後半の「整列集合 $(Y, \le_Y)$ と順序同型な半順序集合 $(X, \le_X)$ が整列集合であること」は、順序同型 $f: X \to Y$ について $\le_X$ がまさに @eq-06-03-pullback-order で与えられることから直ちに従う。

**(4)** 背理法（@thm-01-04-inference-laws の (4)）のため、ある $x \in X$ に対して $x \not\le f(x)$ が成り立つと仮定する。整列集合は全順序（@prp-04-04-well-ordered-basic の (1)）であるから $x \not\le f(x) \Leftrightarrow f(x) < x$ である。したがって集合
$$B = \bigl\{x \in X \;\big|\; f(x) < x\bigr\} \subseteq X$$
は空でない。$(X, \le)$ の整列性より $B$ は最小元 $m = \min B \in B$ をもつ。$m \in B$ であるから $f(m) < m$ が成り立つ。これに $f$ の狭義順序保存性を適用すると、
$$f\bigl(f(m)\bigr) < f(m)$$
を得る。これは $f(m) \in B$ を意味するから、$m = \min B$ より $m \le f(m)$ でなければならないが、これは $f(m) < m$ と反対称律に矛盾する。よって $B = \emptyset$、すなわちすべての $x \in X$ に対し $x \le f(x)$ が成り立つ。

**(5)**

* **真始切片との非同型性:** 背理法のため、ある $a \in X$ に対し順序同型 $f: (X, \le_X) \to (X_{< a}, \le_X\vert_{X_{< a}})$ が存在すると仮定する。包含写像 $\iota: X_{< a} \to X$ との合成 $\tilde{f} = \iota \circ f: X \to X$ は (1) より狭義順序保存写像であるから、(4) によりすべての $x \in X$ で $x \le_X \tilde{f}(x) = f(x)$ が成り立つ。特に $x = a$ とおくと $a \le_X f(a)$ を得る。ところが $f(a) \in X_{< a}$ であるから $f(a) <_X a$ であり、反対称律に矛盾する。よって $(X, \le_X) \not\cong (X_{< a}, \le_X\vert_{X_{< a}})$ である。
* **相異なる真始切片の非同型性:** $a, b \in X$ かつ $a \neq b$ とする。整列集合の全順序性より一般性を失わず $a <_X b$ としてよい。部分集合への遺伝（@prp-04-04-well-ordered-basic の (2)）より $(X_{< b}, \le_X\vert_{X_{< b}})$ は整列集合であり、$a \in X_{< b}$ である。また混合推移律より任意の $x \in X$ に対し $(x <_X a \land x <_X b) \Leftrightarrow x <_X a$ であるから、$X_{< a}$ は整列集合 $X_{< b}$ における元 $a$ の真始切片 $(X_{< b})_{< a}$ に一致する。したがって直前の結果を整列集合 $X_{< b}$ と元 $a \in X_{< b}$ に適用すれば、$(X_{< b}, \le_X\vert_{X_{< b}}) \not\cong (X_{< a}, \le_X\vert_{X_{< a}})$ を得る。
* **順序同型の一意性:** $f, g: (X, \le_X) \to (Y, \le_Y)$ がともに順序同型であると仮定する。(1) の同値律より、合成写像 $g^{-1} \circ f: X \to X$ および $f^{-1} \circ g: X \to X$ はともに $(X, \le_X)$ から自身への順序同型であり、とくに狭義順序保存写像である。よって (4) をそれぞれに適用すると、任意の $x \in X$ に対して
  $$x \le_X g^{-1}\bigl(f(x)\bigr) \quad\text{かつ}\quad x \le_X f^{-1}\bigl(g(x)\bigr)$$
  が成り立つ。前者に順序同型 $g$ を適用して $g(x) \le_Y g(g^{-1}(f(x))) = f(x)$、後者に順序同型 $f$ を適用して $f(x) \le_Y f(f^{-1}(g(x))) = g(x)$ を得る。よって $(Y, \le_Y)$ の反対称律よりすべての $x \in X$ で $f(x) = g(x)$ であり、写像の相等条件（@prp-03-01-map-equality）より $f = g$ を得る。
:::

---

### ツォルンの補題からの証明と三者の同値性

準備が整った。いよいよ、ツォルンの補題（$\mathrm{ZL}$）から整列可能定理（$\mathrm{WO}$）を導こう。

ここで直感的な落とし穴を1つ確認しておきたい。集合 $X$ の部分集合 $A \subseteq X$ に整列順序 $R_A$ を入れた対 $(A, R_A)$ を集めてツォルンの補題を適用するとき、$(A, R_A)$ を $(B, R_B)$ へ拡張する順序として「単なる誘導順序の拡張（$A \subseteq B \land R_B\vert_A = R_A$）」を採用してはいけない。なぜなら、既存の元の**手前（下側）**に新しい元を際限なく付け加えてしまうと、鎖の和集合において最小元が消滅し、整列集合でなくなってしまうからである（具体例・反例の (3) で詳述する）。そこで、新しい元は必ず既存の元の**後ろ（上側）**にだけ付け加える——すなわち**「$A$ が $(B, R_B)$ の始切片である」**という条件を課した**始切片延長順序** $\preceq$ を導入することが、この証明の核心となる。

::: {#thm-06-03-zorn-implies-well-ordering}
## ツォルンの補題から整列可能定理の導出（$\mathrm{ZL} \Rightarrow \mathrm{WO}$）
ツォルンの補題（$\mathrm{ZL}$：@def-06-02-zorns-lemma）を仮定すれば、整列可能定理（$\mathrm{WO}$：@def-06-03-well-ordering-theorem）が成り立つ。すなわち、任意の集合 $X$ 上に整列順序が存在する。
:::

::: {.proof}
$X$ を任意の集合とする。6.2 節の実践 4 ステップテンプレートに沿って証明する。

**【ステップ 1：部分整列集合の族 $\mathcal{W}(X)$ と始切片延長順序 $\preceq$ の設定】**
直積集合 $\mathcal{P}(X) \times \mathcal{P}(X \times X)$ の部分集合として、$X$ の部分集合上の整列順序全体の集合
$$\mathcal{W}(X) = \Bigl\{(A, R) \in \mathcal{P}(X) \times \mathcal{P}(X \times X) \;\Big|\; R \subseteq A \times A \;\land\; (A, R) \text{ は整列集合}\Bigr\}$$ {#eq-06-03-partial-well-orders}
を定義する（以下、$(A, R) \in \mathcal{W}(X)$ について関係 $(x, y) \in R$ を文脈に応じて $x \mathrel{R} y$ とも書く）。$\mathcal{W}(X)$ 上の二項関係 $\preceq$ を、任意の $(A, R_A), (B, R_B) \in \mathcal{W}(X)$ に対して
$$(A, R_A) \preceq (B, R_B) \;\overset{\text{def}}{\Longleftrightarrow}\; A \subseteq B \;\land\; R_B\vert_A = R_A \;\land\; \bigl(A \text{ は } (B, R_B) \text{ の始切片である}\bigr)$$ {#eq-06-03-end-extension}
によって定める（すなわち、3番目の条件は $\forall a \in A,\; \forall b \in B,\; ((b, a) \in R_B \Rightarrow b \in A)$ である。なお、$(A, R_A) \preceq (B, R_B)$ のとき $R_A = R_B\vert_A = R_B \cap (A \times A) \subseteq R_B$ であることに注意する）。

まず $\preceq$ が $\mathcal{W}(X)$ 上の**半順序**であることを確認する。

* **反射律:** 任意の $(A, R_A) \in \mathcal{W}(X)$ に対し $A \subseteq A$、$R_A\vert_A = R_A$（@prp-04-01-relation-operation-properties の (5)）、かつ $A$ は $(A, R_A)$ の始切片であるから $(A, R_A) \preceq (A, R_A)$。
* **反対称律:** $(A, R_A) \preceq (B, R_B)$ かつ $(B, R_B) \preceq (A, R_A)$ と仮定すると、$A \subseteq B$ かつ $B \subseteq A$ より $A = B$ であり、したがって $R_A = R_B\vert_A = R_B\vert_B = R_B$ を得る。よって $(A, R_A) = (B, R_B)$。
* **推移律:** $(A, R_A) \preceq (B, R_B)$ かつ $(B, R_B) \preceq (C, R_C)$ と仮定する。包含関係の推移律より $A \subseteq C$ であり、関係の制限の結合性（@prp-04-01-relation-operation-properties の (5)）より $R_C\vert_A = (R_C\vert_B)\vert_A = R_B\vert_A = R_A$ である。さらに任意の $a \in A$ と $c \in C$ に対し $(c, a) \in R_C$ と仮定すると、$a \in A \subseteq B$ かつ $B$ は $(C, R_C)$ の始切片ゆえ $c \in B$ であり、よって $(c, a) \in R_C \cap (B \times B) = R_C\vert_B = R_B$ となる。すると $A$ が $(B, R_B)$ の始切片であることから $c \in A$ を得る。したがって $A$ は $(C, R_C)$ の始切片であり、$(A, R_A) \preceq (C, R_C)$ が成り立つ。

**【ステップ 2：$(\mathcal{W}(X), \preceq)$ の帰納性の検証】**
6.2 節の @prp-06-02-inductive-characterization-and-chains の (1) により、非空性と任意の空でない鎖の上界の存在を示す。

* **非空性:** 空集合 $(\emptyset, \emptyset)$ は整列集合であるから（@prp-04-04-well-ordered-basic の (3)）、$(\emptyset, \emptyset) \in \mathcal{W}(X)$ であり、$\mathcal{W}(X) \neq \emptyset$ である。
* **空でない鎖の上界:** $\mathcal{K} \subseteq \mathcal{W}(X)$ を任意の空でない鎖とし、台集合の和集合および関係の和集合をそれぞれ
  $$U = \bigcup \bigl\{A \in \mathcal{P}(X) \;\big|\; \exists R_A \in \mathcal{P}(X \times X),\; (A, R_A) \in \mathcal{K}\bigr\} \subseteq X, \qquad R = \bigcup \bigl\{R_A \in \mathcal{P}(X \times X) \;\big|\; \exists A \in \mathcal{P}(X),\; (A, R_A) \in \mathcal{K}\bigr\} \subseteq U \times U$$
  と定める（すべての $(A, R_A) \in \mathcal{K}$ で $R_A \subseteq A \times A \subseteq U \times U$ ゆえ $R \subseteq U \times U$ である）。以下、$(U, R) \in \mathcal{W}(X)$ かつすべての $(A, R_A) \in \mathcal{K}$ に対して $(A, R_A) \preceq (U, R)$ であることを3段階で検証する。
  * **(i) $(U, R)$ は半順序集合である:**
    * *反射律:* 任意の $x \in U$ に対し、ある $(A, R_A) \in \mathcal{K}$ で $x \in A$ である。$R_A$ の反射律より $(x, x) \in R_A \subseteq R$。
    * *反対称律:* $(x, y) \in R$ かつ $(y, x) \in R$ とすると、ある $(A_1, R_1), (A_2, R_2) \in \mathcal{K}$ が存在して $(x, y) \in R_1$ かつ $(y, x) \in R_2$ である。$\mathcal{K}$ は鎖であるから $(A_1, R_1) \preceq (A_2, R_2)$ または $(A_2, R_2) \preceq (A_1, R_1)$ が成り立つ。大きい方を $(A^*, R^*) \in \mathcal{K}$ とおけば $R_1 \subseteq R^*$ かつ $R_2 \subseteq R^*$ ゆえ $(x, y), (y, x) \in R^*$ であり、$R^*$ の反対称律より $x = y$ を得る。
    * *推移律:* $(x, y) \in R$ かつ $(y, z) \in R$ とすると、同様に鎖性よりある $(A^*, R^*) \in \mathcal{K}$ で $(x, y), (y, z) \in R^*$ となり、$R^*$ の推移律より $(x, z) \in R^* \subseteq R$ を得る。
  * **(ii) 任意の $(A, R_A) \in \mathcal{K}$ に対し $A \subseteq U$、$R\vert_A = R_A$、かつ $A$ は $(U, R)$ の始切片である:**
    * 定義より $A \subseteq U$ かつ $R_A \subseteq R \cap (A \times A) = R\vert_A$ である。逆に任意の $(x, y) \in R\vert_A$ をとると、$x, y \in A$ かつある $(B, R_B) \in \mathcal{K}$ で $(x, y) \in R_B$ である。$\mathcal{K}$ の鎖性より $(B, R_B) \preceq (A, R_A)$ ならば $R_B \subseteq R_A$ ゆえ $(x, y) \in R_A$ であり、$(A, R_A) \preceq (B, R_B)$ ならば $(x, y) \in R_B \cap (A \times A) = R_B\vert_A = R_A$ である。よって $R\vert_A = R_A$ である。
    * 始切片性を確認する。任意の $a \in A$ と $u \in U$ に対し $(u, a) \in R$ と仮定すると、ある $(B, R_B) \in \mathcal{K}$ が存在して $(u, a) \in R_B$（とくに $u, a \in B$）である。$\mathcal{K}$ の鎖性より、$(B, R_B) \preceq (A, R_A)$ ならば $u \in B \subseteq A$ であり、$(A, R_A) \preceq (B, R_B)$ ならば $A$ が $(B, R_B)$ の始切片であることと $a \in A,\; (u, a) \in R_B$ より $u \in A$ を得る。よっていずれにせよ $u \in A$ であり、$A$ は $(U, R)$ の始切片である。
  * **(iii) $(U, R)$ は整列集合である:**
    任意の空でない部分集合 $S \subseteq U$ をとる。$S \neq \emptyset$ よりある元 $s_0 \in S \subseteq U$ が存在し、$U$ の定義よりある $(A_0, R_0) \in \mathcal{K}$ が存在して $s_0 \in A_0$ である。すると $s_0 \in S \cap A_0$ ゆえ $S \cap A_0 \subseteq A_0$ は空でない。$(A_0, R_0) \in \mathcal{W}(X)$ は整列集合であるから、$S \cap A_0$ は $(A_0, R_0)$ における最小元 $m \in S \cap A_0$ をもつ。
    この $m$ が $(U, R)$ における $S$ の最小元であることを示す。任意の $s \in S$ をとり、$s \in A_0$ か $s \notin A_0$ かで場合分けする。
    * $s \in A_0$ のとき：$s \in S \cap A_0$ であるから $m$ の最小性より $(m, s) \in R_0 \subseteq R$。
    * $s \notin A_0$ のとき：$s \in S \subseteq U$ であるから、ある $(A_1, R_1) \in \mathcal{K}$ が存在して $s \in A_1$ である。ここで $s \in A_1 \setminus A_0$ ゆえ $A_1 \nsubseteq A_0$、したがって $(A_1, R_1) \not\preceq (A_0, R_0)$ である。$\mathcal{K}$ は鎖であるから **$(A_0, R_0) \preceq (A_1, R_1)$** でなければならない。よって $m \in A_0 \subseteq A_1$ かつ $s \in A_1$ である。$(A_1, R_1)$ は整列集合ゆえ全順序集合（@prp-04-04-well-ordered-basic の (1)）であるから $(m, s) \in R_1$ または $(s, m) \in R_1$ が成り立つ。もし $(s, m) \in R_1$ であると仮定すると、$A_0$ が $(A_1, R_1)$ の始切片であることと $m \in A_0$ から $s \in A_0$ となり $s \notin A_0$ に矛盾する。したがって $(m, s) \in R_1 \subseteq R$ を得る。
    いずれの場合も $(m, s) \in R$ が成り立つから、$m$ は $(U, R)$ における $S$ の最小元である。

以上より $(U, R) \in \mathcal{W}(X)$ であり、(ii) よりすべての $(A, R_A) \in \mathcal{K}$ に対して $(A, R_A) \preceq (U, R)$ が成り立つため、$(U, R)$ は $\mathcal{W}(X)$ 内における $\mathcal{K}$ の上界である。ゆえに $(\mathcal{W}(X), \preceq)$ は帰納的順序集合である。

**【ステップ 3：ツォルンの補題の適用】**
ツォルンの補題（$\mathrm{ZL}$）を帰納的順序集合 $(\mathcal{W}(X), \preceq)$ に適用すると、$\preceq$ に関して極大な元 $(M, R_M) \in \mathcal{W}(X)$ が少なくとも1つ存在する。

**【ステップ 4：$M = X$ であることの証明（背理法）】**
背理法のため $M \neq X$ と仮定する。$M \subseteq X$ ゆえ $X \setminus M \neq \emptyset$ であり、ある元 $x_0 \in X \setminus M$ が存在する。そこで $x_0$ を $M$ のすべての元の後ろ（最大元）として付け加えた集合と二項関係
$$M' = M \cup \{x_0\} \subseteq X, \qquad R' = R_M \cup \bigl(M' \times \{x_0\}\bigr) \subseteq M' \times M'$$ {#eq-06-03-append-max}
を定義する（すなわち、任意の $x, y \in M'$ に対し $(x, y) \in R' \Leftrightarrow (x, y) \in R_M \lor y = x_0$ である。特に $x_0 \notin M$ より、$(x_0, y) \in R' \Leftrightarrow y = x_0$ が成り立つ）。

* **$(M', R')$ は半順序集合である:**
  * *反射律:* $x \in M$ なら $(x, x) \in R_M \subseteq R'$、$x = x_0$ なら $(x_0, x_0) \in M' \times \{x_0\} \subseteq R'$。
  * *反対称律:* $(x, y) \in R'$ かつ $(y, x) \in R'$ と仮定する。$x = x_0$ なら $(x_0, y) \in R'$ より $y = x_0 = x$；$y = x_0$ なら同様に $x = x_0 = y$；$x, y \in M$ なら $(x, y), (y, x) \in R_M$ ゆえ $R_M$ の反対称律より $x = y$。
  * *推移律:* $(x, y) \in R'$ かつ $(y, z) \in R'$ と仮定する。$z = x_0$ なら $x \in M'$ ゆえ $(x, x_0) \in M' \times \{x_0\} \subseteq R'$。$z \in M$ なら $(y, z) \in R'$ より $y \neq x_0$ すなわち $y \in M$ かつ $(y, z) \in R_M$、同様に $(x, y) \in R'$ より $x \in M$ かつ $(x, y) \in R_M$ であるから、$R_M$ の推移律より $(x, z) \in R_M \subseteq R'$。
* **$(M', R')$ は整列集合である:** 任意の空でない部分集合 $S \subseteq M'$ をとる。
  * $S \cap M \neq \emptyset$ のとき：$(M, R_M)$ の整列性より $S \cap M$ は最小元 $m \in S \cap M$ をもつ。任意の $s \in S$ に対し、$s \in M$ なら $s \in S \cap M$ ゆえ $(m, s) \in R_M \subseteq R'$ であり、$s = x_0$ なら $(m, x_0) \in M' \times \{x_0\} \subseteq R'$ である。よって $m = \min S$。
  * $S \cap M = \emptyset$ のとき：$S \subseteq M' = M \cup \{x_0\}$ かつ $S \neq \emptyset$ より $S = \{x_0\}$ であるから、$x_0$ が $S$ の最小元である。
* **$(M, R_M) \preceq (M', R')$ かつ $(M, R_M) \neq (M', R')$:** 明らかに $M \subsetneq M'$ である。また $x_0 \notin M$ より $(M' \times \{x_0\}) \cap (M \times M) = \emptyset$ であるから $R'\vert_M = R_M$ が成り立つ。さらに任意の $a \in M$ と $y \in M'$ に対し $(y, a) \in R'$ と仮定すると、$a \neq x_0$ ゆえ $(y, a) \notin M' \times \{x_0\}$ であり、したがって $(y, a) \in R_M \subseteq M \times M$ すなわち $y \in M$ を得る。よって $M$ は $(M', R')$ の始切片である。

以上より $(M', R') \in \mathcal{W}(X)$、$(M, R_M) \preceq (M', R')$、かつ $M \neq M'$ ゆえ $(M, R_M) \neq (M', R')$ となり、$(M, R_M)$ の極大性に矛盾する。したがって背理法により $M = X$ であり、$R_M$ は $X$ 上の整列順序である。
:::

これで、**選択公理・ツォルンの補題・整列可能定理の三者同値性**がただちに完結する。最後の矢印 $\mathrm{WO} \Rightarrow \mathrm{AC}$ の美しさと簡潔さに注目しよう。

::: {#thm-06-03-three-equivalences}
## 選択公理・ツォルンの補題・整列可能定理の同値性
選択公理を含まない通常の集合論の枠組みにおいて、以下の3つの命題は互いに論理的に同値である。

1. **選択公理（$\mathrm{AC}$：@def-06-01-axiom-of-choice）**
2. **ツォルンの補題（$\mathrm{ZL}$：@def-06-02-zorns-lemma）**
3. **整列可能定理（$\mathrm{WO}$：@def-06-03-well-ordering-theorem）**
:::

::: {.proof}
循環 $\mathrm{AC} \Rightarrow \mathrm{ZL} \Rightarrow \mathrm{WO} \Rightarrow \mathrm{AC}$ を完成させる。

* **【$\mathrm{AC} \Rightarrow \mathrm{ZL}$】** 6.2 節の @thm-06-02-ac-implies-zorn で証明済みである。
* **【$\mathrm{ZL} \Rightarrow \mathrm{WO}$】** 直前の @thm-06-03-zorn-implies-well-ordering で証明済みである。
* **【$\mathrm{WO} \Rightarrow \mathrm{AC}$】** 整列可能定理（$\mathrm{WO}$）を仮定する。空集合を元にもたない任意の集合族 $\mathcal{F}$（$\emptyset \notin \mathcal{F}$）をとり、和集合 $U = \bigcup \mathcal{F}$ を考える。$\mathrm{WO}$ より、集合 $U$ 上に整列順序 $\le$ が存在する。
  任意の $A \in \mathcal{F}$ に対して、一般の和集合の基本性質（@prp-02-04-basic-properties の (1)）より $A \subseteq U$ であり、かつ仮定より $A \neq \emptyset$ である。したがって整列集合 $(U, \le)$ の定義（@def-04-04-well-ordered-set）と最小元の一意性（@thm-04-04-max-and-maximal-properties の (2)）より、$A$ の最小元 $\min A \in A \subseteq U$ が**ただ一つ**存在する。
  そこで写像 $c: \mathcal{F} \to \bigcup \mathcal{F}$ を
  $$c(A) = \min A \qquad (A \in \mathcal{F})$$
  によって定める（$\mathcal{F} = \emptyset$ のときは空写像 $c = (\emptyset, \emptyset, \emptyset)$）。すると $c$ は well-defined な写像であり、すべての $A \in \mathcal{F}$ に対して $c(A) = \min A \in A$ を満たす $\mathcal{F}$ の選択関数である。よって @def-06-01-axiom-of-choice（選択公理 $\mathrm{AC}$）が成り立つ。
:::

@thm-06-03-zorn-implies-well-ordering における始切片延長順序の仕組み（および手前への拡張が破綻する対比）と、本節の後半でさらに濃度の比較可能性へと広がる同値ネットワーク全体を @fig-06-03-well-ordering-and-equivalence に示す。

![整列可能定理の証明における始切片延長順序の構造と、選択公理をめぐる諸命題の同値ネットワーク](../../assets/figures/fig-06-03-well-ordering-and-equivalence.svg){#fig-06-03-well-ordering-and-equivalence}

<!-- FIGURE_SPEC
id: fig-06-03-well-ordering-and-equivalence
output: assets/figures/fig-06-03-well-ordering-and-equivalence.svg
type: svg
size: 960x460
description: |
  左右2パネル構成で、ZL ⇒ WO の証明の核心（始切片延長順序）と、選択公理と同値な大定理群の循環ネットワークを視覚化する。
  左パネル「(a) ZL ⇒ WO の鍵：始切片延長による後ろ向き成長」:
    上段（成功：始切片延長 ≼）:
      左から右へ鎖が伸びる3本の横帯を縦に並べて示す:
        1本目: (A_1, R_1)（青枠）
        2本目: (A_2, R_2) = A_1 の右側だけに新元を追加（青枠＋緑追加部）
        3本目: 和集合 (U, R)（U = ⋃ A_i, R = ⋃ R_i；右にのみ伸びるため任意の空でない S ⊆ U の最小元は最初に S と交わる A_0 内で確定）
      最下部に極大元 (M, R_M) の右端外側に赤い点 x_0 ∈ X \ M を付け足す破線矢印を描き、「最後尾に x_0 を追加 ⇒ 極大性に矛盾 ⇒ M = X」と注記。
    下段（失敗対比：手前へ伸ばすと破綻）:
      小さな赤枠ボックス内に {−1} ⊊ {−2, −1} ⊊ {−3, −2, −1} ⊊ … と左へ伸びる図を描き、「手前へ拡張すると和集合 ℤ_{<0} に最小元がなく非整列！」と赤注記。
  右パネル「(b) 選択公理をめぐる完全同値ネットワーク」:
    中央に正三角形の主サイクルを配置し、太い矢印で結ぶ:
      頂点上: 選択公理 AC（6.1節）
      頂点右下: ツォルンの補題 ZL（6.2節）
      頂点左下: 整列可能定理 WO（6.3節）
      矢印ラベル:
        AC → ZL: ブルバキ＝ヴィット ＋ (AC5)
        ZL → WO: 部分整列集合族 (W(X), ≼)
        WO → AC: c(A) = min A
    さらに外側に2つの等価ノードを双方向矢印で接続:
      ZL の右外側に: ハウスドルフの極大原理（6.2節）⇔ ZL
      WO の下外側に: 濃度の比較可能性 CC / 三分律 CT（6.3節）⇔ WO
        （WO → CC: 整列集合の比較定理、CC → WO: ハルトークスの定理）
labels:
  - "(a) 始切片延長順序 (W(X), ≼) の構造"
  - "(b) 選択公理と同値な大定理のネットワーク"
  - "(A_1, R_1) ≼ (A_2, R_2) ≼ … ≼ (U, R)"
  - "極大元 (M, R_M) に最後尾 x_0 を追加 ⇒ 矛盾"
  - "反例: 手前へ追加すると ℤ_{<0} に最小元なし"
  - "選択公理 AC"
  - "ツォルンの補題 ZL"
  - "整列可能定理 WO"
  - "ハウスドルフの極大原理"
  - "濃度の比較可能性 CC / 三分律 CT"
  - "比較定理 / ハルトークスの定理"
style_notes: "白背景、クリーンな学術図表スタイル。左パネルは始切片の保存を青、後ろ向き追加部分を緑、矛盾・反例を赤で整理。右パネルは三者の主サイクルを太い青矢印、周辺同値命題を紫・緑の矢印で整理し、全体の見取り図として美しい配置にする。"
-->

---

### 整列集合の比較定理・ハルトークスの定理と濃度の比較可能性

ここからは、5.3 節のコラムで予告していた**濃度の比較可能性**（任意の2つの集合 $A, B$ に対し $\lvert A \rvert \le \lvert B \rvert$ または $\lvert B \rvert \le \lvert A \rvert$ が成り立つこと）を完全に解明し、それが選択公理・整列可能定理と論理的に同値であることを証明する。

その鍵となるのは、いずれも**選択公理も超限再帰も使わずに**証明できる2つの美しい基本定理——**整列集合の比較定理**と**ハルトークスの定理**——である。

まず第1の定理として、任意の2つの整列集合は、その「長さ（順序型）」において必ず比較できることを証明しよう。素朴には「双方の最小元同士を対応させ、次に2番目同士を対応させ、……」と超限的に並べていくイメージだが、順序同型な真始切片のペア全体 $F = \{(x, y) \in X \times Y \mid X_{< x} \cong Y_{< y}\}$ を一挙に切り出すことで、超限再帰を一切使わずに完全に厳密な証明が完成する。

::: {#thm-06-03-well-ordered-comparison}
## 整列集合の比較定理（選択公理不要）
選択公理を用いずに、任意の2つの整列集合 $(X, \le_X), (Y, \le_Y)$ に対して、次の3つの主張のうち**ちょうど1つ**が成り立つ（かつ、それぞれの場合に存在する順序同型写像は @lem-06-03-well-ordered-basic-tools の (5) によりただ一つである）。

* **(i)** $(X, \le_X) \cong (Y, \le_Y)$
* **(ii)** ある**唯一の**元 $b \in Y$ が存在して、$(X, \le_X) \cong \bigl(Y_{< b},\; \le_Y\vert_{Y_{< b}}\bigr)$
* **(iii)** ある**唯一の**元 $a \in X$ が存在して、$\bigl(X_{< a},\; \le_X\vert_{X_{< a}}\bigr) \cong (Y, \le_Y)$
:::

::: {.proof}
直積集合 $X \times Y$ の部分集合 $F \subseteq X \times Y$ を
$$F = \Bigl\{(x, y) \in X \times Y \;\Big|\; \bigl(X_{< x},\; \le_X\vert_{X_{< x}}\bigr) \cong \bigl(Y_{< y},\; \le_Y\vert_{Y_{< y}}\bigr)\Bigr\}$$ {#eq-06-03-wo-comparison-graph}
によって定義し、その定義域と値域にあたる部分集合
$$A = \bigl\{x \in X \;\big|\; \exists y \in Y,\; (x, y) \in F\bigr\} \subseteq X, \qquad B = \bigl\{y \in Y \;\big|\; \exists x \in X,\; (x, y) \in F\bigr\} \subseteq Y$$
をおく。以下、5つのステップで証明を完成させる（@fig-06-03-wo-comparison-and-hartogs の (a)）。

**【ステップ 1：$F$ の一価性と単射性】**
$(x, y_1) \in F$ かつ $(x, y_2) \in F$ と仮定する。定義より $X_{< x} \cong Y_{< y_1}$ かつ $X_{< x} \cong Y_{< y_2}$ であるから、順序同型の対称律と推移律（@lem-06-03-well-ordered-basic-tools の (1)）により $Y_{< y_1} \cong Y_{< y_2}$ を得る。よって整列集合における相異なる真始切片の非同型性（@lem-06-03-well-ordered-basic-tools の (5)）より **$y_1 = y_2$** である。まったく対称に、$(x_1, y) \in F$ かつ $(x_2, y) \in F$ ならば $X_{< x_1} \cong Y_{< y} \cong X_{< x_2}$ より **$x_1 = x_2$** を得る。

これにより、$A$ の各元 $x \in A$ に対して $(x, y) \in F$ を満たす $y \in B$ がただ一つ存在し、かつ逆に $B$ の各元 $y \in B$ に対して $(x, y) \in F$ を満たす $x \in A$ もただ一つ存在するから、三つ組 $f = (A, B, F)$ は**全単射** $f: A \to B$（@def-03-01-map・@prp-03-03-fiber-characterization）を定める（$F = \emptyset$ のときは $A = B = \emptyset$ ゆえ空写像となる）。

**【ステップ 2：$A$ は $(X, \le_X)$ の始切片、$B$ は $(Y, \le_Y)$ の始切片である】**
任意の $x \in A$ と $x' \in X$ に対し $x' <_X x$ と仮定する。$x \in A$ より $y = f(x) \in B$ は $(x, y) \in F$ を満たすから、順序同型 $h: (X_{< x}, \le_X\vert_{X_{< x}}) \to (Y_{< y}, \le_Y\vert_{Y_{< y}})$ が存在する。いま $x' \in X_{< x}$ であるから $y' = h(x') \in Y_{< y}$ とおく。@lem-06-03-well-ordered-basic-tools の (1)（真始切片の保存）を順序同型 $h$ と元 $x' \in X_{< x}$ に適用すると、
$$\bigl((X_{< x})_{< x'},\; \le_X\vert_{(X_{< x})_{< x'}}\bigr) \;\cong\; \bigl((Y_{< y})_{< y'},\; \le_Y\vert_{(Y_{< y})_{< y'}}\bigr)$$
を得る。ここで $x' <_X x$ と混合推移律より $(X_{< x})_{< x'} = X_{< x'}$、同様に $y' <_Y y$ より $(Y_{< y})_{< y'} = Y_{< y'}$ であるから、$X_{< x'} \cong Y_{< y'}$、すなわち **$(x', y') \in F$**（したがって $x' \in A$ かつ **$f(x') = y' = h(x') \in Y_{< y}$**）が成り立つ。よって $A$ は $(X, \le_X)$ の始切片である。

まったく対称に、$B$ は $(Y, \le_Y)$ の始切片である。

**【ステップ 3：$f: (A, \le_X\vert_A) \to (B, \le_Y\vert_B)$ は順序同型である】**
$(A, \le_X\vert_A)$ は整列集合の部分集合ゆえ全順序集合（@prp-04-04-well-ordered-basic の (1)・(2)）であり、$f: A \to B$ は全単射であるから、@lem-06-03-well-ordered-basic-tools の (1) より $f$ が狭義順序保存であることを示せばよい。任意の $x_1, x_2 \in A$ に対し $x_1 <_X x_2$ と仮定する。ステップ 2 の議論（$x = x_2,\; x' = x_1,\; y = f(x_2)$ とおいたもの）で示したとおり、$f(x_1) = y' \in Y_{< f(x_2)}$ すなわち **$f(x_1) <_Y f(x_2)$** が成り立つ。よって $f$ は順序同型 $(A, \le_X\vert_A) \cong (B, \le_Y\vert_B)$ を与える。

**【ステップ 4：$A = X$ または $B = Y$ である】**
背理法のため $A \subsetneq X$ かつ $B \subsetneq Y$ と仮定する。ステップ 2 より $A, B$ はそれぞれ $(X, \le_X), (Y, \le_Y)$ の真の始切片であるから、@lem-06-03-well-ordered-basic-tools の (2) により、ある元 $a = \min(X \setminus A) \in X$ と $b = \min(Y \setminus B) \in Y$ が存在して
$$A = X_{< a}, \qquad B = Y_{< b}$$
が成り立つ。するとステップ 3 の順序同型 $f: A \to B$ はまさに $(X_{< a}, \le_X\vert_{X_{< a}}) \cong (Y_{< b}, \le_Y\vert_{Y_{< b}})$ を与えるから、$F$ の定義 @eq-06-03-wo-comparison-graph より $(a, b) \in F$ である。これは $a \in A$ を意味するが、$a \in X \setminus A$ に矛盾する。よって $A = X$ または $B = Y$ である。

**【ステップ 5：3パターンの成立・排他性・一意性】**
ステップ 4 より次の3通りのいずれかが必ず起こる。

* $A = X$ かつ $B = Y$ のとき：ステップ 3 より $(X, \le_X) \cong (Y, \le_Y)$ となり **(i)** が成り立つ。
* $A = X$ かつ $B \subsetneq Y$ のとき：ステップ 2 と @lem-06-03-well-ordered-basic-tools の (2) よりある $b \in Y$ で $B = Y_{< b}$ となり、ステップ 3 より $(X, \le_X) \cong (Y_{< b}, \le_Y\vert_{Y_{< b}})$ すなわち **(ii)** が成り立つ。
* $A \subsetneq X$ かつ $B = Y$ のとき：同様に、ある $a \in X$ で $A = X_{< a}$ となり、$(X_{< a}, \le_X\vert_{X_{< a}}) \cong (Y, \le_Y)$ すなわち **(iii)** が成り立つ。

最後に排他性と $a, b$ の一意性を確認する。(ii) における $b$ の一意性（および (iii) の $a$ の一意性）は、$Y_{< b_1} \cong X \cong Y_{< b_2} \Rightarrow b_1 = b_2$（@lem-06-03-well-ordered-basic-tools の (5)）から直ちに従う。また (i) と (ii) が同時に成り立つと $Y \cong X \cong Y_{< b}$ となって真始切片との非同型性（@lem-06-03-well-ordered-basic-tools の (5)）に矛盾する。(i) と (iii) も対称に両立しない。さらに (ii) と (iii) が同時に成り立つと、順序同型 $g: Y \to X_{< a}$ に @lem-06-03-well-ordered-basic-tools の (1)（真始切片の保存）を適用して得られる順序同型 $\tilde{g}: Y_{< b} \to (X_{< a})_{< g(b)} = X_{< g(b)}$ と、順序同型 $f: X \to Y_{< b}$ との合成 $\tilde{g} \circ f: X \to X_{< g(b)}$ が $X$ と自身の真始切片 $X_{< g(b)}$ の順序同型を与えてしまい、やはり真始切片との非同型性に矛盾する。したがって (i)〜(iii) のうち**ちょうど1つ**が成り立つ。
:::

続いて第2の鍵となる**ハルトークスの定理**（1915 年）を証明しよう。5.2 節のカントールの定理は「任意の集合 $A$ に対し $\lvert A \rvert < \lvert \mathcal{P}(A) \rvert$」を保証したが、一般のべき集合 $\mathcal{P}(A)$ に整列順序が入るかどうかは選択公理なしには分からない。これに対してハルトークスの定理は、**選択公理を一切使わずに**、与えられた任意の集合 $A$ に対して「$A$ へ単射で埋め込めない**整列集合** $H(A)$」を、4.2 節の商集合の構成だけから直接作り出す驚くべき定理である。

::: {#thm-06-03-hartogs}
## ハルトークスの定理（選択公理不要）
選択公理を用いずに、任意の集合 $A$ に対して、ある整列集合 $\bigl(H(A), \le_H\bigr)$ が存在して、
$$\bigl\lvert H(A) \bigr\rvert \;\not\le\; \lvert A \rvert$$ {#eq-06-03-hartogs}
（すなわち、$H(A)$ から $A$ への単射は存在しない）が成り立つ。

さらに具体的に、$A$ の部分集合上の整列順序全体の集合 $\mathcal{W}(A)$（@eq-06-03-partial-well-orders）を順序同型関係 $\cong$ で割った商集合 $H(A) = \mathcal{W}(A) / {\cong}$ は、始切片埋め込み順序 $\le_H$ によって整列集合となり、その任意の元 $\alpha = [(B, R)]_{\cong} \in H(A)$ の真始切片は $H(A)_{< \alpha} \cong (B, R)$（とくに $\lvert H(A)_{< \alpha} \rvert \le \lvert A \rvert$）を満たす。
:::

::: {.proof}
任意の集合 $A$ を固定し、@eq-06-03-partial-well-orders で導入した集合
$$\mathcal{W}(A) = \Bigl\{(B, R) \in \mathcal{P}(A) \times \mathcal{P}(A \times A) \;\Big|\; R \subseteq B \times B \;\land\; (B, R) \text{ は整列集合}\Bigr\}$$
を考える（$(\emptyset, \emptyset) \in \mathcal{W}(A)$ ゆえ $\mathcal{W}(A) \neq \emptyset$）。$\mathcal{W}(A)$ 上の順序同型関係 $\cong$ は @lem-06-03-well-ordered-basic-tools の (1)（同値律）により $\mathcal{W}(A)$ 上の**同値関係**（@def-04-02-equivalence-relation）であるから、4.2 節の商集合（@def-04-02-quotient-set）
$$H(A) = \mathcal{W}(A) / {\cong} = \Bigl\{\bigl[(B, R)\bigr]_{\cong} \;\Big|\; (B, R) \in \mathcal{W}(A)\Bigr\}$$ {#eq-06-03-hartogs-set}
が well-defined に定まる。以下、各同値類 $[(B, R)]_{\cong}$ を簡潔に $[(B, R)]$ と記す。

$H(A)$ 上の二項関係 $\le_H$ を、代表元 $(B_1, R_1), (B_2, R_2) \in \mathcal{W}(A)$ を用いて
$$\bigl[(B_1, R_1)\bigr] \le_H \bigl[(B_2, R_2)\bigr] \;\overset{\text{def}}{\Longleftrightarrow}\; (B_1, R_1) \cong (B_2, R_2) \;\lor\; \Bigl(\exists b \in B_2,\; (B_1, R_1) \cong \bigl((B_2)_{< b},\; R_2\vert_{(B_2)_{< b}}\bigr)\Bigr)$$ {#eq-06-03-hartogs-order}
によって定める（すなわち、$(B_1, R_1)$ が $(B_2, R_2)$ 自身またはそのある真始切片と順序同型であること）。4つのステップで定理を証明する（@fig-06-03-wo-comparison-and-hartogs の (b)）。

**【ステップ 1：$\le_H$ の well-defined 性と半順序性・全順序性】**

* **well-defined 性:** $(B_1, R_1) \cong (B'_1, R'_1)$ かつ $(B_2, R_2) \cong (B'_2, R'_2)$ と仮定し、順序同型 $\phi: (B_2, R_2) \to (B'_2, R'_2)$ をとる。@lem-06-03-well-ordered-basic-tools の (1)（同値律と真始切片の保存）より、$(B_1, R_1) \cong (B_2, R_2) \Leftrightarrow (B'_1, R'_1) \cong (B'_2, R'_2)$ であり、また任意の $b \in B_2$ に対し $(B_2)_{< b} \cong (B'_2)_{< \phi(b)}$ であるから、$\exists b \in B_2,\; (B_1, R_1) \cong (B_2)_{< b} \Leftrightarrow \exists b' \in B'_2,\; (B'_1, R'_1) \cong (B'_2)_{< b'}$ も成り立つ。よって @eq-06-03-hartogs-order の右辺は代表元の選び方に依存せず、$\le_H$ は well-defined である。
* **反射律:** $(B, R) \cong (B, R)$ より $[(B, R)] \le_H [(B, R)]$。
* **反対称律:** $[(B_1, R_1)] \le_H [(B_2, R_2)]$ かつ $[(B_2, R_2)] \le_H [(B_1, R_1)]$ と仮定する。もし $(B_1, R_1) \not\cong (B_2, R_2)$ ならば、@eq-06-03-hartogs-order よりある $b \in B_2$ で $(B_1, R_1) \cong (B_2)_{< b}$、かつある $a \in B_1$ で $(B_2, R_2) \cong (B_1)_{< a}$ となるが、これは @thm-06-03-well-ordered-comparison における (ii) と (iii) の排他性に矛盾する。したがって $(B_1, R_1) \cong (B_2, R_2)$、すなわち同値類の基本定理（@thm-04-02-equivalence-class-properties の (2)）より $[(B_1, R_1)] = [(B_2, R_2)]$ である。
* **推移律:** $[(B_1, R_1)] \le_H [(B_2, R_2)]$ かつ $[(B_2, R_2)] \le_H [(B_3, R_3)]$ とする。どちらか一方が順序同型（相等）であれば順序同型の推移律から直ちに従う。両方とも真始切片との同型——すなわち $(B_1, R_1) \cong (B_2)_{< b}$（$b \in B_2$）かつ順序同型 $\psi: (B_2, R_2) \to (B_3)_{< c}$（$c \in B_3$）が存在する——場合は、真始切片の保存（@lem-06-03-well-ordered-basic-tools の (1)）より
  $$(B_1, R_1) \cong (B_2)_{< b} \cong \bigl((B_3)_{< c}\bigr)_{< \psi(b)} = (B_3)_{< \psi(b)}$$
  （$\psi(b) \in (B_3)_{< c} \subseteq B_3$）を得るため、$[(B_1, R_1)] \le_H [(B_3, R_3)]$ が成り立つ。
* **全順序性と狭義順序の特徴づけ:** 任意の $[(B_1, R_1)], [(B_2, R_2)] \in H(A)$ に対し、整列集合の比較定理（@thm-06-03-well-ordered-comparison）より (i)〜(iii) のいずれかが成り立つから、$[(B_1, R_1)] \le_H [(B_2, R_2)]$ または $[(B_2, R_2)] \le_H [(B_1, R_1)]$ である。よって $(H(A), \le_H)$ は全順序集合である。また、真始切片との非同型性（@lem-06-03-well-ordered-basic-tools の (5)）より、付随する狭義順序 $<_H$ は
  $$\bigl[(B_1, R_1)\bigr] <_H \bigl[(B_2, R_2)\bigr] \;\Longleftrightarrow\; \exists b \in B_2,\; (B_1, R_1) \cong \bigl((B_2)_{< b},\; R_2\vert_{(B_2)_{< b}}\bigr)$$ {#eq-06-03-hartogs-strict}
  によって厳密に特徴づけられる。

**【ステップ 2：任意の元 $\alpha = [(B, R)] \in H(A)$ の真始切片は $(B, R)$ と順序同型である】**
任意の元 $\alpha = [(B, R)] \in H(A)$ を1つ固定し、写像 $\Theta_\alpha: B \to H(A)_{< \alpha}$ を
$$\Theta_\alpha(b) = \Bigl[\bigl(B_{< b},\; R\vert_{B_{< b}}\bigr)\Bigr] \qquad (b \in B)$$ {#eq-06-03-hartogs-segment-iso}
によって定める。

* **well-defined 性（終域への所属）:** 任意の $b \in B$ に対し $(B_{< b}, R\vert_{B_{< b}})$ は整列集合 $(B, R)$ の部分集合ゆえ整列集合（@prp-04-04-well-ordered-basic の (2)）であり、$B_{< b} \subseteq B \subseteq A$ ゆえ $(B_{< b}, R\vert_{B_{< b}}) \in \mathcal{W}(A)$ である。さらに @eq-06-03-hartogs-strict より $\Theta_\alpha(b) <_H [(B, R)] = \alpha$ であるから $\Theta_\alpha(b) \in H(A)_{< \alpha}$ である。
* **狭義順序保存性（したがって単射性）:** 任意の $b_1, b_2 \in B$ に対し $b_1 <_R b_2$ と仮定すると、混合推移律より $B_{< b_1} = (B_{< b_2})_{< b_1}$ かつ $b_1 \in B_{< b_2}$ であるから、@eq-06-03-hartogs-strict より $\Theta_\alpha(b_1) <_H \Theta_\alpha(b_2)$ を得る。$(B, R)$ は全順序集合ゆえ @lem-06-03-well-ordered-basic-tools の (1) より $\Theta_\alpha$ は単射である。
* **全射性:** 任意の $\beta = [(C, S)] \in H(A)_{< \alpha}$ をとる。$\beta <_H \alpha = [(B, R)]$ であるから、@eq-06-03-hartogs-strict よりある $b \in B$ が存在して $(C, S) \cong (B_{< b}, R\vert_{B_{< b}})$、すなわち $\beta = [(C, S)] = [(B_{< b}, R\vert_{B_{< b}})] = \Theta_\alpha(b)$ である。

以上より $\Theta_\alpha: (B, R) \to \bigl(H(A)_{< \alpha}, \le_H\vert_{H(A)_{< \alpha}}\bigr)$ は全単射かつ狭義順序保存写像であり、@lem-06-03-well-ordered-basic-tools の (1) より**順序同型**である（とくに $B \subseteq A$ ゆえ $\lvert H(A)_{< \alpha} \rvert = \lvert B \rvert \le \lvert A \rvert$）。

**【ステップ 3：$(H(A), \le_H)$ は整列集合である】**
$\mathcal{S} \subseteq H(A)$ を任意の空でない部分集合とし、1元 $\alpha_0 = [(B_0, R_0)] \in \mathcal{S}$ を固定する。場合分けを行う。

* **場合 1（$\mathcal{S} \cap H(A)_{< \alpha_0} = \emptyset$ のとき）:** 任意の $\beta \in \mathcal{S}$ に対して $\beta \notin H(A)_{< \alpha_0}$ すなわち $\beta \not<_H \alpha_0$ である。ステップ 1 の全順序性より $\alpha_0 \le_H \beta$ が成り立つから、$\alpha_0 = \min \mathcal{S}$ である。
* **場合 2（$\mathcal{S} \cap H(A)_{< \alpha_0} \neq \emptyset$ のとき）:** ステップ 2 より $(H(A)_{< \alpha_0}, \le_H\vert_{H(A)_{< \alpha_0}})$ は整列集合 $(B_0, R_0)$ と順序同型であるから、@lem-06-03-well-ordered-basic-tools の (3) より**整列集合**である。よってその空でない部分集合 $\mathcal{S} \cap H(A)_{< \alpha_0}$ は最小元 $\mu \in \mathcal{S} \cap H(A)_{< \alpha_0}$ をもつ。任意の $\beta \in \mathcal{S}$ に対し、$\beta <_H \alpha_0$ なら $\beta \in \mathcal{S} \cap H(A)_{< \alpha_0}$ ゆえ $\mu \le_H \beta$ であり、$\alpha_0 \le_H \beta$ なら $\mu <_H \alpha_0 \le_H \beta$ より推移律から $\mu \le_H \beta$ を得る。よって $\mu = \min \mathcal{S}$ である。

いずれの場合も $\mathcal{S}$ は最小元をもつから、$(H(A), \le_H)$ は**整列集合**である。

**【ステップ 4：$\lvert H(A) \rvert \not\le \lvert A \rvert$ の証明（背理法）】**
背理法のため、$\lvert H(A) \rvert \le \lvert A \rvert$ すなわち**単射** $f: H(A) \to A$ が存在すると仮定する。$B = \operatorname{Im}(f) \subseteq A$ とおき、$f$ によって $H(A)$ の整列順序 $\le_H$ を $B$ へ移す。厳密には、$f$ の終域を $B$ に絞った全単射 $\tilde{f}: H(A) \to B$ の逆写像 $\tilde{f}^{-1}: B \to H(A)$ は単射であるから、@lem-06-03-well-ordered-basic-tools の (3)（単射による整列順序の引き戻し）により、$B$ 上の関係
$$b_1 \mathrel{R} b_2 \;\overset{\text{def}}{\Longleftrightarrow}\; \tilde{f}^{-1}(b_1) \le_H \tilde{f}^{-1}(b_2) \qquad (b_1, b_2 \in B)$$
は $B$ 上の整列順序を与え、$\tilde{f}^{-1}: (B, R) \to (H(A), \le_H)$（したがって $\tilde{f}: (H(A), \le_H) \to (B, R)$）は**順序同型**である。

いま $B \subseteq A$ かつ $(B, R)$ は整列集合であるから、$(B, R) \in \mathcal{W}(A)$ であり、したがって同値類 $\alpha^* = [(B, R)] \in H(A)$ が $H(A)$ の元として存在する。ところがステップ 2 より、この元 $\alpha^* \in H(A)$ が定める真始切片は
$$\bigl(H(A)_{< \alpha^*},\; \le_H\vert_{H(A)_{< \alpha^*}}\bigr) \;\cong\; (B, R) \;\cong\; \bigl(H(A), \le_H\bigr)$$
を満たす。これは整列集合 $(H(A), \le_H)$ が自身の真始切片 $H(A)_{< \alpha^*}$ と順序同型であることを意味し、@lem-06-03-well-ordered-basic-tools の (5)（真始切片との非同型性）に矛盾する。

よって背理法により、$H(A)$ から $A$ への単射は存在しない。すなわち $\lvert H(A) \rvert \not\le \lvert A \rvert$ である。
:::

::: {.callout-note}
## 補足：ハルトークスの定理とカントールの定理・ブラリ＝フォルティのパラドックスの対比
1. **カントールの定理との違い:** 5.2 節のカントールの定理（@thm-05-02-cantors-theorem）は $\lvert A \rvert < \lvert \mathcal{P}(A) \rvert$ を与えるが、選択公理なしには $\mathcal{P}(A)$ が整列可能とは限らない。一方、ハルトークスの定理は選択公理なしで**必ず整列集合 $H(A)$** を構成し、$\lvert H(A) \rvert \not\le \lvert A \rvert$ を示す（ただし選択公理なしでは $\lvert A \rvert \le \lvert H(A) \rvert$ も一般には保証されず、$\lvert A \rvert$ と $\lvert H(A) \rvert$ が比較不能な場合があり得る——まさにこの点こそが直後の「濃度の比較可能性 $\Rightarrow \mathrm{WO}$」のてこになる！）。
2. **普遍集合の非存在とブラリ＝フォルティのパラドックスとの対応:** @thm-06-03-hartogs を用いると、2.1 節・5.2 節で扱った普遍集合の非存在だけでなく、公理的集合論における**ブラリ＝フォルティのパラドックス**（「すべての順序数からなる集合は存在しない」）に対応する事実もただちに導かれる。
   * まず、すべての集合を元として含む普遍集合 $V$ が存在すると仮定すると、$V$ に @thm-06-03-hartogs を適用して得られる整列集合 $H(V)$ は $H(V) \subseteq V$ すなわち $\lvert H(V) \rvert \le \lvert V \rvert$ を満たし、@eq-06-03-hartogs に矛盾する。
   * さらに一般に、「任意の整列集合に対して、それと順序同型な整列集合を少なくとも1つ元として含む集合 $\mathcal{M}$」（公理的集合論で各整列集合の標準代表として**順序数**を定義したときの「すべての順序数からなる集合」に相当する集合）が存在すると仮定しよう。各元 $(X, R) \in \mathcal{M}$ の台集合を集めた和集合 $A$ を固定し、この固定された集合 $A$ に @thm-06-03-hartogs を適用して整列集合 $(H(A), \le_H)$ を作る。すると仮定より $(H(A), \le_H)$ と順序同型な整列集合 $(X_0, R_0) \in \mathcal{M}$ が存在し、$X_0 \subseteq A$ ゆえ $\lvert H(A) \rvert = \lvert X_0 \rvert \le \lvert A \rvert$ を得て、再び @eq-06-03-hartogs に矛盾する。

   このように、すべての整列集合の順序型を代表する集合は存在せず、これが 2.1 節のラッセルのパラドックスおよび 5.2 節のカントールのパラドックスと並ぶ素朴集合論の3大パラドックスの1つ（ブラリ＝フォルティのパラドックス）の構造である。本書の @thm-06-03-hartogs では、あらかじめ固定された集合 $A$ の部分集合族 $\mathcal{W}(A) \subseteq \mathcal{P}(A) \times \mathcal{P}(A \times A)$ の範囲内で 4.2 節の商集合をとっているため、パラドックスは一切生じない。
:::

さあ、すべてのピースが揃った。5.3 節コラムから待ち望んでいた**濃度の比較可能性定理**と、それが選択公理・ツォルンの補題・整列可能定理と完全に同値であることを証明しよう。

::: {#thm-06-03-cardinal-comparability}
## 濃度の比較可能性定理と選択公理・整列可能定理との同値性（5.3 節の回収）
選択公理を含まない通常の集合論の枠組みにおいて、以下の2つの命題は互いに同値であり、さらにこれらは**選択公理（$\mathrm{AC}$）・ツォルンの補題（$\mathrm{ZL}$）・整列可能定理（$\mathrm{WO}$）とすべて論理的に同値**である。

* **($\mathrm{CC}$) 濃度の比較可能性（Cardinal Comparability）:** 任意の2つの集合 $A, B$ に対して、
  $$\lvert A \rvert \le \lvert B \rvert \quad\text{または}\quad \lvert B \rvert \le \lvert A \rvert$$ {#eq-06-03-cardinal-comparability}
  が成り立つ（すなわち、単射 $A \to B$ または単射 $B \to A$ の少なくとも一方が存在する）。
* **($\mathrm{CT}$) 濃度の三分律（Cardinal Trichotomy）:** 任意の2つの集合 $A, B$ に対して、次の3つの条件のうち**ちょうど1つ**が成り立つ。
  $$\lvert A \rvert < \lvert B \rvert, \qquad \lvert A \rvert = \lvert B \rvert, \qquad \lvert B \rvert < \lvert A \rvert$$ {#eq-06-03-cardinal-trichotomy}
:::

::: {.proof}
すでに @thm-06-03-three-equivalences より $\mathrm{AC} \Leftrightarrow \mathrm{ZL} \Leftrightarrow \mathrm{WO}$ が確立されているから、双方向 **$\mathrm{CC} \Leftrightarrow \mathrm{CT}$** および双方向 **$\mathrm{WO} \Leftrightarrow \mathrm{CC}$** を示せばよい。

**【$\mathrm{CT} \Rightarrow \mathrm{CC}$】** 任意の集合 $A, B$ に対し、$\mathrm{CT}$ より $\lvert A \rvert < \lvert B \rvert$、$\lvert A \rvert = \lvert B \rvert$、$\lvert B \rvert < \lvert A \rvert$ のいずれかが成り立つ。第1・第2の場合は $\lvert A \rvert \le \lvert B \rvert$（@def-05-03-cardinal-comparison・@prp-05-03-comparison-basic-properties の (1)・(2)）であり、第3の場合は $\lvert B \rvert \le \lvert A \rvert$ である。よって $\mathrm{CC}$ が成り立つ。

**【$\mathrm{CC} \Rightarrow \mathrm{CT}$】** 任意の集合 $A, B$ をとる。まず3条件 $\lvert A \rvert < \lvert B \rvert$、$\lvert A \rvert = \lvert B \rvert$、$\lvert B \rvert < \lvert A \rvert$ が互いに排反である（2つ以上が同時には成り立たない）ことは、定義（@def-05-03-cardinal-comparison の (3)）およびシュレーダー＝ベルンシュタインの定理の帰結（@cor-05-03-bernstein-consequences の (2) の非対称律）により選択公理なしで既に成り立っている。
さらに $\mathrm{CC}$ より $\lvert A \rvert \le \lvert B \rvert$ または $\lvert B \rvert \le \lvert A \rvert$ である。排中律（@thm-01-02-basic-laws の (7)）により $\lvert A \rvert = \lvert B \rvert$ か $\lvert A \rvert \neq \lvert B \rvert$ かで分けると、$\lvert A \rvert = \lvert B \rvert$ なら中央が成り立ち、$\lvert A \rvert \neq \lvert B \rvert$ なら $\lvert A \rvert \le \lvert B \rvert$ のとき $\lvert A \rvert < \lvert B \rvert$、$\lvert B \rvert \le \lvert A \rvert$ のとき $\lvert B \rvert < \lvert A \rvert$ が成り立つ。よって3条件のうちちょうど1つが成り立ち、$\mathrm{CT}$ を得る。

**【$\mathrm{WO} \Rightarrow \mathrm{CC}$】** 整列可能定理（$\mathrm{WO}$）を仮定し、任意の集合 $A, B$ をとる。$\mathrm{WO}$ より、$A$ 上に整列順序 $\le_A$ が、$B$ 上に整列順序 $\le_B$ がそれぞれ存在する。整列集合の比較定理（@thm-06-03-well-ordered-comparison）を $(A, \le_A)$ と $(B, \le_B)$ に適用すると、次の3通りのいずれかが成り立つ。

* **(i) $(A, \le_A) \cong (B, \le_B)$ のとき:** 順序同型 $f: A \to B$ は全単射（とくに単射）であるから $\lvert A \rvert \le \lvert B \rvert$（かつ $\lvert B \rvert \le \lvert A \rvert$）。
* **(ii) ある $b \in B$ で $(A, \le_A) \cong (B_{< b}, \le_B\vert_{B_{< b}})$ のとき:** 順序同型 $f: A \to B_{< b}$ と包含写像 $\iota: B_{< b} \to B$（@def-03-01-basic-maps の (2)）の合成 $\iota \circ f: A \to B$ は単射（@thm-03-03-composition-inj-surj の (1)）であるから $\lvert A \rvert \le \lvert B \rvert$。
* **(iii) ある $a \in A$ で $(A_{< a}, \le_A\vert_{A_{< a}}) \cong (B, \le_B)$ のとき:** 順序同型の逆写像 $g: B \to A_{< a}$ と包含写像 $\iota': A_{< a} \to A$ の合成 $\iota' \circ g: B \to A$ は単射であるから $\lvert B \rvert \le \lvert A \rvert$。

よっていずれの場合も $\lvert A \rvert \le \lvert B \rvert$ または $\lvert B \rvert \le \lvert A \rvert$ が成り立ち、$\mathrm{CC}$ を得る。

**【$\mathrm{CC} \Rightarrow \mathrm{WO}$】** 濃度の比較可能性（$\mathrm{CC}$）を仮定し、任意の集合 $A$ をとる。ハルトークスの定理（@thm-06-03-hartogs、選択公理不要）により、ある整列集合 $(H(A), \le_H)$ が存在して
$$\bigl\lvert H(A) \bigr\rvert \;\not\le\; \lvert A \rvert$$
が成り立つ。ここで仮定 $\mathrm{CC}$ を2つの集合 $A$ と $H(A)$ に適用すると、
$$\lvert A \rvert \le \bigl\lvert H(A) \bigr\rvert \quad\text{または}\quad \bigl\lvert H(A) \bigr\rvert \le \lvert A \rvert$$
が成り立つ。後者はハルトークスの定理の結論 $\lvert H(A) \rvert \not\le \lvert A \rvert$ に矛盾するから、必ず **$\lvert A \rvert \le \lvert H(A) \rvert$** でなければならない。

すなわち、単射 $f: A \to H(A)$ が存在する。したがって単射による整列順序の引き戻し（@lem-06-03-well-ordered-basic-tools の (3)）により、関係 $a_1 \le_A a_2 \overset{\text{def}}{\Leftrightarrow} f(a_1) \le_H f(a_2)$ は $A$ 上の**整列順序**を与える。集合 $A$ は任意であったから、整列可能定理（$\mathrm{WO}$）が成り立つ。
:::

5.3 節の @cor-05-03-bernstein-consequences の (3) で「半順序集合」まで確立していた固定集合族上の濃度の商集合が、選択公理のもとで一気に**全順序集合**になることも系として回収しておこう（さらに、この商集合は実は**整列集合**にもなる：演習問題 4）。

::: {#cor-06-03-cardinal-total-order}
## 濃度の商集合の全順序構造（5.3 節の回収）
選択公理（$\mathrm{AC}$）を仮定する。任意の固定された集合族 $\mathcal{U}$ に対し、5.3 節 @cor-05-03-bernstein-consequences の (3) で定義した商集合 $\bigl(\mathcal{U} / {\approx},\; \le\bigr)$ は**全順序集合**である。
:::

::: {.proof}
@cor-05-03-bernstein-consequences の (3) より $(\mathcal{U} / {\approx},\; \le)$ は半順序集合である。さらに任意の $[A]_\approx, [B]_\approx \in \mathcal{U} / {\approx}$（$A, B \in \mathcal{U}$）に対して、$\mathrm{AC}$ と @thm-06-03-cardinal-comparability（濃度の比較可能性 $\mathrm{CC}$）より $\lvert A \rvert \le \lvert B \rvert$ または $\lvert B \rvert \le \lvert A \rvert$、すなわち $[A]_\approx \le [B]_\approx$ または $[B]_\approx \le [A]_\approx$ が成り立つ。よって $(\mathcal{U} / {\approx},\; \le)$ は全順序集合である。
:::

整列集合の比較定理（@thm-06-03-well-ordered-comparison）の対応構造、およびハルトークスの定理（@thm-06-03-hartogs）から $\mathrm{CC} \Rightarrow \mathrm{WO}$ が導かれる流れを @fig-06-03-wo-comparison-and-hartogs に示す。

![整列集合の比較定理の3分類と、ハルトークスの定理による濃度の比較可能性から整列可能定理への導出フロー](../../assets/figures/fig-06-03-wo-comparison-and-hartogs.svg){#fig-06-03-wo-comparison-and-hartogs}

<!-- FIGURE_SPEC
id: fig-06-03-wo-comparison-and-hartogs
output: assets/figures/fig-06-03-wo-comparison-and-hartogs.svg
type: svg
size: 960x460
description: |
  左右2パネル構成で、整列集合の比較定理の3つの排他的ケースと、ハルトークスの定理を用いた CC ⇒ WO の証明フローを視覚化する。
  左パネル「(a) 整列集合の比較定理（AC 不要）」:
    上部に式「対応 F = {(x, y) ∈ X × Y | X_{<x} ≅ Y_{<y}} で左端から突き合わせる」を配置。
    その下に3段の横棒ペアで排他的な3ケースを描き分ける:
      ケース (i) X ≅ Y: 同じ長さの青棒 X と緑棒 Y を上下に揃え、全体が双方向破線で対応（同時終了）。
      ケース (ii) X ≅ Y_{<b}: 短い青棒 X が、長い緑棒 Y の左側の真始切片 Y_{<b}（境界点 b を赤点で明示）と一致（X が先に終了 ⇒ |X| ≤ |Y|）。
      ケース (iii) X_{<a} ≅ Y: 長い青棒 X の左側の真始切片 X_{<a}（境界点 a を赤点で明示）が、短い緑棒 Y と一致（Y が先に終了 ⇒ |Y| ≤ |X|）。
  右パネル「(b) ハルトークスの定理と CC ⇒ WO の証明フロー」:
    上から下へ4段の角丸ボックスを矢印で結ぶ:
      1段目（青枠・AC 不要）: 任意の集合 A から部分整列集合族 W(A) を作り、商集合 H(A) = W(A)/≅ を構成（始切片埋め込み順序 ≤_H で整列集合）。
      2段目（紫枠・AC 不要）: もし単射 H(A) → A があれば H(A) ≅ H(A)_{<α*} となり真始切片非同型性に矛盾 ⇒ |H(A)| ≰ |A|（ハルトークスの定理）。
      3段目（橙枠・仮定 CC を適用）: 濃度の比較可能性 CC を A と H(A) に適用すると |H(A)| ≤ |A| が否定されるため |A| ≤ |H(A)| が強制（単射 f: A → H(A) の存在）。
      4段目（緑枠・結論 WO）: 単射 f で H(A) の整列順序 ≤_H を A へ引き戻し ⇒ A 上の整列順序が完成！
labels:
  - "(a) 整列集合の比較定理（AC 不要）"
  - "(b) ハルトークスの定理と CC ⇒ WO"
  - "F = {(x, y) | X_{<x} ≅ Y_{<y}}"
  - "(i) X ≅ Y"
  - "(ii) X ≅ Y_{<b}"
  - "(iii) X_{<a} ≅ Y"
  - "商集合 H(A) = W(A) / ≅（整列集合）"
  - "ハルトークスの定理: |H(A)| ≰ |A|"
  - "CC を適用 ⇒ |A| ≤ |H(A)|（単射 f 存在）"
  - "単射引き戻し ⇒ A に整列順序（WO）"
style_notes: "白背景、クリーンな学術図表スタイル。左パネルは X を青、Y を緑、境界元 a, b を赤点で明快に対比する。右パネルは上2段（AC 不要）と下2段（CC から WO）を色で区別し、論理の流れを一目で追える構成にする。"
-->

---

### 具体例・反例

整列可能定理・ハルトークス集合・始切片延長順序のそれぞれについて、理解を深める具体例と重要な反例を確認しよう。

::: {#exm-06-03-well-ordering-examples-and-pitfalls}
## 整列可能定理・ハルトークス集合・始切片条件の具体例と反例

1. **明示的に整列化できる集合 vs ZF のみでは整列可能性を証明できない集合（4.4 節の回収）:**
   * **可算集合（$\mathbb{Z}, \mathbb{Q}, \mathcal{P}_{\mathrm{fin}}(\mathbb{N})$ など）:** 任意の可算集合 $A$ に対しては単射 $g: A \to \mathbb{N}$ が存在する（5.1 節 @thm-05-01-countable-characterizations の (1)）。したがって、単射による整列順序の引き戻し（@lem-06-03-well-ordered-basic-tools の (3)）により、$a_1 \preceq a_2 \Leftrightarrow g(a_1) \le g(a_2)$ と定めれば**選択公理を一切使わずに**具体的な整列順序を書き下せる（4.4 節演習問題 6 の $\mathbb{Z}$ の整列化 $0 \prec 1 \prec -1 \prec 2 \prec -2 \prec \cdots$ はまさにこの一般原理の特殊例である）。
   * **実数集合 $\mathbb{R}$:** 整列可能定理（$\mathrm{WO}$）を仮定すれば、実数集合 $\mathbb{R}$ にも整列順序 $\preceq$ が存在する。しかし、この $\preceq$ は通常の大小関係 $\le$ とはまったく異なる順序になる（実際、通常の $\le$ に関しては開区間 $(0, 1)$ が最小元をもたないため整列順序ではない）。しかも、公理的集合論においては、ZF が無矛盾ならば「$\mathbb{R}$ 上に整列順序が存在しないモデル（ZF + $\neg\mathrm{AC}$）」が存在することが知られている。すなわち、**ZF のみでは $\mathbb{R}$ の整列順序の存在を証明できず**（なお、$\mathbb{R}$ の整列可能性自体は一般の選択公理 $\mathrm{AC}$ より真に弱いことも知られており、$\mathrm{AC}$ は任意の集合に整列順序を保証する十分条件として働く）、具体的な計算規則によって明示的に書き下す方法も知られていない（純粋な存在定理である点が 6.1 節のヴィタリ集合と共通している）。

2. **ハルトークス集合 $H(\mathbb{N})$：選択公理なしで存在する最小の非可算整列集合（6.2 節演習 1-(5) への接続）:**
   @thm-06-03-hartogs の構成を自然数全体の集合 $A = \mathbb{N}$ に適用して得られる整列集合 $\bigl(H(\mathbb{N}), \le_H\bigr)$ を考えてみよう。
   * ハルトークスの定理より $\lvert H(\mathbb{N}) \rvert \not\le \lvert \mathbb{N} \rvert$ であるから、可算集合の特徴づけ（@prp-05-03-comparison-basic-properties の (4)-(iii)）により **$H(\mathbb{N})$ は非可算集合である**。
   * 一方、$H(\mathbb{N})$ の任意の元 $\alpha = [(B, R)]_{\cong} \in H(\mathbb{N})$ に対し、ステップ 2（@eq-06-03-hartogs-segment-iso）より真始切片 $H(\mathbb{N})_{< \alpha}$ は $(B, R)$ と順序同型（とくに $H(\mathbb{N})_{< \alpha} \approx B$）であり、$B \subseteq \mathbb{N}$ は可算集合（@thm-05-01-countable-characterizations の (3)-(i)）であるから、**$H(\mathbb{N})$ のすべての真始切片は可算集合である**！
   * すなわち $H(\mathbb{N})$ は、「自身は非可算だが、どの元よりも手前を切り取ってもつねに可算しか並ばない」という驚異的な整列集合（公理的集合論で**第1非可算順序数 $\omega_1$** と呼ばれる対象の順序型に相当）であり、しかもその存在は**選択公理を一切使わずに**保証される。さらに選択公理（$\mathrm{AC}$）のもとでは、任意の非可算集合 $X$ に対して $\lvert H(\mathbb{N}) \rvert \le \lvert X \rvert$ が成り立つ（演習問題 3：すなわち $\aleph_1 = \lvert H(\mathbb{N}) \rvert$ は $\aleph_0$ のすぐ次の最小の非可算濃度であり、$\aleph_0 < \lvert H(\mathbb{N}) \rvert \le \mathfrak{c}$ が成り立つ。5.3 節コラムで述べた連続体仮説 CH はまさに $\lvert H(\mathbb{N}) \rvert = \mathfrak{c}$ と同値である）。

3. **反例（$\mathrm{ZL} \Rightarrow \mathrm{WO}$ 証明の落とし穴）：始切片条件を省くと鎖の和集合が整列性を失う:**
   @thm-06-03-zorn-implies-well-ordering の証明において、$\mathcal{W}(\mathbb{Z})$ 上の順序から始切片条件を取り除き、単なる誘導順序の拡張
   $$(A, R_A) \sqsubseteq (B, R_B) \;\overset{\text{def}}{\Longleftrightarrow}\; A \subseteq B \;\land\; R_B\vert_A = R_A$$
   を採用したとしよう。各自然数 $n \in \mathbb{N}$ に対し有限部分集合 $A_n = \{-n, -n + 1, \dots, -1\} \subseteq \mathbb{Z}$ と通常の大小関係の制限 $R_n = (\le)\vert_{A_n}$ を考えると、各 $(A_n, R_n)$ は有限全順序集合ゆえ整列集合（@prp-04-04-well-ordered-basic の (3)）であり、$\mathcal{K} = \{(A_n, R_n) \mid n \in \mathbb{N}\}$ は $(\mathcal{W}(\mathbb{Z}), \sqsubseteq)$ の鎖をなす（$m \le n \Rightarrow A_m \subseteq A_n \land R_n\vert_{A_m} = R_m$）。
   しかし、その和集合として得られる台集合 $U = \bigcup_{n \in \mathbb{N}} A_n = \{-1, -2, -3, \dots\}$ と関係 $R = \bigcup_{n \in \mathbb{N}} R_n = (\le)\vert_U$ は、**$U$ 自身が最小元をもたないため整列集合ではない**（したがって $(U, R) \notin \mathcal{W}(\mathbb{Z})$ であり、さらに任意の $(B, R_B) \in \mathcal{W}(\mathbb{Z})$ が $\mathcal{K}$ の上界だと仮定すると $U \subseteq B$ かつ $R_B\vert_U = R$ となって部分集合 $U \subseteq B$ に最小元がなく $(B, R_B)$ の整列性に矛盾するため、$\mathcal{K}$ には $\mathcal{W}(\mathbb{Z})$ 内に上界が1つも存在しない！）。
   このように、新しい元を手前へ付け加えることを禁じる**始切片条件**（@eq-06-03-end-extension）こそが、鎖の和集合に整列性を遺伝させる決定的な要なのである（@fig-06-03-well-ordering-and-equivalence の (a) 下段）。
:::

::: {.callout-note}
## 本書のまとめとこれからの数学へ
本節をもって、全6章にわたる『集合と論理』の旅は完結する。振り返ってみよう。

* **第1章（論理）** では命題・述語・量化子と証明構造を言葉の土台として確立した。
* **第2章（集合）** では帰属・包含・基本演算・べき集合・直積・添字付き集合族を整備した。
* **第3章（写像）** では写像の三つ組定義、像・逆像、合成、単射・全射・全単射、一般の直積と選択関数を厳密化した。
* **第4章（二項関係）** では同値関係・商集合・普遍性・標準分解と、半順序・全順序・整列集合・超限帰納法を体系化した。
* **第5章（濃度）** では対等・可算・非可算・対角線論法・カントールの定理・シュレーダー＝ベルンシュタインの定理・連続体濃度を、選択公理を使わずにどこまで到達できるかを明示しながら証明した。
* **第6章（選択公理とその同値命題）** では可算選択公理（$\mathrm{AC}_\omega$）をはじめとする選択原理の階層を整理したうえで、選択公理（$\mathrm{AC}$）・ツォルンの補題（$\mathrm{ZL}$）・ハウスドルフの極大原理・整列可能定理（$\mathrm{WO}$）・濃度の比較可能性（$\mathrm{CC}$）の壮大な同値ネットワークを、順序数や超限再帰に頼らず完全に自足的に証明し切った。

ここで手に入れた論理の運用力、集合・写像・商集合・順序の言語、そして選択公理・ツォルンの補題・濃度の感覚は、これから学ぶ**線形代数**（任意のベクトル空間の基底の存在）、**代数学**（群・環・体の準同型定理と極大イデアル）、**解析学**（実数の連続性・距離空間・測度論・関数解析）、**位相空間論**（開集合・連続写像・コンパクト性・チコノフの定理）、さらには**公理的集合論**（ZFC・順序数・基数・独立性証明）のあらゆる場面で、揺るぎない共通言語として生き続けるはずである。
:::

---

### 演習問題

1. （具体的な整列集合の順序同型・比較定理・順序不変量）
   1. 次の2組の整列集合について、順序同型であるか否かを判定して証明せよ。順序同型でない場合は、整列集合の比較定理（@thm-06-03-well-ordered-comparison）においてどちらがどちらのどの真始切片と順序同型になるかも明記せよ（直積の辞書式順序 $\le_{\mathrm{lex}}$ は 4.4 節 @prp-04-04-induced-dual-product-orders の (4) および演習問題 6 の (2) に従う）。
      * **(i)** 通常の大小関係を入れた $(\mathbb{N}, \le)$ と $(\mathbb{N}_0, \le)$
      * **(ii)** 辞書式順序を入れた $(\mathbb{N} \times \{1, 2\},\; \le_{\mathrm{lex}})$ と $(\{1, 2\} \times \mathbb{N},\; \le_{\mathrm{lex}})$
   2. $f: (X, \le_X) \to (Y, \le_Y)$ を2つの半順序集合の間の順序同型（@def-06-03-order-isomorphism-and-segment の (2)）とする。元 $a \in X$ が最大元・最小元であること、および元 $a \in X$ が「直前の元をもつこと（すなわち真始切片 $X_{< a}$ が最大元をもつこと）」がいずれも $f$ によって保たれる（$a$ がその性質をもつことと $f(a)$ が $(Y, \le_Y)$ で同じ性質をもつことが同値である）ことを証明せよ。

2. （非整列な全順序集合における剛性の破綻）@lem-06-03-well-ordered-basic-tools の (4)・(5) で証明した「整列集合の剛性」は、整列性の仮定を「全順序性」へ弱めると成り立たなくなる。通常の大小関係 $\le$ を備えた整数集合 $(\mathbb{Z}, \le)$ および実数集合 $(\mathbb{R}, \le)$ に関して、以下を具体的な写像で構成して検証せよ。
   1. 整列集合でない全順序集合 $(X, \le)$ とその元 $a \in X$ であって、$(X, \le)$ が自身の真始切片 $(X_{< a}, \le\vert_{X_{< a}})$ と順序同型になる例（真始切片との非同型性の破綻）。
   2. 整列集合でない全順序集合 $(X, \le)$ から自身への順序同型 $f: X \to X$ であって、恒等写像 $\mathrm{id}_X$ とは異なるもの、さらにはある $x \in X$ で $f(x) < x$ となるもの（順序同型の一意性および膨張性の破綻）。

3. （ハルトークス集合 $H(\mathbb{N})$ と最小の非可算濃度 $\aleph_1$・6.2 節演習 1-(5) の回収）$H(\mathbb{N})$ を @thm-06-03-hartogs で構成した自然数集合 $\mathbb{N}$ のハルトークス集合とする。
   1. **選択公理（$\mathrm{AC}$）を仮定するとき**、任意の非可算集合 $X$ に対して
      $$\bigl\lvert H(\mathbb{N}) \bigr\rvert \;\le\; \lvert X \rvert$$
      が成り立つことを証明せよ（とくに $\aleph_0 < \lvert H(\mathbb{N}) \rvert \le \mathfrak{c}$ が成り立ち、$\lvert H(\mathbb{N}) \rvert$ は $\aleph_0$ の直後の最小の非可算濃度 $\aleph_1$ を与える）。
   2. (1) で得られる単射 $j: H(\mathbb{N}) \to \mathbb{R}$ を用いて、6.2 節演習問題 1-(5) で扱った半順序集合 $\mathcal{F}_5 = \{A \in \mathcal{P}(\mathbb{R}) \mid A \text{ は可算集合}\}$（包含順序 $\subseteq$）の中に、**上界をもたない具体的な鎖 $\mathcal{K} \subseteq \mathcal{F}_5$** を構成し、$(\mathcal{F}_5, \subseteq)$ が帰納的順序集合でないことを直接証明せよ。

4. （濃度の商集合 $(\mathcal{U} / {\approx}, \le)$ の整列性）選択公理（$\mathrm{AC}$）を仮定するとき、@cor-06-03-cardinal-total-order で全順序集合であることを示した商集合 $(\mathcal{U} / {\approx},\; \le)$（$\mathcal{U}$ は任意の固定された集合族）が、さらに**整列集合**であることを証明せよ（すなわち、任意の空でない集合族 $\mathcal{S} \subseteq \mathcal{U}$ には、濃度が最小となる集合 $A^* \in \mathcal{S}$ が存在する）。
   （ヒント：空でない部分集合 $\mathcal{C} \subseteq \mathcal{U} / {\approx}$ から1元 $[A_0]_\approx \in \mathcal{C}$ を固定し、$\mathrm{WO}$ により $A_0$ に整列順序 $\le_0$ を入れよ。$\mathcal{C}$ に $[A]_\approx < [A_0]_\approx$ なる元があるとき、単射 $f: A \to A_0$ の像 $f(A) \subseteq A_0$ に整列集合の比較定理を適用して $A \approx (A_0)_{< a}$ なる $a \in A_0$ の集合の最小元を考えよ。）

5. （無限集合の濃度の平方等式：$X \times X \approx X$）選択公理（ツォルンの補題 $\mathrm{ZL}$）を仮定するとき、**任意の無限集合 $X$** に対して
   $$X \times X \approx X \qquad \bigl(\text{すなわち } \lvert X \rvert \cdot \lvert X \rvert = \lvert X \rvert\bigr)$$
   が成り立つことを、以下の手順に従って証明せよ。
   1. 集合族 $\mathcal{F} = \bigl\{(A, f) \;\big|\; A \in \mathcal{P}(X) \text{ は無限集合},\; f: A \times A \to A \text{ は全単射}\bigr\}$（三つ組定義より各 $f = (A \times A, A, G_f)$ は $\mathcal{P}(X \times X) \times \mathcal{P}(X) \times \mathcal{P}\bigl((X \times X) \times X\bigr)$ に属するため、$\mathcal{F}$ は既知の直積集合からの切り出しとして集合をなす）上の二項関係 $\preceq$ を
      $$(A_1, f_1) \preceq (A_2, f_2) \;\overset{\text{def}}{\Longleftrightarrow}\; A_1 \subseteq A_2 \;\land\; \forall (x, y) \in A_1 \times A_1,\; f_2(x, y) = f_1(x, y)$$
      で定めるとき、$(\mathcal{F}, \preceq)$ が**帰納的順序集合**であることを証明せよ（非空性には 6.1 節 @thm-06-01-infinite-iff-dedekind-infinite と 5.1 節 @prp-05-01-Z-and-NxN-countable の (2) を用いよ）。
   2. ツォルンの補題により得られる極大元 $(M, f) \in \mathcal{F}$ について、まず $\lvert M \rvert = \lvert I_2 \times M \rvert = \lvert I_3 \times M \rvert$ を確認し、続いて濃度の比較可能性（@thm-06-03-cardinal-comparability）を用いて背理法により $\lvert X \setminus M \rvert \le \lvert M \rvert$ を証明せよ。
   3. (2) から $X \approx M$、したがって $X \times X \approx X$ を導け。

6. （整列集合と無限降鎖の非存在：従属選択公理 $\mathrm{DC}$ の役割）全順序集合 $(X, \le)$ において、すべての $n \in \mathbb{N}$ に対して $x_{n+1} < x_n$（すなわち $x_1 > x_2 > x_3 > \cdots$）を満たす点列 $(x_n)_{n \in \mathbb{N}} \in X^{\mathbb{N}}$ を $(X, \le)$ の**無限降鎖**（infinite descending chain）という。以下を証明せよ。
   1. 選択公理を用いずに、$(X, \le)$ が**整列集合**ならば $(X, \le)$ には無限降鎖が存在しないことを証明せよ。
   2. 6.1 節コラムで紹介した**従属選択公理（$\mathrm{DC}$）**——「空でない集合 $A$ 上の二項関係 $R \subseteq A \times A$ が $\forall x \in A,\; \exists y \in A,\; x \mathrel{R} y$ を満たすならば、すべての $n \in \mathbb{N}$ で $x_n \mathrel{R} x_{n+1}$ を満たす列 $(x_n)_{n \in \mathbb{N}} \in A^{\mathbb{N}}$ が存在する」——を仮定するとき、逆向き「全順序集合 $(X, \le)$ に無限降鎖が存在しないならば、$(X, \le)$ は整列集合である」が成り立つことを対偶によって証明せよ。

::: {.callout-tip collapse="true"}
## ヒント・解答方針

**問1**

* **(1)-(i) $(\mathbb{N}, \le)$ と $(\mathbb{N}_0, \le)$:** **順序同型である。** 写像 $f: \mathbb{N} \to \mathbb{N}_0,\; f(n) = n - 1$ は全単射（逆写像は $m \mapsto m + 1$）であり、任意の $n_1, n_2 \in \mathbb{N}$ に対し $n_1 < n_2 \Rightarrow n_1 - 1 < n_2 - 1$ を満たす狭義順序保存写像であるから、@lem-06-03-well-ordered-basic-tools の (1) より順序同型である。
* **(1)-(ii) $(\mathbb{N} \times \{1, 2\}, \le_{\mathrm{lex}})$ と $(\{1, 2\} \times \mathbb{N}, \le_{\mathrm{lex}})$:** **順序同型ではない。**
  * まず $X = \mathbb{N} \times \{1, 2\}$ の並びは $(1, 1) < (1, 2) < (2, 1) < (2, 2) < \cdots$ であり、写像 $\varphi: X \to \mathbb{N},\; \varphi(n, i) = 2(n - 1) + i$ が全単射かつ狭義順序保存であるから $(X, \le_{\mathrm{lex}}) \cong (\mathbb{N}, \le)$ である。したがって $X$ の最小元 $(1, 1)$ 以外のすべての元は直前の元をもつ（$(n, 2)$ の直前は $(n, 1)$、$(n + 1, 1)$ の直前は $(n, 2)$）。
  * 一方 $Y = \{1, 2\} \times \mathbb{N}$ の並びは $(1, 1) < (1, 2) < (1, 3) < \cdots < (2, 1) < (2, 2) < \cdots$ であり、元 $(2, 1) \in Y$ は最小元 $(1, 1)$ でないにもかかわらず、真始切片 $Y_{< (2, 1)} = \{1\} \times \mathbb{N}$ に最大元がないため**直前の元をもたない**。よって (2) の不変量保存により $X \not\cong Y$ である。
  * 比較定理における対応は、写像 $\psi: X \to Y_{< (2, 1)} = \{1\} \times \mathbb{N},\; \psi(n, i) = (1,\; 2(n - 1) + i)$ が全単射かつ狭義順序保存であることから、**$(X, \le_{\mathrm{lex}}) \cong \bigl(Y_{< (2, 1)},\; \le_{\mathrm{lex}}\vert_{Y_{< (2, 1)}}\bigr)$**（ケース (ii)、境界元は $b = (2, 1)$）である。
* **(2)** $f: X \to Y$ は全単射かつ $x_1 \le_X x_2 \Leftrightarrow f(x_1) \le_Y f(x_2)$ を満たす。
  * **最大元:** $a = \max X \Leftrightarrow \forall x \in X,\; x \le_X a \Leftrightarrow \forall x \in X,\; f(x) \le_Y f(a) \Leftrightarrow \forall y \in Y,\; y \le_Y f(a)$（$f$ の全射性より $y = f(x)$ と表せる）$\Leftrightarrow f(a) = \max Y$。最小元もまったく同様である。
  * **直前の元の存在:** @lem-06-03-well-ordered-basic-tools の (1) より $f$ は順序同型 $f_a: (X_{< a}, \le_X\vert_{X_{< a}}) \to (Y_{< f(a)}, \le_Y\vert_{Y_{< f(a)}})$ を誘導する。いま示した「最大元の保存」をこの順序同型 $f_a$ に適用すれば、$X_{< a}$ が最大元をもつことと $Y_{< f(a)}$ が最大元をもつことが同値であることが直ちに従う。

**問2**

* **(1)** たとえば $(X, \le) = (\mathbb{R}, \le)$（通常の大小関係）と元 $a = 0 \in \mathbb{R}$ をとると、真始切片は $X_{< 0} = (-\infty, 0)$ である。写像 $f: \mathbb{R} \to (-\infty, 0),\; f(x) = -e^{-x}$ は全単射（逆写像は $y \mapsto -\ln(-y)$）であり、$x_1 < x_2 \Rightarrow -x_1 > -x_2 \Rightarrow e^{-x_1} > e^{-x_2} \Rightarrow -e^{-x_1} < -e^{-x_2}$ より狭義順序保存写像である。よって @lem-06-03-well-ordered-basic-tools の (1) より $(\mathbb{R}, \le) \cong ((-\infty, 0), \le)$ を得る（なお $(\mathbb{Z}, \le)$ では真始切片 $\mathbb{Z}_{< 0} = \{-1, -2, -3, \dots\}$ が最大元 $-1$ をもつ一方 $\mathbb{Z}$ は最大元をもたないため同型にならない点も対比するとよい）。
* **(2)** たとえば $(X, \le) = (\mathbb{Z}, \le)$（あるいは $(\mathbb{R}, \le)$）上で、写像 $f: \mathbb{Z} \to \mathbb{Z},\; f(n) = n - 1$ を考える。$f$ は全単射（逆写像 $m \mapsto m + 1$）かつ $n_1 < n_2 \Rightarrow n_1 - 1 < n_2 - 1$ より順序同型である。しかし $f \neq \mathrm{id}_{\mathbb{Z}}$ であり、しかもすべての $n \in \mathbb{Z}$ で $f(n) = n - 1 < n$ を満たす（膨張性 $x \le f(x)$ も一意性も破れる）。

**問3**

* **(1)** 選択公理（$\mathrm{AC}$）より整列可能定理（$\mathrm{WO}$：@thm-06-03-three-equivalences）が成り立つから、任意の非可算集合 $X$ 上に整列順序 $\le_X$ が存在する。整列集合の比較定理（@thm-06-03-well-ordered-comparison）を $(H(\mathbb{N}), \le_H)$ と $(X, \le_X)$ に適用する。
  * もしケース (iii)（ある $\alpha \in H(\mathbb{N})$ で $(H(\mathbb{N})_{< \alpha}, \le_H\vert_{H(\mathbb{N})_{< \alpha}}) \cong (X, \le_X)$）が成り立つとすると、@exm-06-03-well-ordering-examples-and-pitfalls の (2) で確認したとおり $H(\mathbb{N})_{< \alpha}$ は可算集合であるから $X \approx H(\mathbb{N})_{< \alpha}$ も可算集合となり、$X$ の非可算性に矛盾する。
  * したがってケース (i)（$H(\mathbb{N}) \cong X$）またはケース (ii)（ある $x \in X$ で $H(\mathbb{N}) \cong X_{< x}$）が成り立つ。いずれの場合も単射 $H(\mathbb{N}) \to X$ が存在するから **$\lvert H(\mathbb{N}) \rvert \le \lvert X \rvert$** を得る。
  特に $X = \mathbb{R}$ は非可算集合（@thm-05-02-reals-uncountable）ゆえ $\lvert H(\mathbb{N}) \rvert \le \mathfrak{c}$ であり、また $H(\mathbb{N})$ は非可算集合かつ $\mathrm{CC}$（または $\mathrm{AC}_\omega$ と @thm-06-01-infinite-iff-dedekind-infinite）より $\aleph_0 < \lvert H(\mathbb{N}) \rvert$ である。
* **(2)** (1) より単射 $j: H(\mathbb{N}) \to \mathbb{R}$ が存在する。各 $\alpha \in H(\mathbb{N})$ に対し部分集合
  $$A_\alpha = j\bigl(H(\mathbb{N})_{< \alpha}\bigr) \subseteq \mathbb{R}$$
  を定め、集合族 $\mathcal{K} = \{A_\alpha \mid \alpha \in H(\mathbb{N})\}$ を考える。
  * **$\mathcal{K} \subseteq \mathcal{F}_5$:** 任意の $\alpha \in H(\mathbb{N})$ に対し $H(\mathbb{N})_{< \alpha}$ は可算集合であるから、その全射像（とくに単射像）$A_\alpha = j(H(\mathbb{N})_{< \alpha})$ も可算集合（@thm-05-01-countable-characterizations の (3)-(ii)）であり、$A_\alpha \in \mathcal{F}_5$ である。
  * **$\mathcal{K}$ は $(\mathcal{F}_5, \subseteq)$ の鎖である:** 任意の $\alpha, \beta \in H(\mathbb{N})$ に対し、$\alpha \le_H \beta$ ならば $H(\mathbb{N})_{< \alpha} \subseteq H(\mathbb{N})_{< \beta}$ ゆえ像の単調性（@prp-03-02-basic-properties の (3)）より $A_\alpha \subseteq A_\beta$、$\beta \le_H \alpha$ ならば同様に $A_\beta \subseteq A_\alpha$ である。
  * **$\mathcal{K}$ は $\mathcal{F}_5$ 内に上界をもたない:** まず $\bigcup \mathcal{K} = j(H(\mathbb{N}))$ を確認する。任意の $\alpha \in H(\mathbb{N})$ に対し、$H(\mathbb{N})$ には最大元が存在しない（もし最大元 $\mu \in H(\mathbb{N})$ があれば $H(\mathbb{N}) = H(\mathbb{N})_{< \mu} \cup \{\mu\}$ は可算集合と1点集合の和ゆえ可算集合となり $H(\mathbb{N})$ の非可算性に矛盾する）。よって任意の $\alpha \in H(\mathbb{N})$ に対し $\alpha <_H \beta$ なる $\beta \in H(\mathbb{N})$ が存在し $\alpha \in H(\mathbb{N})_{< \beta}$、すなわち $j(\alpha) \in A_\beta \subseteq \bigcup \mathcal{K}$ である。逆の包含 $\bigcup \mathcal{K} \subseteq j(H(\mathbb{N}))$ は明らかゆえ $\bigcup \mathcal{K} = j(H(\mathbb{N}))$ を得る。
  もしある $B \in \mathcal{F}_5$ が $\mathcal{K}$ の上界であると仮定すると、$j(H(\mathbb{N})) = \bigcup \mathcal{K} \subseteq B$ となる。$B \in \mathcal{F}_5$ は可算集合であるからその部分集合 $j(H(\mathbb{N}))$ も可算集合であり、$j$ は単射ゆえ $H(\mathbb{N}) \approx j(H(\mathbb{N}))$ も可算集合となって矛盾する。したがって $\mathcal{K}$ は $\mathcal{F}_5$ 内に上界をもたず、$(\mathcal{F}_5, \subseteq)$ は帰納的順序集合ではない。

**問4**

* @cor-06-03-cardinal-total-order より $(\mathcal{U} / {\approx},\; \le)$ は全順序集合である。任意の空でない部分集合 $\mathcal{C} \subseteq \mathcal{U} / {\approx}$ をとり、1元 $[A_0]_\approx \in \mathcal{C}$ を固定する。
* もし $\mathcal{C}$ のすべての元 $[A]_\approx \in \mathcal{C}$ が $[A_0]_\approx \le [A]_\approx$ を満たすならば、$[A_0]_\approx = \min \mathcal{C}$ である。
* そうでない場合、ある $[A]_\approx \in \mathcal{C}$ が存在して $[A]_\approx < [A_0]_\approx$（すなわち $\lvert A \rvert < \lvert A_0 \rvert$）となる。整列可能定理（$\mathrm{WO}$）により $A_0$ 上に整列順序 $\le_0$ を1つ固定する。ここで部分集合
  $$T = \bigl\{a \in A_0 \;\big|\; \exists [A]_\approx \in \mathcal{C},\; A \approx (A_0)_{< a}\bigr\} \subseteq A_0$$
  を考える。まず $T \neq \emptyset$ を確認する：$[A]_\approx < [A_0]_\approx$ なる $[A]_\approx \in \mathcal{C}$ について、単射 $f: A \to A_0$ が存在するから、像 $B = \operatorname{Im}(f) \subseteq A_0$ は $B \approx A$ かつ誘導順序 $\le_0\vert_B$ に関して整列集合（@prp-04-04-well-ordered-basic の (2)）である。整列集合の比較定理（@thm-06-03-well-ordered-comparison）を $(B, \le_0\vert_B)$ と $(A_0, \le_0)$ に適用すると、もし $B \cong A_0$ または $B_{< b} \cong A_0$ ならば $\lvert A_0 \rvert \le \lvert B \rvert = \lvert A \rvert$ となって $\lvert A \rvert < \lvert A_0 \rvert$（@cor-05-03-bernstein-consequences の (2)）に矛盾する。よって必ずある $a \in A_0$ が存在して $B \cong (A_0)_{< a}$、したがって $A \approx B \approx (A_0)_{< a}$ となり $a \in T$ を得る。
* $(A_0, \le_0)$ は整列集合であるから、空でない部分集合 $T \subseteq A_0$ は最小元 $a^* = \min T \in T$ をもつ。$a^* \in T$ より、ある $[A^*]_\approx \in \mathcal{C}$ が存在して $A^* \approx (A_0)_{< a^*}$ が成り立つ。
* この $[A^*]_\approx$ が $\mathcal{C}$ の最小元であることを背理法で示す：ある $[A]_\approx \in \mathcal{C}$ が $[A]_\approx < [A^*]_\approx$ を満たすと仮定する。いま $(A_0)_{< a^*} \subseteq A_0$ ゆえ $[A^*]_\approx \le [A_0]_\approx$ であり、推移律（@cor-05-03-bernstein-consequences の (2)）より $[A]_\approx < [A_0]_\approx$ である。したがって直前の議論により、ある $a \in T$ が存在して $A \approx (A_0)_{< a}$ となる。ところが $a^* = \min T$ より $a^* \le_0 a$ であるから $(A_0)_{< a^*} \subseteq (A_0)_{< a}$、したがって $\lvert A^* \rvert = \lvert (A_0)_{< a^*} \rvert \le \lvert (A_0)_{< a} \rvert = \lvert A \rvert$ となり、$[A]_\approx < [A^*]_\approx$（@cor-05-03-bernstein-consequences の (2)）に矛盾する。よって全順序性よりすべての $[A]_\approx \in \mathcal{C}$ で $[A^*]_\approx \le [A]_\approx$、すなわち $[A^*]_\approx = \min \mathcal{C}$ である。

**問5**

* **(1)** 半順序性：反射律・推移律は明らか。反対称律は $A_1 = A_2$ かつ $\forall (x, y) \in A_1 \times A_1,\; f_2(x, y) = f_1(x, y)$ より写像の相等条件（@prp-03-01-map-equality）から $f_1 = f_2$ を得る。
  * **非空性:** $\mathrm{AC}$ より $\mathrm{AC}_\omega$ が成り立つ（@prp-06-01-ac-omega-equivalences）から、@thm-06-01-infinite-iff-dedekind-infinite により無限集合 $X$ は可算無限部分集合 $C \subseteq X$（$C \approx \mathbb{N}$）を含む。5.1 節の @prp-05-01-Z-and-NxN-countable の (2) より $\mathbb{N} \times \mathbb{N} \approx \mathbb{N}$ であるから、対等の直積整合性（@prp-05-01-equinumerosity-properties の (3)-(ii)）より $C \times C \approx \mathbb{N} \times \mathbb{N} \approx \mathbb{N} \approx C$ であり、全単射 $f_0: C \times C \to C$ が存在する。よって $(C, f_0) \in \mathcal{F}$ ゆえ $\mathcal{F} \neq \emptyset$。
  * **空でない鎖の上界:** $\mathcal{K} \subseteq \mathcal{F}$ を任意の空でない鎖とし、$U = \bigcup \bigl\{A \in \mathcal{P}(X) \;\big|\; \exists (A', f) \in \mathcal{K},\; A = A'\bigr\} \subseteq X$、およびグラフ $G = \bigcup \bigl\{S \in \mathcal{P}((X \times X) \times X) \;\big|\; \exists (A, f) \in \mathcal{K},\; S = G_f\bigr\} \subseteq (U \times U) \times U$ を考える。なお、順序 $\preceq$ の定義より $(A_1, f_1) \preceq (A_2, f_2)$ ならば $A_1 \subseteq A_2$ かつ $\forall (x, y) \in A_1 \times A_1,\; f_2(x, y) = f_1(x, y)$ であるため、グラフの包含 $G_{f_1} \subseteq G_{f_2}$ が成り立つ。
    * **全域性:** 任意の $(x, y) \in U \times U$ に対し、ある $(A_1, f_1), (A_2, f_2) \in \mathcal{K}$ で $x \in A_1,\; y \in A_2$ である。$\mathcal{K}$ の鎖性より大きい方を $(A^*, f^*) \in \mathcal{K}$ とおけば $x, y \in A^*$ であり、$((x, y), f^*(x, y)) \in G_{f^*} \subseteq G$ を得る。
    * **一価性:** $((x, y), z_1) \in G$ かつ $((x, y), z_2) \in G$ とすると、ある $(A_1, f_1), (A_2, f_2) \in \mathcal{K}$ で $((x, y), z_1) \in G_{f_1}$ かつ $((x, y), z_2) \in G_{f_2}$ である。$\mathcal{K}$ の鎖性と上のグラフ包含 $G_{f_i} \subseteq G_{f^*}$ より、大きい方 $(A^*, f^*) \in \mathcal{K}$ において $((x, y), z_1), ((x, y), z_2) \in G_{f^*}$ となるため、$f^*$ の一価性から $z_1 = f^*(x, y) = z_2$ を得る。よって $h = (U \times U, U, G): U \times U \to U$ は写像を定める。
    * **単射性:** $h(x_1, y_1) = h(x_2, y_2) = z$ とすると、ある $(A_1, f_1), (A_2, f_2) \in \mathcal{K}$ で $((x_1, y_1), z) \in G_{f_1}$ かつ $((x_2, y_2), z) \in G_{f_2}$ である。同様に鎖性とグラフ包含より大きい方 $(A^*, f^*) \in \mathcal{K}$ において $f^*(x_1, y_1) = z = f^*(x_2, y_2)$ となるため、$f^*$ の単射性から $(x_1, y_1) = (x_2, y_2)$ を得る。
    * **全射性:** 任意の $z \in U$ に対し、$U$ の定義よりある $(A, f) \in \mathcal{K}$ が存在して $z \in A$ である。$f: A \times A \to A$ は全射であるから、ある $(x, y) \in A \times A \subseteq U \times U$ が存在して $f(x, y) = z$、すなわち $((x, y), z) \in G_f \subseteq G$（よって $h(x, y) = z$）を満たす。
    以上より $h: U \times U \to U$ は全単射であり、任意の $(A, f) \in \mathcal{K}$ に対し $A \subseteq U$ かつ $G_f \subseteq G$ より $\forall (x, y) \in A \times A,\; h(x, y) = f(x, y)$ すなわち $(A, f) \preceq (U, h)$ が成り立つ。また $\mathcal{K} \neq \emptyset$ よりある無限集合 $A_0 \subseteq U$ を含むから $U$ も無限集合（@thm-05-01-finite-set-properties の (2) の対偶）である。よって $(U, h) \in \mathcal{F}$ が $\mathcal{K}$ の上界となり、$(\mathcal{F}, \preceq)$ は帰納的順序集合である。
* **(2)** 極大元 $(M, f) \in \mathcal{F}$ をとる。$M$ は無限集合かつ $M \times M \approx M$ である。まず 5.3 節 @prp-05-03-comparison-basic-properties の (4)-(ii) より $\lvert \{1\} \rvert \le \lvert I_2 \rvert \le \lvert I_3 \rvert < \lvert M \rvert$ であるから、直積の単調性（@prp-05-03-cardinal-monotonicity-and-laws の (1)-(ii)）より
  $$\lvert M \rvert = \lvert \{1\} \times M \rvert \le \lvert I_2 \times M \rvert \le \lvert I_3 \times M \rvert \le \lvert M \times M \rvert = \lvert M \rvert$$
  が成り立ち、挟み撃ちの原理（@cor-05-03-bernstein-consequences の (1)）より **$M \approx I_2 \times M \approx I_3 \times M$** を得る。
  ここで背理法のため $\lvert X \setminus M \rvert \not\le \lvert M \rvert$ と仮定すると、濃度の比較可能性（@thm-06-03-cardinal-comparability）より $\lvert M \rvert < \lvert X \setminus M \rvert$、とくに単射 $k: M \to X \setminus M$ が存在する。$B = \operatorname{Im}(k) \subseteq X \setminus M$ とおくと、$B \approx M$（とくに $B \neq \emptyset$）かつ $M \cap B = \emptyset$ である。直積集合 $(M \cup B) \times (M \cup B)$ は、互いに素な4つの集合の和
  $$(M \cup B) \times (M \cup B) = (M \times M) \cup D, \qquad D = (M \times B) \cup (B \times M) \cup (B \times B)$$
  に分解される（$(M \times M) \cap D = \emptyset$）。$D$ をなす3つの集合はいずれも $M \times M \approx M$ と対等かつ対ごとに互いに素であるから、互いに素な和集合と対等の整合性（@prp-05-01-equinumerosity-properties の (3)-(i)）を2回適用すると
  $$D \approx (\{1\} \times M) \cup (\{2\} \times M) \cup (\{3\} \times M) = I_3 \times M \approx M \approx B$$
  を得る。よって全単射 $g: D \to B$ が存在する。包含写像 $\iota_M: M \to M \cup B,\; \iota_B: B \to M \cup B$ と合成した $\iota_M \circ f: M \times M \to M \cup B$ および $\iota_B \circ g: D \to M \cup B$ を貼り合わせた写像 $f': (M \cup B) \times (M \cup B) \to M \cup B$（@prp-03-01-gluing-maps）は全単射であり、$M \cup B$ は無限集合ゆえ $(M \cup B, f') \in \mathcal{F}$、しかも $(M, f) \preceq (M \cup B, f')$ かつ $M \subsetneq M \cup B$ となって $(M, f)$ の極大性に矛盾する。したがって背理法により **$\lvert X \setminus M \rvert \le \lvert M \rvert$** を得る。
* **(3)** $X = M \cup (X \setminus M)$（互いに素な和）であり、$\lvert X \setminus M \rvert \le \lvert M \rvert$ より単射 $r: X \setminus M \to M$ が存在するから、$M \subseteq X$ および単射 $X \to I_2 \times M$（$x \in M \mapsto (1, x),\; x \in X \setminus M \mapsto (2, r(x))$）により
  $$\lvert M \rvert \le \lvert X \rvert \le \lvert I_2 \times M \rvert = \lvert M \rvert$$
  を得る。シュレーダー＝ベルンシュタインの定理（@thm-05-03-schroder-bernstein）より $X \approx M$ であり、したがって $X \times X \approx M \times M \approx M \approx X$ である。

**問6**

* **(1)** 整列集合 $(X, \le)$ に無限降鎖 $(x_n)_{n \in \mathbb{N}} \in X^{\mathbb{N}}$（$\forall n \in \mathbb{N},\; x_{n+1} < x_n$）が存在すると仮定して矛盾を導く。値域 $A = \{x_n \mid n \in \mathbb{N}\} \subseteq X$ は $x_1 \in A$ ゆえ空でない。整列性より $A$ は最小元 $m = \min A \in A$ をもつ。ある $k \in \mathbb{N}$ が存在して $m = x_k$ と書けるが、無限降鎖の定義より $x_{k+1} \in A$ かつ $x_{k+1} < x_k = m$ となり、$m = \min A$ に矛盾する。よって無限降鎖は存在しない。
* **(2)** 対偶（@thm-01-02-contrapositive）で示す：全順序集合 $(X, \le)$ が整列集合でないと仮定し、従属選択公理 $\mathrm{DC}$ を用いて無限降鎖が存在することを証明する。
  $(X, \le)$ は整列集合でないから、最小元をもたない空でない部分集合 $A \subseteq X$（$A \neq \emptyset$）が存在する。$A$ 上の二項関係 $R \subseteq A \times A$ を
  $$R = \bigl\{(x, y) \in A \times A \;\big|\; y < x\bigr\}$$
  と定める。任意の $x \in A$ に対し、$x$ は $A$ の最小元ではないから、ある $y \in A$ が存在して $x \not\le y$ となる。$(X, \le)$ は全順序集合であるから $x \not\le y \Leftrightarrow y < x$、すなわち $(x, y) \in R$ を得る。よって $R$ は全域性 $\forall x \in A,\; \exists y \in A,\; x \mathrel{R} y$ を満たす。
  したがって従属選択公理 $\mathrm{DC}$ を $(A, R)$ に適用すると、すべての $n \in \mathbb{N}$ に対して $x_n \mathrel{R} x_{n+1}$ すなわち **$x_{n+1} < x_n$** を満たす列 $(x_n)_{n \in \mathbb{N}} \in A^{\mathbb{N}}$ が存在する。包含写像 $A \hookrightarrow X$ と合成すれば、これは $(X, \le)$ における無限降鎖である。
:::
