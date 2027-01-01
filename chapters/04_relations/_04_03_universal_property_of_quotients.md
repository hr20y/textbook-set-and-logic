## 商集合の普遍性と写像の分解

### 導入

前節 4.2 節では、集合 $X$ 上の[同値関係](@def-04-02-equivalence-relation) $R \in \operatorname{Eq}(X)$ に対して[同値類](@def-04-02-equivalence-class) $[x]_R$ と[商集合](@def-04-02-quotient-set) $X / R$ を定義し、$X / R$ が集合 $X$ の[分割](@def-04-02-partition)をなすこと、および任意の[写像](@def-03-01-map) $f: X \to Y$ の定める[核同値関係](@prp-04-02-equivalence-basic-constructions) $R_f$ が空でない[ファイバー](@def-03-02-image-and-preimage)の族による $X$ の[分割](@def-04-02-partition)を与えること（[商集合による分割と核同値関係のファイバー表示](@cor-04-02-quotient-is-partition)）を確立した。

[商集合](@def-04-02-quotient-set) $X / R$ は、単に「同値な元を1つの塊にまとめて新しい集合をつくる」という静的な構成にとどまらず、**他の集合 $Y$ との間の[写像](@def-03-01-map)を扱う強力な枠組み**を提供する。本節では、[商集合](@def-04-02-quotient-set)と[写像](@def-03-01-map)の結びつきを次の3つの柱に沿って厳密に展開する。

1. **標準射影:** 元の集合 $X$ の各元をその[同値類](@def-04-02-equivalence-class)へ送る自然な[写像](@def-03-01-map) $\pi_R: X \to X / R$ を定義し、[全射性](@def-03-03-injective-surjective-bijective)・[核同値関係](@prp-04-02-equivalence-basic-constructions)と[ファイバー](@def-03-02-image-and-preimage)・[単射](@def-03-03-injective-surjective-bijective)条件・[右逆写像](@def-03-03-inverses)と[完全代表系](@def-04-02-quotient-set)の対応を確立する。
2. **well-defined 性と[商集合](@def-04-02-quotient-set)の普遍性（[写像](@def-03-01-map)の誘導定理）:** 4.2 節で注意したとおり、[同値類](@def-04-02-equivalence-class) $[x]_R$ の[代表元](@def-04-02-equivalence-class) $x$ は一般には一意に定まらない。そのため「$\bar{f}([x]_R) = f(x)$」という規則が本当に[写像](@def-03-01-map) $\bar{f}: X / R \to Y$ を定めるか（**well-defined であるか**）を判定する厳密な[必要十分条件](@def-01-02-necessary-sufficient)が必要になる。3.1 節で予告した well-defined 性の問題をここで本格的に回収し、[商集合](@def-04-02-quotient-set)からの[写像](@def-03-01-map)を一意に決定する**[商集合](@def-04-02-quotient-set)の普遍性**と、その重要な応用（写像空間の対応・[商集合](@def-04-02-quotient-set)間の誘導写像・[細分](@prp-04-02-refinement)による[全射](@def-03-03-injective-surjective-bijective)・普遍性による[商集合](@def-04-02-quotient-set)の一意性）を証明する。
3. **[写像](@def-03-01-map)の標準分解:** 任意の[写像](@def-03-01-map) $f: X \to Y$ は、[核同値関係](@prp-04-02-equivalence-basic-constructions) $R_f$ による[商集合](@def-04-02-quotient-set) $X / R_f$ と[値域](@def-03-01-map) $\operatorname{Im}(f)$ を経由することで、つねに「**[全射](@def-03-03-injective-surjective-bijective) $\to$ [全単射](@def-03-03-injective-surjective-bijective) $\to$ [単射](@def-03-03-injective-surjective-bijective)**」という3つの基本[写像](@def-03-01-map)の[合成](@def-03-03-composition) $f = \iota \circ \tilde{f} \circ \pi_{R_f}$ に分解でき、しかもこの分解は[全単射](@def-03-03-injective-surjective-bijective)を除いて本質的に一意であることを証明する。

本節の「[商集合](@def-04-02-quotient-set)の普遍性」は、3.4 節で学んだ「[一般の直積集合の普遍性](@thm-03-04-universal-property)」と対をなす現代数学の根幹であり、代数学の準同型定理や位相空間論の商位相など、大学数学のあらゆる分野で繰り返し現れる基本構造である。

---

### 標準射影

まず、集合 $X$ から[商集合](@def-04-02-quotient-set) $X / R$ への最も自然な[写像](@def-03-01-map)——各元をそれが属する[同値類](@def-04-02-equivalence-class)へ対応させる[写像](@def-03-01-map)——を厳密に定義しよう。

::: {#def-04-03-canonical-projection}
## 標準射影
集合 $X$ とその上の[同値関係](@def-04-02-equivalence-relation) $R \in \operatorname{Eq}(X)$ に対し、[直積集合](@def-02-03-cartesian-product) $X \times (X / R)$ の[部分集合](@def-02-01-subset)
$$G_{\pi_R} = \bigl\{(x, C) \in X \times (X / R) \;\big|\; C = [x]_R\bigr\}$$
を[グラフ](@def-03-01-correspondence)にもつ[写像](@def-03-01-map) $\pi_R = \bigl(X,\; X / R,\; G_{\pi_R}\bigr)$、すなわち
$$\pi_R: X \to X / R, \qquad \pi_R(x) = [x]_R$$ {#eq-04-03-canonical-projection}
を、[同値関係](@def-04-02-equivalence-relation) $R$ に関する**標準射影**（canonical projection、あるいは**自然な射影** natural projection・**商写像** quotient map）という。

[同値関係](@def-04-02-equivalence-relation)を中置記号 $\sim$ で表すときは $\pi_\sim: X \to X / {\sim}$ と書き、文脈から[同値関係](@def-04-02-equivalence-relation)が明らかなときは添字を省略して単に $\pi$ と書く（3.1 節・3.4 節における[直積集合の射影](@def-03-01-basic-maps) $\pi_1, \pi_2$ や[一般の直積集合の射影](@def-03-04-projection) $\pi_\mu$ と同じ記号 $\pi$ を用いるため、混同のおそれがある場面では添字 $R$ や $\sim$ を明示して区別する）。
:::

$\pi_R$ が[写像の定義](@def-03-01-map)における[写像条件](@eq-03-01-map-condition)を満たすことは直ちに確かめられる。すなわち、任意の $x \in X$ に対し、[同値類](@def-04-02-equivalence-class) $[x]_R = \{y \in X \mid x \mathrel{R} y\}$ は $x$ と $R$ から集合として一意に定まり、[商集合の定義](@eq-04-02-quotient-set)より $[x]_R \in X / R$ であるから、$(x, C) \in G_{\pi_R}$ を満たす $C \in X / R$ は $C = [x]_R$ のただ一つである（$X = \emptyset$ のときは $X / \emptyset = \emptyset$ かつ $G_{\pi_\emptyset} = \emptyset$ であり、[空写像](@prp-03-01-boundary-maps) $\pi_\emptyset = \mathrm{id}_\emptyset: \emptyset \to \emptyset$ となる）。

[標準射影](@def-04-03-canonical-projection) $\pi_R$ の基本性質を、次の命題にまとめて証明しよう。特に (4) では、3.4 節の[選択関数](@def-03-04-choice-function)・[右逆写像](@def-03-03-inverses)（[選択関数と切断の対応](@prp-03-04-choice-function-and-sections)）と 4.2 節の[完全代表系](@def-04-02-quotient-set)が[標準射影](@def-04-03-canonical-projection)を介して完全に結びつくことがわかる。

::: {#prp-04-03-canonical-projection-properties}
## 標準射影の基本性質
集合 $X$ とその上の[同値関係](@def-04-02-equivalence-relation) $R \in \operatorname{Eq}(X)$、および[標準射影](@def-04-03-canonical-projection) $\pi_R: X \to X / R$ に対し、以下が成り立つ。

1. **全射性:** $\pi_R: X \to X / R$ はつねに**[全射](@def-03-03-injective-surjective-bijective)**である。
2. **[核同値関係](@prp-04-02-equivalence-basic-constructions)と[ファイバー](@def-03-02-image-and-preimage):** $\pi_R$ の[核同値関係](@eq-04-02-kernel-relation) $R_{\pi_R}$ は元の[同値関係](@def-04-02-equivalence-relation) $R$ に一致する：
   $$R_{\pi_R} = R$$
   また、任意の $x \in X$ に対し $\pi_R^{-1}\bigl(\{[x]_R\}\bigr) = [x]_R$ であり、任意の $C \in X / R$ に対し $\pi_R^{-1}(\{C\}) = C$ である。
3. **[単射](@def-03-03-injective-surjective-bijective)・[全単射](@def-03-03-injective-surjective-bijective)になる条件:** 次の3条件は互いに同値である。
   $$\pi_R \text{ は単射である} \;\Longleftrightarrow\; \pi_R \text{ は全単射である} \;\Longleftrightarrow\; R = \Delta_X$$
4. **[右逆写像](@def-03-03-inverses)・[選択関数](@def-03-04-choice-function)・[完全代表系](@def-04-02-quotient-set)の対応:**
   * [写像](@def-03-01-map) $s: X / R \to X$ が $\pi_R$ の[右逆写像](@def-03-03-inverses)（$\pi_R \circ s = \mathrm{id}_{X / R}$）であるための[必要十分条件](@def-01-02-necessary-sufficient)は、$s$ が[集合族](@def-02-04-set-family) $X / R$ の[選択関数](@def-03-04-choice-function)（$\forall C \in X / R,\; s(C) \in C$）であることである。
   * $s: X / R \to X$ が $\pi_R$ の[右逆写像](@def-03-03-inverses)ならば、[値域](@def-03-01-map) $\operatorname{Im}(s) \subseteq X$ は $R$ の[完全代表系](@def-04-02-quotient-set)である。逆に、$R$ の任意の[完全代表系](@def-04-02-quotient-set) $S \subseteq X$ に対し、$\operatorname{Im}(s) = S$ を満たす $\pi_R$ の[右逆写像](@def-03-03-inverses) $s: X / R \to X$ が**ただ一つ**存在する。
:::

::: {.proof}
**(1)** 任意の $C \in X / R$ をとる。[商集合の定義](@eq-04-02-quotient-set)より、ある $x \in X$ が存在して $C = [x]_R = \pi_R(x)$ を満たす。よって[全射の定義](@def-03-03-injective-surjective-bijective)より $\pi_R$ は[全射](@def-03-03-injective-surjective-bijective)である（$X = \emptyset$ のときは $X / R = \emptyset$ 上の全称命題として[空虚な真](@prp-02-01-vacuous-quantifiers)となる）。

**(2)** まず $R_{\pi_R} = R$ を示す。$R_{\pi_R}$ と $R$ はともに $X \times X$ の[部分集合](@def-02-01-subset)である。任意の $(x, y) \in X \times X$ に対し、[核同値関係の定義](@eq-04-02-kernel-relation)、[標準射影](@def-04-03-canonical-projection)の定義（@eq-04-03-canonical-projection）、および[同値類の基本性質](@thm-04-02-equivalence-class-properties) (2) より、
$$(x, y) \in R_{\pi_R} \;\Longleftrightarrow\; \pi_R(x) = \pi_R(y) \;\Longleftrightarrow\; [x]_R = [y]_R \;\Longleftrightarrow\; x \mathrel{R} y \;\Longleftrightarrow\; (x, y) \in R$$
が成り立つ。よって[外延性の原理](@def-02-01-set-equality)より $R_{\pi_R} = R$ を得る。

次に、任意の $x \in X$ に対し、[核同値関係のファイバー表示](@eq-04-02-kernel-fiber)（[商集合による分割と核同値関係のファイバー表示](@cor-04-02-quotient-is-partition) (2)）を $\pi_R$ に適用し $R_{\pi_R} = R$ を用いると、
$$\pi_R^{-1}\bigl(\{[x]_R\}\bigr) = \pi_R^{-1}\bigl(\{\pi_R(x)\}\bigr) = [x]_{R_{\pi_R}} = [x]_R$$
を得る。さらに任意の $C \in X / R$ に対しては、ある $x \in X$ で $C = [x]_R$ と書けるから、$\pi_R^{-1}(\{C\}) = \pi_R^{-1}(\{[x]_R\}) = [x]_R = C$ である。

**(3)** (1) より $\pi_R$ はつねに[全射](@def-03-03-injective-surjective-bijective)であるから、「$\pi_R$ が[単射](@def-03-03-injective-surjective-bijective)」と「$\pi_R$ が[全単射](@def-03-03-injective-surjective-bijective)」は同値である。次に「$\pi_R$ が[単射](@def-03-03-injective-surjective-bijective) $\Leftrightarrow R = \Delta_X$」を示す。

* **（$\Rightarrow$）:** $\pi_R$ が[単射](@def-03-03-injective-surjective-bijective)であると仮定する。$R \in \operatorname{Eq}(X)$ ゆえ[同値関係の基本構成](@prp-04-02-equivalence-basic-constructions) (1) より[対角集合](@def-04-01-special-relations) $\Delta_X$ について $\Delta_X \subseteq R$ はつねに成り立つ。逆に任意の $(x, y) \in R$ をとると、(2) より $(x, y) \in R_{\pi_R}$ すなわち $\pi_R(x) = \pi_R(y)$ であるから、$\pi_R$ の単射性により $x = y$、よって $(x, y) \in \Delta_X$ を得る。したがって $R \subseteq \Delta_X$ であり、[包含関係の反対称律](@prp-02-01-inclusion-properties)より $R = \Delta_X$ である。
* **（$\Leftarrow$）:** $R = \Delta_X$ と仮定する。任意の $x, y \in X$ が $\pi_R(x) = \pi_R(y)$ を満たすとすると、(2) より $(x, y) \in R_{\pi_R} = R = \Delta_X$ であるから $x = y$ を得る。よって $\pi_R$ は[単射](@def-03-03-injective-surjective-bijective)である。

**(4)** まず前半を示す。[商集合が分割であること](@cor-04-02-quotient-is-partition)と[分割の定義](@def-04-02-partition)により、$\emptyset \notin X / R$ かつ $\bigcup (X / R) = X$ である。したがって、$X / R$ の[選択関数](@def-03-04-choice-function)とは[写像](@def-03-01-map) $s: X / R \to X$ であって $\forall C \in X / R,\; s(C) \in C$ を満たすものである。ここで任意の[写像](@def-03-01-map) $s: X / R \to X$ に対し、(2) の $\pi_R^{-1}(\{C\}) = C$ を[右逆写像とファイバー直積の対応](@eq-03-04-right-inverses-as-product)（[選択関数と切断の対応](@prp-03-04-choice-function-and-sections) (3)）に適用すれば（あるいは各 $C \in X / R$ について $\pi_R(s(C)) = C \Leftrightarrow s(C) \in \pi_R^{-1}(\{C\}) = C$ を直接確認すれば）、
$$\pi_R \circ s = \mathrm{id}_{X / R} \;\Longleftrightarrow\; \forall C \in X / R,\; \pi_R\bigl(s(C)\bigr) = C \;\Longleftrightarrow\; \forall C \in X / R,\; s(C) \in C$$
が成り立つ。よって $s$ が $\pi_R$ の[右逆写像](@def-03-03-inverses)であることと、$s$ が $X / R$ の[選択関数](@def-03-04-choice-function)であることは同値である。

次に後半を示す。

* **（[右逆写像](@def-03-03-inverses) $\Rightarrow$ [値域](@def-03-01-map)は[完全代表系](@def-04-02-quotient-set)）:** $s: X / R \to X$ が $\pi_R$ の[右逆写像](@def-03-03-inverses)であると仮定し、$S = \operatorname{Im}(s) \subseteq X$ とおく。[完全代表系の条件](@eq-04-02-complete-representatives)（$\forall C \in X / R,\; \exists! u \in S,\; u \in C$）を示すため、任意の $C \in X / R$ をとる。
  * **存在性:** 前半より $s(C) \in C$ であり、定義より $s(C) \in \operatorname{Im}(s) = S$ であるから、$u = s(C) \in S$ は $u \in C$ を満たす。
  * **一意性:** $u \in S$ が $u \in C$ を満たすと仮定する。$u \in \operatorname{Im}(s)$ より、ある $C' \in X / R$ が存在して $u = s(C')$ である。すると前半より $u = s(C') \in C'$ であるから $u \in C \cap C'$、すなわち $C \cap C' \neq \emptyset$ となる。$X / R$ は[分割](@def-04-02-partition)（[対ごとに互いに素](@def-02-04-pairwise-disjoint)、[分割の互いに素条件](@eq-04-02-part-disjoint)の[対偶](@thm-01-02-contrapositive)）であるから $C' = C$ を得、よって $u = s(C') = s(C)$ である。
  以上より $S = \operatorname{Im}(s)$ は $R$ の[完全代表系](@def-04-02-quotient-set)である。
* **（[完全代表系](@def-04-02-quotient-set) $\Rightarrow$ 対応する[右逆写像](@def-03-03-inverses)の一意存在）:** $S \subseteq X$ を $R$ の任意の[完全代表系](@def-04-02-quotient-set)とする。
  * **存在性:** $(X / R) \times X$ の[部分集合](@def-02-01-subset) $G_s = \{(C, u) \in (X / R) \times X \mid u \in S \land u \in C\}$ を考える。[完全代表系の定義](@eq-04-02-complete-representatives)により、任意の $C \in X / R$ に対して $u \in S \land u \in C$ を満たす $u \in S$（したがって $u \in X$）はただ一つ存在するから、$G_s$ は[写像条件](@eq-03-01-map-condition)を満たし、[写像](@def-03-01-map) $s = (X / R, X, G_s): X / R \to X$ を定める（$X = \emptyset$ のときは $S = \emptyset$、$s = \mathrm{id}_\emptyset$）。構成よりすべての $C \in X / R$ に対し $s(C) \in C$ であるから、前半より $s$ は $\pi_R$ の[右逆写像](@def-03-03-inverses)である。さらに $\operatorname{Im}(s) = S$ を双方向包含で示す。すべての $C \in X / R$ で $s(C) \in S$ であるから $\operatorname{Im}(s) \subseteq S$ である。逆に任意の $u \in S$ をとると $S \subseteq X$ より $C = [u]_R \in X / R$ とおけ、[同値類の基本性質](@thm-04-02-equivalence-class-properties) (1) より $u \in C$ かつ $u \in S$ である。一方 $s(C) \in C$ かつ $s(C) \in S$ でもあるから、[完全代表系の一意性](@eq-04-02-complete-representatives)により $u = s(C) \in \operatorname{Im}(s)$ を得る。よって $S \subseteq \operatorname{Im}(s)$ であり、$\operatorname{Im}(s) = S$ である。
  * **一意性:** [写像](@def-03-01-map) $s': X / R \to X$ もまた $\pi_R$ の[右逆写像](@def-03-03-inverses)かつ $\operatorname{Im}(s') = S$ を満たすと仮定する。任意の $C \in X / R$ に対し、前半より $s'(C) \in C$、仮定より $s'(C) \in \operatorname{Im}(s') = S$ であるから、$s'(C)$ と $s(C)$ はともに $u \in S \land u \in C$ を満たす。よって[完全代表系の一意性](@eq-04-02-complete-representatives)により $s'(C) = s(C)$ である。したがって[写像の相等判定](@prp-03-01-map-equality)より $s' = s$ を得る。
:::

::: {.callout-note}
## 標準射影の右逆写像と選択公理（第6章への接続）
[標準射影の基本性質](@prp-04-03-canonical-projection-properties) (4) が示すとおり、[標準射影](@def-04-03-canonical-projection) $\pi_R: X \to X / R$ の[右逆写像](@def-03-03-inverses)（切断）を与えることは、各[同値類](@def-04-02-equivalence-class)から[代表元](@def-04-02-equivalence-class)を1つずつ選び出す[選択関数](@def-03-04-choice-function)を与えること、そして[完全代表系](@def-04-02-quotient-set) $S \subseteq X$ を1つ指定することと**完全に同じ**である。たとえば法 $m$ の[標準射影](@def-04-03-canonical-projection) $\pi_m: \mathbb{Z} \to \mathbb{Z} / m\mathbb{Z},\; a \mapsto [a]_m$ に対しては、各剰余類 $[r]_m$（$r \in \{0, 1, \dots, m - 1\}$）にその最小非負[代表元](@def-04-02-equivalence-class) $r$ を対応させる[写像](@def-03-01-map) $s([r]_m) = r$ が[右逆写像](@def-03-03-inverses)となり、その[値域](@def-03-01-map)が[完全代表系](@def-04-02-quotient-set) $\{0, 1, \dots, m - 1\}$ である。一方、任意の集合 $X$ と任意の[同値関係](@def-04-02-equivalence-relation) $R \in \operatorname{Eq}(X)$ に対して[標準射影](@def-04-03-canonical-projection) $\pi_R$ がつねに[右逆写像](@def-03-03-inverses)をもつかどうかは、一般には**選択公理**を必要とする（第6章 6.1 節で詳述する）。なお、本節の以降の主定理（[商集合](@def-04-02-quotient-set)の普遍性・[写像](@def-03-01-map)の標準分解）は、選択公理や[完全代表系](@def-04-02-quotient-set)の存在を**一切使わずに**証明できる点にも注目されたい。
:::

---

### well-defined 性と商集合の普遍性

[商集合](@def-04-02-quotient-set) $X / R$ を[定義域](@def-03-01-map)とする[写像](@def-03-01-map) $\bar{f}: X / R \to Y$ を構成したい場面は、大学数学のいたるところに現れる。たとえば、剰余類集合 $\mathbb{Z} / 6\mathbb{Z}$ から $\mathbb{Z} / 2\mathbb{Z}$ への[写像](@def-03-01-map)を「$[a]_6 \mapsto [a]_2$」と定めたり、実数直線の[商集合](@def-04-02-quotient-set) $\mathbb{R} / \mathbb{Z}$ から単位円周 $S^1$ への[写像](@def-03-01-map)を「$[x] \mapsto (\cos 2\pi x, \sin 2\pi x)$」と定めたりする操作である。

ここで本質的な注意が必要になる。このような定義の仕方は、[商集合](@def-04-02-quotient-set) $X / R$ の元である[同値類](@def-04-02-equivalence-class) $C = [x]_R$ そのものではなく、その**[代表元](@def-04-02-equivalence-class) $x \in X$** を取り出して式 $f(x)$ を計算している。しかし 4.2 節で強調したとおり、同じ[同値類](@def-04-02-equivalence-class) $C \in X / R$ に対して $C = [x_1]_R = [x_2]_R$（すなわち $x_1 \mathrel{R} x_2$）となる異なる[代表元](@def-04-02-equivalence-class) $x_1 \neq x_2$ が一般には存在する。もし $f(x_1) \neq f(x_2)$ であれば、同じ入力 $C \in X / R$ に対して $f(x_1)$ と $f(x_2)$ という2つの異なる出力が割り当てられてしまい、[写像の一価性](@def-03-01-map)が破綻する——すなわち、**well-defined ではなく[写像](@def-03-01-map)を定めない**（3.1 節 @exm-03-01-maps-and-non-maps の (5) で予告した現象の正体である）。

逆に、「同じ[同値類](@def-04-02-equivalence-class)に属する任意の2元 $x_1 \mathrel{R} x_2$ に対して必ず $f(x_1) = f(x_2)$ が成り立つ」——すなわち $f$ が[同値関係](@def-04-02-equivalence-relation) $R$ と**整合的**である——ならば、[代表元](@def-04-02-equivalence-class)の選び方に依存せず、[商集合](@def-04-02-quotient-set)からの[写像](@def-03-01-map) $\bar{f}: X / R \to Y$ が矛盾なく**ただ一つ**誘導される。この事実を厳密に定式化したものが、本節の第1の主定理である**[商集合](@def-04-02-quotient-set)の普遍性（[写像](@def-03-01-map)の誘導定理）**である。

::: {#thm-04-03-universal-property-of-quotient}
## 商集合の普遍性（商集合からの写像の誘導定理）
集合 $X$、その上の[同値関係](@def-04-02-equivalence-relation) $R \in \operatorname{Eq}(X)$、[標準射影](@def-04-03-canonical-projection) $\pi_R: X \to X / R$、および任意の集合 $Y$ と[写像](@def-03-01-map) $f: X \to Y$ を考える。このとき、次の2つの条件は互いに同値である。

1. **整合条件（well-defined 条件）:** 任意の $x_1, x_2 \in X$ に対し、
   $$x_1 \mathrel{R} x_2 \;\Longrightarrow\; f(x_1) = f(x_2)$$ {#eq-04-03-compatibility}
   が成り立つ（[核同値関係](@prp-04-02-equivalence-basic-constructions) $R_f$ を用いれば $R \subseteq R_f$ と同値である。このとき、$f$ は[同値関係](@def-04-02-equivalence-relation) $R$ と**整合的** compatible であるという）。
2. [合成写像](@def-03-03-composition)の等式
   $$\bar{f} \circ \pi_R = f \qquad \bigl(\text{すなわち } \forall x \in X,\; \bar{f}\bigl([x]_R\bigr) = f(x)\bigr)$$ {#eq-04-03-induced-map}
   を満たす[写像](@def-03-01-map) $\bar{f}: X / R \to Y$ が存在する。

さらに、条件 (1) が成り立つとき、@eq-04-03-induced-map を満たす[写像](@def-03-01-map) $\bar{f}: X / R \to Y$ は**ただ一つ**存在し（この $\bar{f}$ を $f$ から[商集合](@def-04-02-quotient-set) $X / R$ 上に**誘導される[写像](@def-03-01-map)**という）、以下の性質を満たす。

* **(a) [値域](@def-03-01-map)と全射性:** $\operatorname{Im}(\bar{f}) = \operatorname{Im}(f)$ である。したがって、
  $$\bar{f} \text{ が全射である} \;\Longleftrightarrow\; f \text{ が全射である}$$
* **(b) 単射性の特徴づけ:**
  $$\bar{f} \text{ が単射である} \;\Longleftrightarrow\; \forall x_1, x_2 \in X,\; \bigl(f(x_1) = f(x_2) \Rightarrow x_1 \mathrel{R} x_2\bigr) \;\Longleftrightarrow\; R = R_f$$
* **(c) 全単射性の特徴づけ:**
  $$\bar{f} \text{ が全単射である} \;\Longleftrightarrow\; f \text{ が全射かつ } R = R_f$$
:::

::: {.proof}
まず条件 (1) における $R \subseteq R_f$ との同値性を確認しておく。任意の $(x_1, x_2) \in X \times X$ に対し $(x_1, x_2) \in R_f \Leftrightarrow f(x_1) = f(x_2)$（[核同値関係の定義](@eq-04-02-kernel-relation)）であるから、[部分集合の定義](@def-02-01-subset)より $R \subseteq R_f$ は @eq-04-03-compatibility と完全に同値である。

**【(2) $\Rightarrow$ (1)】** $\bar{f} \circ \pi_R = f$ を満たす[写像](@def-03-01-map) $\bar{f}: X / R \to Y$ が存在すると仮定する。任意の $x_1, x_2 \in X$ に対し $x_1 \mathrel{R} x_2$ と仮定すると、[同値類の基本性質](@thm-04-02-equivalence-class-properties) (2) より $[x_1]_R = [x_2]_R$、すなわち $\pi_R(x_1) = \pi_R(x_2)$ である。[写像](@def-03-01-map) $\bar{f}$ の一価性と @eq-04-03-induced-map を用いれば、
$$f(x_1) = (\bar{f} \circ \pi_R)(x_1) = \bar{f}\bigl(\pi_R(x_1)\bigr) = \bar{f}\bigl(\pi_R(x_2)\bigr) = (\bar{f} \circ \pi_R)(x_2) = f(x_2)$$
を得る。よって @eq-04-03-compatibility が成り立つ（$X = \emptyset$ のときは[空虚な真](@prp-02-01-vacuous-quantifiers)として成り立つ）。

**【(1) $\Rightarrow$ (2)（存在と一意性）】** 条件 (1)（@eq-04-03-compatibility）が成り立つと仮定する。

* **存在性:** [直積集合](@def-02-03-cartesian-product) $(X / R) \times Y$ の[部分集合](@def-02-01-subset)
  $$G = \bigl\{(C, y) \in (X / R) \times Y \;\big|\; \exists x \in X,\; (C = [x]_R \land y = f(x))\bigr\}$$
  を考え、[対応](@def-03-01-correspondence) $\bar{f} = (X / R, Y, G)$ が[写像条件](@eq-03-01-map-condition)を満たすことを2段階で示す（$X = \emptyset$ のときは $X / R = \emptyset$ かつ $G = \emptyset$ ゆえ、$\bar{f}$ は[空写像](@prp-03-01-boundary-maps) $(\emptyset, Y, \emptyset): \emptyset \to Y$ となり条件は[空虚な真](@prp-02-01-vacuous-quantifiers)として成り立つ）。
  * **全域性:** 任意の $C \in X / R$ をとる。[商集合の定義](@eq-04-02-quotient-set)よりある $x \in X$ が存在して $C = [x]_R$ である。$f: X \to Y$ は[写像](@def-03-01-map)であるから $y = f(x) \in Y$ が定まり、$(C, y) \in G$ を満たす $y \in Y$ が存在する。
  * **一価性:** 任意の $C \in X / R$ と任意の $y_1, y_2 \in Y$ に対し、$(C, y_1) \in G$ かつ $(C, y_2) \in G$ と仮定する。$G$ の定義より、ある $x_1, x_2 \in X$ が存在して
    $$C = [x_1]_R \;\land\; y_1 = f(x_1), \qquad C = [x_2]_R \;\land\; y_2 = f(x_2)$$
    が成り立つ。すると $[x_1]_R = C = [x_2]_R$ であるから、[同値類の基本性質](@thm-04-02-equivalence-class-properties) (2) より $x_1 \mathrel{R} x_2$ を得る。したがって仮定 @eq-04-03-compatibility により $f(x_1) = f(x_2)$、すなわち $y_1 = y_2$ である。
  以上より $\bar{f}: X / R \to Y$ は well-defined な[写像](@def-03-01-map)である。さらに任意の $x \in X$ に対し、$([x]_R, f(x)) \in G$ であるから[グラフと値の対応](@eq-03-01-graph-value)より $\bar{f}([x]_R) = f(x)$ であり、[合成写像の値](@eq-03-03-composition-value)より $(\bar{f} \circ \pi_R)(x) = \bar{f}(\pi_R(x)) = \bar{f}([x]_R) = f(x)$ が成り立つ。$\bar{f} \circ \pi_R$ と $f$ はともに[定義域](@def-03-01-map)が $X$・[終域](@def-03-01-map)が $Y$ であるから、[写像の相等判定](@prp-03-01-map-equality)により $\bar{f} \circ \pi_R = f$ を得る。
* **一意性:** [写像](@def-03-01-map) $\bar{f}_1, \bar{f}_2: X / R \to Y$ がともに $\bar{f}_1 \circ \pi_R = f$ および $\bar{f}_2 \circ \pi_R = f$ を満たすと仮定する。任意の $C \in X / R$ をとると、$\pi_R$ の[全射性](@prp-04-03-canonical-projection-properties)よりある $x \in X$ が存在して $C = \pi_R(x)$ である。したがって
  $$\bar{f}_1(C) = \bar{f}_1\bigl(\pi_R(x)\bigr) = (\bar{f}_1 \circ \pi_R)(x) = f(x) = (\bar{f}_2 \circ \pi_R)(x) = \bar{f}_2\bigl(\pi_R(x)\bigr) = \bar{f}_2(C)$$
  が成り立つ。$C \in X / R$ は任意であり[定義域](@def-03-01-map)・[終域](@def-03-01-map)も一致するため、[写像の相等判定](@prp-03-01-map-equality)により $\bar{f}_1 = \bar{f}_2$ である。

続いて、誘導された[写像](@def-03-01-map) $\bar{f}$ の性質 (a)〜(c) を示す。

**(a)** [値域の定義](@eq-03-01-image)、[商集合の定義](@eq-04-02-quotient-set)、および @eq-04-03-induced-map を用いると、任意の $y \in Y$ に対し、
$$\begin{aligned}
y \in \operatorname{Im}(\bar{f})
&\;\Longleftrightarrow\; \exists C \in X / R,\; y = \bar{f}(C) \\
&\;\Longleftrightarrow\; \exists x \in X,\; y = \bar{f}\bigl([x]_R\bigr) \\
&\;\Longleftrightarrow\; \exists x \in X,\; y = f(x) \\
&\;\Longleftrightarrow\; y \in \operatorname{Im}(f)
\end{aligned}$$
が成り立つ。よって[外延性の原理](@def-02-01-set-equality)より $\operatorname{Im}(\bar{f}) = \operatorname{Im}(f)$ である（なお、[合成写像の像の公式](@prp-03-03-composition-image-preimage)と $\pi_R$ の全射性を用いて $\operatorname{Im}(f) = (\bar{f} \circ \pi_R)(X) = \bar{f}(\pi_R(X)) = \bar{f}(X / R) = \operatorname{Im}(\bar{f})$ と導くこともできる）。さらに、[全射のファイバー特徴づけ](@prp-03-03-fiber-characterization)より、$\bar{f}$ が[全射](@def-03-03-injective-surjective-bijective) $\Leftrightarrow \operatorname{Im}(\bar{f}) = Y \Leftrightarrow \operatorname{Im}(f) = Y \Leftrightarrow f$ が[全射](@def-03-03-injective-surjective-bijective)である。

**(b)** まず、条件 (1) より既に $R \subseteq R_f$ が成り立っているため、[包含関係の反対称律](@prp-02-01-inclusion-properties)により
$$R = R_f \;\Longleftrightarrow\; R_f \subseteq R \;\Longleftrightarrow\; \forall x_1, x_2 \in X,\; \bigl(f(x_1) = f(x_2) \Rightarrow x_1 \mathrel{R} x_2\bigr)$$
が成り立つ。よって「$\bar{f}$ が[単射](@def-03-03-injective-surjective-bijective) $\Leftrightarrow R_f \subseteq R$」を示せば十分である。

* **（$\Rightarrow$）:** $\bar{f}$ が[単射](@def-03-03-injective-surjective-bijective)であると仮定する。任意の $(x_1, x_2) \in R_f$ をとると $f(x_1) = f(x_2)$ であり、@eq-04-03-induced-map より $\bar{f}([x_1]_R) = f(x_1) = f(x_2) = \bar{f}([x_2]_R)$ である。$\bar{f}$ の単射性により $[x_1]_R = [x_2]_R$ を得、[同値類の基本性質](@thm-04-02-equivalence-class-properties) (2) より $x_1 \mathrel{R} x_2$、すなわち $(x_1, x_2) \in R$ である。よって $R_f \subseteq R$。
* **（$\Leftarrow$）:** $R_f \subseteq R$ と仮定する。任意の $C_1, C_2 \in X / R$ が $\bar{f}(C_1) = \bar{f}(C_2)$ を満たすと仮定する。ある $x_1, x_2 \in X$ で $C_1 = [x_1]_R,\; C_2 = [x_2]_R$ と書けるから、@eq-04-03-induced-map より $f(x_1) = \bar{f}(C_1) = \bar{f}(C_2) = f(x_2)$、すなわち $(x_1, x_2) \in R_f$ である。仮定 $R_f \subseteq R$ より $x_1 \mathrel{R} x_2$ であり、[同値類の基本性質](@thm-04-02-equivalence-class-properties) (2) より $C_1 = [x_1]_R = [x_2]_R = C_2$ を得る。よって $\bar{f}$ は[単射](@def-03-03-injective-surjective-bijective)である。

**(c)** [全単射の定義](@def-03-03-injective-surjective-bijective)より、$\bar{f}$ が[全単射](@def-03-03-injective-surjective-bijective)であることは $\bar{f}$ が[全射](@def-03-03-injective-surjective-bijective)かつ[単射](@def-03-03-injective-surjective-bijective)であることと同値であるから、(a) と (b) より直ちに従う。
:::

[商集合の普遍性](@thm-04-03-universal-property-of-quotient)から、[商集合](@def-04-02-quotient-set)に関する4つの重要な応用——**写像空間の対応**、**[商集合](@def-04-02-quotient-set)間の誘導写像**、**[細分](@prp-04-02-refinement)による[全射](@def-03-03-injective-surjective-bijective)**、そして「なぜこの性質を**普遍性**と呼ぶのか」を示す**[全単射](@def-03-03-injective-surjective-bijective)を除いた[商集合](@def-04-02-quotient-set)の一意性**——が直ちに系として導かれる。

::: {#cor-04-03-quotient-universal-applications}
## 商集合の普遍性の応用
集合 $X, Y$ と[同値関係](@def-04-02-equivalence-relation) $R \in \operatorname{Eq}(X)$ に対し、以下が成り立つ。

1. **[商集合](@def-04-02-quotient-set)からの写像空間の特徴づけ:** $X$ から $Y$ への[写像全体の集合](@def-03-01-set-of-maps) $Y^X$ のうち $R$ と[整合的](@thm-04-03-universal-property-of-quotient)なもの全体からなる[部分集合](@def-02-01-subset)を
   $$\operatorname{Map}_R(X, Y) = \bigl\{f \in Y^X \;\big|\; R \subseteq R_f\bigr\} \subseteq Y^X$$ {#eq-04-03-compatible-maps}
   とおく。このとき、各 $g \in Y^{X / R}$ に[合成写像](@def-03-03-composition) $g \circ \pi_R$ を対応させる[写像](@def-03-01-map)
   $$\Phi: Y^{X / R} \to \operatorname{Map}_R(X, Y), \qquad g \mapsto g \circ \pi_R$$ {#eq-04-03-map-space-bijection}
   は**[全単射](@def-03-03-injective-surjective-bijective)**である。
2. **[商集合](@def-04-02-quotient-set)間の誘導写像:** $S \in \operatorname{Eq}(Y)$ と[写像](@def-03-01-map) $f: X \to Y$ に対し、次の2条件は互いに同値である。
   * **(a)** [引き戻し](@prp-04-02-equivalence-basic-constructions) $f^*(S)$ に関して
     $$\forall x_1, x_2 \in X,\; \bigl(x_1 \mathrel{R} x_2 \Rightarrow f(x_1) \mathrel{S} f(x_2)\bigr) \qquad \bigl(\text{すなわち } R \subseteq f^*(S)\bigr)$$ {#eq-04-03-quotient-to-quotient-compat}
     が成り立つ。
   * **(b)** [合成写像](@def-03-03-composition)の等式
     $$\bar{f} \circ \pi_R = \pi_S \circ f \qquad \bigl(\text{すなわち } \forall x \in X,\; \bar{f}\bigl([x]_R\bigr) = \bigl[f(x)\bigr]_S\bigr)$$ {#eq-04-03-quotient-to-quotient-map}
     を満たす[写像](@def-03-01-map) $\bar{f}: X / R \to Y / S$ が存在する。

   さらに、条件 (a) が成り立つとき、@eq-04-03-quotient-to-quotient-map を満たす[写像](@def-03-01-map) $\bar{f}: X / R \to Y / S$ は**ただ一つ**存在し、次が成り立つ。
   * $\bar{f}$ が[単射](@def-03-03-injective-surjective-bijective)であるための[必要十分条件](@def-01-02-necessary-sufficient)は $R = f^*(S)$（すなわち $\forall x_1, x_2 \in X,\; (x_1 \mathrel{R} x_2 \Leftrightarrow f(x_1) \mathrel{S} f(x_2))$）である。
   * $f$ が[全射](@def-03-03-injective-surjective-bijective)ならば、$\bar{f}$ も[全射](@def-03-03-injective-surjective-bijective)である（ただし逆は一般には成り立たない。演習問題 4 を参照）。
3. **[細分](@prp-04-02-refinement)が誘導する標準的[全射](@def-03-03-injective-surjective-bijective):** 同じ集合 $X$ 上の2つの[同値関係](@def-04-02-equivalence-relation) $R_1, R_2 \in \operatorname{Eq}(X)$ が $R_1 \subseteq R_2$（すなわち $X / R_1$ が $X / R_2$ の[細分](@prp-04-02-refinement)）を満たすとき、
   $$p \circ \pi_{R_1} = \pi_{R_2} \qquad \bigl(\text{すなわち } \forall x \in X,\; p\bigl([x]_{R_1}\bigr) = [x]_{R_2}\bigr)$$
   を満たす[写像](@def-03-01-map) $p: X / R_1 \to X / R_2$ が**ただ一つ**存在し、$p$ はつねに**[全射](@def-03-03-injective-surjective-bijective)**である。
4. **普遍性による[商集合](@def-04-02-quotient-set)の一意性:** 集合 $Q$ と[写像](@def-03-01-map) $q: X \to Q$ が次の2条件を満たすと仮定する。
   * **(i)** $R \subseteq R_q$（すなわち $\forall x_1, x_2 \in X,\; (x_1 \mathrel{R} x_2 \Rightarrow q(x_1) = q(x_2))$）。
   * **(ii)** 任意の集合 $Z$ と $R \subseteq R_f$ を満たす任意の[写像](@def-03-01-map) $f: X \to Z$ に対し、$g \circ q = f$ を満たす[写像](@def-03-01-map) $g: Q \to Z$ が**ただ一つ**存在する。

   このとき、$h \circ \pi_R = q$ を満たす[写像](@def-03-01-map) $h: X / R \to Q$ がただ一つ存在し、しかも **$h$ は[全単射](@def-03-03-injective-surjective-bijective)**である。
:::

::: {.proof}
**(1)** 任意の $g \in Y^{X / R}$ に対し、$f = g \circ \pi_R \in Y^X$ とおくと、[商集合の普遍性](@thm-04-03-universal-property-of-quotient)の (2) $\Rightarrow$ (1) より $R \subseteq R_f$、すなわち $g \circ \pi_R \in \operatorname{Map}_R(X, Y)$ である。よって $\Phi: Y^{X / R} \to \operatorname{Map}_R(X, Y)$ は well-defined な[写像](@def-03-01-map)である。ここで任意の $f \in \operatorname{Map}_R(X, Y)$ をとると $R \subseteq R_f$ であるから、[商集合の普遍性](@thm-04-03-universal-property-of-quotient)により $\Phi(g) = g \circ \pi_R = f$ を満たす $g \in Y^{X / R}$ が**ただ一つ**存在する。したがって[全単射のファイバー特徴づけ](@prp-03-03-fiber-characterization)により、$\Phi$ は[全単射](@def-03-03-injective-surjective-bijective)である。

**(2)** [合成写像](@def-03-03-composition) $h = \pi_S \circ f: X \to Y / S$ を考える。任意の $(x_1, x_2) \in X \times X$ に対し、[核同値関係の定義](@eq-04-02-kernel-relation)および[同値類の基本性質](@thm-04-02-equivalence-class-properties) (2) より、
$$(x_1, x_2) \in R_h \;\Longleftrightarrow\; \pi_S\bigl(f(x_1)\bigr) = \pi_S\bigl(f(x_2)\bigr) \;\Longleftrightarrow\; \bigl[f(x_1)\bigr]_S = \bigl[f(x_2)\bigr]_S \;\Longleftrightarrow\; f(x_1) \mathrel{S} f(x_2) \;\Longleftrightarrow\; (x_1, x_2) \in f^*(S)$$
であるから、$R_h = f^*(S)$ である。したがって、[商集合の普遍性](@thm-04-03-universal-property-of-quotient)を[写像](@def-03-01-map) $h: X \to Y / S$ に適用すれば、条件 (a)（$R \subseteq f^*(S) = R_h$）と条件 (b)（$\bar{f} \circ \pi_R = h = \pi_S \circ f$ を満たす[写像](@def-03-01-map) $\bar{f}: X / R \to Y / S$ の存在）の同値性、および条件 (a) のもとでの $\bar{f}$ の一意存在が直ちに従う。さらに、[商集合の普遍性](@thm-04-03-universal-property-of-quotient)の (b) より $\bar{f}$ が[単射](@def-03-03-injective-surjective-bijective) $\Leftrightarrow R = R_h = f^*(S)$ である。また $f$ が[全射](@def-03-03-injective-surjective-bijective)であれば、$\pi_S$ も[全射](@prp-04-03-canonical-projection-properties)であるから[合成写像の全射性](@thm-03-03-composition-inj-surj)より $h = \pi_S \circ f$ は[全射](@def-03-03-injective-surjective-bijective)となり、[商集合の普遍性](@thm-04-03-universal-property-of-quotient)の (a) により $\bar{f}$ も[全射](@def-03-03-injective-surjective-bijective)である。

**(3)** (2) において $Y = X,\; R = R_1,\; S = R_2,\; f = \mathrm{id}_X: X \to X$ とおく。このとき $\mathrm{id}_X^*(R_2) = R_2$ であり、仮定より $R_1 \subseteq R_2 = \mathrm{id}_X^*(R_2)$ が成り立つ。また[恒等写像](@def-03-01-basic-maps) $\mathrm{id}_X$ は[全射](@def-03-03-injective-surjective-bijective)であるから、(2) により $p \circ \pi_{R_1} = \pi_{R_2} \circ \mathrm{id}_X = \pi_{R_2}$ を満たす[写像](@def-03-01-map) $p: X / R_1 \to X / R_2$ がただ一つ存在し、$p$ は[全射](@def-03-03-injective-surjective-bijective)である。

**(4)** 条件 (i) より $R \subseteq R_q$ であるから、[商集合の普遍性](@thm-04-03-universal-property-of-quotient)を $q: X \to Q$ に適用すると、
$$h \circ \pi_R = q$$
を満たす[写像](@def-03-01-map) $h: X / R \to Q$ が**ただ一つ**存在する。一方、[標準射影の基本性質](@prp-04-03-canonical-projection-properties) (2) より $R_{\pi_R} = R$ すなわち $R \subseteq R_{\pi_R}$ であるから、条件 (ii) を $Z = X / R$ および $f = \pi_R: X \to X / R$ に適用すると、
$$k \circ q = \pi_R$$
を満たす[写像](@def-03-01-map) $k: Q \to X / R$ がただ一つ存在する。

いま、[合成写像](@def-03-03-composition) $k \circ h: X / R \to X / R$ に対して[合成の結合法則と単位律](@prp-03-03-composition-basic)を用いると、
$$(k \circ h) \circ \pi_R = k \circ (h \circ \pi_R) = k \circ q = \pi_R = \mathrm{id}_{X / R} \circ \pi_R$$
が成り立つ。すなわち $k \circ h$ と $\mathrm{id}_{X / R}$ はともに $X / R \to X / R$ の[写像](@def-03-01-map)であって $\bar{g} \circ \pi_R = \pi_R$ を満たすから、[商集合の普遍性](@thm-04-03-universal-property-of-quotient)の一意性により **$k \circ h = \mathrm{id}_{X / R}$** を得る。まったく同様に、[合成写像](@def-03-03-composition) $h \circ k: Q \to Q$ に対しても
$$(h \circ k) \circ q = h \circ (k \circ q) = h \circ \pi_R = q = \mathrm{id}_Q \circ q$$
が成り立つから、$q$ のもつ条件 (ii) の一意性（$Z = Q,\; f = q$ に適用）により **$h \circ k = \mathrm{id}_Q$** を得る。したがって $k$ は $h$ の[逆写像](@def-03-03-inverses)であり、[逆写像の存在と一意性](@thm-03-03-inverse-existence-uniqueness)により $h: X / R \to Q$ は[全単射](@def-03-03-injective-surjective-bijective)である。
:::

::: {.callout-note}
## 直積の普遍性（3.4 節）と商集合の普遍性（本節）の対比
3.4 節の[一般の直積集合の普遍性](@thm-03-04-universal-property)と本節の[商集合の普遍性](@thm-04-03-universal-property-of-quotient)を並べると、**対象へ「入る[写像](@def-03-01-map)」によって特徴づける普遍性**と、**対象から「出る[写像](@def-03-01-map)」によって特徴づける普遍性**という対照的な構造が見えてくる（なお、直積の普遍性では各成分への任意の写像族を制約なく与えられるのに対し、[商集合](@def-04-02-quotient-set)の普遍性では[同値関係](@def-04-02-equivalence-relation) $R$ との整合条件 $R \subseteq R_f$ が課される点も異なる。直積の普遍性の図式全体の矢印をすべて逆転させて得られるものは[商集合](@def-04-02-quotient-set)ではなく、互いに素な[和集合](@def-02-02-union-intersection)である非交和の普遍性に対応する）。

* **[一般の直積集合](@def-03-04-general-cartesian-product) $\prod_{\lambda \in \Lambda} A_\lambda$ の普遍性:** 任意の集合 $W$ から直積へ**入る**[写像](@def-03-01-map) $W \to \prod_{\lambda \in \Lambda} A_\lambda$ が、各成分への[写像](@def-03-01-map)の族 $(W \to A_\lambda)_{\lambda \in \Lambda}$ と一対一に対応する（$\bigl(\prod A_\lambda\bigr)^W$ と $\prod A_\lambda^W$ の間に自然な[全単射](@def-03-03-injective-surjective-bijective)がある：[直積写像と写像空間の分解](@cor-03-04-product-maps-and-decomposition) (1)）。
* **[商集合](@def-04-02-quotient-set) $X / R$ の普遍性:** [商集合](@def-04-02-quotient-set)から任意の集合 $Y$ へ**出る**[写像](@def-03-01-map) $X / R \to Y$ が、$R$ と整合的な[写像](@def-03-01-map) $X \to Y$ と一対一に対応する（$Y^{X / R}$ と $\operatorname{Map}_R(X, Y)$ の間に自然な[全単射](@def-03-03-injective-surjective-bijective)がある：[商集合の普遍性の応用](@cor-04-03-quotient-universal-applications) (1)）。

そして[商集合の普遍性の応用](@cor-04-03-quotient-universal-applications) (4) が示すとおり、この「[写像](@def-03-01-map)の通し方（普遍性）」だけで[商集合](@def-04-02-quotient-set) $(X / R, \pi_R)$ は[全単射](@def-03-03-injective-surjective-bijective)を除いて一意に特徴づけられる。すなわち、[同値類](@def-04-02-equivalence-class)という具体的な[集合族](@def-02-04-set-family)の構成法（[商集合の定義](@def-04-02-quotient-set)）はいわば「存在証明のための具体的な実装」であり、[商集合](@def-04-02-quotient-set)の本質的な働きは普遍性そのものに凝縮されている（この「入る[写像](@def-03-01-map)／出る[写像](@def-03-01-map)による特徴づけ」を一般の数学的構造へ昇華させた分野が圏論であるが、本書では圏論の枠組みには立ち入らない）。
:::

[商集合の普遍性](@thm-04-03-universal-property-of-quotient)および[商集合間の誘導写像](@cor-04-03-quotient-universal-applications)の可換図式と、well-defined 性が成り立つ場合・破綻する場合の具体的な仕組みを @fig-04-03-universal-property-and-welldefined に示す。

![商集合の普遍性の可換図式と、well-defined 性の成立・破綻の視覚的比較](../../assets/figures/fig-04-03-universal-property-and-welldefined.svg){#fig-04-03-universal-property-and-welldefined}

<!-- FIGURE_SPEC
id: fig-04-03-universal-property-and-welldefined
output: assets/figures/fig-04-03-universal-property-and-welldefined.svg
type: svg
size: 960x480
description: |
  左右2パネル構成で、商集合の普遍性の可換図式と well-defined 性の本質を視覚化する。
  左パネル「(a) 商集合の普遍性（可換図式）」:
    上段に三角形の可換図式を配置:
      左上 X、右上 Y、左下 X / R。
      X → Y に青実線矢印 f（「R ⊆ R_f（整合的）」とラベル）。
      X → X / R に緑実線矢印 π_R（全射）。
      X / R → Y に斜め上向きの紫破線強調矢印「∃! f̄」（等式 f̄ ◦ π_R = f を添記）。
    下段に商集合間の誘導写像の可換四角形を配置:
      左上 X、右上 Y、左下 X / R、右下 Y / S。
      X → Y に f（R ⊆ f*(S)）、X → X / R に π_R、Y → Y / S に π_S、X / R → Y / S に紫破線強調矢印「∃! f̄」（f̄ ◦ π_R = π_S ◦ f）。
  右パネル「(b) well-defined 性の成立と破綻（代表元非依存性）」:
    上段「○ well-defined（R ⊆ R_f）」:
      左に集合 X の同値類 [x_1] = {x_1, x_2} を青破線枠で囲み、x_1 と x_2 の両方から右の集合 Y 内の同じ1点 y = f(x_1) = f(x_2) へ青実線矢印を引く。
      その下に縮約された点 [x_1] ∈ X / R から y へ1本の紫矢印 f̄ を描き、「代表元によらず値が1つに定まる」と注記。
    下段「× well-defined でない（R ⊈ R_f）」:
      左に同じ同値類 [x_1] = {x_1, x_2} を赤破線枠で囲み、x_1 から Y 内の点 y_1 = f(x_1) へ、x_2 から別の点 y_2 = f(x_2)（y_1 ≠ y_2）へ赤実線矢印を引く。
      その下に縮約された点 [x_1] ∈ X / R から y_1 と y_2 へ2本の赤破線矢印（×マーク付き）を描き、「同じ元 [x_1] に2つの値が対応（一価性の破綻）」と注記。
labels:
  - "(a) 商集合の普遍性（可換図式）"
  - "(b) well-defined 性の成立と破綻"
  - "X"
  - "Y"
  - "X / R"
  - "Y / S"
  - "π_R"
  - "π_S"
  - "f"
  - "∃! f̄"
  - "f̄ ◦ π_R = f"
  - "f̄ ◦ π_R = π_S ◦ f"
  - "○ well-defined（x_1 R x_2 ⇒ f(x_1) = f(x_2)）"
  - "× well-defined でない（x_1 R x_2 だが f(x_1) ≠ f(x_2)）"
style_notes: "白背景、クリーンな学術図表スタイル。可換図式の一意存在矢印 ∃! f̄ は 3.4 節の図と揃えて紫系破線で統一し、OK は青・緑系、NG は赤系で対比させる。"
-->

---

### 写像の標準分解

一般の[写像](@def-03-01-map) $f: X \to Y$ は、[単射](@def-03-03-injective-surjective-bijective)でも[全射](@def-03-03-injective-surjective-bijective)でもないことが多い。すなわち、$f$ には次の2つの「非理想性」が混在している。

1. **非単射性（元の合流）:** [定義域](@def-03-01-map) $X$ の異なる元 $x_1 \neq x_2$ が同じ値 $f(x_1) = f(x_2)$ に潰れてしまう。
2. **非全射性（届かない余白）:** [終域](@def-03-01-map) $Y$ の中に[値域](@def-03-01-map) $\operatorname{Im}(f)$ に入らない元が余っている。

この2つの要因をきれいに分離してやると、任意の[写像](@def-03-01-map) $f: X \to Y$ は驚くほど明快な3段階の合成に分解される。

* **第1段階（合流の吸収＝[全射](@def-03-03-injective-surjective-bijective)）:** [核同値関係](@prp-04-02-equivalence-basic-constructions) $R_f$ によって同じ値に潰れる元どうしを1つの[同値類](@def-04-02-equivalence-class)（[ファイバー](@def-03-02-image-and-preimage)）に束ね、[標準射影](@def-04-03-canonical-projection) $\pi_{R_f}: X \to X / R_f$ で[商集合](@def-04-02-quotient-set)へ移す。
* **第2段階（本質的な一対一対応＝[全単射](@def-03-03-injective-surjective-bijective)）:** [商集合](@def-04-02-quotient-set) $X / R_f$ の各[ファイバー](@def-03-02-image-and-preimage) $[x]_{R_f}$ を、その共通の行き先 $f(x) \in \operatorname{Im}(f)$ へ送る[写像](@def-03-01-map) $\tilde{f}: X / R_f \to \operatorname{Im}(f)$ をとる。
* **第3段階（[終域](@def-03-01-map)への埋め込み＝[単射](@def-03-03-injective-surjective-bijective)）:** [値域](@def-03-01-map) $\operatorname{Im}(f)$ を[包含写像](@def-03-01-basic-maps) $\iota: \operatorname{Im}(f) \to Y$ によって元の[終域](@def-03-01-map) $Y$ へ埋め込む。

この分解を厳密に定式化し証明するものが、本節の第2の主定理——**[写像](@def-03-01-map)の標準分解定理**——である。

::: {#thm-04-03-canonical-decomposition}
## 写像の標準分解定理
任意の[写像](@def-03-01-map) $f: X \to Y$ に対し、その[核同値関係](@eq-04-02-kernel-relation) $R_f = \{(x_1, x_2) \in X \times X \mid f(x_1) = f(x_2)\}$、[標準射影](@def-04-03-canonical-projection) $\pi_{R_f}: X \to X / R_f$、および[値域](@def-03-01-map) $\operatorname{Im}(f) \subseteq Y$ の[包含写像](@def-03-01-basic-maps) $\iota: \operatorname{Im}(f) \to Y$ を考える。このとき、すべての $x \in X$ に対して
$$\tilde{f}\bigl([x]_{R_f}\bigr) = f(x)$$ {#eq-04-03-canonical-bijection}
を満たす[写像](@def-03-01-map) $\tilde{f}: X / R_f \to \operatorname{Im}(f)$ が**ただ一つ**存在し、以下が成り立つ。

1. $\pi_{R_f}: X \to X / R_f$ は**[全射](@def-03-03-injective-surjective-bijective)**である。
2. $\tilde{f}: X / R_f \to \operatorname{Im}(f)$ は**[全単射](@def-03-03-injective-surjective-bijective)**である。
3. $\iota: \operatorname{Im}(f) \to Y$ は**[単射](@def-03-03-injective-surjective-bijective)**である。
4. [合成写像](@def-03-03-composition)の等式
   $$f = \iota \circ \tilde{f} \circ \pi_{R_f}$$ {#eq-04-03-canonical-decomposition}
   が成り立つ（これを[写像](@def-03-01-map) $f$ の**標準分解** canonical decomposition という）。
:::

::: {.proof}
まず、$f: X \to Y$ の[終域](@def-03-01-map)を[値域](@def-03-01-map) $\operatorname{Im}(f) \subseteq Y$ に狭めた[写像](@def-03-01-map)（余制限）$f_0: X \to \operatorname{Im}(f)$ を厳密に構成する。[写像](@def-03-01-map) $f = (X, Y, G_f)$ の[グラフ](@def-03-01-correspondence) $G_f$ について、任意の $(x, y) \in G_f$ は[グラフと値の対応](@eq-03-01-graph-value)と[値域の定義](@eq-03-01-image)より $y = f(x) \in \operatorname{Im}(f)$ を満たすから、$G_f \subseteq X \times \operatorname{Im}(f)$ である。さらに任意の $x \in X$ に対し $(x, y) \in G_f$ を満たす $y \in Y$ は $y = f(x) \in \operatorname{Im}(f)$ ただ一つに限られるから、[順序 $3$ 組](@def-02-03-finite-cartesian-product) $f_0 = (X, \operatorname{Im}(f), G_f)$ は $X$ から $\operatorname{Im}(f)$ への[写像](@def-03-01-map)であり、すべての $x \in X$ に対して $f_0(x) = f(x)$ を満たす（$X = \emptyset$ のときは $\operatorname{Im}(f) = \emptyset$ かつ $f_0 = \mathrm{id}_\emptyset: \emptyset \to \emptyset$）。

この[写像](@def-03-01-map) $f_0: X \to \operatorname{Im}(f)$ について、次の3事実を確認する。

* **$f_0$ は[全射](@def-03-03-injective-surjective-bijective)である:** 任意の $y \in \operatorname{Im}(f)$ に対し、[値域の定義](@eq-03-01-image)よりある $x \in X$ が存在して $y = f(x) = f_0(x)$ を満たす。
* **$R_{f_0} = R_f$:** 任意の $x_1, x_2 \in X$ に対し、$f_0(x_1) = f_0(x_2) \Leftrightarrow f(x_1) = f(x_2)$ であるから $R_{f_0} = R_f$ である。
* **$\iota \circ f_0 = f$:** $\iota \circ f_0$ と $f$ はともに[定義域](@def-03-01-map)が $X$・[終域](@def-03-01-map)が $Y$ であり、任意の $x \in X$ に対し $(\iota \circ f_0)(x) = \iota(f_0(x)) = f_0(x) = f(x)$ であるから、[写像の相等判定](@prp-03-01-map-equality)より $\iota \circ f_0 = f$ である。

ここで、[商集合の普遍性](@thm-04-03-universal-property-of-quotient)を[同値関係](@def-04-02-equivalence-relation) $R = R_f$ および[写像](@def-03-01-map) $f_0: X \to \operatorname{Im}(f)$ に適用する。$R_f = R_{f_0}$（特に $R_f \subseteq R_{f_0}$）であるから、
$$\tilde{f} \circ \pi_{R_f} = f_0 \qquad \bigl(\text{すなわち } \forall x \in X,\; \tilde{f}\bigl([x]_{R_f}\bigr) = f_0(x) = f(x)\bigr)$$
を満たす[写像](@def-03-01-map) $\tilde{f}: X / R_f \to \operatorname{Im}(f)$ が**ただ一つ**存在する。さらに、各項目を確かめよう。

1. **$\pi_{R_f}$ の全射性:** [標準射影の基本性質](@prp-04-03-canonical-projection-properties) (1) より直ちに従う。
2. **$\tilde{f}$ の全単射性:** $f_0$ は[全射](@def-03-03-injective-surjective-bijective)かつ $R_f = R_{f_0}$ であるから、[商集合の普遍性](@thm-04-03-universal-property-of-quotient)の (c) より $\tilde{f}$ は[全単射](@def-03-03-injective-surjective-bijective)である。
3. **$\iota$ の単射性:** 任意の $y_1, y_2 \in \operatorname{Im}(f)$ に対し $\iota(y_1) = \iota(y_2)$ と仮定すると、[包含写像の定義](@def-03-01-basic-maps)より $y_1 = \iota(y_1) = \iota(y_2) = y_2$ を得る。よって $\iota$ は[単射](@def-03-03-injective-surjective-bijective)である。
4. **合成の等式:** [合成写像の結合法則](@prp-03-03-composition-basic)と上で示した $\tilde{f} \circ \pi_{R_f} = f_0$ および $\iota \circ f_0 = f$ より、
   $$\iota \circ \tilde{f} \circ \pi_{R_f} = \iota \circ (\tilde{f} \circ \pi_{R_f}) = \iota \circ f_0 = f$$
   を得る。
:::

::: {.callout-note}
## 終域の厳密な区別（$\bar{f}$ と $\tilde{f}$）および代数学の準同型定理への展望
1. **$\bar{f}: X / R_f \to Y$ と $\tilde{f}: X / R_f \to \operatorname{Im}(f)$ の区別:** 本書では[写像](@def-03-01-map)を[終域](@def-03-01-map)込みの三つ組 $(X, Y, G_f)$ として定義している。[商集合の普遍性](@thm-04-03-universal-property-of-quotient)を $R = R_f$ と元の[写像](@def-03-01-map) $f: X \to Y$ に直接適用して得られる[誘導写像](@thm-04-03-universal-property-of-quotient) $\bar{f}: X / R_f \to Y$ は、**[単射](@def-03-03-injective-surjective-bijective)**ではあるが、$f$ が[全射](@def-03-03-injective-surjective-bijective)でない（$\operatorname{Im}(f) \subsetneq Y$）限り[全単射](@def-03-03-injective-surjective-bijective)ではない。これに対し[写像の標準分解定理](@thm-04-03-canonical-decomposition)の $\tilde{f}: X / R_f \to \operatorname{Im}(f)$ は[終域](@def-03-01-map)を[値域](@def-03-01-map) $\operatorname{Im}(f)$ に絞った[写像](@def-03-01-map)であり、つねに**[全単射](@def-03-03-injective-surjective-bijective)**になる。両者は $\bar{f} = \iota \circ \tilde{f}$ の関係にあり、$\bar{f} = \tilde{f}$ となるのは $\operatorname{Im}(f) = Y$（すなわち $f$ が[全射](@def-03-03-injective-surjective-bijective)）のときに限られる。
2. **代数学における準同型定理（第一同型定理）への展望:** 群・環・ベクトル空間など、集合に演算構造が載った世界（代数学・線形代数学）では、演算を保つ[写像](@def-03-01-map)（準同型写像・線形写像）$f: X \to Y$ に対して、本節の[標準分解](@thm-04-03-canonical-decomposition) $X \xrightarrow{\pi_{R_f}} X / R_f \xrightarrow{\tilde{f}} \operatorname{Im}(f) \xrightarrow{\iota} Y$ をそのまま演算構造付きで実行したものが、かの有名な**準同型定理（第一同型定理）**（群や線形空間における「核による商構造と[値域](@def-03-01-map) $\operatorname{Im}(f)$ の同型」）にほかならない。本節の[写像の標準分解定理](@thm-04-03-canonical-decomposition)は、その集合論的な土台（原型）を与えている。
:::

さらに、[写像](@def-03-01-map) $f: X \to Y$ が何らかの集合 $Z$、[全射](@def-03-03-injective-surjective-bijective) $p: X \to Z$、および[単射](@def-03-03-injective-surjective-bijective) $j: Z \to Y$ によって $f = j \circ p$ と分解されているとき、そのような分解は[標準分解](@thm-04-03-canonical-decomposition) $f = \iota \circ \tilde{f} \circ \pi_{R_f}$ と[全単射](@def-03-03-injective-surjective-bijective)を介してただ1通りに一致する（すなわち、[写像](@def-03-01-map)の[全射](@def-03-03-injective-surjective-bijective)・[単射](@def-03-03-injective-surjective-bijective)分解は本質的に一意である）。これを次の命題として証明しておこう。

::: {#prp-04-03-uniqueness-of-decomposition}
## 全射・単射分解の本質的一意性
[写像](@def-03-01-map) $f: X \to Y$ に対し、集合 $Z$、[全射](@def-03-03-injective-surjective-bijective) $p: X \to Z$、および[単射](@def-03-03-injective-surjective-bijective) $j: Z \to Y$ が
$$f = j \circ p$$
を満たすとする。このとき、以下が成り立つ。

1. $p$ の[核同値関係](@prp-04-02-equivalence-basic-constructions)は $f$ の[核同値関係](@prp-04-02-equivalence-basic-constructions)に一致し（$R_p = R_f$）、$j$ の[値域](@def-03-01-map)は $f$ の[値域](@def-03-01-map)に一致する（$\operatorname{Im}(j) = \operatorname{Im}(f)$）。
2. $\phi \circ \pi_{R_f} = p$ かつ $j \circ \phi = \iota \circ \tilde{f}$ を満たす[写像](@def-03-01-map) $\phi: X / R_f \to Z$ が**ただ一つ**存在し、しかも **$\phi$ は[全単射](@def-03-03-injective-surjective-bijective)**である。
3. $\psi \circ p = \tilde{f} \circ \pi_{R_f}$ かつ $\iota \circ \psi = j$ を満たす[写像](@def-03-01-map) $\psi: Z \to \operatorname{Im}(f)$ が**ただ一つ**存在し、しかも **$\psi$ は[全単射](@def-03-03-injective-surjective-bijective)**であり $\psi = \tilde{f} \circ \phi^{-1}$ である。
:::

::: {.proof}
**(1)** まず $R_p = R_f$ を示す。任意の $(x_1, x_2) \in X \times X$ に対し、$f = j \circ p$、[写像](@def-03-01-map) $j$ の一価性、および $j$ の[単射性の条件](@eq-03-03-injective)より、
$$(x_1, x_2) \in R_f \;\Longleftrightarrow\; f(x_1) = f(x_2) \;\Longleftrightarrow\; j\bigl(p(x_1)\bigr) = j\bigl(p(x_2)\bigr) \;\Longleftrightarrow\; p(x_1) = p(x_2) \;\Longleftrightarrow\; (x_1, x_2) \in R_p$$
が成り立つ。よって[外延性の原理](@def-02-01-set-equality)より $R_p = R_f$ である。

次に $\operatorname{Im}(j) = \operatorname{Im}(f)$ を示す。$p: X \to Z$ が[全射](@def-03-03-injective-surjective-bijective)であるから $p(X) = \operatorname{Im}(p) = Z$（[像の基本性質](@prp-03-02-basic-properties)、[全射のファイバー特徴づけ](@prp-03-03-fiber-characterization)）であり、[合成写像の像の公式](@prp-03-03-composition-image-preimage)を用いると、
$$\operatorname{Im}(f) = f(X) = (j \circ p)(X) = j\bigl(p(X)\bigr) = j(Z) = \operatorname{Im}(j)$$
を得る。

**(2)** (1) より $R_f = R_p$ かつ $p: X \to Z$ は[全射](@def-03-03-injective-surjective-bijective)であるから、[商集合の普遍性](@thm-04-03-universal-property-of-quotient)の (c) を $R = R_f$ と $p: X \to Z$ に適用すると、
$$\phi \circ \pi_{R_f} = p$$
を満たす[写像](@def-03-01-map) $\phi: X / R_f \to Z$ が**ただ一つ**存在し、しかも $\phi$ は**[全単射](@def-03-03-injective-surjective-bijective)**である。この $\phi$ が $j \circ \phi = \iota \circ \tilde{f}$ を満たすことを確認しよう。[結合法則](@prp-03-03-composition-basic)、$\phi \circ \pi_{R_f} = p$、仮定 $j \circ p = f$、および[標準分解](@thm-04-03-canonical-decomposition) @eq-04-03-canonical-decomposition より、
$$(j \circ \phi) \circ \pi_{R_f} = j \circ (\phi \circ \pi_{R_f}) = j \circ p = f = \iota \circ \tilde{f} \circ \pi_{R_f} = (\iota \circ \tilde{f}) \circ \pi_{R_f}$$
が成り立つ。すなわち $j \circ \phi$ と $\iota \circ \tilde{f}$ はともに $X / R_f \to Y$ の[写像](@def-03-01-map)であって $\bar{g} \circ \pi_{R_f} = f$ を満たすから、[商集合の普遍性](@thm-04-03-universal-property-of-quotient)の一意性により $j \circ \phi = \iota \circ \tilde{f}$ を得る。

**(3)** (2) の[全単射](@def-03-03-injective-surjective-bijective) $\phi: X / R_f \to Z$ は[逆写像](@def-03-03-inverses) $\phi^{-1}: Z \to X / R_f$ をただ一つもち（[逆写像の存在と一意性](@thm-03-03-inverse-existence-uniqueness)）、$\tilde{f}: X / R_f \to \operatorname{Im}(f)$ も[全単射](@thm-04-03-canonical-decomposition)であるから、[合成写像](@def-03-03-composition)
$$\psi = \tilde{f} \circ \phi^{-1}: Z \to \operatorname{Im}(f)$$
は[全単射](@def-03-03-injective-surjective-bijective)である（[全単射の合成](@thm-03-03-composition-inj-surj)）。さらに結合法則と[逆写像の条件](@eq-03-03-inverse-condition)および (2) より、
$$\psi \circ p = (\tilde{f} \circ \phi^{-1}) \circ (\phi \circ \pi_{R_f}) = \tilde{f} \circ (\phi^{-1} \circ \phi) \circ \pi_{R_f} = \tilde{f} \circ \mathrm{id}_{X / R_f} \circ \pi_{R_f} = \tilde{f} \circ \pi_{R_f},$$
$$\iota \circ \psi = (\iota \circ \tilde{f}) \circ \phi^{-1} = (j \circ \phi) \circ \phi^{-1} = j \circ (\phi \circ \phi^{-1}) = j \circ \mathrm{id}_Z = j$$
が成り立つ。一意性については、[写像](@def-03-01-map) $\psi': Z \to \operatorname{Im}(f)$ が $\iota \circ \psi' = j$ を満たすと仮定すると、任意の $z \in Z$ に対し $\iota(\psi'(z)) = j(z) = \iota(\psi(z))$ であり、$\iota$ の単射性から $\psi'(z) = \psi(z)$ を得るため、[写像の相等判定](@prp-03-01-map-equality)より $\psi' = \psi$ である（また $\psi' \circ p = \tilde{f} \circ \pi_{R_f} = \psi \circ p$ と $p$ の全射性から直接 $\psi' = \psi$ を導くこともできる）。
:::

[写像の標準分解定理](@thm-04-03-canonical-decomposition)の可換図式と、有限集合上の具体例における3段階の分解プロセスを @fig-04-03-canonical-decomposition に示す。

![写像の標準分解の可換図式と、有限集合上の具体例における全射・全単射・単射の3段階分解](../../assets/figures/fig-04-03-canonical-decomposition.svg){#fig-04-03-canonical-decomposition}

<!-- FIGURE_SPEC
id: fig-04-03-canonical-decomposition
output: assets/figures/fig-04-03-canonical-decomposition.svg
type: svg
size: 960x480
description: |
  左右2パネル構成で、写像の標準分解 f = ι ◦ f̃ ◦ π_{R_f} を可換図式と有限集合の具体例で視覚化する。
  左パネル「(a) 写像の標準分解（可換図式）」:
    上段に X → Y（青い太実線矢印 f）。
    下段に X / R_f と Im(f) を配置し、
      X → X / R_f に緑矢印 π_{R_f}（ラベル「全射」）、
      X / R_f → Im(f) に紫破線強調矢印 ∃! f̃（ラベル「全単射」）、
      Im(f) → Y に橙矢印 ι（ラベル「単射（包含）」）
    を結ぶ矩形の可換図式を描く。
    さらに斜め線 X / R_f → Y を淡い灰色の点線で「f̄ = ι ◦ f̃（単射）」と補足しても見やすい（重ならない場合のみ、簡潔に下部に等式「f = ι ◦ f̃ ◦ π_{R_f}」を明記する）。
  右パネル「(b) 具体例での3段階分解」:
    X = {1, 2, 3, 4, 5}, Y = {a, b, c, d}、f(1)=f(2)=a, f(3)=b, f(4)=f(5)=c（d は値域外）を4つの縦楕円で左から右へ並べる:
      1. X: {1, 2}（青枠）, {3}（緑枠）, {4, 5}（橙枠）
      2. X / R_f: 3つの元 [1]_{R_f} = {1, 2}, [3]_{R_f} = {3}, [4]_{R_f} = {4, 5}（π_{R_f} による「全射：同じ値に潰れる元を1つの同値類に束ねる」）
      3. Im(f): {a, b, c}（f̃ による「全単射：1対1の対応」）
      4. Y: {a, b, c, d}（Y 全体を表す大きな外枠の中に a, b, c, d の4点をすべて配置し、その内部で Im(f) = {a, b, c} を内側の破線枠で囲む。d は Y の外枠の内側かつ Im(f) の内枠の外側に灰色で配置し、d ∈ Y \ Im(f) であることを明示；ι による「単射：値域 Im(f) を終域 Y へ埋め込む」）
    各ステップ間の矢印色を左パネル（緑・紫・橙）と統一する。
labels:
  - "(a) 写像の標準分解（可換図式）"
  - "(b) 具体例での3段階分解"
  - "X"
  - "Y"
  - "X / R_f"
  - "Im(f)"
  - "π_{R_f}（全射）"
  - "f̃（全単射）"
  - "ι（単射）"
  - "f = ι ◦ f̃ ◦ π_{R_f}"
style_notes: "白背景、クリーンな学術図表スタイル。3つの射（全射＝緑、全単射＝紫、単射＝橙）の配色を左右パネルで完全に統一し、標準分解の役割分担が一目でわかるようにする。"
-->

---

### 具体例・反例

[商集合](@def-04-02-quotient-set)の普遍性と[写像](@def-03-01-map)の[標準分解](@thm-04-03-canonical-decomposition)が、代数学・幾何学・解析学の基本対象にどのように適用されるかを、代表的な具体例と反例で確かめよう。

::: {#exm-04-03-welldefined-and-decomposition-examples}
## well-defined 性の検証・反例と標準分解の具体例

1. **剰余類集合 $\mathbb{Z} / m\mathbb{Z}$ 間の[写像](@def-03-01-map)と演算の well-defined 性:**
   * **well-defined かつ[全射](@def-03-03-injective-surjective-bijective)な例（法 $6$ から法 $2$ へ）:**
     4.2 節（演習問題 6 の (2) とも整合するが、ここでは直接確認する）において、任意の $a, b \in \mathbb{Z}$ に対し $a \equiv_6 b$ ならばある $k \in \mathbb{Z}$ で $a - b = 6k = 2(3k)$（$3k \in \mathbb{Z}$）ゆえ $a \equiv_2 b$ である。すなわち $R_{\equiv_6} \subseteq R_{\equiv_2}$ が成り立つから、[細分が誘導する標準的全射](@cor-04-03-quotient-universal-applications)により、
     $$p: \mathbb{Z} / 6\mathbb{Z} \to \mathbb{Z} / 2\mathbb{Z}, \qquad p\bigl([a]_6\bigr) = [a]_2$$
     は well-defined な**[全射](@def-03-03-injective-surjective-bijective)**である（具体的には $[0]_6, [2]_6, [4]_6 \mapsto [0]_2$、$[1]_6, [3]_6, [5]_6 \mapsto [1]_2$）。一方、$0 \equiv_2 2$ だが $0 \not\equiv_6 2$ ゆえ $R_{\equiv_6} \subsetneq R_{\equiv_2} = \mathrm{id}_{\mathbb{Z}}^*(R_{\equiv_2})$ であり、[商集合間の誘導写像の単射性](@cor-04-03-quotient-universal-applications)より $p$ は[単射](@def-03-03-injective-surjective-bijective)ではない。
   * **well-defined でない反例（法 $2$ から法 $6$ への素朴な試み）:**
     逆向きに「$q([a]_2) = [a]_6$」によって[写像](@def-03-01-map) $q: \mathbb{Z} / 2\mathbb{Z} \to \mathbb{Z} / 6\mathbb{Z}$ を定義しようと試みる。しかし $0 \equiv_2 2$ すなわち $[0]_2 = [2]_2$ であるにもかかわらず、$[0]_6 \neq [2]_6$ である。よって整合条件 @eq-04-03-quotient-to-quotient-compat（$R_{\equiv_2} \subseteq R_{\equiv_6}$）が破綻しており、この規則は **well-defined ではなく[写像](@def-03-01-map)を定めない**。
   * **well-defined かつ[単射](@def-03-03-injective-surjective-bijective)な例（$3$ 倍[写像](@def-03-01-map)）:**
     [写像](@def-03-01-map) $f: \mathbb{Z} \to \mathbb{Z},\; f(a) = 3a$ を考える。任意の $a, b \in \mathbb{Z}$ に対し、
     $$a \equiv_2 b \;\Longleftrightarrow\; \exists k \in \mathbb{Z},\; a - b = 2k \;\Longleftrightarrow\; \exists k \in \mathbb{Z},\; 3a - 3b = 6k \;\Longleftrightarrow\; 3a \equiv_6 3b$$
     が成り立つ（左から右は両辺に $3$ を掛け、右から左は $3(a - b) = 6k$ の両辺を $3$ で割ればよい）。すなわち $R_{\equiv_2} = f^*(R_{\equiv_6})$ である。したがって[商集合間の誘導写像](@cor-04-03-quotient-universal-applications)により、
     $$\bar{f}: \mathbb{Z} / 2\mathbb{Z} \to \mathbb{Z} / 6\mathbb{Z}, \qquad \bar{f}\bigl([a]_2\bigr) = [3a]_6$$
     は well-defined な**[単射](@def-03-03-injective-surjective-bijective)**である（$[0]_2 \mapsto [0]_6,\; [1]_2 \mapsto [3]_6$。[値域](@def-03-01-map)は $\{[0]_6, [3]_6\} \subsetneq \mathbb{Z} / 6\mathbb{Z}$ ゆえ[全射](@def-03-03-injective-surjective-bijective)ではない）。
   * **$\mathbb{Z} / m\mathbb{Z}$ 上の加法と乗法の well-defined 性:**
     固定した $m \in \mathbb{N}$ に対し、[商集合](@def-04-02-quotient-set) $\mathbb{Z} / m\mathbb{Z}$ 上の2変数演算（加法と乗法）
     $$+: (\mathbb{Z} / m\mathbb{Z}) \times (\mathbb{Z} / m\mathbb{Z}) \to \mathbb{Z} / m\mathbb{Z}, \qquad [a]_m + [b]_m = [a + b]_m,$$
     $$\cdot: (\mathbb{Z} / m\mathbb{Z}) \times (\mathbb{Z} / m\mathbb{Z}) \to \mathbb{Z} / m\mathbb{Z}, \qquad [a]_m \cdot [b]_m = [ab]_m$$
     が well-defined であることを確かめよう。[直積集合](@def-02-03-cartesian-product) $(\mathbb{Z} / m\mathbb{Z}) \times (\mathbb{Z} / m\mathbb{Z})$ の任意の元 $(C, D)$ は、ある $a, b \in \mathbb{Z}$ で $C = [a]_m,\; D = [b]_m$ と書ける（全域性）。一価性を示すため、$[a_1]_m = [a_2]_m$ かつ $[b_1]_m = [b_2]_m$ と仮定すると、ある $k, l \in \mathbb{Z}$ が存在して $a_1 - a_2 = mk$ かつ $b_1 - b_2 = ml$ である。このとき
     $$(a_1 + b_1) - (a_2 + b_2) = (a_1 - a_2) + (b_1 - b_2) = m(k + l) \quad (k + l \in \mathbb{Z})$$
     より $a_1 + b_1 \equiv_m a_2 + b_2$ すなわち $[a_1 + b_1]_m = [a_2 + b_2]_m$ を得、さらに
     $$a_1 b_1 - a_2 b_2 = (a_1 - a_2)b_1 + a_2(b_1 - b_2) = m(kb_1 + a_2 l) \quad (kb_1 + a_2 l \in \mathbb{Z})$$
     より $a_1 b_1 \equiv_m a_2 b_2$ すなわち $[a_1 b_1]_m = [a_2 b_2]_m$ を得る。よって加法と乗法はいずれも[代表元](@def-04-02-equivalence-class)の選び方に依存せず well-defined な[写像](@def-03-01-map)を定める（なお、直積上の商の同型を用いた普遍性からの解釈は演習問題 5 で扱う）。

2. **実数直線の[商集合](@def-04-02-quotient-set) $\mathbb{R} / \mathbb{Z}$ と単位円周 $S^1$ の[全単射](@def-03-03-injective-surjective-bijective)（幾何学的[標準分解](@thm-04-03-canonical-decomposition)）:**
   実数全体 $\mathbb{R}$ から平面 $\mathbb{R}^2$ への[写像](@def-03-01-map)
   $$f: \mathbb{R} \to \mathbb{R}^2, \qquad f(x) = (\cos 2\pi x,\; \sin 2\pi x)$$
   を考える。まず、任意の $x_1, x_2 \in \mathbb{R}$ に対して
   $$f(x_1) = f(x_2) \;\Longleftrightarrow\; x_1 - x_2 \in \mathbb{Z}$$
   が成り立つことを両方向で確かめる。
   * **（$\Leftarrow$）:** $x_1 - x_2 = n \in \mathbb{Z}$ と仮定すると $2\pi x_1 = 2\pi x_2 + 2\pi n$ であるから、既知の三角関数 $\cos, \sin$ の周期性（周期 $2\pi$）より $\cos 2\pi x_1 = \cos 2\pi x_2$ かつ $\sin 2\pi x_1 = \sin 2\pi x_2$、すなわち $f(x_1) = f(x_2)$ を得る。
   * **（$\Rightarrow$）:** $f(x_1) = f(x_2)$、すなわち $\cos 2\pi x_1 = \cos 2\pi x_2$ かつ $\sin 2\pi x_1 = \sin 2\pi x_2$ と仮定する。三角関数の加法定理および基本恒等式 $\cos^2 \theta + \sin^2 \theta = 1$ より、
     $$\cos\bigl(2\pi(x_1 - x_2)\bigr) = \cos 2\pi x_1 \cos 2\pi x_2 + \sin 2\pi x_1 \sin 2\pi x_2 = \cos^2 2\pi x_1 + \sin^2 2\pi x_1 = 1$$
     が成り立つ。既知の三角関数の性質より $\cos \theta = 1 \Leftrightarrow \exists n \in \mathbb{Z},\; \theta = 2\pi n$ であるから、ある $n \in \mathbb{Z}$ が存在して $2\pi(x_1 - x_2) = 2\pi n$、すなわち $x_1 - x_2 = n \in \mathbb{Z}$ を得る。

   したがって $f$ の[核同値関係](@prp-04-02-equivalence-basic-constructions) $R_f$ は、4.2 節（@exm-04-02-quotient-examples の (5)）で導入した $\mathbb{R} / \mathbb{Z}$ の[同値関係](@def-04-02-equivalence-relation) $x_1 \sim x_2 \Leftrightarrow x_1 - x_2 \in \mathbb{Z}$ に**完全に一致する**。

   次に、原点中心・半径 $1$ の**単位円周** $S^1 = \{(u, v) \in \mathbb{R}^2 \mid u^2 + v^2 = 1\}$ に対して $\operatorname{Im}(f) = S^1$ であることを双方向包含で確認する。
   * **（$\operatorname{Im}(f) \subseteq S^1$）:** 任意の $x \in \mathbb{R}$ に対し基本恒等式 $\cos^2 2\pi x + \sin^2 2\pi x = 1$ が成り立つから、$f(x) \in S^1$ である。
   * **（$S^1 \subseteq \operatorname{Im}(f)$）:** 任意の点 $(u, v) \in S^1$（$u^2 + v^2 = 1$）に対し、既知の三角関数の定義（単位円周上の点の偏角表示）よりある $\theta \in [0, 2\pi)$ が存在して $(u, v) = (\cos \theta, \sin \theta)$ と表される。そこで $x = \frac{\theta}{2\pi} \in \mathbb{R}$ とおけば $f(x) = (\cos \theta, \sin \theta) = (u, v)$ となり、$(u, v) \in \operatorname{Im}(f)$ である。

   以上より $\operatorname{Im}(f) = S^1$ である。よって[写像の標準分解定理](@thm-04-03-canonical-decomposition)により、
   $$\tilde{f}: \mathbb{R} / \mathbb{Z} \to S^1, \qquad \tilde{f}([x]) = (\cos 2\pi x,\; \sin 2\pi x)$$
   は well-defined な**[全単射](@def-03-03-injective-surjective-bijective)**であり、$f$ は
   $$\mathbb{R} \xrightarrow{\;\pi\text{（全射）}\;} \mathbb{R} / \mathbb{Z} \xrightarrow{\;\tilde{f}\text{（全単射）}\;} S^1 \xrightarrow{\;\iota\text{（単射）}\;} \mathbb{R}^2$$
   と[標準分解](@thm-04-03-canonical-decomposition)される。「実数直線 $\mathbb{R}$ を整数差ごとに同一視して丸めると単位円周 $S^1$ が得られる」という幾何学的な直感が、標準分解定理によって1つの厳密な[全単射](@def-03-03-injective-surjective-bijective) $\tilde{f}$ として実現されたのである。

   **【well-defined 性が破れる反例】** これに対し、同じ[商集合](@def-04-02-quotient-set) $\mathbb{R} / \mathbb{Z}$ 上で[写像](@def-03-01-map) $g: \mathbb{R} \to \mathbb{R},\; g(x) = \cos(\pi x)$ から $\bar{g}([x]) = \cos(\pi x)$ を誘導しようとすると、$0 \sim 1$（$0 - 1 = -1 \in \mathbb{Z}$）すなわち $[0] = [1]$ であるにもかかわらず $g(0) = \cos 0 = 1 \neq -1 = \cos \pi = g(1)$ となるため整合条件が破綻し、$\mathbb{R} / \mathbb{Z} \to \mathbb{R}$ の[写像](@def-03-01-map)は誘導されない。

3. **有理数構成モデルと 3.1 節反例の回収:**
   4.2 節（@exm-04-02-quotient-examples の (4)）で構成した集合 $X = \mathbb{Z} \times (\mathbb{Z} \setminus \{0\})$ と[同値関係](@def-04-02-equivalence-relation) $(a, b) \sim (c, d) \Leftrightarrow ad = bc$ を考える。
   * **3.1 節反例の回収:** [写像](@def-03-01-map) $p_1: X \to \mathbb{Z},\; p_1(a, b) = a$（分子を取り出す[第1射影](@def-03-01-basic-maps)）から[商集合](@def-04-02-quotient-set) $X / {\sim}$ 上の[写像](@def-03-01-map) $\bar{p}_1([(a, b)]) = a$ を誘導しようと試みると、$(1, 2) \sim (2, 4)$（$1 \cdot 4 = 2 \cdot 2$）であるにもかかわらず $p_1(1, 2) = 1 \neq 2 = p_1(2, 4)$ となる。すなわち $p_1$ は[同値関係](@def-04-02-equivalence-relation) $\sim$ との整合条件 @eq-04-03-compatibility を満たさないため、[商集合の普遍性](@thm-04-03-universal-property-of-quotient)により $\bar{p}_1$ は存在しない。これが 3.1 節 @exm-03-01-maps-and-non-maps の (5) で「有理数 $\frac{m}{n} \mapsto m$ は well-defined でない」と述べた現象の厳密な回収である。
   * **有理数集合 $\mathbb{Q}$ との[全単射](@def-03-03-injective-surjective-bijective):** 既知の有理数集合 $\mathbb{Q}$ への[写像](@def-03-01-map) $q: X \to \mathbb{Q},\; q(a, b) = \frac{a}{b}$ を考えると、任意の $(a, b), (c, d) \in X$ に対し $\frac{a}{b} = \frac{c}{d} \Leftrightarrow ad = bc \Leftrightarrow (a, b) \sim (c, d)$ ゆえ[核同値関係](@prp-04-02-equivalence-basic-constructions) $R_q$ は $\sim$ に一致し、さらにすべての有理数は $b \neq 0$ なる整数比 $\frac{a}{b}$ で表されるから $q$ は[全射](@def-03-03-injective-surjective-bijective)（$\operatorname{Im}(q) = \mathbb{Q}$）である。したがって[写像の標準分解定理](@thm-04-03-canonical-decomposition)（または[商集合の普遍性](@thm-04-03-universal-property-of-quotient)の (c)）により、$\tilde{q}: X / {\sim} \to \mathbb{Q},\; \tilde{q}([(a, b)]) = \frac{a}{b}$ は**[全単射](@def-03-03-injective-surjective-bijective)**である。

4. **二次関数 $f: \mathbb{R} \to \mathbb{R},\; f(x) = x^2$ の[標準分解](@thm-04-03-canonical-decomposition):**
   4.2 節（@exm-04-02-quotient-examples の (3)）で確認したとおり、[核同値関係](@prp-04-02-equivalence-basic-constructions) $R_f$ は $x_1 \sim_f x_2 \Leftrightarrow x_1^2 = x_2^2 \Leftrightarrow x_2 = \pm x_1$ であり、[商集合](@def-04-02-quotient-set)は $\mathbb{R} / R_f = \{\{0\}\} \cup \{\{x, -x\} \mid x > 0\}$ である。また[値域](@def-03-01-map)は $\operatorname{Im}(f) = \mathbb{R}_{\ge 0} = [0, \infty)$ であるから、[標準分解](@thm-04-03-canonical-decomposition) $f = \iota \circ \tilde{f} \circ \pi_{R_f}$ は
   $$\mathbb{R} \xrightarrow{\;\pi_{R_f}: x \mapsto \{x, -x\}\;} \mathbb{R} / R_f \xrightarrow{\;\tilde{f}: \{x, -x\} \mapsto x^2\;} [0, \infty) \xrightarrow{\;\iota: y \mapsto y\;} \mathbb{R}$$
   で与えられる（[全単射](@def-03-03-injective-surjective-bijective) $\tilde{f}$ の[逆写像](@def-03-03-inverses)は $\tilde{f}^{-1}(y) = \{\sqrt{y}, -\sqrt{y}\}$ である）。
:::

@exm-04-03-welldefined-and-decomposition-examples のうち、$\mathbb{R} \to \mathbb{R}/\mathbb{Z} \to S^1 \hookrightarrow \mathbb{R}^2$ の幾何学的[標準分解](@thm-04-03-canonical-decomposition)と、$\mathbb{Z}/6\mathbb{Z} \to \mathbb{Z}/2\mathbb{Z}$ および逆向きの試みによる well-defined 性の対比を @fig-04-03-concrete-quotient-maps に示す。

![R/Z から単位円周への標準分解の幾何学的イメージと、剰余類集合間の well-defined 性の比較](../../assets/figures/fig-04-03-concrete-quotient-maps.svg){#fig-04-03-concrete-quotient-maps}

<!-- FIGURE_SPEC
id: fig-04-03-concrete-quotient-maps
output: assets/figures/fig-04-03-concrete-quotient-maps.svg
type: svg
size: 960x460
description: |
  左右2パネル構成で、具体例における標準分解と well-defined 性を視覚化する。
  左パネル「(a) f(x) = (cos 2πx, sin 2πx) の標準分解：R → R/Z → S^1 ↪ R^2」:
    上段に実数直線 R（-1, 0, 1, 2 を目盛り、同値な点 -0.75, 0.25, 1.25 を青点＋破線弧で結ぶ）。
    中段左に商集合 R/Z の幾何学的イメージとして、閉区間 [0, 1]（両端 0, 1 とも塗りつぶし丸）を描き、両端 0 と 1 を「0 ~ 1（[0] = [1]）により同一視」の破線矢印で結んで丸める様子を示す（完全代表系 [0, 1) と混同しないよう「閉区間 [0, 1] の両端を同一視」と明記し、同値類 [0.25] を青丸で表示する）。
    中段右に単位円周 S^1（半径1の円、角度 2π×0.25 = π/2 の頂点 (0, 1) を青丸で表示）。
    下段右に座標平面 R^2 の枠の中に S^1 を埋め込んだ図。
    矢印: R → R/Z（緑・π：全射）、R/Z → S^1（紫・f̃：全単射）、S^1 → R^2（橙・ι：単射）。
  右パネル「(b) 剰余類集合間の well-defined 性（Z/6Z と Z/2Z）」:
    上段「○ p([a]_6) = [a]_2（well-defined・全射）」:
      左に Z/6Z の6元 [0]_6, [2]_6, [4]_6（青群）と [1]_6, [3]_6, [5]_6（緑群）を並べ、右に Z/2Z の2元 [0]_2（青）, [1]_2（緑）を配置。
      青群の3元から [0]_2 へ青矢印、緑群の3元から [1]_2 へ緑矢印を引き、「6 の倍数差 ⇒ 2 の倍数差（細分からの自然な全射）」と注記。
    下段「× [a]_2 ↦ [a]_6（well-defined でない）」:
      左に Z/2Z の1元 [0]_2 = [2]_2 = [4]_2（赤強調）を置き、右の Z/6Z 内の [0]_6, [2]_6, [4]_6 へ3本の赤破線矢印（×マーク）を伸ばし、「代表元 0, 2, 4 で行き先が分裂（一価性の破綻）」と注記。
      最下部に小さく補足「一方 [a]_2 ↦ [3a]_6 は well-defined な単射（[0]_2 ↦ [0]_6, [1]_2 ↦ [3]_6）」。
labels:
  - "(a) 標準分解 R → R / Z → S¹ ↪ R²"
  - "(b) 剰余類集合間の well-defined 性"
  - "π（全射）"
  - "f̃（全単射）"
  - "ι（単射）"
  - "Z / 6Z"
  - "Z / 2Z"
  - "○ [a]_6 ↦ [a]_2（well-defined・全射）"
  - "× [a]_2 ↦ [a]_6（well-defined でない）"
style_notes: "白背景、クリーンな学術図表スタイル。左パネルの配色を前の図（緑＝全射、紫＝全単射、橙＝単射）と統一する。"
-->

ここまで 4.2 節と本節 4.3 節を通して、[二項関係](@def-04-01-binary-relation)の2大潮流の一方である**[同値関係](@def-04-02-equivalence-relation)**の理論——[同値類](@def-04-02-equivalence-class)・[商集合](@def-04-02-quotient-set)・[分割](@def-04-02-partition)との[全単射](@def-03-03-injective-surjective-bijective)・[標準射影](@def-04-03-canonical-projection)・[普遍性](@thm-04-03-universal-property-of-quotient)・[写像の標準分解](@thm-04-03-canonical-decomposition)——を完全に確立した。次節 4.4 節では、もう一方の大きな柱である**順序関係**（[反射律](@def-04-01-fundamental-properties)・**[反対称律](@def-04-01-fundamental-properties)**・[推移律](@def-04-01-fundamental-properties)を満たす[二項関係](@def-04-01-binary-relation)）へと進み、半順序・全順序・最大/極大・上限/下限・整列集合の理論を展開する。

---

### 演習問題

1. （剰余類集合間の[写像](@def-03-01-map)の well-defined 性と[標準分解](@thm-04-03-canonical-decomposition)）自然数 $m, n \in \mathbb{N}$ と整数 $k \in \mathbb{Z}$ を固定する。
   1. 規則 $\varphi([a]_m) = [ka]_n$ によって[写像](@def-03-01-map) $\varphi: \mathbb{Z} / m\mathbb{Z} \to \mathbb{Z} / n\mathbb{Z}$ が well-defined に定まるための[必要十分条件](@def-01-02-necessary-sufficient)は、$n \mid km$（すなわち $km$ が $n$ の倍数であること）であることを証明せよ。
   2. 次の各規則が well-defined な[写像](@def-03-01-map)を定めるか判定し、[写像](@def-03-01-map)を定めるものについては単射性・全射性を調べ、[標準分解](@thm-04-03-canonical-decomposition) $\iota \circ \tilde{\varphi} \circ \pi_{R_\varphi}$ を具体的に書き下せ。
      * **(i)** $\varphi_1: \mathbb{Z} / 12\mathbb{Z} \to \mathbb{Z} / 4\mathbb{Z},\quad \varphi_1([a]_{12}) = [2a]_4$
      * **(ii)** $\varphi_2: \mathbb{Z} / 6\mathbb{Z} \to \mathbb{Z} / 6\mathbb{Z},\quad \varphi_2([a]_6) = [a^2]_6$
      * **(iii)** $\varphi_3: \mathbb{Z} / 6\mathbb{Z} \to \mathbb{Z} / 4\mathbb{Z},\quad \varphi_3([a]_6) = [a^2]_4$
      * **(iv)** $\varphi_4: \mathbb{Z} / 6\mathbb{Z} \to \mathbb{Z} / 8\mathbb{Z},\quad \varphi_4([a]_6) = [a^2]_8$

2. （有理数構成モデル上の加法と乗法の well-defined 性）集合 $X = \mathbb{Z} \times (\mathbb{Z} \setminus \{0\})$ 上の[同値関係](@def-04-02-equivalence-relation) $(a, b) \sim (c, d) \Leftrightarrow ad = bc$ による[商集合](@def-04-02-quotient-set) $X / {\sim}$ を考える。$X / {\sim}$ 上の2つの演算（加法と乗法）を、[代表元](@def-04-02-equivalence-class) $(a, b), (c, d) \in X$ を用いて
   $$[(a, b)] + [(c, d)] = \bigl[(ad + bc,\; bd)\bigr], \qquad [(a, b)] \cdot [(c, d)] = \bigl[(ac,\; bd)\bigr]$$
   によって定義したい。これらがいずれも $(X / {\sim}) \times (X / {\sim}) \to X / {\sim}$ の[写像](@def-03-01-map)として well-defined であること（特に計算結果の対が再び $X$ に属する全域性、および[代表元](@def-04-02-equivalence-class)の取り方によらない一価性の双方）を厳密に証明せよ。

3. （具体[写像](@def-03-01-map)の[標準分解](@thm-04-03-canonical-decomposition)）次の各[写像](@def-03-01-map) $f$ について、[核同値関係](@prp-04-02-equivalence-basic-constructions) $R_f$、[商集合](@def-04-02-quotient-set) $X / R_f$、[値域](@def-03-01-map) $\operatorname{Im}(f)$、および[標準分解](@thm-04-03-canonical-decomposition) $f = \iota \circ \tilde{f} \circ \pi_{R_f}$ を具体的に書き下せ。
   1. $f: \mathbb{R}^2 \to \mathbb{R},\quad f(x, y) = x^2 + y^2$
   2. $g: \mathbb{Z} \to \mathbb{Z} / 5\mathbb{Z},\quad g(n) = [n^2]_5$

4. （[商集合間の誘導写像](@cor-04-03-quotient-universal-applications)の全射性と反例）[商集合間の誘導写像](@cor-04-03-quotient-universal-applications)の設定のもと、集合 $X, Y$、[同値関係](@def-04-02-equivalence-relation) $R \in \operatorname{Eq}(X),\; S \in \operatorname{Eq}(Y)$、および $R \subseteq f^*(S)$ を満たす[写像](@def-03-01-map) $f: X \to Y$ から誘導される[写像](@def-03-01-map) $\bar{f}: X / R \to Y / S$（$\bar{f}([x]_R) = [f(x)]_S$）を考える。
   1. $f: X \to Y$ が[全射](@def-03-03-injective-surjective-bijective)でないにもかかわらず、[誘導写像](@cor-04-03-quotient-universal-applications) $\bar{f}: X / R \to Y / S$ が[全射](@def-03-03-injective-surjective-bijective)（さらには[全単射](@def-03-03-injective-surjective-bijective)）となる具体的な例を構成せよ。
   2. $\bar{f}: X / R \to Y / S$ が[全射](@def-03-03-injective-surjective-bijective)であるための[必要十分条件](@def-01-02-necessary-sufficient)は、
      $$\forall y \in Y,\; \exists x \in X,\; f(x) \mathrel{S} y$$
      （すなわち、$Y / S$ のすべての[同値類](@def-04-02-equivalence-class)が $\operatorname{Im}(f)$ と交わること）であることを証明せよ。

5. （[直積集合](@def-02-03-cartesian-product)の[商集合](@def-04-02-quotient-set)と2変数演算への応用）集合 $X$ 上の[同値関係](@def-04-02-equivalence-relation) $\sim_X$ と集合 $Y$ 上の[同値関係](@def-04-02-equivalence-relation) $\sim_Y$ に対し、[直積集合](@def-02-03-cartesian-product) $X \times Y$ 上の[同値関係](@def-04-02-equivalence-relation) $\sim$ を
   $$(x_1, y_1) \sim (x_2, y_2) \;\Longleftrightarrow\; (x_1 \sim_X x_2 \land y_1 \sim_Y y_2)$$
   によって定める（これが[同値関係](@def-04-02-equivalence-relation)であることは 4.2 節演習問題 4 の (1) で確認済みである）。
   1. [写像](@def-03-01-map) $F: X \times Y \to (X / {\sim_X}) \times (Y / {\sim_Y})$ を $F(x, y) = \bigl([x]_{\sim_X},\; [y]_{\sim_Y}\bigr)$ で定義し、[商集合の普遍性](@thm-04-03-universal-property-of-quotient)の (c)（または[写像の標準分解定理](@thm-04-03-canonical-decomposition)）を適用して、
      $$\bar{F}: (X \times Y) / {\sim} \to (X / {\sim_X}) \times (Y / {\sim_Y}), \qquad \bar{F}\bigl([(x, y)]_\sim\bigr) = \bigl([x]_{\sim_X},\; [y]_{\sim_Y}\bigr)$$
      が well-defined な**[全単射](@def-03-03-injective-surjective-bijective)**であることを証明せよ。
   2. (1) の[全単射](@def-03-03-injective-surjective-bijective) $\bar{F}$ の[逆写像](@def-03-03-inverses) $\bar{F}^{-1}$ と[商集合の普遍性](@thm-04-03-universal-property-of-quotient)を組み合わせることで、任意の集合 $Z$ と[写像](@def-03-01-map) $h: X \times Y \to Z$ が「$x_1 \sim_X x_2 \land y_1 \sim_Y y_2 \Rightarrow h(x_1, y_1) = h(x_2, y_2)$」を満たすとき、$\hat{h}([x]_{\sim_X}, [y]_{\sim_Y}) = h(x, y)$ を満たす[写像](@def-03-01-map) $\hat{h}: (X / {\sim_X}) \times (Y / {\sim_Y}) \to Z$ がただ一つ存在することを示せ。

6. （[商集合](@def-04-02-quotient-set)の[商集合](@def-04-02-quotient-set)：第三同型定理の集合論版）集合 $X$ 上の2つの[同値関係](@def-04-02-equivalence-relation) $R_1, R_2 \in \operatorname{Eq}(X)$ が $R_1 \subseteq R_2$ を満たすとする。[細分が誘導する標準的全射](@cor-04-03-quotient-universal-applications) $p: X / R_1 \to X / R_2,\; p([x]_{R_1}) = [x]_{R_2}$ の[核同値関係](@prp-04-02-equivalence-basic-constructions) $R_p \in \operatorname{Eq}(X / R_1)$ を **$R_2 / R_1$** と表記する。
   1. 任意の $x, y \in X$ に対し、
      $$[x]_{R_1} \mathrel{(R_2 / R_1)} [y]_{R_1} \;\Longleftrightarrow\; x \mathrel{R_2} y$$
      が成り立つことを示せ。
   2. [写像の標準分解定理](@thm-04-03-canonical-decomposition)を $p$ に適用することにより、
      $$\tilde{p}: (X / R_1) / (R_2 / R_1) \to X / R_2, \qquad \tilde{p}\bigl(\bigl[[x]_{R_1}\bigr]_{R_2 / R_1}\bigr) = [x]_{R_2}$$
      が well-defined な**[全単射](@def-03-03-injective-surjective-bijective)**であることを証明せよ。

::: {.callout-tip collapse="true"}
## ヒント・解答方針

**問1**

* **(1)** $f: \mathbb{Z} \to \mathbb{Z},\; f(a) = ka$ とおくと、[商集合間の誘導写像](@cor-04-03-quotient-universal-applications)より $\varphi$ が well-defined であるための[必要十分条件](@def-01-02-necessary-sufficient)は $\forall a, b \in \mathbb{Z},\; (a \equiv_m b \Rightarrow ka \equiv_n kb)$ である。
  * **（$\Rightarrow$）:** $m \equiv_m 0$（$m - 0 = m \cdot 1$）に条件を適用すると $km \equiv_n 0$、すなわちある $q \in \mathbb{Z}$ で $km = nq$ を得る。よって $n \mid km$。
  * **（$\Leftarrow$）:** $n \mid km$（すなわちある $q \in \mathbb{Z}$ で $km = nq$）と仮定する。任意の $a, b \in \mathbb{Z}$ が $a \equiv_m b$ を満たすとすると、ある $t \in \mathbb{Z}$ で $a - b = mt$ であり、$ka - kb = k(a - b) = kmt = n(qt)$（$qt \in \mathbb{Z}$）となるから $ka \equiv_n kb$ を得る。
* **(2)**
  * **(i)** $m = 12, n = 4, k = 2$ で $km = 24 = 4 \cdot 6$ ゆえ $4 \mid 24$ となり **well-defined**。[値域](@def-03-01-map)は $\operatorname{Im}(\varphi_1) = \{[0]_4, [2]_4\} \subsetneq \mathbb{Z} / 4\mathbb{Z}$（非全射）。また $[0]_{12} \neq [2]_{12}$ だが $\varphi_1([0]_{12}) = [0]_4 = \varphi_1([2]_{12})$ ゆえ非単射。[核同値関係](@prp-04-02-equivalence-basic-constructions) $R_{\varphi_1}$ の[同値類](@def-04-02-equivalence-class)は偶奇で分かれた2つ：$E_0 = \{[0]_{12}, [2]_{12}, [4]_{12}, [6]_{12}, [8]_{12}, [10]_{12}\}$ と $E_1 = \{[1]_{12}, [3]_{12}, [5]_{12}, [7]_{12}, [9]_{12}, [11]_{12}\}$。[標準分解](@thm-04-03-canonical-decomposition)は $\mathbb{Z} / 12\mathbb{Z} \xrightarrow{\pi} \{E_0, E_1\} \xrightarrow{\tilde{\varphi}_1} \{[0]_4, [2]_4\} \xrightarrow{\iota} \mathbb{Z} / 4\mathbb{Z}$（$\tilde{\varphi}_1(E_0) = [0]_4,\; \tilde{\varphi}_1(E_1) = [2]_4$）。
  * **(ii)** $a \equiv_6 b$ なら $a - b = 6t$ より $a^2 - b^2 = (a - b)(a + b) = 6t(a + b)$ ゆえ $a^2 \equiv_6 b^2$ となり **well-defined**（あるいは @exm-04-03-welldefined-and-decomposition-examples の (1) で示した乗法 $[a]_6 \cdot [a]_6 = [a^2]_6$ から直ちに分かる）。各元の値は $[0]_6 \mapsto [0]_6,\; [1]_6, [5]_6 \mapsto [1]_6,\; [2]_6, [4]_6 \mapsto [4]_6,\; [3]_6 \mapsto [3]_6$ であり、非単射かつ非全射（[値域](@def-03-01-map)は $\{[0]_6, [1]_6, [3]_6, [4]_6\}$）。[商集合](@def-04-02-quotient-set)は $\{\{[0]_6\}, \{[1]_6, [5]_6\}, \{[2]_6, [4]_6\}, \{[3]_6\}\}$ であり、$\tilde{\varphi}_2$ が各類をそれぞれ $[0]_6, [1]_6, [4]_6, [3]_6$ へ[全単射](@def-03-03-injective-surjective-bijective)で対応づけ、$\iota$ が $\mathbb{Z} / 6\mathbb{Z}$ へ埋め込む。
  * **(iii)** 任意の $a, b \in \mathbb{Z}$ に対し $a \equiv_6 b$（すなわち $a - b = 6t,\; t \in \mathbb{Z}$）と仮定すると、$a + b = 2b + 6t = 2(b + 3t)$ となるから、
    $$a^2 - b^2 = (a - b)(a + b) = 6t \cdot 2(b + 3t) = 12t(b + 3t) = 4 \cdot 3t(b + 3t)$$
    が成り立ち、つねに $a^2 \equiv_4 b^2$ である。したがって（法が $4 \nmid 6$ であるにもかかわらず）$\varphi_3$ は **well-defined である**。各元の値は $[0]_6, [2]_6, [4]_6 \mapsto [0]_4$、$[1]_6, [3]_6, [5]_6 \mapsto [1]_4$ であり、非単射・非全射（[値域](@def-03-01-map) $\{[0]_4, [1]_4\}$）。[商集合](@def-04-02-quotient-set)の2ブロック $E_0 = \{[0]_6, [2]_6, [4]_6\},\; E_1 = \{[1]_6, [3]_6, [5]_6\}$ が $\tilde{\varphi}_3$ により $[0]_4, [1]_4$ へ[全単射](@def-03-03-injective-surjective-bijective)で対応し、$\iota$ が $\mathbb{Z} / 4\mathbb{Z}$ へ埋め込む。
  * **(iv)** $2 \equiv_6 8$ すなわち $[2]_6 = [8]_6$ であるが、$2^2 = 4 \equiv_8 4$ に対し $8^2 = 64 \equiv_8 0$ であり $[4]_8 \neq [0]_8$ である。したがって $\varphi_4$ は **well-defined ではなく[写像](@def-03-01-map)を定めない**（(iii) の式 $a^2 - b^2 = 12t(b + 3t)$ はつねに $4$ の倍数にはなるが、$b = 2, t = 1$ で $60$ となり $8$ の倍数とは限らない）。

**問2**

* **全域性:** $(a, b), (c, d) \in X = \mathbb{Z} \times (\mathbb{Z} \setminus \{0\})$ より $b \neq 0$ かつ $d \neq 0$ である。整数の積の性質より $bd \neq 0$ ゆえ、$(ad + bc, bd) \in X$ かつ $(ac, bd) \in X$ である。
* **一価性（[代表元](@def-04-02-equivalence-class)非依存性）:** $(a_1, b_1) \sim (a_2, b_2)$ かつ $(c_1, d_1) \sim (c_2, d_2)$ と仮定する。すなわち $a_1 b_2 = b_1 a_2$ かつ $c_1 d_2 = d_1 c_2$ である。
  * **加法:** $(a_1 d_1 + b_1 c_1)(b_2 d_2) = (a_1 b_2)(d_1 d_2) + (b_1 b_2)(c_1 d_2) = (b_1 a_2)(d_1 d_2) + (b_1 b_2)(d_1 c_2) = (b_1 d_1)(a_2 d_2 + b_2 c_2)$ より $(a_1 d_1 + b_1 c_1, b_1 d_1) \sim (a_2 d_2 + b_2 c_2, b_2 d_2)$、よって $[(a_1 d_1 + b_1 c_1, b_1 d_1)] = [(a_2 d_2 + b_2 c_2, b_2 d_2)]$。
  * **乗法:** $(a_1 c_1)(b_2 d_2) = (a_1 b_2)(c_1 d_2) = (b_1 a_2)(d_1 c_2) = (b_1 d_1)(a_2 c_2)$ より $(a_1 c_1, b_1 d_1) \sim (a_2 c_2, b_2 d_2)$、よって $[(a_1 c_1, b_1 d_1)] = [(a_2 c_2, b_2 d_2)]$。

**問3**

* **(1)** 4.2 節 @exm-04-02-quotient-examples の (3) より、$R_f$ は $(x_1, y_1) \sim_f (x_2, y_2) \Leftrightarrow x_1^2 + y_1^2 = x_2^2 + y_2^2$、[商集合](@def-04-02-quotient-set) $\mathbb{R}^2 / R_f$ は原点 $\{(0, 0)\}$ と原点中心のすべての同心円周 $C_r = \{(x, y) \in \mathbb{R}^2 \mid x^2 + y^2 = r^2\}$（$r > 0$）からなる[集合族](@def-02-04-set-family)である。[値域](@def-03-01-map)は $\operatorname{Im}(f) = [0, \infty)$ であり、[標準分解](@thm-04-03-canonical-decomposition)は
  $$\mathbb{R}^2 \xrightarrow{\;\pi_{R_f}: (x, y) \mapsto C_{\sqrt{x^2+y^2}}\;} \mathbb{R}^2 / R_f \xrightarrow{\;\tilde{f}: C_r \mapsto r^2\;} [0, \infty) \xrightarrow{\;\iota\;} \mathbb{R}$$
  （ただし $C_0 = \{(0, 0)\}$ とする）。
* **(2)** $n \in \mathbb{Z}$ を $5$ で割った余り $0, 1, 2, 3, 4$ に対し、$n^2$ を $5$ で割った余りはそれぞれ $0, 1, 4, 4, 1$ である。したがって、
  * [核同値関係](@prp-04-02-equivalence-basic-constructions) $R_g$: $m \sim_g n \Leftrightarrow m^2 \equiv_5 n^2$（[同値類](@def-04-02-equivalence-class)は3つ：$B_0 = [0]_5$、$B_1 = [1]_5 \cup [4]_5$、$B_4 = [2]_5 \cup [3]_5$）。
  * [商集合](@def-04-02-quotient-set): $\mathbb{Z} / R_g = \{B_0, B_1, B_4\}$。[値域](@def-03-01-map): $\operatorname{Im}(g) = \{[0]_5, [1]_5, [4]_5\} \subsetneq \mathbb{Z} / 5\mathbb{Z}$。
  * [標準分解](@thm-04-03-canonical-decomposition): $\mathbb{Z} \xrightarrow{\pi_{R_g}} \{B_0, B_1, B_4\} \xrightarrow{\tilde{g}} \{[0]_5, [1]_5, [4]_5\} \xrightarrow{\iota} \mathbb{Z} / 5\mathbb{Z}$（$\tilde{g}(B_0) = [0]_5,\; \tilde{g}(B_1) = [1]_5,\; \tilde{g}(B_4) = [4]_5$）。

**問4**

* **(1)** たとえば $X = \{0, 1\},\; Y = \mathbb{Z},\; R = \Delta_X,\; S = R_{\equiv_2}$ とし、[包含写像](@def-03-01-basic-maps) $f: \{0, 1\} \to \mathbb{Z},\; f(x) = x$ を考える。$f$ は[値域](@def-03-01-map) $\{0, 1\} \subsetneq \mathbb{Z}$ ゆえ明らかに[全射](@def-03-03-injective-surjective-bijective)ではないが、$R = \Delta_X = f^*(R_{\equiv_2})$ かつ $\bar{f}(\{0\}) = [0]_2,\; \bar{f}(\{1\}) = [1]_2$ となるため、$\bar{f}: X / \Delta_X \to \mathbb{Z} / 2\mathbb{Z}$ は[全単射](@def-03-03-injective-surjective-bijective)である（一般に、[完全代表系](@def-04-02-quotient-set) $S_0 \subsetneq Y$ からの[包含写像](@def-03-01-basic-maps) $\iota: S_0 \to Y$ をとればつねに同じ現象が起きる）。
* **(2)** $\bar{f}: X / R \to Y / S$ が[全射](@def-03-03-injective-surjective-bijective)であることは、「任意の $D \in Y / S$ に対し、ある $C \in X / R$ が存在して $\bar{f}(C) = D$」と同値である。任意の $D \in Y / S$ は $D = [y]_S$（$y \in Y$）、任意の $C \in X / R$ は $C = [x]_R$（$x \in X$）と表されるから、これは
  $$\forall y \in Y,\; \exists x \in X,\; [f(x)]_S = [y]_S$$
  と同値である。[同値類の基本性質](@thm-04-02-equivalence-class-properties) (2) より $[f(x)]_S = [y]_S \Leftrightarrow f(x) \mathrel{S} y$ であるから、主張の[必要十分条件](@def-01-02-necessary-sufficient)を得る（また $[y]_S \cap \operatorname{Im}(f) \neq \emptyset \Leftrightarrow \exists x \in X,\; f(x) \in [y]_S \Leftrightarrow \exists x \in X,\; f(x) \mathrel{S} y$）。

**問5**

* **(1)** 直積上の[同値関係](@def-04-02-equivalence-relation) $\sim$ を[部分集合](@def-02-01-subset) $R \subseteq (X \times Y) \times (X \times Y)$ で表す。[写像](@def-03-01-map) $F: X \times Y \to (X / {\sim_X}) \times (Y / {\sim_Y}),\; F(x, y) = ([x]_{\sim_X}, [y]_{\sim_Y})$ について、
  * **[核同値関係](@prp-04-02-equivalence-basic-constructions) $R_F$:** [順序対の相等条件](@thm-02-03-ordered-pair-equality)および[同値類の基本性質](@thm-04-02-equivalence-class-properties) (2) より、
    $$F(x_1, y_1) = F(x_2, y_2) \;\Leftrightarrow\; ([x_1]_{\sim_X} = [x_2]_{\sim_X} \land [y_1]_{\sim_Y} = [y_2]_{\sim_Y}) \;\Leftrightarrow\; (x_1 \sim_X x_2 \land y_1 \sim_Y y_2) \;\Leftrightarrow\; (x_1, y_1) \sim (x_2, y_2)$$
    ゆえ $R_F = R$ である。
  * **全射性:** 任意の $(C, D) \in (X / {\sim_X}) \times (Y / {\sim_Y})$ に対し、ある $x \in X,\; y \in Y$ で $C = [x]_{\sim_X},\; D = [y]_{\sim_Y}$ と書けるから $F(x, y) = (C, D)$。
  よって[商集合の普遍性](@thm-04-03-universal-property-of-quotient)の (c) より $\bar{F}: (X \times Y) / {\sim} \to (X / {\sim_X}) \times (Y / {\sim_Y})$ は well-defined な[全単射](@def-03-03-injective-surjective-bijective)である。
* **(2)** 仮定「$x_1 \sim_X x_2 \land y_1 \sim_Y y_2 \Rightarrow h(x_1, y_1) = h(x_2, y_2)$」はまさに $R \subseteq R_h$ を意味する。よって[商集合の普遍性](@thm-04-03-universal-property-of-quotient)により $\bar{h} \circ \pi_\sim = h$ を満たす[写像](@def-03-01-map) $\bar{h}: (X \times Y) / {\sim} \to Z$ がただ一つ存在する。そこで $\hat{h} = \bar{h} \circ \bar{F}^{-1}: (X / {\sim_X}) \times (Y / {\sim_Y}) \to Z$ とおくと、任意の $(x, y) \in X \times Y$ に対し $\bar{F}^{-1}([x]_{\sim_X}, [y]_{\sim_Y}) = [(x, y)]_\sim$ より $\hat{h}([x]_{\sim_X}, [y]_{\sim_Y}) = \bar{h}([(x, y)]_\sim) = h(x, y)$ を満たす。一意性も、$\hat{h}'([x]_{\sim_X}, [y]_{\sim_Y}) = h(x, y)$ を満たす任意の $\hat{h}'$ に対し $\hat{h}' \circ \bar{F} \circ \pi_\sim = \hat{h}' \circ F = h$ となるため普遍性の一意性から $\hat{h}' \circ \bar{F} = \bar{h}$、すなわち $\hat{h}' = \bar{h} \circ \bar{F}^{-1} = \hat{h}$ を得る（$\mathbb{Z} / m\mathbb{Z}$ の加法・乗法や問2の有理数モデルの加法・乗法の well-defined 性は、まさにこの主張の具体例である）。

**問6**

* **(1)** [核同値関係の定義](@eq-04-02-kernel-relation)、$p$ の定義（$p([x]_{R_1}) = [x]_{R_2}$）、および[同値類の基本性質](@thm-04-02-equivalence-class-properties) (2) を順に適用すると、任意の $x, y \in X$ に対し、
  $$[x]_{R_1} \mathrel{(R_2 / R_1)} [y]_{R_1} \;\Longleftrightarrow\; p\bigl([x]_{R_1}\bigr) = p\bigl([y]_{R_1}\bigr) \;\Longleftrightarrow\; [x]_{R_2} = [y]_{R_2} \;\Longleftrightarrow\; x \mathrel{R_2} y$$
  を得る。
* **(2)** [細分が誘導する標準的全射](@cor-04-03-quotient-universal-applications)より $p: X / R_1 \to X / R_2$ は[全射](@def-03-03-injective-surjective-bijective)であるから $\operatorname{Im}(p) = X / R_2$ である。したがって $p$ に[写像の標準分解定理](@thm-04-03-canonical-decomposition)を適用すると、[核同値関係](@prp-04-02-equivalence-basic-constructions) $R_p = R_2 / R_1$ による[商集合](@def-04-02-quotient-set) $(X / R_1) / (R_2 / R_1)$ から $\operatorname{Im}(p) = X / R_2$ への[写像](@def-03-01-map)
  $$\tilde{p}: (X / R_1) / (R_2 / R_1) \to X / R_2, \qquad \tilde{p}\bigl(\bigl[[x]_{R_1}\bigr]_{R_2 / R_1}\bigr) = p\bigl([x]_{R_1}\bigr) = [x]_{R_2}$$
  が well-defined な**[全単射](@def-03-03-injective-surjective-bijective)**であることが直ちに従う（なお、代数学では群や環の商構造に対してこれと同じ対応が「第三同型定理」として現れる）。
:::
