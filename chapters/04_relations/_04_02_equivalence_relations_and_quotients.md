## 同値関係と商集合

### 導入

前節 4.1 節では、[集合](@def-02-01-set-and-membership) $X$ 上の[二項関係](@def-04-01-binary-relation) $R \subseteq X \times X$ に対し、4つの基本性質——**[反射律](@def-04-01-fundamental-properties)・[対称律](@def-04-01-fundamental-properties)・[反対称律](@def-04-01-fundamental-properties)・[推移律](@def-04-01-fundamental-properties)**——を導入した。さらに[対称律と反対称律が両立する関係](@cor-04-01-symmetric-and-antisymmetric)によって、[反射律](@def-04-01-fundamental-properties)・[対称律](@def-04-01-fundamental-properties)・[反対称律](@def-04-01-fundamental-properties)を同時に満たす関係は[対角集合](@def-04-01-special-relations) $\Delta_X$（等号関係）ただ1つに限られることを確認した。

したがって、等号 $=$ を一般化して「対象どうしをある観点のもとで『同じ仲間』とみなす」仕組みを抽象化するには、[反射律](@def-04-01-fundamental-properties)・[推移律](@def-04-01-fundamental-properties)に**[対称律](@def-04-01-fundamental-properties)**を加えた3公理を課すのが自然である。このように定義される[二項関係](@def-04-01-binary-relation)が**同値関係**（equivalence relation）である。たとえば、整数を $m$ で割った余りが等しいという合同関係 $\equiv_m$ や、同じ値を与える[写像](@def-03-01-map)の入力どうしを同一視する関係は、いずれも元の細かな違いを捨象して共通の性質でグループ分けを行う働きをもつ。

本節では、同値関係から生まれる集合論的構造を次の3つの柱に沿って厳密に展開する。

1. **同値関係と基本構成:** 同値関係を定義し、[制限](@def-04-01-relation-operations)・[共通部分](@def-02-04-general-union-intersection)・[写像](@def-03-01-map)による引き戻し（特に核同値関係）・最小の同値関係（同値閉包）といった基本構成を確立する。
2. **同値類と商集合:** 互いに同値な元を集めた**同値類**の基本定理を証明し、同値類全体を元とする新しい[集合](@def-02-01-set-and-membership)——**商集合**——と**完全代表系**を導入する。
3. **集合の分割との[全単射](@def-03-03-injective-surjective-bijective)対応と細分:** 「[集合](@def-02-01-set-and-membership)を空でない[互いに素](@def-02-02-union-intersection)なブロックに分ける」という**分割**の概念を定式化し、[集合](@def-02-01-set-and-membership) $X$ 上の同値関係全体の[集合](@def-02-01-set-and-membership)と分割全体の[集合](@def-02-01-set-and-membership)の間に厳密な**[全単射](@def-03-03-injective-surjective-bijective)**が存在すること（同値関係と分割の基本定理）、および同値関係の包含が分割の**細分**に対応することを証明する。

本節で確立する同値類・商集合・[ファイバー](@def-03-02-image-and-preimage)分解の理論は、次節 4.3 節における「商集合の普遍性と写像の標準分解」の直接の土台となる。

---

### 同値関係の定義と基本構成

まず、同値関係および[集合](@def-02-01-set-and-membership) $X$ 上の同値関係全体の[集合](@def-02-01-set-and-membership)を厳密に定義する。

::: {#def-04-02-equivalence-relation}
## 同値関係
[集合](@def-02-01-set-and-membership) $X$ 上の[二項関係](@def-04-01-binary-relation) $R \subseteq X \times X$ が、**[反射律](@def-04-01-fundamental-properties)・[対称律](@def-04-01-fundamental-properties)・[推移律](@def-04-01-fundamental-properties)**の3つすべてを満たすとき、$R$ を $X$ 上の**同値関係**（equivalence relation）という。すなわち、次の3条件が成り立つことをいう。

1. **[反射律](@def-04-01-fundamental-properties):** $\forall x \in X,\; x \mathrel{R} x$
2. **[対称律](@def-04-01-fundamental-properties):** $\forall x, y \in X,\; (x \mathrel{R} y \Rightarrow y \mathrel{R} x)$
3. **[推移律](@def-04-01-fundamental-properties):** $\forall x, y, z \in X,\; ((x \mathrel{R} y \land y \mathrel{R} z) \Rightarrow x \mathrel{R} z)$

同値関係を中置記号 $\sim$ で表すことも多く、$(x, y) \in R$ を $x \sim y$（「$x$ と $y$ は同値である」）、否定 $(x, y) \notin R$ を $x \not\sim y$ と書く。

また、[集合](@def-02-01-set-and-membership) $X$ 上の同値関係全体の[集合](@def-02-01-set-and-membership)を $\operatorname{Eq}(X)$ と書き、[べき集合](@def-02-03-power-set) $\mathcal{P}(X \times X)$ の[部分集合](@def-02-01-subset)として
$$\operatorname{Eq}(X) = \bigl\{R \in \mathcal{P}(X \times X) \;\big|\; R \text{ は } X \text{ 上の同値関係である}\bigr\}$$ {#eq-04-02-eq-set}
と定義する。
:::

4.1 節の[基本性質の集合論的特徴づけ](@thm-04-01-set-theoretic-characterization)によれば、[二項関係](@def-04-01-binary-relation) $R \subseteq X \times X$ が $X$ 上の[同値関係](@def-04-02-equivalence-relation)であることは、集合論的関係式
$$\Delta_X \subseteq R, \qquad R^{-1} = R, \qquad R \circ R \subseteq R$$ {#eq-04-02-eq-char}
の3つが同時に成り立つことと[同値](@def-01-01-biconditional)である（なお、$\Delta_X \subseteq R$ と $R \circ R \subseteq R$ の下では[関係の合成の単位律](@eq-04-01-rel-identity)と[単調性](@prp-04-01-relation-operation-properties)より $R = \Delta_X \circ R \subseteq R \circ R \subseteq R$ ゆえ、実は $R \circ R = R$ も成り立つ）。

::: {.callout-note}
## 境界ケース：$X = \emptyset$ 上の同値関係
台集合が[空集合](@def-02-01-empty-set) $X = \emptyset$ のとき、$X \times X = \emptyset$ の[部分集合](@def-02-01-subset)は[空関係](@def-04-01-special-relations) $R = \emptyset$ ただ1つである。4.1 節の @exm-04-01-pitfalls-and-independence の (2) で確認したとおり、$X = \emptyset$ 上の[空関係](@def-04-01-special-relations) $\emptyset$ は[反射律](@def-04-01-fundamental-properties)・[対称律](@def-04-01-fundamental-properties)・[推移律](@def-04-01-fundamental-properties)のすべてを[空虚な真](@prp-02-01-vacuous-quantifiers)として満たすため、[同値関係](@def-04-02-equivalence-relation)である。したがって $\operatorname{Eq}(\emptyset) = \{\emptyset\}$ である（[空集合](@def-02-01-empty-set)ではなく単元集合であることに注意せよ）。
:::

次に、与えられた[集合](@def-02-01-set-and-membership)・[同値関係](@def-04-02-equivalence-relation)・[写像](@def-03-01-map)から新たな[同値関係](@def-04-02-equivalence-relation)を作り出す4つの基本構成をまとめて証明しておこう。特に (3) の[写像](@def-03-01-map)による引き戻しと核同値関係は、4.3 節の写像の標準分解で中心的な役割を果たす。

::: {#prp-04-02-equivalence-basic-constructions}
## 同値関係の基本構成と保存則
任意の[集合](@def-02-01-set-and-membership) $X$ に対し、以下が成り立つ。

1. **最小・最大の[同値関係](@def-04-02-equivalence-relation):** [対角集合](@def-04-01-special-relations) $\Delta_X$ および[全関係](@def-04-01-special-relations) $X \times X$ はいずれも $X$ 上の[同値関係](@def-04-02-equivalence-relation)であり、任意の $R \in \operatorname{Eq}(X)$ に対して
   $$\Delta_X \subseteq R \subseteq X \times X$$
   が成り立つ。
2. **[制限](@def-04-01-relation-operations)と[共通部分](@def-02-04-general-union-intersection)による保存:**
   * $R \in \operatorname{Eq}(X)$ および任意の[部分集合](@def-02-01-subset) $A \subseteq X$ に対し、[制限](@def-04-01-relation-operations) $R\vert_A = R \cap (A \times A)$ は $A$ 上の[同値関係](@def-04-02-equivalence-relation)である。
   * 空でない添字集合 $\Lambda \neq \emptyset$ 上の[同値関係](@def-04-02-equivalence-relation)の族 $(R_\lambda)_{\lambda \in \Lambda}$（各 $\lambda \in \Lambda$ で $R_\lambda \in \operatorname{Eq}(X)$）に対し、[共通部分](@def-02-04-general-union-intersection) $\bigcap_{\lambda \in \Lambda} R_\lambda$ は $X$ 上の[同値関係](@def-04-02-equivalence-relation)である。
3. **[写像](@def-03-01-map)による引き戻しと核同値関係:** [写像](@def-03-01-map) $f: X \to Y$ と $Y$ 上の[同値関係](@def-04-02-equivalence-relation) $S \in \operatorname{Eq}(Y)$ に対し、$X$ 上の[二項関係](@def-04-01-binary-relation)（$f$ による $S$ の引き戻し）
   $$f^*(S) = \bigl\{(x_1, x_2) \in X \times X \;\big|\; f(x_1) \mathrel{S} f(x_2)\bigr\}$$
   は $X$ 上の[同値関係](@def-04-02-equivalence-relation)である。特に $S = \Delta_Y$ とおいた[二項関係](@def-04-01-binary-relation)
   $$R_f = f^*(\Delta_Y) = \bigl\{(x_1, x_2) \in X \times X \;\big|\; f(x_1) = f(x_2)\bigr\}$$ {#eq-04-02-kernel-relation}
   は $X$ 上の[同値関係](@def-04-02-equivalence-relation)である（$R_f$ を[写像](@def-03-01-map) $f$ の定める[同値関係](@def-04-02-equivalence-relation)、あるいは**核同値関係** kernel equivalence relation といい、中置記法では $x_1 \sim_f x_2 \Leftrightarrow f(x_1) = f(x_2)$ と書く）。
4. **同値閉包の存在と一意性:** [集合](@def-02-01-set-and-membership) $X$ 上の任意の[二項関係](@def-04-01-binary-relation) $R \subseteq X \times X$ に対し、$R$ を含む最小の[同値関係](@def-04-02-equivalence-relation) $\overline{R} \in \operatorname{Eq}(X)$——すなわち
   $$R \subseteq \overline{R}, \qquad \forall E \in \operatorname{Eq}(X),\; \bigl(R \subseteq E \Rightarrow \overline{R} \subseteq E\bigr)$$
   を満たす[同値関係](@def-04-02-equivalence-relation) $\overline{R}$——がただ一つ存在し、
   $$\overline{R} = \bigcap \bigl\{E \in \operatorname{Eq}(X) \;\big|\; R \subseteq E\bigr\}$$ {#eq-04-02-equivalence-closure}
   で与えられる（$\overline{R}$ を $R$ によって生成される[同値関係](@def-04-02-equivalence-relation)、あるいは $R$ の**同値閉包** equivalence closure という）。
:::

::: {.proof}
**(1)** [関係操作の基本性質](@prp-04-01-relation-operation-properties)の (1)・(2) より、$\Delta_X$ については $\Delta_X \subseteq \Delta_X$、$\Delta_X^{-1} = \Delta_X$、$\Delta_X \circ \Delta_X = \Delta_X \subseteq \Delta_X$ が成り立つ。また $X \times X$ については $\Delta_X \subseteq X \times X$、$(X \times X)^{-1} = X \times X$、および定義より $(X \times X) \circ (X \times X) \subseteq X \times X$ が成り立つ。よって @eq-04-02-eq-char（[基本性質の集合論的特徴づけ](@thm-04-01-set-theoretic-characterization)）により $\Delta_X, X \times X \in \operatorname{Eq}(X)$ である。さらに任意の $R \in \operatorname{Eq}(X)$ に対し、[反射律の集合論的特徴づけ](@thm-04-01-set-theoretic-characterization)より $\Delta_X \subseteq R$、[二項関係の定義](@def-04-01-binary-relation)より $R \subseteq X \times X$ である。

**(2)** [基本性質の保存則](@prp-04-01-preservation-of-properties)の (2)・(3) を[反射律](@def-04-01-fundamental-properties)・[対称律](@def-04-01-fundamental-properties)・[推移律](@def-04-01-fundamental-properties)の3性質に適用することで直ちに従う。

**(3)** $f^*(S)$ が[反射律](@def-04-01-fundamental-properties)・[対称律](@def-04-01-fundamental-properties)・[推移律](@def-04-01-fundamental-properties)を満たすことを直接確かめる（なお $X = \emptyset$ のときは3条件とも[空虚な真](@prp-02-01-vacuous-quantifiers)として成り立つ）。

* **[反射律](@def-04-01-fundamental-properties):** 任意の $x \in X$ に対し $f(x) \in Y$ であるから、$S$ の[反射律](@def-04-01-fundamental-properties)より $f(x) \mathrel{S} f(x)$ が成り立ち、$(x, x) \in f^*(S)$ である。
* **[対称律](@def-04-01-fundamental-properties):** 任意の $x_1, x_2 \in X$ に対し $(x_1, x_2) \in f^*(S)$ と仮定すると $f(x_1) \mathrel{S} f(x_2)$ であり、$S$ の[対称律](@def-04-01-fundamental-properties)より $f(x_2) \mathrel{S} f(x_1)$、よって $(x_2, x_1) \in f^*(S)$ である。
* **[推移律](@def-04-01-fundamental-properties):** 任意の $x_1, x_2, x_3 \in X$ に対し $(x_1, x_2) \in f^*(S)$ かつ $(x_2, x_3) \in f^*(S)$ と仮定すると、$f(x_1) \mathrel{S} f(x_2)$ かつ $f(x_2) \mathrel{S} f(x_3)$ である。$S$ の[推移律](@def-04-01-fundamental-properties)より $f(x_1) \mathrel{S} f(x_3)$、よって $(x_1, x_3) \in f^*(S)$ である。

後半は (1) より $\Delta_Y \in \operatorname{Eq}(Y)$ であり、[対角集合の定義](@eq-04-01-diagonal)より $f(x_1) \mathrel{\Delta_Y} f(x_2) \Leftrightarrow f(x_1) = f(x_2)$ であるから直ちに従う。

**(4)** $\mathcal{E}_R = \{E \in \operatorname{Eq}(X) \mid R \subseteq E\} \subseteq \operatorname{Eq}(X)$ とおく。まず (1) より $X \times X \in \operatorname{Eq}(X)$ かつ $R \subseteq X \times X$ であるから、$X \times X \in \mathcal{E}_R$ であり、したがって[集合族](@def-02-04-set-family) $\mathcal{E}_R$ は**空でない**（$\mathcal{E}_R \neq \emptyset$）。よって $\Lambda = \mathcal{E}_R$、$R_E = E$ として (2) を適用すると、$\overline{R} = \bigcap \mathcal{E}_R \in \operatorname{Eq}(X)$ を得る。

次に最小性を示す。すべての $E \in \mathcal{E}_R$ に対して $R \subseteq E$ が成り立つから、[一般の共通部分の最大性](@prp-02-04-basic-properties)により $R \subseteq \bigcap \mathcal{E}_R = \overline{R}$ である。逆に、$R \subseteq E$ を満たす任意の $E \in \operatorname{Eq}(X)$ をとると定義より $E \in \mathcal{E}_R$ であるから、[一般の共通部分の包含](@prp-02-04-basic-properties)により $\overline{R} = \bigcap \mathcal{E}_R \subseteq E$ が成り立つ。

最後に一意性を示す。$E_1, E_2 \in \operatorname{Eq}(X)$ がともに同じ条件を満たすとすると、$R \subseteq E_2$ と $E_1$ の最小性から $E_1 \subseteq E_2$ が成り立ち、同様に $R \subseteq E_1$ と $E_2$ の最小性から $E_2 \subseteq E_1$ が成り立つ。よって[包含関係の反対称律](@prp-02-01-inclusion-properties)により $E_1 = E_2$ である。
:::

::: {.callout-note}
## 同値関係の和集合について
[同値関係の保存則](@prp-04-02-equivalence-basic-constructions)が示すように、[同値関係](@def-04-02-equivalence-relation)の**[共通部分](@def-02-04-general-union-intersection)**はつねに[同値関係](@def-04-02-equivalence-relation)になる。一方、4.1 節の補足でも注意したとおり、2つの[同値関係](@def-04-02-equivalence-relation) $R_1, R_2 \in \operatorname{Eq}(X)$ の**[和集合](@def-02-02-union-intersection)** $R_1 \cup R_2$ は、[反射律](@def-04-01-fundamental-properties)と[対称律](@def-04-01-fundamental-properties)は満たすものの**[推移律](@def-04-01-fundamental-properties)を一般には満たさない**（具体反例は演習問題 4 で扱う）。$R_1$ と $R_2$ の両方を含む最小の[同値関係](@def-04-02-equivalence-relation)がほしい場合は、単純な[和集合](@def-02-02-union-intersection)ではなく @eq-04-02-equivalence-closure による[同値閉包](@prp-04-02-equivalence-basic-constructions) $\overline{R_1 \cup R_2}$ をとる必要がある。
:::

---

### 同値類と商集合

[集合](@def-02-01-set-and-membership) $X$ 上に[同値関係](@def-04-02-equivalence-relation)が与えられたとき、各元 $x \in X$ に対して「$x$ と同値な元すべて」を集めてできる[部分集合](@def-02-01-subset)を定義しよう。

::: {#def-04-02-equivalence-class}
## 同値類と代表元
[集合](@def-02-01-set-and-membership) $X$ 上の[同値関係](@def-04-02-equivalence-relation) $R \in \operatorname{Eq}(X)$ と元 $x \in X$ に対し、$X$ の[部分集合](@def-02-01-subset)
$$[x]_R = \bigl\{y \in X \;\big|\; x \mathrel{R} y\bigr\} \subseteq X$$ {#eq-04-02-equivalence-class}
を、$R$ に関する $x$ の**同値類**（equivalence class）という。また、元 $x$ を同値類 $[x]_R$ の**代表元**（representative）という。

[同値関係](@def-04-02-equivalence-relation)を中置記号 $\sim$ で表すときは $[x]_\sim = \{y \in X \mid x \sim y\}$ と書き、文脈から[同値関係](@def-04-02-equivalence-relation)が明らかなときは添字を省略して単に $[x]$ と書く（特に法 $m$ の合同関係 $\equiv_m$ に対しては $[a]_m$ とも書く）。なお、[対称律](@eq-04-01-symmetric)により任意の $y \in X$ で $x \mathrel{R} y \Leftrightarrow y \mathrel{R} x$ が成り立つため、$[x]_R = \{y \in X \mid y \mathrel{R} x\}$ とも書ける。
:::

[同値類](@def-04-02-equivalence-class)は、[同値関係](@def-04-02-equivalence-relation)の3公理（[反射律](@def-04-01-fundamental-properties)・[対称律](@def-04-01-fundamental-properties)・[推移律](@def-04-01-fundamental-properties)）をすべて使うことで、驚くほど整然とした性質——**「2つの[同値類](@def-04-02-equivalence-class)は完全に一致するか、完全に交わらないかのいずれか一方しかない」**——を満たす。これを次の基本定理として証明しよう。

::: {#thm-04-02-equivalence-class-properties}
## 同値類の基本定理
[集合](@def-02-01-set-and-membership) $X$ 上の[同値関係](@def-04-02-equivalence-relation) $R \in \operatorname{Eq}(X)$ に対し、以下が成り立つ。

1. 任意の $x \in X$ に対し、$x \in [x]_R$（特に $[x]_R \neq \emptyset$）。
2. 任意の $x, y \in X$ に対し、次の4つの条件は互いに[同値](@def-01-01-biconditional)である。
   $$x \mathrel{R} y \;\Longleftrightarrow\; y \in [x]_R \;\Longleftrightarrow\; x \in [y]_R \;\Longleftrightarrow\; [x]_R = [y]_R$$ {#eq-04-02-class-equality}
3. 任意の $x, y \in X$ に対し、$[x]_R \cap [y]_R \neq \emptyset \;\Longleftrightarrow\; [x]_R = [y]_R$。
   [対偶](@thm-01-02-contrapositive)をとれば、$[x]_R \neq [y]_R \;\Longrightarrow\; [x]_R \cap [y]_R = \emptyset$ である。
4. $\displaystyle \bigcup_{x \in X} [x]_R = X$。
:::

::: {.proof}
**(1)** 任意の $x \in X$ をとる。$R$ の[反射律](@def-04-01-fundamental-properties)より $x \mathrel{R} x$ が成り立つから、[同値類の定義](@def-04-02-equivalence-class)（@eq-04-02-equivalence-class）より $x \in [x]_R$ である。したがって[空集合の定義](@def-02-01-empty-set)より $[x]_R \neq \emptyset$ である。

**(2)** 任意の $x, y \in X$ をとり、4条件をそれぞれ (a) $x \mathrel{R} y$、(b) $y \in [x]_R$、(c) $x \in [y]_R$、(d) $[x]_R = [y]_R$ とおく。

* **(a) $\Leftrightarrow$ (b):** @eq-04-02-equivalence-class の定義そのものである。
* **(a) $\Leftrightarrow$ (c):** $R$ の[対称律](@def-04-01-fundamental-properties)より $x \mathrel{R} y \Leftrightarrow y \mathrel{R} x$ であり、@eq-04-02-equivalence-class より $y \mathrel{R} x \Leftrightarrow x \in [y]_R$ である。
* **(d) $\Rightarrow$ (c):** $[x]_R = [y]_R$ と仮定する。(1) より $x \in [x]_R$ であるから $x \in [y]_R$ を得る。
* **(a) $\Rightarrow$ (d):** $x \mathrel{R} y$ と仮定し、[包含関係の反対称律](@prp-02-01-inclusion-properties)により双方向包含を示す。
  * **$[x]_R \subseteq [y]_R$:** 任意の $z \in [x]_R$ をとると、定義より $x \mathrel{R} z$ である。仮定 $x \mathrel{R} y$ に[対称律](@def-04-01-fundamental-properties)を適用すると $y \mathrel{R} x$ を得る。よって $y \mathrel{R} x \land x \mathrel{R} z$ に[推移律](@def-04-01-fundamental-properties)を適用すると $y \mathrel{R} z$、すなわち $z \in [y]_R$ である。
  * **$[y]_R \subseteq [x]_R$:** 任意の $z \in [y]_R$ をとると、定義より $y \mathrel{R} z$ である。仮定 $x \mathrel{R} y$ と $y \mathrel{R} z$ に[推移律](@def-04-01-fundamental-properties)を適用すると $x \mathrel{R} z$、すなわち $z \in [x]_R$ である。

  以上より $[x]_R = [y]_R$ を得る。これで (a) $\Leftrightarrow$ (b)、(a) $\Leftrightarrow$ (c)、および (a) $\Rightarrow$ (d) $\Rightarrow$ (c) $\Rightarrow$ (a) がすべて示され、4条件は互いに[同値](@def-01-01-biconditional)である。

**(3)** 任意の $x, y \in X$ をとる。

* **（$\Leftarrow$）:** $[x]_R = [y]_R$ と仮定すると、(1) より $x \in [x]_R$ かつ $x \in [y]_R$ であるから $x \in [x]_R \cap [y]_R$、よって $[x]_R \cap [y]_R \neq \emptyset$ である。
* **（$\Rightarrow$）:** $[x]_R \cap [y]_R \neq \emptyset$ と仮定する。ある $z \in [x]_R \cap [y]_R$ が存在し、[共通部分の定義](@def-02-02-union-intersection)と @eq-04-02-equivalence-class より $x \mathrel{R} z$ かつ $y \mathrel{R} z$ が成り立つ。$y \mathrel{R} z$ に[対称律](@def-04-01-fundamental-properties)を適用して $z \mathrel{R} y$ を得、$x \mathrel{R} z \land z \mathrel{R} y$ に[推移律](@def-04-01-fundamental-properties)を適用すると $x \mathrel{R} y$ を得る。したがって (2) より $[x]_R = [y]_R$ である。

後半の主張は「$[x]_R \cap [y]_R \neq \emptyset \Rightarrow [x]_R = [y]_R$」の[対偶](@thm-01-02-contrapositive)そのものである。

**(4)** 各 $x \in X$ に対し $[x]_R \subseteq X$ であるから、[一般の和集合の最小性](@prp-02-04-basic-properties)（$X = \emptyset$ のときは[空な添字集合に対する和集合](@prp-02-04-empty-index)より $\bigcup_{x \in \emptyset} [x]_R = \emptyset \subseteq \emptyset$）によって
$$\bigcup_{x \in X} [x]_R \subseteq X$$
が成り立つ。逆に、任意の $z \in X$ をとると (1) より $z \in [z]_R$ であるから、$\exists x \in X,\; z \in [x]_R$（$x = z$ を選べばよい）が成り立ち、[一般の和集合の定義](@def-02-04-general-union-intersection)より $z \in \bigcup_{x \in X} [x]_R$ を得る。ゆえに $X \subseteq \bigcup_{x \in X} [x]_R$ であり、[双方向包含](@prp-02-01-inclusion-properties)によって $\bigcup_{x \in X} [x]_R = X$ を得る。
:::

::: {.callout-note}
## 重要注意：代表元の非一意性と集合の階層（$\in$ と $\subseteq$）
[同値類](@def-04-02-equivalence-class)を扱ううえで、次の2点は初学者にとって最重要の勘所である。

1. **[代表元](@def-04-02-equivalence-class)は[同値類](@def-04-02-equivalence-class)から一意に定まるとは限らない（[同値類](@def-04-02-equivalence-class)の表示の非一意性）:** [同値類の基本定理](@thm-04-02-equivalence-class-properties)が示すとおり、[同値類](@def-04-02-equivalence-class) $[x]_R$ の記号には元 $x$ が現れているが、$x \mathrel{R} y$ を満たす任意の元 $y \in [x]_R$ を[代表元](@def-04-02-equivalence-class)に選んでも、[集合](@def-02-01-set-and-membership)としては $[x]_R = [y]_R$ と**完全に同一の[同値類](@def-04-02-equivalence-class)**を表す。単元集合からなる[同値類](@def-04-02-equivalence-class)（$[x]_R = \{x\}$）では[代表元](@def-04-02-equivalence-class)は $x$ ただ1つに限られるが、2個以上の元を含む[同値類](@def-04-02-equivalence-class)では $x \neq y$ であっても $[x]_R = [y]_R$ となり、異なる[代表元](@def-04-02-equivalence-class)による複数の表示が生じる（たとえば法 $3$ の合同では $[1]_3 = [4]_3 = [-2]_3 = \{\dots, -2, 1, 4, 7, \dots\}$ である）。この「一般には[代表元](@def-04-02-equivalence-class)が一意に定まらない」という事実は、次節 4.3 節で商集合上に[写像](@def-03-01-map)や演算を定義する際の **well-defined 性** の本質的な動機となる。
2. **階層の厳密な区別:** 任意の $x \in X$ と[同値類](@def-04-02-equivalence-class) $[x]_R$、さらに直後で定義する商集合 $X / R$ の間には、2.1 節（@fig-02-01-subset-and-membership）で学んだ3段階の帰属・包含の階層がある。
   * $x \in X$（$x$ は台集合 $X$ の元）、$x \in [x]_R$（$x$ は[同値類](@def-04-02-equivalence-class) $[x]_R$ の元）
   * $[x]_R \subseteq X$（[同値類](@def-04-02-equivalence-class) $[x]_R$ は $X$ の**[部分集合](@def-02-01-subset)**、すなわち $[x]_R \in \mathcal{P}(X)$）
   * $[x]_R \in X / R$（[同値類](@def-04-02-equivalence-class) $[x]_R$ は商集合 $X / R$ の**1つの元**）
   * $X / R \subseteq \mathcal{P}(X)$（商集合 $X / R$ は $X$ の[部分集合](@def-02-01-subset)からなる[集合族](@def-02-04-set-family)）

   「元の世界（$X$）」と「[同値類](@def-04-02-equivalence-class)を1つの点とみなした世界（$X / R$）」の階層を混同しないことが肝要である。
:::

いま、[同値類](@def-04-02-equivalence-class)そのものを「新しい1つの元」として集め直すことで、**商集合**および**完全代表系**を定義する。

::: {#def-04-02-quotient-set}
## 商集合と完全代表系
[集合](@def-02-01-set-and-membership) $X$ 上の[同値関係](@def-04-02-equivalence-relation) $R \in \operatorname{Eq}(X)$ に対し、$R$ によるすべての[同値類](@def-04-02-equivalence-class)からなる[集合族](@def-02-04-set-family)を、$X$ の $R$ による**商集合**（quotient set）といい、$X / R$（中置記号 $\sim$ を用いるときは $X / {\sim}$）と表記する。厳密には、[べき集合](@def-02-03-power-set) $\mathcal{P}(X)$ からの[内包的記法](@eq-02-01-set-builder)によって
$$X / R = \bigl\{C \in \mathcal{P}(X) \;\big|\; \exists x \in X,\; C = [x]_R\bigr\} = \bigl\{[x]_R \;\big|\; x \in X\bigr\} \subseteq \mathcal{P}(X)$$ {#eq-04-02-quotient-set}
と定義する。

また、[部分集合](@def-02-01-subset) $S \subseteq X$ が、商集合 $X / R$ のすべての[同値類](@def-04-02-equivalence-class)からちょうど1つずつ[代表元](@def-04-02-equivalence-class)を含んでいるとき——すなわち
$$\forall C \in X / R,\; \exists! s \in S,\; s \in C$$ {#eq-04-02-complete-representatives}
を満たすとき、$S$ を $R$ の（あるいは商集合 $X / R$ の）**完全代表系**（complete system of representatives / transversal）という。
:::

::: {.callout-note}
## 商集合の境界ケースと完全代表系の同値表現・選択公理との関係
1. **$X = \emptyset$ のときの[商集合](@def-04-02-quotient-set):** $X = \emptyset$ 上の唯一の[同値関係](@def-04-02-equivalence-relation) $R = \emptyset$ に対し、@eq-04-02-quotient-set の条件 $\exists x \in \emptyset,\; C = [x]_R$ は[空集合上の存在命題の偽](@prp-02-01-vacuous-quantifiers)であるから、$\emptyset / \emptyset = \emptyset$ である。また[完全代表系](@def-04-02-quotient-set)の条件 @eq-04-02-complete-representatives も $X / R = \emptyset$ 上の[全称命題](@def-01-03-quantifiers)ゆえ[空虚な真](@prp-02-01-vacuous-quantifiers)となり、$S = \emptyset \subseteq \emptyset$ が唯一の[完全代表系](@def-04-02-quotient-set)である。
2. **[完全代表系](@def-04-02-quotient-set)の[同値](@def-01-01-biconditional)な言い換え:** [同値類の基本定理](@thm-04-02-equivalence-class-properties)により、任意の $C = [x]_R \in X / R$ と $s \in S$ に対して $s \in C \Leftrightarrow s \in [x]_R \Leftrightarrow x \mathrel{R} s \Leftrightarrow C = [s]_R$ である。したがって、[部分集合](@def-02-01-subset) $S \subseteq X$ が $R$ の[完全代表系](@def-04-02-quotient-set)であることは、次の条件と[論理的に同値](@def-01-02-logical-equivalence)である。
   $$\forall x \in X,\; \exists! s \in S,\; x \mathrel{R} s$$
   すなわち「$X$ のどの元 $x$ に対しても、$x$ と同値な元 $s \in S$ がただ一つ存在する」こと（言い換えれば、1. $S$ はすべての[同値類](@def-04-02-equivalence-class)と交わる［代表の網羅性］、2. $S$ の相異なる2元は互いに同値でない［代表の無重複性］）を意味する。
3. **一般の[完全代表系](@def-04-02-quotient-set)の存在と選択公理（第6章への予告）:** 具体的な[同値関係](@def-04-02-equivalence-relation)では直後の具体例のように[完全代表系](@def-04-02-quotient-set)を明示的に構成できることが多い。一方、任意の[集合](@def-02-01-set-and-membership) $X$ 上の任意の[同値関係](@def-04-02-equivalence-relation) $R$ に対して[完全代表系](@def-04-02-quotient-set) $S \subseteq X$ がつねに存在するか、という問いは、各非空[同値類](@def-04-02-equivalence-class) $C \in X / R$ から1元ずつ選び出す[選択関数](@def-03-04-choice-function)の存在に直結しており、一般には**選択公理**を必要とする（選択公理とその同値命題は第6章で厳密に扱う）。
:::

[同値関係](@def-04-02-equivalence-relation)（有向グラフ表示における辺の集まり：互いに同値な元どうしが自己ループと双方向矢印で結ばれた姿）から、同じ仲間ごとにまとめた[同値類](@def-04-02-equivalence-class)によるグループ分けを経て、各[同値類](@def-04-02-equivalence-class)を1つの元へ縮約して[商集合](@def-04-02-quotient-set) $X / {\sim}$ を得る思考のステップを @fig-04-02-equivalence-classes-and-quotient に示す。

![同値関係から同値類によるグループ分けを経て商集合を構成する手順と代表元の非一意性](../../assets/figures/fig-04-02-equivalence-classes-and-quotient.svg){#fig-04-02-equivalence-classes-and-quotient}

<!-- FIGURE_SPEC
id: fig-04-02-equivalence-classes-and-quotient
output: assets/figures/fig-04-02-equivalence-classes-and-quotient.svg
type: svg
size: 960x440
description: |
  左から右へ3段階のパネルで、集合 X = {1, 2, 3, 4, 5, 6} 上の同値関係 ~（ブロック {1, 4}, {2, 5, 6}, {3}）から商集合 X / ~ を構成する流れを視覚化する。
  左パネル「(a) 同値関係 ~（有向グラフ）」:
    6頂点 1, 2, 3, 4, 5, 6 を3つのグループ付近に配置し、各頂点に自己ループ、および同じグループ内の全ペア間に双方向矢印を描く（{1, 4} は2点間の双方向矢印＋各自己ループ、{2, 5, 6} は三角形の全双方向矢印＋各自己ループ、{3} は自己ループのみ）。
  中央パネル「(b) 同値類によるグループ分け（X の部分集合）」:
    集合 X の大きな外枠の中に、互いに重ならない3つの色付き破線枠を描き、それぞれ [1] = [4] = {1, 4}（青枠）、[2] = [5] = [6] = {2, 5, 6}（緑枠）、[3] = {3}（橙枠）と表示する。
    青枠の下に「代表元を 1 にしても 4 にしても同じ同値類: [1] = [4]」と注記する。
  右パネル「(c) 商集合 X / ~（各同値類を1つの元とみなす）」:
    各ブロックが1つの「点」に縮約された3元集合 X / ~ = {[1], [2], [3]} を描く（青い大点 [1]、緑の大点 [2]、橙の大点 [3]）。
    下部に階層の確認として「1 ∈ [1] ⊆ X、かつ [1] ∈ X / ~ ⊆ P(X)」と簡潔に添える。
  パネル間は太い右向き矢印でつなぐ。
labels:
  - "(a) 同値関係 ~"
  - "(b) 同値類（X の部分集合）"
  - "(c) 商集合 X / ~"
  - "[1] = [4] = {1, 4}"
  - "[2] = [5] = [6] = {2, 5, 6}"
  - "[3] = {3}"
  - "X / ~ = {[1], [2], [3]}"
style_notes: "白背景、クリーンな学術図表スタイル。3つの同値類を青・緑・橙の落ち着いた配色で統一し、左→中→右で同じ色が対応するようにする。ラベルと矢印が重ならないよう十分な余白を確保する。"
-->

[商集合](@def-04-02-quotient-set)の具体例を通して、代数学・解析学・幾何学のさまざまな対象が「[商集合](@def-04-02-quotient-set)」として統一的に捉えられることを確かめよう。

::: {#exm-04-02-quotient-examples}
## 代表的な同値関係・同値類・商集合の具体例

1. **極端な2つの[同値関係](@def-04-02-equivalence-relation)（[対角集合](@def-04-01-special-relations) $\Delta_X$ と[全関係](@def-04-01-special-relations) $X \times X$）:**
   * **$R = \Delta_X$（等号関係）:** 任意の $x \in X$ に対し $[x]_{\Delta_X} = \{y \in X \mid x = y\} = \{x\}$（単元集合）である。したがって[商集合](@def-04-02-quotient-set)は
     $$X / \Delta_X = \bigl\{\{x\} \;\big|\; x \in X\bigr\}$$
     となり、元の[集合](@def-02-01-set-and-membership) $X$ を1点ずつに細かく分けた姿になる（なお $x \mapsto \{x\}$ は $X \to X / \Delta_X$ の[全単射](@def-03-03-injective-surjective-bijective)であり、[完全代表系](@def-04-02-quotient-set)は $S = X$ ただ1つである）。
   * **$R = X \times X$（[全関係](@def-04-01-special-relations)）:**
     * $X \neq \emptyset$ のとき、任意の $x \in X$ に対し $[x]_{X \times X} = X$ であるから、[商集合](@def-04-02-quotient-set)は単元集合 $X / (X \times X) = \{X\}$ となる（すべての元が1つの塊に潰れる）。任意の1元 $x_0 \in X$ に対し単元集合 $\{x_0\}$ が[完全代表系](@def-04-02-quotient-set)となる。
     * $X = \emptyset$ のとき、$\emptyset / (\emptyset \times \emptyset) = \emptyset / \emptyset = \emptyset$ である（$\{\emptyset\}$ ではないことに注意）。

2. **法 $m$ の合同関係と剰余類集合 $\mathbb{Z} / m\mathbb{Z}$:**
   自然数 $m \in \mathbb{N}$ を固定し、4.1 節（@exm-04-01-basic-relations の (5)、@exm-04-01-property-classification の (4)）で定義・検証した整数集合 $\mathbb{Z}$ 上の合同関係
   $$a \equiv_m b \;\Longleftrightarrow\; \exists k \in \mathbb{Z},\; a - b = mk$$
   を考える。これは $\mathbb{Z}$ 上の[同値関係](@def-04-02-equivalence-relation)である。各 $a \in \mathbb{Z}$ の[同値類](@def-04-02-equivalence-class)
   $$[a]_m = \bigl\{b \in \mathbb{Z} \;\big|\; a \equiv_m b\bigr\} = \bigl\{a + mk \;\big|\; k \in \mathbb{Z}\bigr\}$$
   を法 $m$ の**剰余類**（residue class）といい、その[商集合](@def-04-02-quotient-set) $\mathbb{Z} / {\equiv_m}$ を慣用的に **$\mathbb{Z} / m\mathbb{Z}$** と表記する。

   既知の**整数の除法の原理**（任意の $a \in \mathbb{Z}$ に対し $a = mq + r$ かつ $0 \le r < m$ を満たす整数 $q, r \in \mathbb{Z}$ がただ一つ存在する）を用いると、[商集合](@def-04-02-quotient-set) $\mathbb{Z} / m\mathbb{Z}$ の元を完全に決定できる。
   * **網羅性:** 任意の $a \in \mathbb{Z}$ に対し、$a = mq + r$（$q \in \mathbb{Z},\; r \in \{0, 1, \dots, m - 1\}$）と書けば $a - r = mq$ より $a \equiv_m r$ である。したがって[同値類の基本定理](@thm-04-02-equivalence-class-properties)より $[a]_m = [r]_m$ を得る。よって $\mathbb{Z} / m\mathbb{Z} = \{[0]_m, [1]_m, \dots, [m - 1]_m\}$ である。
   * **相異性:** $r_1, r_2 \in \{0, 1, \dots, m - 1\}$ が $r_1 \neq r_2$ を満たすとする。一般性を失わず $0 \le r_1 < r_2 \le m - 1$ と仮定すると、$0 < r_2 - r_1 \le m - 1 < m$ である。もし $r_2 - r_1 = mk$ なる $k \in \mathbb{Z}$ が存在するとすると、$k \le 0$ なら $mk \le 0 < r_2 - r_1$、$k \ge 1$ なら $mk \ge m > r_2 - r_1$ となりいずれも[矛盾](@def-01-02-tautology-contradiction)する。よって $r_1 \not\equiv_m r_2$ であり、[同値類の基本定理](@thm-04-02-equivalence-class-properties)より $[r_1]_m \neq [r_2]_m$ である。

   以上より、$\mathbb{Z} / m\mathbb{Z}$ は互いに相異なるちょうど $m$ 個の剰余類 $[0]_m, [1]_m, \dots, [m - 1]_m$ からなる[集合](@def-02-01-set-and-membership)である（$m = 1$ のときは $\mathbb{Z} / 1\mathbb{Z} = \{[0]_1\} = \{\mathbb{Z}\}$）。特に $S_0 = \{0, 1, \dots, m - 1\}$ は $\equiv_m$ の[完全代表系](@def-04-02-quotient-set)である。[完全代表系](@def-04-02-quotient-set)は一意ではなく、たとえば $m = 3$ に対しては $\{0, 1, 2\}$ だけでなく $\{1, 2, 3\}$ や $\{-1, 0, 1\}$ や $\{3, 10, -1\}$ もすべて[完全代表系](@def-04-02-quotient-set)になる。

3. **[写像](@def-03-01-map)の定める[核同値関係](@prp-04-02-equivalence-basic-constructions)と[ファイバー](@def-03-02-image-and-preimage)による分類:**
   * $f: \mathbb{R} \to \mathbb{R},\; f(x) = x^2$ による[核同値関係](@prp-04-02-equivalence-basic-constructions) $x_1 \sim_f x_2 \Leftrightarrow x_1^2 = x_2^2 \Leftrightarrow x_2 = \pm x_1$ を考える。$x = 0$ の[同値類](@def-04-02-equivalence-class)は $[0] = \{0\}$、$x \neq 0$ の[同値類](@def-04-02-equivalence-class)は $[x] = \{x, -x\}$ である。[完全代表系](@def-04-02-quotient-set)の1つは非負実数全体 $S = [0, \infty) = \{x \in \mathbb{R} \mid x \ge 0\}$ である。
   * $g: \mathbb{R}^2 \to \mathbb{R},\; g(x, y) = x^2 + y^2$ による[核同値関係](@prp-04-02-equivalence-basic-constructions) $(x_1, y_1) \sim_g (x_2, y_2) \Leftrightarrow x_1^2 + y_1^2 = x_2^2 + y_2^2$ では、原点 $(0, 0)$ の[同値類](@def-04-02-equivalence-class)は1点集合 $\{(0, 0)\}$、原点以外の点 $(x, y)$ の[同値類](@def-04-02-equivalence-class)は原点中心・半径 $r = \sqrt{x^2 + y^2} > 0$ の円周 $\{(u, v) \in \mathbb{R}^2 \mid u^2 + v^2 = r^2\}$ である。すなわち[商集合](@def-04-02-quotient-set) $\mathbb{R}^2 / {\sim_g}$ は平面 $\mathbb{R}^2$ を原点と同心円たちに分解した族であり、非負の $x$ 軸 $S = \{(r, 0) \mid r \ge 0\}$ が[完全代表系](@def-04-02-quotient-set)となる。

4. **整数対の比による[同値関係](@def-04-02-equivalence-relation)（有理数 $\mathbb{Q}$ の構成モデル）:**
   [集合](@def-02-01-set-and-membership) $X = \mathbb{Z} \times (\mathbb{Z} \setminus \{0\})$ 上に[二項関係](@def-04-01-binary-relation) $\sim$ を
   $$(a, b) \sim (c, d) \;\Longleftrightarrow\; ad = bc$$
   で定める（直感的には分数 $\frac{a}{b} = \frac{c}{d}$ の通分条件である）。これが[同値関係](@def-04-02-equivalence-relation)であることを確かめよう。
   * **[反射律](@def-04-01-fundamental-properties):** 任意の $(a, b) \in X$ に対し $ab = ba$ より $(a, b) \sim (a, b)$。
   * **[対称律](@def-04-01-fundamental-properties):** $(a, b) \sim (c, d)$ ならば $ad = bc$、ゆえに $cb = da$ より $(c, d) \sim (a, b)$。
   * **[推移律](@def-04-01-fundamental-properties):** $(a, b) \sim (c, d)$ かつ $(c, d) \sim (e, f)$ と仮定すると、$ad = bc$ かつ $cf = de$ である。第1式の両辺に $f$、第2式の両辺に $b$ を掛けて結合すると、
     $$adf = bcf = bde \;\Longrightarrow\; (af - be)d = 0$$
     を得る。ここで $(c, d) \in \mathbb{Z} \times (\mathbb{Z} \setminus \{0\})$ より **$d \neq 0$** であるから、整数の積の性質により $af - be = 0$、すなわち $af = be$ を得る。よって $(a, b) \sim (e, f)$ である。

   たとえば $(1, 2)$ の[同値類](@def-04-02-equivalence-class)は $[(1, 2)] = \{(k, 2k) \mid k \in \mathbb{Z} \setminus \{0\}\} = \{\dots, (-2, -4), (-1, -2), (1, 2), (2, 4), \dots\}$ であり、有理数 $\frac{1}{2}$ のあらゆる分数表示をひとまとめにした[集合](@def-02-01-set-and-membership)にほかならない（代数学では、まさにこの[商集合](@def-04-02-quotient-set) $X / {\sim}$ を有理数集合 $\mathbb{Q}$ の厳密な定義とする）。

   **【分母 $0$ を除いた理由の反例】** もし台集合を $\mathbb{Z} \times \mathbb{Z}$ に広げて同じ条件 $ad = bc$ を課すと、$(1, 2) \sim (0, 0)$（$1 \cdot 0 = 2 \cdot 0$）かつ $(0, 0) \sim (1, 3)$（$0 \cdot 3 = 0 \cdot 1$）が成り立つにもかかわらず、$1 \cdot 3 = 3 \neq 2 = 2 \cdot 1$ より $(1, 2) \not\sim (1, 3)$ となり、**[推移律](@def-04-01-fundamental-properties)が破れて[同値関係](@def-04-02-equivalence-relation)にならない**。上の証明で $d \neq 0$ を用いたステップが本質的であることがよくわかる。

5. **実数直線の整数差による同一視（$\mathbb{R} / \mathbb{Z}$）:**
   実数集合 $\mathbb{R}$ 上に[二項関係](@def-04-01-binary-relation) $\sim$ を
   $$x \sim y \;\Longleftrightarrow\; x - y \in \mathbb{Z}$$
   で定める。任意の $x, y, z \in \mathbb{R}$ に対し、$x - x = 0 \in \mathbb{Z}$（[反射律](@def-04-01-fundamental-properties)）、$x - y \in \mathbb{Z} \Rightarrow y - x = -(x - y) \in \mathbb{Z}$（[対称律](@def-04-01-fundamental-properties)）、$x - y \in \mathbb{Z} \land y - z \in \mathbb{Z} \Rightarrow x - z = (x - y) + (y - z) \in \mathbb{Z}$（[推移律](@def-04-01-fundamental-properties)）より、$\sim$ は $\mathbb{R}$ 上の[同値関係](@def-04-02-equivalence-relation)である。各 $x \in \mathbb{R}$ の[同値類](@def-04-02-equivalence-class)は $[x] = \{x + n \mid n \in \mathbb{Z}\}$ であり、この[商集合](@def-04-02-quotient-set)を $\mathbb{R} / \mathbb{Z}$ と書くことが多い。

   半開区間 $S = [0, 1) = \{s \in \mathbb{R} \mid 0 \le s < 1\}$ はこの[同値関係](@def-04-02-equivalence-relation)の[完全代表系](@def-04-02-quotient-set)である。実際、任意の実数 $x \in \mathbb{R}$ に対し $n \le x < n + 1$ を満たす整数 $n \in \mathbb{Z}$ がただ一つ存在し、$s = x - n \in [0, 1)$ は $x - s = n \in \mathbb{Z}$ ゆえ $x \sim s$ を満たす（存在性）。また $s_1, s_2 \in [0, 1)$ が $x \sim s_1$ かつ $x \sim s_2$ を満たせば、[対称律](@def-04-01-fundamental-properties)と[推移律](@def-04-01-fundamental-properties)より $s_1 - s_2 \in \mathbb{Z}$ であり、$-1 < s_1 - s_2 < 1$ とあわせて $s_1 - s_2 = 0$、すなわち $s_1 = s_2$ を得る（一意性）。一方、閉区間 $[0, 1]$ は $0 \sim 1$ かつ $0 \neq 1$ のため代表が重複して[完全代表系](@def-04-02-quotient-set)にならず、開区間 $(0, 1)$ は $[0] = \mathbb{Z}$ の[代表元](@def-04-02-equivalence-class)を欠くため[完全代表系](@def-04-02-quotient-set)にならない。
:::

@exm-04-02-quotient-examples で扱った3つの代表的な[商集合](@def-04-02-quotient-set)——$\mathbb{Z} / 3\mathbb{Z}$、$\mathbb{R} / \mathbb{Z}$、および有理数構成モデル $\bigl(\mathbb{Z} \times (\mathbb{Z} \setminus \{0\})\bigr) / {\sim}$——の幾何学的イメージを @fig-04-02-concrete-quotients に示す。

![代表的な3つの商集合の視覚化（Z/3Z の剰余類・R/Z の完全代表系・整数対の比の同値類）](../../assets/figures/fig-04-02-concrete-quotients.svg){#fig-04-02-concrete-quotients}

<!-- FIGURE_SPEC
id: fig-04-02-concrete-quotients
output: assets/figures/fig-04-02-concrete-quotients.svg
type: svg
size: 960x440
description: |
  3パネル横並び構成で、代表的な3つの商集合を視覚化する。
  左パネル「(a) 剰余類集合 Z / 3Z」:
    整数数直線（-4 から 5 まで）を描き、3の倍数 ..., -3, 0, 3（青丸）、余り1 ..., -2, 1, 4（緑丸）、余り2 ..., -4, -1, 2, 5（橙丸）を色分けする。
    上部に各色の点を束ねる弧またはラベル [0]_3, [1]_3, [2]_3 を付け、{0, 1, 2} を「完全代表系の一例」としてハイライト枠で囲む。
  中央パネル「(b) 実数直線の整数差 R / Z」:
    実数直線（-1 から 2 まで）を描き、同じ小数部をもつ点（たとえば -0.7, 0.3, 1.3）を赤い強調点＋破線アーチで「同値（差が整数）」として結ぶ。
    区間 [0, 1) を太い青線分で強調し、左端 0 を塗りつぶし黒丸（含む）、右端 1 を白抜き丸（含まない）として「完全代表系 [0, 1)」と明示する。下に 0 ~ 1 のため [0, 1] は不可と注記。
  右パネル「(c) 有理数の構成モデル Z × (Z \ {0})」:
    横軸 b（分母、-4〜4、ただし縦軸 b = 0 は赤破線で「除外ライン b = 0」と明示）、縦軸 a（分子、-4〜4）の整数格子点を描く。
    原点 (0, 0) に赤い × 印を付け、「(0, 0) を含めると推移律が破綻」と注記。
    同値類 [(1, 2)]（点 (1, 2) は (a, b) = (1, 2) なので横軸 b = 2, 縦軸 a = 1、および (b, a) = (4, 2), (-2, -1), (-4, -2)）を通る傾き 1/2 の青い直線と、同値類 [(1, 1)] を通る傾き 1 の緑の直線を描き、各同値類が原点を通る直線上の格子点（原点を除く）に対応することを示す。
labels:
  - "(a) 剰余類集合 Z / 3Z"
  - "(b) 実数直線の整数差 R / Z"
  - "(c) 有理数モデル Z × (Z \\ {0})"
  - "完全代表系 [0, 1)"
  - "b = 0 は除外"
  - "[(1, 2)]"
  - "[(1, 1)]"
style_notes: "白背景、クリーンな学術図表スタイル。(c) の軸の対応（横軸 b・縦軸 a で傾き a/b が有理数の値に一致すること）を軸ラベル「分母 b」「分子 a」で明確に示す。"
-->

---

### 集合の分割と同値関係との全単射対応

[同値類の基本定理](@thm-04-02-equivalence-class-properties)によって、[集合](@def-02-01-set-and-membership) $X$ 上の[同値関係](@def-04-02-equivalence-relation) $R$ から作られる[商集合](@def-04-02-quotient-set) $X / R$ は、「空でない[部分集合](@def-02-01-subset)たちが互いに重ならず、全部合わせると $X$ 全体をちょうど覆う」という構造をもつことがわかった。この幾何学的・組合せ論的な構造そのものを、[二項関係](@def-04-01-binary-relation)を用いずに[集合族](@def-02-04-set-family)の言葉だけで定義したのが**集合の分割**である。

::: {#def-04-02-partition}
## 集合の分割
[集合](@def-02-01-set-and-membership) $X$ の[部分集合](@def-02-01-subset)からなる[集合族](@def-02-04-set-family) $\mathcal{D} \subseteq \mathcal{P}(X)$ が次の3条件をすべて満たすとき、$\mathcal{D}$ を $X$ の**分割**（partition、あるいは**類別**）といい、$\mathcal{D}$ の各元 $B \in \mathcal{D}$ を分割 $\mathcal{D}$ の**ブロック**（block、あるいは**類**）という。

1. **非空性:** $\mathcal{D}$ のどのブロックも空でない。
   $$\forall B \in \mathcal{D},\; B \neq \emptyset \qquad \text{（すなわち } \emptyset \notin \mathcal{D} \text{）}$$ {#eq-04-02-part-nonempty}
2. **[対ごとに互いに素](@def-02-04-pairwise-disjoint):** $\mathcal{D}$ の相異なる2つのブロックは[共通部分](@def-02-02-union-intersection)をもたない。
   $$\forall B_1, B_2 \in \mathcal{D},\; \bigl(B_1 \neq B_2 \Rightarrow B_1 \cap B_2 = \emptyset\bigr)$$ {#eq-04-02-part-disjoint}
3. **被覆性:** $\mathcal{D}$ のブロックの[一般の和集合](@def-02-04-general-union-intersection)が $X$ 全体に一致する。
   $$\bigcup \mathcal{D} = X \qquad \text{（すなわち } \forall x \in X,\; \exists B \in \mathcal{D},\; x \in B \text{）}$$ {#eq-04-02-part-cover}

また、[集合](@def-02-01-set-and-membership) $X$ の分割全体の[集合](@def-02-01-set-and-membership)を $\operatorname{Part}(X)$ と書き、$\mathcal{P}(\mathcal{P}(X))$ の[部分集合](@def-02-01-subset)として
$$\operatorname{Part}(X) = \bigl\{\mathcal{D} \in \mathcal{P}(\mathcal{P}(X)) \;\big|\; \mathcal{D} \text{ は } X \text{ の分割である}\bigr\}$$ {#eq-04-02-part-set}
と定義する。
:::

::: {.callout-note}
## 分割の定義に関する2つの注意（一意な所属と $X = \emptyset$ の境界ケース）
1. **各元が属するブロックの一意性:** [集合族](@def-02-04-set-family) $\mathcal{D} \subseteq \mathcal{P}(X)$ が $X$ の[分割](@def-04-02-partition)であるとき、任意の $x \in X$ に対し、$x \in B$ を満たすブロック $B \in \mathcal{D}$ は**ただ一つ存在する**（$\forall x \in X,\; \exists! B \in \mathcal{D},\; x \in B$）。実際、存在性は被覆性 @eq-04-02-part-cover から、一意性は $x \in B_1 \land x \in B_2$ ならば $B_1 \cap B_2 \neq \emptyset$ ゆえ条件 @eq-04-02-part-disjoint の[対偶](@thm-01-02-contrapositive)により $B_1 = B_2$ となることから従う。逆に、$\emptyset \notin \mathcal{D}$ かつ $\forall x \in X,\; \exists! B \in \mathcal{D},\; x \in B$ が成り立てば $\mathcal{D}$ は[分割](@def-04-02-partition)である。
2. **$X = \emptyset$ のときの[分割](@def-04-02-partition):** $X = \emptyset$ のとき $\mathcal{P}(\emptyset) = \{\emptyset\}$ なので、$\mathcal{P}(\emptyset)$ の[部分集合](@def-02-01-subset) $\mathcal{D}$ は $\mathcal{D} = \emptyset$ と $\mathcal{D} = \{\emptyset\}$ の2つしかない。このうち $\mathcal{D} = \{\emptyset\}$ は $\emptyset \in \mathcal{D}$ のため非空性 @eq-04-02-part-nonempty に違反し、[分割](@def-04-02-partition)ではない。一方 $\mathcal{D} = \emptyset$ は、条件 (1)・(2) が[空虚な真](@prp-02-01-vacuous-quantifiers)として成り立ち、さらに[空な添字集合に対する和集合](@prp-02-04-empty-index)より $\bigcup \emptyset = \emptyset = X$ が成り立つため条件 (3) も満たす。したがって $\operatorname{Part}(\emptyset) = \{\emptyset\}$ であり、先の $\operatorname{Eq}(\emptyset) = \{\emptyset\}$ と個数・構造ともに完全に整合する。
:::

まず、[同値類の基本定理](@thm-04-02-equivalence-class-properties)の直ちの帰結として、[商集合](@def-04-02-quotient-set)がつねに[分割](@def-04-02-partition)をなすこと、および[写像](@def-03-01-map)の[核同値関係](@prp-04-02-equivalence-basic-constructions)による[商集合](@def-04-02-quotient-set)が空でない[ファイバー](@def-03-02-image-and-preimage)の族に一致することを確認しよう。

::: {#cor-04-02-quotient-is-partition}
## 商集合の分割性と写像のファイバー分解
1. 任意の[集合](@def-02-01-set-and-membership) $X$ とその上の任意の[同値関係](@def-04-02-equivalence-relation) $R \in \operatorname{Eq}(X)$ に対し、[商集合](@def-04-02-quotient-set) $X / R$ は $X$ の[分割](@def-04-02-partition)である（$X / R \in \operatorname{Part}(X)$）。
2. 任意の[写像](@def-03-01-map) $f: X \to Y$ の定める[核同値関係](@prp-04-02-equivalence-basic-constructions) $R_f$（@eq-04-02-kernel-relation）に対し、任意の $x \in X$ の[同値類](@def-04-02-equivalence-class)は $f(x)$ 上の[ファイバー](@def-03-02-image-and-preimage)に一致する。
   $$[x]_{R_f} = f^{-1}\bigl(\{f(x)\}\bigr)$$ {#eq-04-02-kernel-fiber}
   したがって[商集合](@def-04-02-quotient-set) $X / R_f$ は、[値域](@def-03-01-map) $\operatorname{Im}(f)$ 上のすべての空でない[ファイバー](@def-03-02-image-and-preimage)からなる $X$ の[分割](@def-04-02-partition)
   $$X / R_f = \bigl\{f^{-1}(\{y\}) \;\big|\; y \in \operatorname{Im}(f)\bigr\} \in \operatorname{Part}(X)$$ {#eq-04-02-fiber-partition}
   を与える。
:::

::: {.proof}
**(1)** $X / R \subseteq \mathcal{P}(X)$ が[集合の分割の定義](@def-04-02-partition)の3条件を満たすことを確かめる（$X = \emptyset$ のときは $X / R = \emptyset \in \operatorname{Part}(\emptyset)$ より成り立つ）。

* **非空性:** 任意の $B \in X / R$ に対し、ある $x \in X$ が存在して $B = [x]_R$ である。[同値類の基本定理](@thm-04-02-equivalence-class-properties)の (1) より $B = [x]_R \neq \emptyset$ である。
* **[対ごとに互いに素](@def-02-04-pairwise-disjoint):** 任意の $B_1, B_2 \in X / R$ に対し $B_1 \neq B_2$ と仮定する。ある $x, y \in X$ で $B_1 = [x]_R,\; B_2 = [y]_R$ と書け、$[x]_R \neq [y]_R$ であるから[同値類の基本定理](@thm-04-02-equivalence-class-properties)の (3) の[対偶](@thm-01-02-contrapositive)により $B_1 \cap B_2 = [x]_R \cap [y]_R = \emptyset$ を得る。
* **被覆性:** 任意の $z$ に対し、$z \in \bigcup (X / R) \Leftrightarrow \exists B \in X / R,\; z \in B \Leftrightarrow \exists x \in X,\; z \in [x]_R \Leftrightarrow z \in \bigcup_{x \in X} [x]_R$ であるから、[同値類の基本定理](@thm-04-02-equivalence-class-properties)の (4) より $\bigcup (X / R) = \bigcup_{x \in X} [x]_R = X$ を得る。

以上より $X / R \in \operatorname{Part}(X)$ である。

**(2)** 任意の $x \in X$ および任意の $x' \in X$ に対し、@eq-04-02-equivalence-class、@eq-04-02-kernel-relation、および[ファイバーの定義](@def-03-02-image-and-preimage)より
$$x' \in [x]_{R_f} \;\Longleftrightarrow\; x \mathrel{R_f} x' \;\Longleftrightarrow\; f(x) = f(x') \;\Longleftrightarrow\; f(x') \in \{f(x)\} \;\Longleftrightarrow\; x' \in f^{-1}\bigl(\{f(x)\}\bigr)$$
が成り立つ。よって[外延性の原理](@def-02-01-set-equality)により @eq-04-02-kernel-fiber を得る。

さらに、任意の $B \in \mathcal{P}(X)$ に対し、[値域の定義](@def-03-01-map)（$\operatorname{Im}(f) = \{f(x) \mid x \in X\}$）と @eq-04-02-kernel-fiber を用いると、
$$\begin{aligned}
B \in X / R_f
&\;\Longleftrightarrow\; \exists x \in X,\; B = [x]_{R_f} \\
&\;\Longleftrightarrow\; \exists x \in X,\; B = f^{-1}\bigl(\{f(x)\}\bigr) \\
&\;\Longleftrightarrow\; \exists y \in \operatorname{Im}(f),\; B = f^{-1}(\{y\})
\end{aligned}$$
が成り立つ。よって @eq-04-02-fiber-partition が従い、(1) よりこれは $X$ の[分割](@def-04-02-partition)である。
:::

今度は逆に、[集合](@def-02-01-set-and-membership) $X$ の[分割](@def-04-02-partition) $\mathcal{D}$ が与えられたとき、「同じブロックに属する2元を同値とみなす」ことで $X$ 上の[同値関係](@def-04-02-equivalence-relation)が誘導されることを証明しよう。

::: {#prp-04-02-relation-from-partition}
## 分割から誘導される同値関係
[集合](@def-02-01-set-and-membership) $X$ の任意の[分割](@def-04-02-partition) $\mathcal{D} \in \operatorname{Part}(X)$ に対し、$X$ 上の[二項関係](@def-04-01-binary-relation) $R_{\mathcal{D}} \subseteq X \times X$ を
$$R_{\mathcal{D}} = \bigl\{(x, y) \in X \times X \;\big|\; \exists B \in \mathcal{D},\; (x \in B \land y \in B)\bigr\}$$ {#eq-04-02-relation-from-partition}
と定める。このとき、以下が成り立つ。

1. $R_{\mathcal{D}}$ は $X$ 上の[同値関係](@def-04-02-equivalence-relation)である（$R_{\mathcal{D}} \in \operatorname{Eq}(X)$）。
2. 任意の $x \in X$ に対し、$x \in B$ を満たすブロック $B \in \mathcal{D}$ はただ一つ存在し、$[x]_{R_{\mathcal{D}}} = B$ が成り立つ。
3. [商集合](@def-04-02-quotient-set)は元の[分割](@def-04-02-partition)に一致する：$X / R_{\mathcal{D}} = \mathcal{D}$。
:::

::: {.proof}
**(1)** $R_{\mathcal{D}}$ が[反射律](@def-04-01-fundamental-properties)・[対称律](@def-04-01-fundamental-properties)・[推移律](@def-04-01-fundamental-properties)を満たすことを直接確かめる（なお $X = \emptyset$ のときは $\mathcal{D} = \emptyset$ かつ $R_{\mathcal{D}} = \emptyset \in \operatorname{Eq}(\emptyset)$ として成り立つ）。

* **[反射律](@def-04-01-fundamental-properties):** 任意の $x \in X$ をとる。被覆性 @eq-04-02-part-cover より、ある $B \in \mathcal{D}$ が存在して $x \in B$ である。よって $x \in B \land x \in B$ となり $(x, x) \in R_{\mathcal{D}}$ である。
* **[対称律](@def-04-01-fundamental-properties):** 任意の $x, y \in X$ に対し $(x, y) \in R_{\mathcal{D}}$ と仮定すると、ある $B \in \mathcal{D}$ が存在して $x \in B \land y \in B$ である。[連言の交換法則](@thm-01-02-basic-laws)より $y \in B \land x \in B$ であるから $(y, x) \in R_{\mathcal{D}}$ を得る。
* **[推移律](@def-04-01-fundamental-properties):** 任意の $x, y, z \in X$ に対し $(x, y) \in R_{\mathcal{D}}$ かつ $(y, z) \in R_{\mathcal{D}}$ と仮定する。定義 @eq-04-02-relation-from-partition より、ある $B_1, B_2 \in \mathcal{D}$ が存在して
  $$(x \in B_1 \land y \in B_1) \;\land\; (y \in B_2 \land z \in B_2)$$
  が成り立つ。すると $y \in B_1 \cap B_2$ より $B_1 \cap B_2 \neq \emptyset$ であるから、[対ごとに互いに素](@def-02-04-pairwise-disjoint)の条件 @eq-04-02-part-disjoint の[対偶](@thm-01-02-contrapositive)によって $B_1 = B_2$ を得る。したがって $x \in B_1$ かつ $z \in B_2 = B_1$ が成り立ち、$(x, z) \in R_{\mathcal{D}}$ である。

以上より $R_{\mathcal{D}} \in \operatorname{Eq}(X)$ である。

**(2)** 任意の $x \in X$ をとる。[分割の定義](@def-04-02-partition)直後の注意で確認したとおり、被覆性と[対ごとに互いに素](@def-02-04-pairwise-disjoint)な条件から $x \in B$ を満たすブロック $B \in \mathcal{D}$ はただ一つ存在する。この $B$ に対し $[x]_{R_{\mathcal{D}}} = B$ を[双方向包含](@prp-02-01-inclusion-properties)で示す。

* **$[x]_{R_{\mathcal{D}}} \subseteq B$:** 任意の $y \in [x]_{R_{\mathcal{D}}}$ をとると $(x, y) \in R_{\mathcal{D}}$ ゆえ、ある $B' \in \mathcal{D}$ が存在して $x \in B' \land y \in B'$ である。ここで $x \in B \cap B'$ ゆえ $B \cap B' \neq \emptyset$ であり、@eq-04-02-part-disjoint の[対偶](@thm-01-02-contrapositive)より $B' = B$ を得る。よって $y \in B$ である。
* **$B \subseteq [x]_{R_{\mathcal{D}}}$:** 任意の $y \in B$ をとる。$x \in B$ かつ $y \in B$ を満たす $B \in \mathcal{D}$ が存在するから、@eq-04-02-relation-from-partition より $(x, y) \in R_{\mathcal{D}}$、すなわち $y \in [x]_{R_{\mathcal{D}}}$ である。

以上より $[x]_{R_{\mathcal{D}}} = B$ を得る。

**(3)** [双方向包含](@prp-02-01-inclusion-properties)によって $X / R_{\mathcal{D}} = \mathcal{D}$ を示す。

* **$X / R_{\mathcal{D}} \subseteq \mathcal{D}$:** 任意の $C \in X / R_{\mathcal{D}}$ をとると、ある $x \in X$ で $C = [x]_{R_{\mathcal{D}}}$ と書ける。(2) より $C = [x]_{R_{\mathcal{D}}} = B \in \mathcal{D}$ である。
* **$\mathcal{D} \subseteq X / R_{\mathcal{D}}$:** 任意の $B \in \mathcal{D}$ をとる。非空性 @eq-04-02-part-nonempty より $B \neq \emptyset$ であるから、ある元 $x \in B$ を選ぶことができる（$B \subseteq X$ より $x \in X$）。このとき (2) により $x \in B$ を満たす唯一のブロック $B$ は $[x]_{R_{\mathcal{D}}}$ に一致するから、$B = [x]_{R_{\mathcal{D}}} \in X / R_{\mathcal{D}}$ である。

よって $X / R_{\mathcal{D}} = \mathcal{D}$ を得る（なお $X = \emptyset$ のときは $\mathcal{D} = \emptyset$ かつ $X / R_{\mathcal{D}} = \emptyset$ ゆえ両包含とも[空虚な真](@prp-02-01-vacuous-quantifiers)として成り立つ）。
:::

いま、[商集合の分割性](@cor-04-02-quotient-is-partition)と[分割から誘導される同値関係](@prp-04-02-relation-from-partition)を結びつけることで、本節の主定理——**同値関係と分割の基本定理**——が証明される。

::: {#thm-04-02-equivalence-partition-bijection}
## 同値関係と分割の基本定理
任意の[集合](@def-02-01-set-and-membership) $X$ に対し、[同値関係](@def-04-02-equivalence-relation)全体の[集合](@def-02-01-set-and-membership) $\operatorname{Eq}(X)$ から[分割](@def-04-02-partition)全体の[集合](@def-02-01-set-and-membership) $\operatorname{Part}(X)$ への対応規則
$$\Phi: \operatorname{Eq}(X) \to \operatorname{Part}(X), \qquad \Phi(R) = X / R$$ {#eq-04-02-phi-map}
および逆向きの対応規則
$$\Psi: \operatorname{Part}(X) \to \operatorname{Eq}(X), \qquad \Psi(\mathcal{D}) = R_{\mathcal{D}}$$ {#eq-04-02-psi-map}
はいずれも well-defined な[写像](@def-03-01-map)であり、
$$\Psi \circ \Phi = \mathrm{id}_{\operatorname{Eq}(X)}, \qquad \Phi \circ \Psi = \mathrm{id}_{\operatorname{Part}(X)}$$ {#eq-04-02-phi-psi-inverses}
を満たす。したがって、$\Phi: \operatorname{Eq}(X) \to \operatorname{Part}(X)$ は**[全単射](@def-03-03-injective-surjective-bijective)**であり、その唯一の[逆写像](@def-03-03-inverses)は $\Phi^{-1} = \Psi$ である。
:::

::: {.proof}
まず $\Phi$ と $\Psi$ がそれぞれ[写像](@def-03-01-map)として well-defined であることを確認する。任意の $R \in \operatorname{Eq}(X)$ に対し、[商集合](@def-04-02-quotient-set) $X / R$ は[集合](@def-02-01-set-and-membership) $R$ から一意に定まり、[商集合の分割性](@cor-04-02-quotient-is-partition)より $X / R \in \operatorname{Part}(X)$ であるから、$\Phi$ は[写像](@def-03-01-map) $\operatorname{Eq}(X) \to \operatorname{Part}(X)$ を定める。同様に、任意の $\mathcal{D} \in \operatorname{Part}(X)$ に対し、$R_{\mathcal{D}}$ は $\mathcal{D}$ から一意に定まり、[分割から誘導される同値関係](@prp-04-02-relation-from-partition)より $R_{\mathcal{D}} \in \operatorname{Eq}(X)$ であるから、$\Psi$ は[写像](@def-03-01-map) $\operatorname{Part}(X) \to \operatorname{Eq}(X)$ を定める。

次に[合成写像](@def-03-03-composition)の等式 @eq-04-02-phi-psi-inverses を、[写像の相等条件](@prp-03-01-map-equality)により各元での値の一致で確認する。

1. **$\Phi \circ \Psi = \mathrm{id}_{\operatorname{Part}(X)}$:** 任意の $\mathcal{D} \in \operatorname{Part}(X)$ に対し、[分割から誘導される同値関係の商集合](@prp-04-02-relation-from-partition)より
   $$(\Phi \circ \Psi)(\mathcal{D}) = \Phi(\Psi(\mathcal{D})) = X / R_{\mathcal{D}} = \mathcal{D} = \mathrm{id}_{\operatorname{Part}(X)}(\mathcal{D})$$
   である。よって $\Phi \circ \Psi = \mathrm{id}_{\operatorname{Part}(X)}$。
2. **$\Psi \circ \Phi = \mathrm{id}_{\operatorname{Eq}(X)}$:** 任意の $R \in \operatorname{Eq}(X)$ に対し、$(\Psi \circ \Phi)(R) = R_{X / R} = R$ を示す。$R_{X / R}$ も $R$ も $X \times X$ の[部分集合](@def-02-01-subset)であるから、任意の $(x, y) \in X \times X$ に対する帰属の[同値](@def-01-01-biconditional)を示せばよい（$X = \emptyset$ のときは $X \times X = \emptyset$ ゆえ $R_{X / R} = \emptyset = R$ が直ちに成り立つ）。
   * **（$(x, y) \in R_{X / R} \Rightarrow (x, y) \in R$）:** $(x, y) \in R_{X / R}$ と仮定する。@eq-04-02-relation-from-partition より、あるブロック $B \in X / R$ が存在して $x \in B \land y \in B$ が成り立つ。$B \in X / R$ よりある $z \in X$ で $B = [z]_R$ と書けるから、$x \in [z]_R$ かつ $y \in [z]_R$、すなわち $z \mathrel{R} x$ かつ $z \mathrel{R} y$ である。$z \mathrel{R} x$ に[対称律](@def-04-01-fundamental-properties)を適用して $x \mathrel{R} z$ を得、$x \mathrel{R} z \land z \mathrel{R} y$ に[推移律](@def-04-01-fundamental-properties)を適用すると $x \mathrel{R} y$、すなわち $(x, y) \in R$ を得る。
   * **（$(x, y) \in R \Rightarrow (x, y) \in R_{X / R}$）:** $(x, y) \in R$（すなわち $x \mathrel{R} y$）と仮定する。$B = [x]_R \in X / R$ とおくと、[同値類の基本定理](@thm-04-02-equivalence-class-properties)の (1) より $x \in [x]_R = B$ であり、@eq-04-02-equivalence-class より $y \in [x]_R = B$ である。よって $x \in B \land y \in B$ を満たす $B \in X / R$ が存在するため、@eq-04-02-relation-from-partition より $(x, y) \in R_{X / R}$ を得る。

   以上より $R_{X / R} = R$ であり、任意の $R \in \operatorname{Eq}(X)$ で $(\Psi \circ \Phi)(R) = R = \mathrm{id}_{\operatorname{Eq}(X)}(R)$ となるから $\Psi \circ \Phi = \mathrm{id}_{\operatorname{Eq}(X)}$ を得る。

最後に、@eq-04-02-phi-psi-inverses と[逆写像の存在と一意性](@thm-03-03-inverse-existence-uniqueness)により、$\Phi$ は[全単射](@def-03-03-injective-surjective-bijective)であり、その唯一の[逆写像](@def-03-03-inverses)は $\Phi^{-1} = \Psi$ である。
:::

[同値関係と分割の基本定理](@thm-04-02-equivalence-partition-bijection)は、「[集合](@def-02-01-set-and-membership) $X$ 上に[同値関係](@def-04-02-equivalence-relation)を与えること」と「[集合](@def-02-01-set-and-membership) $X$ を[分割](@def-04-02-partition)すること」が**数学的に完全に等価な情報をもつ**ことを保証している。

さらに、2つの[同値関係](@def-04-02-equivalence-relation)の間の[包含関係](@def-02-01-subset) $R_1 \subseteq R_2$ が、対応する[分割](@def-04-02-partition) $X / R_1$ と $X / R_2$ の間のどのような関係に対応するかを調べてみよう。$R_1 \subseteq R_2$ は「$R_1$ で同値な2元は $R_2$ でも同値である（$R_1$ の方がより厳しい・細かい同値条件である）」ことを意味し、[分割](@def-04-02-partition)側では**細分**（refinement）という直感的な階層構造に対応する。

::: {#prp-04-02-refinement}
## 同値関係の包含と分割の細分
[集合](@def-02-01-set-and-membership) $X$ 上の2つの[同値関係](@def-04-02-equivalence-relation) $R_1, R_2 \in \operatorname{Eq}(X)$ に対し、次の3つの条件は互いに[同値](@def-01-01-biconditional)である。

1. $R_1 \subseteq R_2$
2. $\forall x \in X,\; [x]_{R_1} \subseteq [x]_{R_2}$
3. $\forall B_1 \in X / R_1,\; \exists B_2 \in X / R_2,\; B_1 \subseteq B_2$（このとき、[分割](@def-04-02-partition) $X / R_1$ は[分割](@def-04-02-partition) $X / R_2$ の**細分** refinement である、あるいは $X / R_1$ は $X / R_2$ より**細かい**という）

さらに、これらの条件が成り立つとき、$X / R_2$ の任意のブロック $B_2 \in X / R_2$ は、$B_2$ に含まれる $X / R_1$ のブロック全体の[和集合](@def-02-04-general-union-intersection)として表される：
$$B_2 = \bigcup \bigl\{B_1 \in X / R_1 \;\big|\; B_1 \subseteq B_2\bigr\}$$ {#eq-04-02-refinement-union}
:::

::: {.proof}
**(1) $\Rightarrow$ (2):** $R_1 \subseteq R_2$ と仮定し、任意の $x \in X$ をとる。任意の $y \in [x]_{R_1}$ に対し $x \mathrel{R_1} y$ であり、仮定 $R_1 \subseteq R_2$ より $x \mathrel{R_2} y$、すなわち $y \in [x]_{R_2}$ である。よって $[x]_{R_1} \subseteq [x]_{R_2}$。

**(2) $\Rightarrow$ (3):** (2) を仮定し、任意の $B_1 \in X / R_1$ をとる。ある $x \in X$ が存在して $B_1 = [x]_{R_1}$ と書ける。$B_2 = [x]_{R_2} \in X / R_2$ とおくと、(2) より $B_1 = [x]_{R_1} \subseteq [x]_{R_2} = B_2$ である。

**(3) $\Rightarrow$ (1):** (3) を仮定し、任意の $(x, y) \in R_1$ をとる。$B_1 = [x]_{R_1} \in X / R_1$ とおくと、[同値類の基本定理](@thm-04-02-equivalence-class-properties)の (1) および @eq-04-02-equivalence-class より $x \in B_1$ かつ $y \in B_1$ である。仮定 (3) より、ある $B_2 \in X / R_2$ が存在して $B_1 \subseteq B_2$ が成り立つから、$x \in B_2$ かつ $y \in B_2$ である。ここで $B_2 \in X / R_2$ より、ある $z \in X$ で $B_2 = [z]_{R_2}$ と書けるから、$z \mathrel{R_2} x$ かつ $z \mathrel{R_2} y$ である。$R_2$ の[対称律](@def-04-01-fundamental-properties)より $x \mathrel{R_2} z$、[推移律](@def-04-01-fundamental-properties)より $x \mathrel{R_2} y$、すなわち $(x, y) \in R_2$ を得る。よって $R_1 \subseteq R_2$ である。

最後に、等式 @eq-04-02-refinement-union を[双方向包含](@prp-02-01-inclusion-properties)によって示す。任意の $B_2 \in X / R_2$ に対し、[集合族](@def-02-04-set-family) $\mathcal{F} = \{B_1 \in X / R_1 \mid B_1 \subseteq B_2\}$ とおく。すべての $B_1 \in \mathcal{F}$ について $B_1 \subseteq B_2$ が成り立つから、[一般の和集合の最小性](@prp-02-04-basic-properties)により $\bigcup \mathcal{F} \subseteq B_2$ である。逆に、任意の $x \in B_2$ をとる。$B_2 \in X / R_2$ はある $z \in X$ について $B_2 = [z]_{R_2}$ と書け、$x \in [z]_{R_2}$ であるから[同値類の基本定理](@thm-04-02-equivalence-class-properties)の (2) より $B_2 = [x]_{R_2}$ である。すると (2) より $[x]_{R_1} \subseteq [x]_{R_2} = B_2$ となるから、$[x]_{R_1} \in \mathcal{F}$ である。さらに[同値類の基本定理](@thm-04-02-equivalence-class-properties)の (1) より $x \in [x]_{R_1}$ であるから、$x \in \bigcup \mathcal{F}$ を得る。よって $B_2 \subseteq \bigcup \mathcal{F}$ であり、[双方向包含](@prp-02-01-inclusion-properties)によって @eq-04-02-refinement-union が成り立つ。
:::

---

### 具体例・反例

[同値関係](@def-04-02-equivalence-relation)と[分割](@def-04-02-partition)の[全単射](@def-03-03-injective-surjective-bijective)対応の具体的な姿を有限集合 $X = \{1, 2, 3\}$ 上で余すところなく列挙し、さらに「[同値関係](@def-04-02-equivalence-relation)の3公理」や「[分割](@def-04-02-partition)の3条件」のどれか1つが欠けたときに何が壊れるかを反例で確認しよう。

::: {#exm-04-02-partition-and-counterexamples}
## 有限集合上の全列挙と、公理・条件が欠けたときの反例

1. **$X = \{1, 2, 3\}$ 上の全5通りの[同値関係](@def-04-02-equivalence-relation)と[分割](@def-04-02-partition):**
   3元集合 $X = \{1, 2, 3\}$ の[分割](@def-04-02-partition)は、ブロックの個数とサイズ（$1 + 1 + 1$、$2 + 1$、$3$）で分類するとちょうど 5 通り存在し、[同値関係と分割の基本定理](@thm-04-02-equivalence-partition-bijection)によって[同値関係](@def-04-02-equivalence-relation)もまたちょうど 5 通り存在する。

   | 番号 | [分割](@def-04-02-partition) $\mathcal{D} \in \operatorname{Part}(X)$ | 対応する[同値関係](@def-04-02-equivalence-relation) $R_{\mathcal{D}} \in \operatorname{Eq}(X)$ | 特徴 |
   |---|---|---|---|
   | (i) | $\bigl\{\{1\},\; \{2\},\; \{3\}\bigr\}$ | $\Delta_X = \{(1, 1), (2, 2), (3, 3)\}$ | 最も細かい（最小の[同値関係](@def-04-02-equivalence-relation)） |
   | (ii) | $\bigl\{\{1, 2\},\; \{3\}\bigr\}$ | $\Delta_X \cup \{(1, 2), (2, 1)\}$ | 1 と 2 のみ同一視 |
   | (iii) | $\bigl\{\{1, 3\},\; \{2\}\bigr\}$ | $\Delta_X \cup \{(1, 3), (3, 1)\}$ | 1 と 3 のみ同一視 |
   | (iv) | $\bigl\{\{2, 3\},\; \{1\}\bigr\}$ | $\Delta_X \cup \{(2, 3), (3, 2)\}$ | 2 と 3 のみ同一視 |
   | (v) | $\bigl\{\{1, 2, 3\}\bigr\}$ | $X \times X$ | 最も粗い（最大の[同値関係](@def-04-02-equivalence-relation)） |

   たとえば、(i) は (ii)〜(v) すべての[細分](@prp-04-02-refinement)であり、(ii)・(iii)・(iv) はいずれも (v) の[細分](@prp-04-02-refinement)であるが、(ii) と (iii) は互いに一方が他方の[細分](@prp-04-02-refinement)にはなっていない（$R_{\text{(ii)}} \nsubseteq R_{\text{(iii)}}$ かつ $R_{\text{(iii)}} \nsubseteq R_{\text{(ii)}}$）。なお、$n$ 元集合の[分割](@def-04-02-partition)の総数（[同値関係](@def-04-02-equivalence-relation)の総数）は組合せ論で**ベル数**（Bell number）と呼ばれ、$n = 0, 1, 2, 3, 4$ に対してそれぞれ $1, 1, 2, 5, 15$ である（$n = 4$ の計算は演習問題 6 の (1)）。

2. **[同値関係](@def-04-02-equivalence-relation)の3公理のいずれかが欠けたときの反例:**
   [同値関係](@def-04-02-equivalence-relation)でない一般の[二項関係](@def-04-01-binary-relation) $R \subseteq X \times X$ に対しても、形式的に[部分集合](@def-02-01-subset) $C_R(x) = \{y \in X \mid x \mathrel{R} y\}$ とその族 $\mathcal{F}_R = \{C_R(x) \mid x \in X\}$ を作ってみると、3公理のどれが欠けても $\mathcal{F}_R$ は $X$ の[分割](@def-04-02-partition)にならない場合が生じる（$X = \{1, 2, 3\}$ とする）。
   * **[反射律](@def-04-01-fundamental-properties)のみ欠如:** $R_1 = \{(1, 1), (2, 2), (1, 2), (2, 1)\}$（対称・推移 ○、反射 ×）。このとき $C_{R_1}(1) = C_{R_1}(2) = \{1, 2\}$、$C_{R_1}(3) = \emptyset$ となり、$\mathcal{F}_{R_1} = \{\{1, 2\}, \emptyset\}$ は**[空集合](@def-02-01-empty-set)を含み**（非空性破綻）、さらに $\bigcup \mathcal{F}_{R_1} = \{1, 2\} \neq X$（被覆性破綻）となる。
   * **[対称律](@def-04-01-fundamental-properties)のみ欠如:** $R_2 = \Delta_X \cup \{(1, 2)\}$（反射・推移 ○、対称 ×）。このとき $C_{R_2}(1) = \{1, 2\}$、$C_{R_2}(2) = \{2\}$、$C_{R_2}(3) = \{3\}$ となり、$\{1, 2\} \neq \{2\}$ であるにもかかわらず $\{1, 2\} \cap \{2\} = \{2\} \neq \emptyset$ となって**[対ごとに互いに素](@def-02-04-pairwise-disjoint)が破綻**する。
   * **[推移律](@def-04-01-fundamental-properties)のみ欠如:** $R_3 = \Delta_X \cup \{(1, 2), (2, 1), (2, 3), (3, 2)\}$（反射・対称 ○、推移 ×）。このとき $C_{R_3}(1) = \{1, 2\}$、$C_{R_3}(2) = \{1, 2, 3\}$、$C_{R_3}(3) = \{2, 3\}$ となり、異なる[集合](@def-02-01-set-and-membership)どうしが重なり合って**[対ごとに互いに素](@def-02-04-pairwise-disjoint)が破綻**する。

3. **[分割](@def-04-02-partition)の3条件のいずれかが欠けた反例（$X = \{1, 2, 3\}$）:**
   * $\mathcal{D}_1 = \{\{1, 2\}, \{3\}, \emptyset\}$: 条件 (2)・(3) は満たすが、$\emptyset \in \mathcal{D}_1$ より**非空性 (1) が破綻**（[分割](@def-04-02-partition)ではない。実際、仮に $\emptyset$ を許すと、同じ[同値関係](@def-04-02-equivalence-relation)に $\{\{1, 2\}, \{3\}\}$ と $\{\{1, 2\}, \{3\}, \emptyset\}$ の2つが対応してしまい[全単射](@def-03-03-injective-surjective-bijective)が崩れる）。
   * $\mathcal{D}_2 = \{\{1, 2\}, \{2, 3\}\}$: 条件 (1)・(3) は満たすが、$\{1, 2\} \cap \{2, 3\} = \{2\} \neq \emptyset$ より**[対ごとに互いに素](@def-02-04-pairwise-disjoint) (2) が破綻**（式 @eq-04-02-relation-from-partition で関係を作ると $(1, 2), (2, 3) \in R$ なのに $(1, 3) \notin R$ となり[推移律](@def-04-01-fundamental-properties)が破綻する）。
   * $\mathcal{D}_3 = \{\{1, 2\}\}$: 条件 (1)・(2) は満たすが、$\bigcup \mathcal{D}_3 = \{1, 2\} \neq X$ より**被覆性 (3) が破綻**（式 @eq-04-02-relation-from-partition で関係を作ると $(3, 3) \notin R$ となり[反射律](@def-04-01-fundamental-properties)が破綻する）。
:::

[同値関係](@def-04-02-equivalence-relation)と[分割](@def-04-02-partition)の[全単射](@def-03-03-injective-surjective-bijective)対応 $\Phi \leftrightarrows \Psi$、および $X = \{1, 2, 3\}$ における全5通りの対応と[細分](@prp-04-02-refinement)階層を @fig-04-02-eq-partition-bijection に示す。

![同値関係と分割の全単射対応および3元集合上の全5通りの細分階層](../../assets/figures/fig-04-02-eq-partition-bijection.svg){#fig-04-02-eq-partition-bijection}

<!-- FIGURE_SPEC
id: fig-04-02-eq-partition-bijection
output: assets/figures/fig-04-02-eq-partition-bijection.svg
type: svg
size: 960x480
description: |
  左右2パネル構成で、同値関係と分割の基本定理（全単射対応）と細分構造を視覚化する。
  左パネル「(a) 基本定理：全単射対応 Φ と Ψ」:
    左側に集合 Eq(X)（青楕円）、右側に集合 Part(X)（緑楕円）を配置する。
    上向きの弧矢印 Φ: R ↦ X / R（商集合をとる）と、下向きの弧矢印 Ψ: D ↦ R_D（同じブロックの元を結ぶ）を描き、中央に「Ψ ◦ Φ = id_{Eq(X)}」「Φ ◦ Ψ = id_{Part(X)}」「Φ は全単射・Φ^{-1} = Ψ」と明記する。
    下部に境界ケースとして「X = ∅ のとき Eq(∅) = {∅} ↔ Part(∅) = {∅}」を小さく添える。
  右パネル「(b) X = {1, 2, 3} 上の全5通りの同値関係・分割と細分階層」:
    下から上へ3段の階層図（ハッセ図風）を描く。各ノードのボックスに、分割の図（3点 1, 2, 3 を枠で囲んだミニ図）と分割表記および対応する同値関係を併記する:
      最下段（最も細かい・ブロック数3）: {{1}, {2}, {3}} ↔ Δ_X
      中段（ブロック数2、横並び3個）:
        左: {{1, 2}, {3}}
        中: {{1, 3}, {2}}
        右: {{2, 3}, {1}}
      最上段（最も粗い・ブロック数1）: {{1, 2, 3}} ↔ X × X
    最下段から中段3個へ、中段3個から最上段へ上向きの細分矢印（R_1 ⊆ R_2）を引き、右脇に縦矢印で「上へ行くほど関係が大きく（粗く）、下へ行くほど関係が小さく（細かい＝細分）」と注記する。
labels:
  - "(a) 同値関係と分割の全単射対応"
  - "(b) X = {1, 2, 3} 上の全5通りと細分階層"
  - "Eq(X)"
  - "Part(X)"
  - "Φ(R) = X / R"
  - "Ψ(D) = R_D"
  - "最も粗い（最大）: X × X"
  - "最も細かい（最小）: Δ_X"
style_notes: "白背景、クリーンな学術図表スタイル。左パネルは青と緑の対比、右パネルの5ノードは枠線で揃えて細分の上下関係が一目でわかるようにする。"
-->

本節では、[同値関係](@def-04-02-equivalence-relation)によって[集合](@def-02-01-set-and-membership) $X$ を[同値類](@def-04-02-equivalence-class)に[分割](@def-04-02-partition)し、[商集合](@def-04-02-quotient-set) $X / R$ という新しい[集合](@def-02-01-set-and-membership)を構成する仕組みを確立した。さらに[写像のファイバー分解](@cor-04-02-quotient-is-partition)によって、任意の[写像](@def-03-01-map) $f: X \to Y$ は[核同値関係](@prp-04-02-equivalence-basic-constructions) $R_f$ を通じて $X$ を[ファイバー](@def-03-02-image-and-preimage)ごとに[分割](@def-04-02-partition)することもわかった。次節 4.3 節では、元の[集合](@def-02-01-set-and-membership) $X$ から[商集合](@def-04-02-quotient-set) $X / R$ への[写像](@def-03-01-map)（標準射影）を導入したうえで、「[代表元](@def-04-02-equivalence-class)の選び方によらずに[商集合](@def-04-02-quotient-set)からの[写像](@def-03-01-map)を矛盾なく定義するための条件（well-defined 性と普遍性）」、および「任意の[写像](@def-03-01-map)を[全射](@def-03-03-injective-surjective-bijective)・[全単射](@def-03-03-injective-surjective-bijective)・[単射](@def-03-03-injective-surjective-bijective)の合成に分解する写像の標準分解定理」を厳密に展開する。

---

### 演習問題

1. 以下の各[集合](@def-02-01-set-and-membership) $X$ 上の[二項関係](@def-04-01-binary-relation) $R$ が[同値関係](@def-04-02-equivalence-relation)であることを証明し、すべての[同値類](@def-04-02-equivalence-class)・[商集合](@def-04-02-quotient-set) $X / R$・および[完全代表系](@def-04-02-quotient-set)を1つ求めよ。
   1. $X = \{1, 2, 3, 4, 5, 6\}$、$x \mathrel{R} y \;\Leftrightarrow\; x - y \text{ が偶数であり、かつ } (x \le 3 \Leftrightarrow y \le 3)$
   2. $X = \mathbb{Z}$、$x \mathrel{R} y \;\Leftrightarrow\; x^2 - y^2 \text{ が } 3 \text{ の倍数である}$

2. （原点を通る直線と実射影直線の原型）平面から原点を除いた[集合](@def-02-01-set-and-membership) $X = \mathbb{R}^2 \setminus \{(0, 0)\}$ 上に[二項関係](@def-04-01-binary-relation) $\sim$ を
   $$(x_1, y_1) \sim (x_2, y_2) \;\Longleftrightarrow\; \exists t \in \mathbb{R} \setminus \{0\},\; (x_2, y_2) = (tx_1, ty_1)$$
   によって定める。
   1. $\sim$ が $X$ 上の[同値関係](@def-04-02-equivalence-relation)であることを証明せよ。
   2. 任意の点 $(x_0, y_0) \in X$ の[同値類](@def-04-02-equivalence-class) $[(x_0, y_0)]$ の幾何学的意味を述べ、さらに半円周（端点の一方を除いたもの）を用いて[完全代表系](@def-04-02-quotient-set)を1つ具体的に与え、それが[完全代表系](@def-04-02-quotient-set)であることを証明せよ。
   3. 台集合に原点 $(0, 0)$ を加えて $X' = \mathbb{R}^2$ 上で同じ定義 $\exists t \in \mathbb{R} \setminus \{0\},\; (x_2, y_2) = (tx_1, ty_1)$ を考えると、これは[同値関係](@def-04-02-equivalence-relation)になるか判定せよ。一方、条件を「$\exists t \in \mathbb{R},\; (x_2, y_2) = (tx_1, ty_1)$」（$t = 0$ を許容）に変えた場合、$X' = \mathbb{R}^2$ 上で[同値関係](@def-04-02-equivalence-relation)になるかもあわせて判定せよ。

3. （[同値関係](@def-04-02-equivalence-relation)の2公理による特徴づけ）[集合](@def-02-01-set-and-membership) $X$ 上の[二項関係](@def-04-01-binary-relation) $R \subseteq X \times X$ について、$R$ が[同値関係](@def-04-02-equivalence-relation)であるための[必要十分条件](@def-01-02-necessary-sufficient)は、$R$ が次の2条件を同時に満たすことであることを証明せよ。
   * （[反射律](@def-04-01-fundamental-properties)）$\forall x \in X,\; x \mathrel{R} x$
   * （ユークリッド性）$\forall x, y, z \in X,\; \bigl((x \mathrel{R} y \land x \mathrel{R} z) \Rightarrow y \mathrel{R} z\bigr)$

4. （直積[同値関係](@def-04-02-equivalence-relation)、および[同値関係](@def-04-02-equivalence-relation)の[和集合](@def-02-02-union-intersection)・[合成](@def-04-01-relation-operations)）
   1. [集合](@def-02-01-set-and-membership) $X$ 上の[同値関係](@def-04-02-equivalence-relation) $\sim_X$ と[集合](@def-02-01-set-and-membership) $Y$ 上の[同値関係](@def-04-02-equivalence-relation) $\sim_Y$ に対し、[直積集合](@def-02-03-cartesian-product) $X \times Y$ 上の[二項関係](@def-04-01-binary-relation) $\sim$ を
      $$(x_1, y_1) \sim (x_2, y_2) \;\Longleftrightarrow\; (x_1 \sim_X x_2 \land y_1 \sim_Y y_2)$$
      で定める。$\sim$ が $X \times Y$ 上の[同値関係](@def-04-02-equivalence-relation)であることを証明し、さらに任意の $(x, y) \in X \times Y$ に対して[同値類](@def-04-02-equivalence-class)が
      $$[(x, y)]_\sim = [x]_{\sim_X} \times [y]_{\sim_Y}$$
      となることを示せ。
   2. [集合](@def-02-01-set-and-membership) $X$ 上の2つの[同値関係](@def-04-02-equivalence-relation) $R_1, R_2 \in \operatorname{Eq}(X)$ に対し、[和集合](@def-02-02-union-intersection) $R_1 \cup R_2$ が[同値関係](@def-04-02-equivalence-relation)にならない具体的な反例を $X = \{1, 2, 3\}$ 上で構成せよ。
   3. [集合](@def-02-01-set-and-membership) $X$ 上の2つの[同値関係](@def-04-02-equivalence-relation) $R_1, R_2 \in \operatorname{Eq}(X)$ に対し、[関係の合成](@def-04-01-relation-operations) $R_2 \circ R_1$ が $X$ 上の[同値関係](@def-04-02-equivalence-relation)であるための[必要十分条件](@def-01-02-necessary-sufficient)は
      $$R_2 \circ R_1 = R_1 \circ R_2$$
      であることを証明せよ。

5. （[同値閉包](@prp-04-02-equivalence-basic-constructions)の性質と計算）[集合](@def-02-01-set-and-membership) $X$ 上の[二項関係](@def-04-01-binary-relation) $R, S \subseteq X \times X$ とその[同値閉包](@prp-04-02-equivalence-basic-constructions) $\overline{R}, \overline{S}$（@eq-04-02-equivalence-closure）について、以下の各問に答えよ。
   1. 次の3性質を証明せよ。
      * $R \subseteq S \;\Longrightarrow\; \overline{R} \subseteq \overline{S}$（単調性）
      * $\overline{\overline{R}} = \overline{R}$（べき等性）
      * $R \in \operatorname{Eq}(X) \;\Longleftrightarrow\; \overline{R} = R$
   2. [集合](@def-02-01-set-and-membership) $X = \{1, 2, 3, 4\}$ 上の[二項関係](@def-04-01-binary-relation) $R = \{(1, 2), (2, 3)\}$ に対し、[同値閉包](@prp-04-02-equivalence-basic-constructions) $\overline{R}$ と[商集合](@def-04-02-quotient-set) $X / \overline{R}$ を具体的に求めよ。

6. （[分割](@def-04-02-partition)の数え上げと合同関係の[細分](@prp-04-02-refinement)）
   1. 4元集合 $X = \{1, 2, 3, 4\}$ 上の[同値関係](@def-04-02-equivalence-relation)（すなわち[分割](@def-04-02-partition)）の総数が $15$ 通りであることを、ブロックの個数とサイズによる場合分けを用いてすべて列挙・数え上げよ。
   2. 自然数 $m, n \in \mathbb{N}$ に対する $\mathbb{Z}$ 上の合同関係 $R_{\equiv_m}, R_{\equiv_n} \in \operatorname{Eq}(\mathbb{Z})$ について、次が成り立つことを証明せよ。
      $$R_{\equiv_m} \subseteq R_{\equiv_n} \;\Longleftrightarrow\; n \mid m$$
      さらにこの結果と[同値関係の包含と分割の細分](@prp-04-02-refinement)を用いて、$m = 6, n = 2$ のとき剰余類 $[0]_2, [1]_2 \in \mathbb{Z} / 2\mathbb{Z}$ が $\mathbb{Z} / 6\mathbb{Z}$ の剰余類の[和集合](@def-02-02-union-intersection)としてどのように分解されるか具体的に書き下せ。

::: {.callout-tip collapse="true"}
## ヒント・解答方針

**問1**

* **(1)** $X$ 上の[写像](@def-03-01-map) $f: X \to \{0, 1\} \times \{0, 1\}$ を、$x$ の偶奇（偶数なら $0$、奇数なら $1$）と $x \le 3$ の真偽（$x \le 3$ なら $0$、$x \ge 4$ なら $1$）の組として定義すると、$R$ は[核同値関係](@prp-04-02-equivalence-basic-constructions) $R_f$ に一致する（よって[核同値関係の同値性](@prp-04-02-equivalence-basic-constructions)より[同値関係](@def-04-02-equivalence-relation)である。直接3公理を確認してもよい）。
  * [同値類](@def-04-02-equivalence-class)は $[1] = [3] = \{1, 3\}$、$[2] = \{2\}$、$[4] = [6] = \{4, 6\}$、$[5] = \{5\}$ の4個。
  * [商集合](@def-04-02-quotient-set)は $X / R = \{\{1, 3\}, \{2\}, \{4, 6\}, \{5\}\}$。[完全代表系](@def-04-02-quotient-set)の一例は $\{1, 2, 4, 5\}$。
* **(2)** [写像](@def-03-01-map) $f: \mathbb{Z} \to \mathbb{Z} / 3\mathbb{Z}$ を $f(x) = [x^2]_3$（あるいは $x^2$ を $3$ で割った余り $f: \mathbb{Z} \to \{0, 1, 2\}$）とみなすと、$R = R_f$ より[同値関係](@def-04-02-equivalence-relation)である（直接確かめる場合も、[反射律](@def-04-01-fundamental-properties)は任意の $x \in \mathbb{Z}$ で $x^2 - x^2 = 0 = 3 \cdot 0$、[対称律](@def-04-01-fundamental-properties)は $x^2 - y^2$ が $3$ の倍数と仮定すると $y^2 - x^2 = -(x^2 - y^2)$ も $3$ の倍数、[推移律](@def-04-01-fundamental-properties)は $x^2 - y^2$ と $y^2 - z^2$ がともに $3$ の倍数と仮定すると $x^2 - z^2 = (x^2 - y^2) + (y^2 - z^2)$ も $3$ の倍数であることから直ちに従う）。
  * 任意の整数 $x$ を $3$ で割った余りは $0, 1, 2$ であり、それぞれ $x^2$ を $3$ で割った余りは $0, 1, 1$ となる。したがって、$x^2 - y^2$ が $3$ の倍数であるのは「$x, y$ がともに $3$ の倍数」または「$x, y$ がともに $3$ の倍数でない」場合に限られる。
  * [同値類](@def-04-02-equivalence-class)は $[0] = \{3k \mid k \in \mathbb{Z}\}$ と $[1] = \{x \in \mathbb{Z} \mid 3 \nmid x\} = \{3k + 1 \mid k \in \mathbb{Z}\} \cup \{3k + 2 \mid k \in \mathbb{Z}\}$ の2個。
  * [商集合](@def-04-02-quotient-set)は $\mathbb{Z} / R = \{[0], [1]\}$、[完全代表系](@def-04-02-quotient-set)の一例は $\{0, 1\}$。

**問2**

* **(1)**
  * **[反射律](@def-04-01-fundamental-properties):** $t = 1 \in \mathbb{R} \setminus \{0\}$ をとれば $(x_1, y_1) = (1 \cdot x_1, 1 \cdot y_1)$。
  * **[対称律](@def-04-01-fundamental-properties):** $(x_2, y_2) = (tx_1, ty_1)$（$t \neq 0$）ならば $t^{-1} \in \mathbb{R} \setminus \{0\}$ に対して $(x_1, y_1) = (t^{-1} x_2, t^{-1} y_2)$。
  * **[推移律](@def-04-01-fundamental-properties):** $(x_2, y_2) = (tx_1, ty_1)$ かつ $(x_3, y_3) = (sx_2, sy_2)$（$t, s \neq 0$）ならば $st \in \mathbb{R} \setminus \{0\}$ に対して $(x_3, y_3) = ((st)x_1, (st)y_1)$。
* **(2)** [同値類](@def-04-02-equivalence-class) $[(x_0, y_0)] = \{(tx_0, ty_0) \mid t \in \mathbb{R} \setminus \{0\}\}$ は、原点 $(0, 0)$ と点 $(x_0, y_0)$ を通る直線から原点を除いた点集合である。
  * [完全代表系](@def-04-02-quotient-set)の一例は、上半円周から左端点を除いた[集合](@def-02-01-set-and-membership)
    $$S = \bigl\{(x, y) \in \mathbb{R}^2 \;\big|\; x^2 + y^2 = 1 \land (y > 0 \lor (y = 0 \land x = 1))\bigr\} = \bigl\{(\cos\theta, \sin\theta) \;\big|\; 0 \le \theta < \pi\bigr\}$$
  * 検証：任意の $(x_0, y_0) \in X$ に対し $r = \sqrt{x_0^2 + y_0^2} > 0$ とおくと、点 $(x_0 / r, y_0 / r)$ と $(-x_0 / r, -y_0 / r)$ は単位円周上で原点に関して対称な2点であり、一方が $y > 0$ なら他方は $y < 0$、$y_0 = 0$ なら一方が $(1, 0)$ で他方が $(-1, 0)$ となるため、ちょうど一方のみが $S$ に属する（存在性と一意性。実際、$S$ の相異なる2点が同値なら $(x_2, y_2) = (tx_1, ty_1)$ で長さ $1$ より $|t| = 1$ となるが、$t = -1$ の原点対称な2点は $S$ の定義から同時には属さないため $t = 1$ しかあり得ない）。
* **(3)**
  * $t \in \mathbb{R} \setminus \{0\}$ のまま $X' = \mathbb{R}^2$ に広げた場合：(1) の証明は $(x, y) = (0, 0)$ でもそのまま成り立つため、**[同値関係](@def-04-02-equivalence-relation)になる**（原点の[同値類](@def-04-02-equivalence-class)は単元集合 $[(0, 0)] = \{(0, 0)\}$ として独立したブロックになる）。
  * $t \in \mathbb{R}$（$t = 0$ を許容）に変えた場合：$(1, 0) \sim (0, 0)$（$t = 0$）だが $(0, 0) \not\sim (1, 0)$（任意の $t \in \mathbb{R}$ で $(t \cdot 0, t \cdot 0) = (0, 0) \neq (1, 0)$）となり、**[対称律](@def-04-01-fundamental-properties)が破れて[同値関係](@def-04-02-equivalence-relation)にならない**。

**問3**

* **（$\Rightarrow$）** $R$ が[同値関係](@def-04-02-equivalence-relation)ならば[反射律](@def-04-01-fundamental-properties)は定義より成り立つ。また任意の $x, y, z \in X$ に対し $x \mathrel{R} y \land x \mathrel{R} z$ と仮定すると、[対称律](@def-04-01-fundamental-properties)より $y \mathrel{R} x$ を得、$y \mathrel{R} x \land x \mathrel{R} z$ に[推移律](@def-04-01-fundamental-properties)を適用して $y \mathrel{R} z$ を得る（ユークリッド性）。
* **（$\Leftarrow$）** [反射律](@def-04-01-fundamental-properties)とユークリッド性を仮定する。
  * **[対称律](@def-04-01-fundamental-properties):** 任意の $x, y \in X$ に対し $x \mathrel{R} y$ と仮定する。[反射律](@def-04-01-fundamental-properties)より $x \mathrel{R} x$ であるから、$x \mathrel{R} y \land x \mathrel{R} x$ にユークリッド性（$z = x$）を適用すると $y \mathrel{R} x$ を得る。
  * **[推移律](@def-04-01-fundamental-properties):** 任意の $x, y, z \in X$ に対し $x \mathrel{R} y \land y \mathrel{R} z$ と仮定する。上で示した[対称律](@def-04-01-fundamental-properties)を $x \mathrel{R} y$ に適用して $y \mathrel{R} x$ を得る。よって $y \mathrel{R} x \land y \mathrel{R} z$ にユークリッド性を適用すると $x \mathrel{R} z$ を得る。

**問4**

* **(1)** [反射律](@def-04-01-fundamental-properties)・[対称律](@def-04-01-fundamental-properties)・[推移律](@def-04-01-fundamental-properties)は成分ごとに $\sim_X, \sim_Y$ の各公理を適用すれば直ちに従う。さらに任意の $(u, v) \in X \times Y$ に対し、[直積集合の帰属条件](@eq-02-03-pair-membership)より
  $$(u, v) \in [(x, y)]_\sim \;\Leftrightarrow\; (x, y) \sim (u, v) \;\Leftrightarrow\; (x \sim_X u \land y \sim_Y v) \;\Leftrightarrow\; (u \in [x]_{\sim_X} \land v \in [y]_{\sim_Y}) \;\Leftrightarrow\; (u, v) \in [x]_{\sim_X} \times [y]_{\sim_Y}$$
  となり $[(x, y)]_\sim = [x]_{\sim_X} \times [y]_{\sim_Y}$ を得る。
* **(2)** $X = \{1, 2, 3\}$ 上で $R_1 = \Delta_X \cup \{(1, 2), (2, 1)\}$、$R_2 = \Delta_X \cup \{(2, 3), (3, 2)\}$ とおく（@exm-04-02-partition-and-counterexamples の (1) よりともに[同値関係](@def-04-02-equivalence-relation)）。このとき $(1, 2) \in R_1 \cup R_2$ かつ $(2, 3) \in R_1 \cup R_2$ であるが $(1, 3) \notin R_1 \cup R_2$ ゆえ、$R_1 \cup R_2$ は[推移的](@def-04-01-fundamental-properties)でなく[同値関係](@def-04-02-equivalence-relation)ではない。
* **(3)** $R_1, R_2 \in \operatorname{Eq}(X)$ より $\Delta_X \subseteq R_i,\; R_i^{-1} = R_i,\; R_i \circ R_i \subseteq R_i$（$i = 1, 2$、@eq-04-02-eq-char）。
  * **（$\Rightarrow$）:** $R_2 \circ R_1 \in \operatorname{Eq}(X)$ ならば特に[対称的](@def-04-01-fundamental-properties)であるから、[逆関係と合成の反準同型律](@prp-04-01-relation-operation-properties)より $R_2 \circ R_1 = (R_2 \circ R_1)^{-1} = R_1^{-1} \circ R_2^{-1} = R_1 \circ R_2$ を得る。
  * **（$\Leftarrow$）:** $R_2 \circ R_1 = R_1 \circ R_2$ と仮定し、@eq-04-02-eq-char の3式を確かめる。
    * **[反射律](@def-04-01-fundamental-properties):** [関係の合成の単位律と単調性](@prp-04-01-relation-operation-properties)より $\Delta_X = \Delta_X \circ \Delta_X \subseteq R_2 \circ R_1$。
    * **[対称律](@def-04-01-fundamental-properties):** $(R_2 \circ R_1)^{-1} = R_1^{-1} \circ R_2^{-1} = R_1 \circ R_2 = R_2 \circ R_1$。
    * **[推移律](@def-04-01-fundamental-properties):** [関係の合成の結合法則](@eq-04-01-rel-associativity)、仮定 $R_1 \circ R_2 = R_2 \circ R_1$、および[単調性](@prp-04-01-relation-operation-properties)より
      $$(R_2 \circ R_1) \circ (R_2 \circ R_1) = R_2 \circ (R_1 \circ R_2) \circ R_1 = R_2 \circ (R_2 \circ R_1) \circ R_1 = (R_2 \circ R_2) \circ (R_1 \circ R_1) \subseteq R_2 \circ R_1$$
      を得る。よって $R_2 \circ R_1 \in \operatorname{Eq}(X)$ である。

**問5**

* **(1)** [同値閉包の最小性](@prp-04-02-equivalence-basic-constructions)のみを用いて簡潔に証明できる。
  * **単調性:** $R \subseteq S$ と仮定すると、$R \subseteq S \subseteq \overline{S}$ かつ $\overline{S} \in \operatorname{Eq}(X)$ であるから、$\overline{R}$ の最小性により $\overline{R} \subseteq \overline{S}$ を得る。
  * **第3主張（$R \in \operatorname{Eq}(X) \Leftrightarrow \overline{R} = R$）:** （$\Leftarrow$）$\overline{R} \in \operatorname{Eq}(X)$ より明らか。（$\Rightarrow$）$R \in \operatorname{Eq}(X)$ かつ $R \subseteq R$ より、最小性から $\overline{R} \subseteq R$ であり、定義より $R \subseteq \overline{R}$ も成り立つから $\overline{R} = R$。
  * **べき等性:** $\overline{R} \in \operatorname{Eq}(X)$ であるから、第3主張を $\overline{R}$ に適用して $\overline{\overline{R}} = \overline{R}$ を得る。
* **(2)** $R = \{(1, 2), (2, 3)\}$ を含む任意の[同値関係](@def-04-02-equivalence-relation) $E \in \operatorname{Eq}(X)$ は、[反射律](@def-04-01-fundamental-properties)より $\Delta_X \subseteq E$、[対称律](@def-04-01-fundamental-properties)より $(2, 1), (3, 2) \in E$、[推移律](@def-04-01-fundamental-properties)より $(1, 3) \in E$、さらにその対称より $(3, 1) \in E$ をすべて含まなければならない。したがって $E_0 = (\{1, 2, 3\} \times \{1, 2, 3\}) \cup \{(4, 4)\}$ とおくと、$R \subseteq E$ を満たすすべての[同値関係](@def-04-02-equivalence-relation) $E \in \operatorname{Eq}(X)$ について $E_0 \subseteq E$ である。一方、$E_0$ は[分割](@def-04-02-partition) $\mathcal{D}_0 = \{\{1, 2, 3\}, \{4\}\}$ から誘導される[同値関係](@prp-04-02-relation-from-partition) $R_{\mathcal{D}_0}$ にほかならないため $E_0 \in \operatorname{Eq}(X)$ かつ $R \subseteq E_0$ である。よって最小性・一意性により $\overline{R} = E_0 = (\{1, 2, 3\} \times \{1, 2, 3\}) \cup \{(4, 4)\}$ であり、[商集合](@def-04-02-quotient-set)は $X / \overline{R} = \{\{1, 2, 3\}, \{4\}\}$ である。

**問6**

* **(1)** $X = \{1, 2, 3, 4\}$ の[分割](@def-04-02-partition)をブロックのサイズの組合せで分類すると以下の5型があり、重複なくすべて尽くされる。
  * **4（1ブロック）:** $\{\{1, 2, 3, 4\}\}$ の **1通り**。
  * **3 + 1（2ブロック）:** 単独の1元を選ぶ選び方4通り（$\{\{2, 3, 4\}, \{1\}\}, \{\{1, 3, 4\}, \{2\}\}, \{\{1, 2, 4\}, \{3\}\}, \{\{1, 2, 3\}, \{4\}\}$）の **4通り**。
  * **2 + 2（2ブロック）:** 元 $1$ と同じブロックに入る相手を選ぶ3通り（$\{\{1, 2\}, \{3, 4\}\}, \{\{1, 3\}, \{2, 4\}\}, \{\{1, 4\}, \{2, 3\}\}$）の **3通り**。
  * **2 + 1 + 1（3ブロック）:** 2元ブロックの選び方 $\binom{4}{2} = 6$ 通り（$\{1, 2\}, \{1, 3\}, \{1, 4\}, \{2, 3\}, \{2, 4\}, \{3, 4\}$ のそれぞれと残り2元の各単元集合）の **6通り**。
  * **1 + 1 + 1 + 1（4ブロック）:** $\{\{1\}, \{2\}, \{3\}, \{4\}\}$ の **1通り**。
  * 合計 $1 + 4 + 3 + 6 + 1 = 15$ 通りであり、[同値関係と分割の基本定理](@thm-04-02-equivalence-partition-bijection)により[同値関係](@def-04-02-equivalence-relation)の総数も $15$ 通りである。
* **(2)**
  * **（$\Leftarrow$）:** $n \mid m$ と仮定すると、ある $q \in \mathbb{N}$ が存在して $m = nq$ である。任意の $(a, b) \in R_{\equiv_m}$ をとると、ある $k \in \mathbb{Z}$ で $a - b = mk = n(qk)$（$qk \in \mathbb{Z}$）と書けるから $(a, b) \in R_{\equiv_n}$ である。よって $R_{\equiv_m} \subseteq R_{\equiv_n}$。
  * **（$\Rightarrow$）:** $R_{\equiv_m} \subseteq R_{\equiv_n}$ と仮定する。$m - 0 = m \cdot 1$ より $(m, 0) \in R_{\equiv_m}$ であるから、仮定より $(m, 0) \in R_{\equiv_n}$ である。したがってある $k \in \mathbb{Z}$ が存在して $m = m - 0 = nk$ が成り立つ。ここで $m, n \in \mathbb{N}$（すなわち $m > 0,\; n > 0$）ゆえ $k > 0$ でなければならず $k \in \mathbb{N}$ である。よって $n \mid m$ を得る。
  * **$m = 6, n = 2$ の具体分解:** $2 \mid 6$ ゆえ $R_{\equiv_6} \subseteq R_{\equiv_2}$ であり、@eq-04-02-refinement-union より
    $$[0]_2 = [0]_6 \cup [2]_6 \cup [4]_6, \qquad [1]_2 = [1]_6 \cup [3]_6 \cup [5]_6$$
    となる。
:::
