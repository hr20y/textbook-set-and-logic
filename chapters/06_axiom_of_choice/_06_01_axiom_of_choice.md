## 選択公理の定式化と基本帰結

### 導入

第1章から第5章にかけて、私たちは[命題](@def-01-01-proposition)・述語論理、[集合](@def-02-01-set-and-membership)の基本演算、[写像](@def-03-01-map)、[二項関係](@def-04-01-binary-relation)（[同値関係](@def-04-02-equivalence-relation)と[順序関係](@def-04-04-partial-order)）、そして[濃度](@def-05-03-cardinal-comparison)の理論を、一歩も論理の飛躍を許さずに積み上げてきた。その過程で、ある重要な方針を一貫して守ってきたことに気づいているだろうか。すなわち、**「選択公理を使わずにどこまで証明できるか」**を明確に切り分ける方針である。

実際、[有限個の空でない集合の直積の非空性](@prp-03-04-choice-function-and-sections)、$\mathbb{N}$ の[整列性](@thm-04-04-natural-numbers-well-ordering)を用いた[全射](@def-03-03-injective-surjective-bijective) $\mathbb{N} \to A$ の[右逆写像の構成](@thm-05-01-countable-characterizations)、[列挙族が与えられた可算和の可算性](@thm-05-01-countable-union)、[カントールの定理](@thm-05-02-cantors-theorem)、そして[クナスター＝タルスキの不動点定理](@lem-05-03-knaster-tarski-powerset)を用いた[シュレーダー＝ベルンシュタインの定理](@thm-05-03-schroder-bernstein)はいずれも選択公理を一切使わずに証明できた。

しかしその一方で、私たちはこれまでの各章の要所で、**無限個の[任意集合](@def-02-01-set-and-membership)から一斉に1つずつ元を選び出す操作**に何度も直面し、そのつど第6章への橋渡しとして保留してきた。

* **第3章（3.3 節・3.4 節）:** 任意の[全射](@def-03-03-injective-surjective-bijective) $f: X \to Y$ に[右逆写像](@def-03-03-inverses)が存在するか？ 空でない[集合](@def-02-01-set-and-membership)からなる一般の[添字付き集合族](@def-02-04-set-family) $(A_\lambda)_{\lambda \in \Lambda}$ の[直積](@def-03-04-general-cartesian-product) $\prod_{\lambda \in \Lambda} A_\lambda$ は空でないか？ すべての[成分写像](@cor-03-04-product-maps-and-decomposition)が[全射](@def-03-03-injective-surjective-bijective)のとき[直積写像](@cor-03-04-product-maps-and-decomposition) $\prod_{\lambda \in \Lambda} g_\lambda$ も[全射](@def-03-03-injective-surjective-bijective)になるか？
* **第4章（4.2 節・4.3 節）:** 任意の[同値関係](@def-04-02-equivalence-relation) $R \in \operatorname{Eq}(X)$ に対し、[標準射影](@def-04-03-canonical-projection) $\pi_R: X \to X / R$ の[右逆写像](@def-03-03-inverses)（および、その[値域](@def-03-01-map)として与えられる[完全代表系](@def-04-02-quotient-set) $S \subseteq X$）がつねに存在するか？
* **第5章（5.1 節・5.3 節）:** 列挙族を事前に与えない「[可算個](@def-05-01-countable-set)の[可算集合](@def-05-01-countable-set)の[和集合](@def-02-04-general-union-intersection)」はつねに[可算集合](@def-05-01-countable-set)か？ すべての[無限集合](@def-05-01-finite-and-infinite)は自身の[真部分集合](@def-02-01-subset)と[対等](@def-05-01-equinumerosity)（デデキント無限）か？ 任意の2つの[集合](@def-02-01-set-and-membership) $A, B$ について必ず $\lvert A \rvert \le \lvert B \rvert$ または $\lvert B \rvert \le \lvert A \rvert$ が成り立つか（[濃度](@def-05-03-cardinal-comparison)の比較可能性）？

最終章である第6章では、現代数学（ZFC）の根幹を支える**選択公理**を正面から定式化し、第3章〜第5章のすべての伏線を回収したうえで、選択公理が**ツォルンの補題**（6.2 節）および**整列可能定理**（6.3 節）と論理的に完全に[同値](@def-01-01-biconditional)であることを証明する。

本節では、その第1歩として以下の3つの柱を展開する。

1. **選択公理の定式化と5つの[同値表現](@def-01-01-biconditional):** 選択公理（$\mathrm{AC}$）を[集合族](@def-02-04-set-family)の[選択関数](@def-03-04-choice-function)の存在として正式に定式化し、[一般の直積](@def-03-04-general-cartesian-product)の非空性・[全射](@def-03-03-injective-surjective-bijective)の[右逆写像](@def-03-03-inverses)・[対ごとに互いに素な集合族](@def-02-04-pairwise-disjoint)の選択集合（[完全代表系](@def-04-02-quotient-set)）・[べき集合](@def-02-03-power-set)上の[選択関数](@def-03-04-choice-function)という5つの標準表現が互いに[同値](@def-01-01-biconditional)であることを証明する。
2. **選択公理の基本帰結:** [全射](@def-03-03-injective-surjective-bijective)による[濃度の大小](@def-05-03-cardinal-comparison)の特徴づけ、[商集合](@def-04-02-quotient-set)の[完全代表系](@def-04-02-quotient-set)と[濃度評価](@def-05-03-cardinal-comparison) $\lvert X / R \rvert \le \lvert X \rvert$、[一般の直積](@def-03-04-general-cartesian-product)の[空集合](@def-02-01-empty-set)条件の完全版、および[写像族の直積](@cor-03-04-product-maps-and-decomposition)における全射保存則（さらにこれが $\mathrm{AC}$ 自身と[同値](@def-01-01-biconditional)であること）を確立する。
3. **可算選択公理（$\mathrm{AC}_\omega$）とその役割:** 添字を[可算集合](@def-05-01-countable-set)に制限した**可算選択公理**を定式化し、5.1 節で保留した2大定理——「一般の[可算和](@def-02-04-general-union-intersection)の[可算性](@def-05-01-countable-set)」および「[無限集合](@def-05-01-finite-and-infinite)とデデキント無限集合の[同値性](@def-01-01-biconditional)（特に $\aleph_0$ が最小の[無限濃度](@def-05-03-cardinal-comparison)であること）」——を、従属選択公理や再帰定理を暗黙に用いることなく $\mathrm{AC}_\omega$ のみから完全に厳密に証明する。

---

### 選択公理の定式化と同値な表現

3.4 節で導入した「[集合族に対する選択関数](@def-03-04-choice-function)」を用いて、選択公理を正式に定式化しよう。

::: {#def-06-01-axiom-of-choice}
## 選択公理（$\mathrm{AC}$）
次の主張を**選択公理**（Axiom of Choice、略記 **$\mathrm{AC}$**）という。

> [空集合](@def-02-01-empty-set)を元にもたない任意の[集合族](@def-02-04-set-family) $\mathcal{F}$（すなわち $\emptyset \notin \mathcal{F}$、言い換えれば $\forall A \in \mathcal{F},\; A \neq \emptyset$）に対して、$\mathcal{F}$ の**[選択関数](@def-03-04-choice-function)**——すなわち、すべての $A \in \mathcal{F}$ に対して $c(A) \in A$ を満たす[写像](@def-03-01-map) $c: \mathcal{F} \to \bigcup \mathcal{F}$——が存在する。
:::

::: {.callout-note}
## 選択公理の性格・ZF からの独立性・本章の記述ルール
1. **純粋な存在公理（非構成的性格）:** [選択公理](@def-06-01-axiom-of-choice)は、与えられた[集合族](@def-02-04-set-family) $\mathcal{F}$ に対して「[選択関数](@def-03-04-choice-function) $c$ が**存在する**」ことだけを主張し、各[集合](@def-02-01-set-and-membership) $A \in \mathcal{F}$ からどの元 $c(A) \in A$ を選ぶかの具体的な規則やアルゴリズムは一切与えない。この「具体的な構成法なしに無限個の同時選択の存在を認める」という性格ゆえに、1904 年にエルンスト・ツェルメロ（Ernst Zermelo）が整列可能定理の証明のために[選択公理](@def-06-01-axiom-of-choice)を明示的に導入した当初、数学界で激しい議論が巻き起こった。
2. **ZF からの独立性と ZFC:** 公理的集合論における20世紀最大の成果の1つとして、クルト・ゲーデル（1938–1940 年）は「[選択公理](@def-06-01-axiom-of-choice)を除いた標準公理系 **ZF**（ツェルメロ＝フレンケル公理系）が無矛盾ならば、そこに[選択公理](@def-06-01-axiom-of-choice)を加えた公理系 **ZFC**（ZF + AC）も無矛盾である」ことを証明し、続いてポール・コーエン（1963 年）は「ZF が無矛盾ならば、[選択公理](@def-06-01-axiom-of-choice)の[否定](@def-01-01-negation)を加えた ZF + $\neg\mathrm{AC}$ も無矛盾である」ことを証明した。すなわち、ZF が無矛盾であるという仮定のもとで、[選択公理](@def-06-01-axiom-of-choice)は ZF から証明も反証もできない（**ZF から独立である**）。
3. **本章における厳密な記述ルール:** 本書は素朴集合論の枠組みで展開するため ZF 公理系の形式化には立ち入らないが、どの定理が[選択公理](@def-06-01-axiom-of-choice)に依存しどの定理が依存しないかを常に透明に保つため、**第6章では「[選択公理](@def-06-01-axiom-of-choice)（$\mathrm{AC}$）を仮定する」「可算選択公理（$\mathrm{AC}_\omega$）を仮定する」あるいは「[選択公理](@def-06-01-axiom-of-choice)を用いずに（通常の集合論の枠組みで）[同値](@def-01-01-biconditional)である」ことを、すべての[命題](@def-01-01-proposition)・定理で明示する**。
:::

[選択公理](@def-06-01-axiom-of-choice)は、集合論・代数学・解析学・位相空間論のそれぞれの場面に応じて、見かけの異なるさまざまな形で登場する。次の主定理は、第3章・第4章で準備してきた**5つの標準的な定式化**が、[選択公理](@def-06-01-axiom-of-choice)を含まない通常の集合論の枠組みにおいて**すべて[論理的に同値](@def-01-02-logical-equivalence)である**ことを示すものである。

::: {#thm-06-01-ac-equivalences}
## 選択公理の同値な表現
[選択公理](@def-06-01-axiom-of-choice)を含まない通常の集合論の枠組みにおいて、以下の5つの[命題](@def-01-01-proposition)は互いに[同値](@def-01-01-biconditional)である。

* **(AC1) [集合族の選択関数形](@def-06-01-axiom-of-choice):** [空集合](@def-02-01-empty-set)を元にもたない任意の[集合族](@def-02-04-set-family) $\mathcal{F}$（$\emptyset \notin \mathcal{F}$）に対して、[選択関数](@def-03-04-choice-function) $c: \mathcal{F} \to \bigcup \mathcal{F}$（$\forall A \in \mathcal{F},\; c(A) \in A$）が存在する。
* **(AC2) [一般の直積](@def-03-04-general-cartesian-product)の非空性形（乗法公理の添字族版）:** 空でない[集合](@def-02-01-set-and-membership)からなる任意の[添字付き集合族](@def-02-04-set-family) $(A_\lambda)_{\lambda \in \Lambda}$（$\forall \lambda \in \Lambda,\; A_\lambda \neq \emptyset$）に対して、[一般の直積集合](@def-03-04-general-cartesian-product) $\prod_{\lambda \in \Lambda} A_\lambda$ は空でない（$\prod_{\lambda \in \Lambda} A_\lambda \neq \emptyset$）。
* **(AC3) [全射](@def-03-03-injective-surjective-bijective)の[右逆写像形](@def-03-03-inverses)（切断の存在）:** 任意の[集合](@def-02-01-set-and-membership) $X, Y$ と任意の[全射](@def-03-03-injective-surjective-bijective) $f: X \to Y$ に対して、$f$ の[右逆写像](@def-03-03-inverses) $h: Y \to X$（すなわち $f \circ h = \mathrm{id}_Y$ を満たす[写像](@def-03-01-map)）が存在する。
* **(AC4) [対ごとに互いに素な集合族](@def-02-04-pairwise-disjoint)の選択集合形（[完全代表系形](@def-04-02-quotient-set)）:** [空集合](@def-02-01-empty-set)を元にもたず、かつ[対ごとに互いに素](@def-02-04-pairwise-disjoint)な任意の[集合族](@def-02-04-set-family) $\mathcal{D}$（すなわち $\emptyset \notin \mathcal{D}$ かつ相異なる $A, B \in \mathcal{D}$ に対し $A \cap B = \emptyset$）に対して、すべての $A \in \mathcal{D}$ とちょうど1点で交わる[部分集合](@def-02-01-subset) $S \subseteq \bigcup \mathcal{D}$——すなわち
  $$\forall A \in \mathcal{D},\; \exists! x \in S,\; x \in A$$ {#eq-06-01-choice-set}
  を満たす[部分集合](@def-02-01-subset) $S$（$\mathcal{D}$ の**選択集合**または**横断集合**）——が存在する。
* **(AC5) [べき集合](@def-02-03-power-set)上の[選択関数形](@def-03-04-choice-function):** 任意の[集合](@def-02-01-set-and-membership) $X$ に対して、$X$ 上の[選択関数](@def-03-04-choice-function) $c: \mathcal{P}(X) \setminus \{\emptyset\} \to X$（すなわち $\forall A \in \mathcal{P}(X) \setminus \{\emptyset\},\; c(A) \in A$）が存在する。
:::

::: {.proof}
循環 $\text{(AC1)} \Rightarrow \text{(AC2)} \Rightarrow \text{(AC3)} \Rightarrow \text{(AC4)} \Rightarrow \text{(AC1)}$、および双方向 $\text{(AC1)} \Leftrightarrow \text{(AC5)}$ を順に証明する。

**【(AC1) $\Rightarrow$ (AC2)】** $(A_\lambda)_{\lambda \in \Lambda}$ を空でない[集合](@def-02-01-set-and-membership)からなる任意の[添字付き集合族](@def-02-04-set-family)とする。その[値域](@def-03-01-map)として定まる[集合族](@def-02-04-set-family) $\mathcal{F} = \{A_\lambda \mid \lambda \in \Lambda\}$ を考えると、すべての $\lambda \in \Lambda$ で $A_\lambda \neq \emptyset$ であるから $\emptyset \notin \mathcal{F}$ である。(AC1) により $\mathcal{F}$ には[選択関数](@def-03-04-choice-function) $c: \mathcal{F} \to \bigcup \mathcal{F}$ が存在する。したがって[選択関数と直積の対応](@prp-03-04-choice-function-and-sections)（後半）より、$\prod_{\lambda \in \Lambda} A_\lambda \neq \emptyset$ を得る（なお $\Lambda = \emptyset$ のときは $\mathcal{F} = \emptyset$ であり、[空積の性質](@prp-03-04-basic-properties)より $\prod_{\lambda \in \emptyset} A_\lambda = \{(\emptyset, \emptyset, \emptyset)\} \neq \emptyset$ である）。

**【(AC2) $\Rightarrow$ (AC3)】** $f: X \to Y$ を任意の[全射](@def-03-03-injective-surjective-bijective)とする。[全射の特徴づけ](@prp-03-03-fiber-characterization)により、すべての $y \in Y$ に対して[ファイバー](@def-03-02-image-and-preimage) $f^{-1}(\{y\}) \subseteq X$ は空でない。よって $(f^{-1}(\{y\}))_{y \in Y}$ は空でない[集合](@def-02-01-set-and-membership)からなる[添字付き集合族](@def-02-04-set-family)であるから、(AC2) より $\prod_{y \in Y} f^{-1}(\{y\}) \neq \emptyset$ を得る。[全射の右逆写像と直積の対応](@prp-03-04-choice-function-and-sections)（[右逆写像全体を直積で表す式](@eq-03-04-right-inverses-as-product)）より、これは $f$ の[右逆写像](@def-03-03-inverses) $h: Y \to X$ が存在することにほかならない。

**【(AC3) $\Rightarrow$ (AC4)】** $\mathcal{D}$ を、[空集合](@def-02-01-empty-set)を元にもたず[対ごとに互いに素](@def-02-04-pairwise-disjoint)な任意の[集合族](@def-02-04-set-family)とし、$X = \bigcup \mathcal{D}$ とおく。このとき $\mathcal{D}$ は「$\emptyset \notin \mathcal{D}$」「[対ごとに互いに素](@def-02-04-pairwise-disjoint)」「$\bigcup \mathcal{D} = X$」の3条件をすべて満たすため、[集合](@def-02-01-set-and-membership) $X$ の**[分割](@def-04-02-partition)**である（$\mathcal{D} = \emptyset$ のときも $X = \emptyset$ の唯一の[分割](@def-04-02-partition)となる）。

[分割](@def-04-02-partition) $\mathcal{D}$ から[誘導される同値関係](@prp-04-02-relation-from-partition) $R = R_{\mathcal{D}} \in \operatorname{Eq}(X)$ に関して[商集合](@def-04-02-quotient-set)が $X / R = \mathcal{D}$ となる。[標準射影](@def-04-03-canonical-projection) $\pi_R: X \to X / R = \mathcal{D}$ は[つねに全射である](@prp-04-03-canonical-projection-properties)から、(AC3) により $\pi_R$ の[右逆写像](@def-03-03-inverses) $s: \mathcal{D} \to X$ が存在する。すると[右逆写像の値域と完全代表系の関係](@prp-04-03-canonical-projection-properties)により、[値域](@def-03-01-map) $S = \operatorname{Im}(s) \subseteq X = \bigcup \mathcal{D}$ は $R$ の[完全代表系](@def-04-02-quotient-set)である。[完全代表系の定義](@def-04-02-quotient-set)と $X / R = \mathcal{D}$ より、$S$ はすべての $A \in \mathcal{D}$ に対して $\exists! x \in S,\; x \in A$（@eq-06-01-choice-set）を満たす。

**【(AC4) $\Rightarrow$ (AC1)】** $\mathcal{F}$ を $\emptyset \notin \mathcal{F}$ なる任意の[集合族](@def-02-04-set-family)とし、$U = \bigcup \mathcal{F}$ とおく。$\mathcal{F}$ に属する[集合](@def-02-01-set-and-membership)たちは互いに交わり得るため、各[集合](@def-02-01-set-and-membership) $A \in \mathcal{F}$ に自分自身 $A$ を第2成分の「名札（タグ）」として付けた[直積](@def-02-03-cartesian-product)
$$\widetilde{A} = A \times \{A\} = \bigl\{(a, A) \in U \times \mathcal{F} \;\big|\; a \in A\bigr\} \subseteq U \times \mathcal{F}$$
を考え、新しい[集合族](@def-02-04-set-family)
$$\mathcal{D} = \bigl\{D \in \mathcal{P}(U \times \mathcal{F}) \;\big|\; \exists A \in \mathcal{F},\; D = \widetilde{A}\bigr\} = \bigl\{\widetilde{A} \;\big|\; A \in \mathcal{F}\bigr\}$$
を定める。以下、$\mathcal{D}$ が (AC4) の仮定を満たすことを確認する。

* **$\emptyset \notin \mathcal{D}$:** 任意の $A \in \mathcal{F}$ は $A \neq \emptyset$ かつ $\{A\} \neq \emptyset$ であるから、[直積集合の空集合条件](@prp-02-03-cartesian-product-empty-and-subset)より $\widetilde{A} = A \times \{A\} \neq \emptyset$ である。
* **$\mathcal{D}$ は[対ごとに互いに素](@def-02-04-pairwise-disjoint):** 任意の $A, B \in \mathcal{F}$ に対し $\widetilde{A} \cap \widetilde{B} \neq \emptyset$ と仮定する（[対偶](@thm-01-02-contrapositive)で示す）。するとある元 $z \in \widetilde{A} \cap \widetilde{B}$ が存在し、$\widetilde{A} = A \times \{A\}$ かつ $\widetilde{B} = B \times \{B\}$ より、ある $a \in A$ と $b \in B$ が存在して $z = (a, A) = (b, B)$ となる。[順序対の相等条件](@thm-02-03-ordered-pair-equality)より $A = B$ を得、したがって $\widetilde{A} = \widetilde{B}$ である。[対偶の同値性](@thm-01-02-contrapositive)より、$\widetilde{A} \neq \widetilde{B}$ ならば $\widetilde{A} \cap \widetilde{B} = \emptyset$ である。

よって (AC4) を $\mathcal{D}$ に適用すると、すべての $A \in \mathcal{F}$ に対して
$$\exists! z \in S,\; z \in A \times \{A\}$$ {#eq-06-01-tagged-unique}
を満たす[部分集合](@def-02-01-subset) $S \subseteq \bigcup \mathcal{D} \subseteq U \times \mathcal{F}$ が存在する。ここで[直積集合](@def-02-03-cartesian-product) $\mathcal{F} \times U$ の[部分集合](@def-02-01-subset)
$$G_c = \bigl\{(A, a) \in \mathcal{F} \times U \;\big|\; (a, A) \in S\bigr\}$$
を[グラフ](@def-03-01-correspondence)にもつ[対応](@def-03-01-correspondence) $c = (\mathcal{F}, U, G_c)$ を考え、任意の $A \in \mathcal{F}$ に対して $(A, a) \in G_c$ を満たす $a \in U$ がただ一つ存在し、かつそれが $a \in A$ を満たすことを確認する（$\mathcal{F} = \emptyset$ のときは $U = \emptyset,\; G_c = \emptyset$ ゆえ[空写像](@prp-03-01-boundary-maps) $c = (\emptyset, \emptyset, \emptyset)$ が[空虚な真](@prp-02-01-vacuous-quantifiers)として[選択関数](@def-03-04-choice-function)となる）。

* **存在性および $a \in A$:** @eq-06-01-tagged-unique より、ある元 $z \in S \cap (A \times \{A\})$ が存在する。$z \in A \times \{A\}$ であるからある $a \in A$ で $z = (a, A)$ と表され、$A \subseteq U$（[一般の和集合の包含関係](@prp-02-04-basic-properties)）より $a \in U$、さらに $(a, A) = z \in S$ より $(A, a) \in G_c$ である。
* **一意性（かつ任意の解が $A$ に属すること）:** $(A, a_1) \in G_c$ かつ $(A, a_2) \in G_c$（$a_1, a_2 \in U$）と仮定する。定義より $(a_1, A) \in S \subseteq \bigcup \mathcal{D}$ であるから、ある $B_1 \in \mathcal{F}$ が存在して $(a_1, A) \in \widetilde{B_1} = B_1 \times \{B_1\}$ となる。[順序対の相等条件](@thm-02-03-ordered-pair-equality)より $A = B_1$ かつ $a_1 \in B_1 = A$ であり、したがって $(a_1, A) \in S \cap (A \times \{A\})$ を得る。まったく同様に $(a_2, A) \in S \cap (A \times \{A\})$ も成り立つ。よって @eq-06-01-tagged-unique の一意性より $(a_1, A) = (a_2, A)$ であり、再び同じ定理より $a_1 = a_2$ を得る。

以上より、$c = (\mathcal{F}, U, G_c): \mathcal{F} \to \bigcup \mathcal{F}$ は well-defined な[写像](@def-03-01-map)であり、すべての $A \in \mathcal{F}$ に対し $c(A) \in A$ を満たす $\mathcal{F}$ の[選択関数](@def-03-04-choice-function)である。

**【(AC1) $\Rightarrow$ (AC5)】** $X$ を任意の[集合](@def-02-01-set-and-membership)とし、$\mathcal{F} = \mathcal{P}(X) \setminus \{\emptyset\}$ とおく。明らかに $\emptyset \notin \mathcal{F}$ であり、[集合族に対する選択関数の定義](@def-03-04-choice-function)で確認したとおり $\bigcup \mathcal{F} = X$ である。よって (AC1) を $\mathcal{F}$ に適用すれば、$X$ 上の[選択関数](@def-03-04-choice-function) $c: \mathcal{P}(X) \setminus \{\emptyset\} \to X$ が直ちに得られる。

**【(AC5) $\Rightarrow$ (AC1)】** $\mathcal{F}$ を $\emptyset \notin \mathcal{F}$ なる任意の[集合族](@def-02-04-set-family)とし、$X = \bigcup \mathcal{F}$ とおく。すべての $A \in \mathcal{F}$ に対して $A \subseteq X$（[一般の和集合の包含関係](@prp-02-04-basic-properties)）かつ $A \neq \emptyset$ であるから、$\mathcal{F} \subseteq \mathcal{P}(X) \setminus \{\emptyset\}$ が成り立つ。(AC5) を[集合](@def-02-01-set-and-membership) $X$ に適用すると[選択関数](@def-03-04-choice-function) $\tilde{c}: \mathcal{P}(X) \setminus \{\emptyset\} \to X$ が存在するから、その $\mathcal{F}$ への[制限](@def-03-01-restriction-and-extension) $c = \tilde{c}\vert_{\mathcal{F}}: \mathcal{F} \to X = \bigcup \mathcal{F}$ をとれば、任意の $A \in \mathcal{F}$ に対して $c(A) = \tilde{c}(A) \in A$ を満たす $\mathcal{F}$ の[選択関数](@def-03-04-choice-function)を得る。
:::

::: {.callout-note}
## 補足：(AC4) と同値関係の完全代表系、および (AC5) の次節での活躍
[選択公理の同値な表現](@thm-06-01-ac-equivalences)の証明中（`【(AC3) ⇒ (AC4)】`）で見たとおり、4.2 節の[同値関係と分割の基本定理](@thm-04-02-equivalence-partition-bijection)を通じて、**[選択公理の表現 (AC4)](@thm-06-01-ac-equivalences) は「任意の[集合](@def-02-01-set-and-membership) $X$ とその上の任意の[同値関係](@def-04-02-equivalence-relation) $R \in \operatorname{Eq}(X)$ に対して、$R$ の[完全代表系](@def-04-02-quotient-set) $S \subseteq X$ が存在する」という[命題](@def-01-01-proposition)とそのまま[同値](@def-01-01-biconditional)**である（実際、任意の[同値関係](@def-04-02-equivalence-relation) $R$ に対し $\mathcal{D} = X / R$ は[空集合](@def-02-01-empty-set)を元にもたず[対ごとに互いに素な集合族](@def-02-04-pairwise-disjoint)であり、逆にそのような任意の[集合族](@def-02-04-set-family) $\mathcal{D}$ に対し $X = \bigcup \mathcal{D}$ 上の $R_{\mathcal{D}}$ が $X / R_{\mathcal{D}} = \mathcal{D}$ を与える）。

また、**(AC5)「任意の[集合](@def-02-01-set-and-membership) $X$ 上の[選択関数](@def-03-04-choice-function) $c: \mathcal{P}(X) \setminus \{\emptyset\} \to X$ の存在」**は、次節 6.2 節で[選択公理](@def-06-01-axiom-of-choice)からツォルンの補題を証明する際（ひいては 6.3 節でツォルンの補題を経由して整列可能定理を導く際）の出発点として直接用いられる極めて便利な定式化である。
:::

![選択公理の5つの同値表現の循環関係と、タグ付けによる互いに素化の仕組み](../../assets/figures/fig-06-01-ac-equivalences.svg){#fig-06-01-ac-equivalences}

<!-- FIGURE_SPEC
id: fig-06-01-ac-equivalences
output: assets/figures/fig-06-01-ac-equivalences.svg
type: svg
size: 960x450
description: |
  左右2パネル構成で、選択公理の5つの同値表現の証明ループと、タグ付けによる互いに素化のアイデアを視覚化する。
  左パネル「(a) 選択公理の5つの同値表現（定理 6.1）」:
    中央左寄りに4つのノードを円環状に配置し、右寄りに (AC5) を配置して矢印で結ぶ:
      上: (AC1) 集合族の選択関数 c: F → ⋃F
      右: (AC2) 一般の直積の非空性 ∏ A_λ ≠ ∅
      下: (AC3) 全射の右逆写像 f ◦ h = id_Y
      左: (AC4) 互いに素な族の選択集合 S（完全代表系）
      (AC1) から外側に双方向矢印 ⇔ で結ぶ別ノード: (AC5) べき集合上の選択関数 P(X)\{∅} → X
    循環矢印に簡潔な根拠ラベルを添える:
      (AC1) → (AC2): 値域族 F = {A_λ}
      (AC2) → (AC3): ファイバー族 f^{-1}({y})
      (AC3) → (AC4): 標準射影 π_R の右逆写像
      (AC4) → (AC1): タグ付け A × {A}（強調・赤系矢印）
      (AC1) ⇔ (AC5): F = P(X)\{∅} と制限
  右パネル「(b) (AC4) ⇒ (AC1) の鍵：タグ付けによる交わりの解消」:
    上段「元の集合族 F（重なりあり）」:
      2つの楕円 A = {x, y} と B = {y, z} が共通元 y で重なっているベン図を描く（重なり部分を淡い橙で強調）。
    中央に下向き太矢印「タグ付け: A ↦ A × {A},  B ↦ B × {B}」。
    下段「タグ付き集合族 D（対ごとに互いに素）」:
      互いに完全に離れた2つの枠 A × {A} = {(x, A), (y, A)} と B × {B} = {(y, B), (z, B)} を左右に並べて描く。
      (y, A) ≠ (y, B) であることを強調し、選択集合 S（赤い破線丸で各枠から1点ずつ、たとえば (y, A) と (y, B) を選ぶ様子）を示し、「第1成分を取り出せば c(A) = y, c(B) = y ∈ A ∩ B の重複選択も許容！」と注記する。
labels:
  - "(a) 5つの同値表現と証明の循環"
  - "(b) タグ付けによる互いに素化"
  - "(AC1) 集合族の選択関数"
  - "(AC2) 一般の直積の非空性"
  - "(AC3) 全射の右逆写像"
  - "(AC4) 選択集合 / 完全代表系"
  - "(AC5) P(X) \\ {∅} の選択関数"
  - "A = {x, y}"
  - "B = {y, z}"
  - "A × {A} = {(x, A), (y, A)}"
  - "B × {B} = {(y, B), (z, B)}"
  - "(y, A) ≠ (y, B)"
  - "選択集合 S → 第1成分で c を構成"
style_notes: "白背景、クリーンな学術図表スタイル。左パネルは各ノードを角丸ボックスで整理し、循環矢印を青、核心のタグ付け矢印を赤で強調する。右パネルは重なっていた元 y がタグ付きで別点 (y, A), (y, B) に分離される様子を明快に示す。"
-->

[選択公理の5つの同値表現](@thm-06-01-ac-equivalences)を結ぶ証明の流れを @fig-06-01-ac-equivalences の (a) に、`【(AC4) ⇒ (AC1)】` の鍵であるタグ付け $\widetilde{A} = A \times \{A\}$ による互いに素化の仕組みを @fig-06-01-ac-equivalences の (b) に示した。

---

### 選択公理の基本帰結

[選択公理の5つの表現が同値であること](@thm-06-01-ac-equivalences)を示したので、第3章・第4章・第5章で保留していた重要な諸性質が、[選択公理](@def-06-01-axiom-of-choice)の直接の帰結として一挙に回収される。とくに (4) の「[写像族の直積](@cor-03-04-product-maps-and-decomposition)における[全射](@def-03-03-injective-surjective-bijective)の保存」は、単なる帰結にとどまらず**それ自体が[選択公理](@def-06-01-axiom-of-choice)と[同値](@def-01-01-biconditional)である**点にも注目しよう。

::: {#prp-06-01-ac-basic-consequences}
## 選択公理の基本帰結
[選択公理](@def-06-01-axiom-of-choice)（$\mathrm{AC}$）を仮定するとき、以下が成り立つ。

1. **[全射](@def-03-03-injective-surjective-bijective)による[濃度の大小](@def-05-03-cardinal-comparison)の特徴づけ（5.3 節の回収）:** 任意の**空でない**[集合](@def-02-01-set-and-membership) $A$ と任意の[集合](@def-02-01-set-and-membership) $B$ に対し、
   $$\lvert A \rvert \le \lvert B \rvert \;\Longleftrightarrow\; \text{全射 } g: B \to A \text{ が存在する。}$$ {#eq-06-01-cardinal-surjection}
   特に、任意の[集合](@def-02-01-set-and-membership) $X, Y$ に対し、[全射](@def-03-03-injective-surjective-bijective) $f: X \to Y$ が存在するならば $\lvert Y \rvert \le \lvert X \rvert$ である。
2. **[商集合](@def-04-02-quotient-set)の[完全代表系](@def-04-02-quotient-set)と[濃度評価](@def-05-03-cardinal-comparison)（4.2 節・4.3 節の回収）:** 任意の[集合](@def-02-01-set-and-membership) $X$ とその上の任意の[同値関係](@def-04-02-equivalence-relation) $R \in \operatorname{Eq}(X)$ に対し、[標準射影](@def-04-03-canonical-projection) $\pi_R: X \to X / R$ は[右逆写像](@def-03-03-inverses)をもち、$R$ の[完全代表系](@def-04-02-quotient-set) $S \subseteq X$ が存在する。さらに、
   $$\lvert X / R \rvert \le \lvert X \rvert$$ {#eq-06-01-quotient-cardinality}
   が成り立つ。
3. **[一般の直積集合](@def-03-04-general-cartesian-product)の[空集合](@def-02-01-empty-set)条件と[射影の全射性](@prp-03-04-projection-surjectivity)（3.4 節の回収）:** 任意の[添字付き集合族](@def-02-04-set-family) $(A_\lambda)_{\lambda \in \Lambda}$ に対し、
   $$\prod_{\lambda \in \Lambda} A_\lambda = \emptyset \;\Longleftrightarrow\; \exists \lambda \in \Lambda,\; A_\lambda = \emptyset$$ {#eq-06-01-product-empty-iff}
   が成り立つ。特に、すべての $\lambda \in \Lambda$ で $A_\lambda \neq \emptyset$ ならば、すべての $\mu \in \Lambda$ に対して第 $\mu$ [射影](@def-03-04-projection) $\pi_\mu: \prod_{\lambda \in \Lambda} A_\lambda \to A_\mu$ は**[全射](@def-03-03-injective-surjective-bijective)**である。
4. **[写像族の直積](@cor-03-04-product-maps-and-decomposition)における[全射](@def-03-03-injective-surjective-bijective)の保存（3.4 節の回収）:** 同じ[添字集合](@def-02-04-set-family) $\Lambda$ 上の2つの[添字付き集合族](@def-02-04-set-family) $(A_\lambda)_{\lambda \in \Lambda}$、$(B_\lambda)_{\lambda \in \Lambda}$ と[写像](@def-03-01-map)の族 $(g_\lambda: A_\lambda \to B_\lambda)_{\lambda \in \Lambda}$ に対し、すべての $\lambda \in \Lambda$ で $g_\lambda$ が[全射](@def-03-03-injective-surjective-bijective)であるならば、[直積写像](@cor-03-04-product-maps-and-decomposition) $\prod_{\lambda \in \Lambda} g_\lambda: \prod_{\lambda \in \Lambda} A_\lambda \to \prod_{\lambda \in \Lambda} B_\lambda$ も**[全射](@def-03-03-injective-surjective-bijective)**である。さらに逆に、この全射保存則がすべての[添字集合](@def-02-04-set-family) $\Lambda$ と[全射族](@def-03-03-injective-surjective-bijective) $(g_\lambda)_{\lambda \in \Lambda}$ に対して成り立つと仮定すると、[選択公理](@def-06-01-axiom-of-choice)（$\mathrm{AC}$）が導かれる（すなわち、この全射保存則自体が[選択公理](@def-06-01-axiom-of-choice)と[同値](@def-01-01-biconditional)である）。
:::

::: {.proof}
**(1)** まず後半（任意の[全射](@def-03-03-injective-surjective-bijective) $f: X \to Y \Rightarrow \lvert Y \rvert \le \lvert X \rvert$）を示す。$\mathrm{AC}$ の[同値表現 (AC3)](@thm-06-01-ac-equivalences)より、[全射](@def-03-03-injective-surjective-bijective) $f: X \to Y$ は[右逆写像](@def-03-03-inverses) $h: Y \to X$（$f \circ h = \mathrm{id}_Y$）をもつ。この等式は $f$ が $h$ の[左逆写像](@def-03-03-inverses)であることを意味するから、[左逆写像と単射の関係](@prp-03-03-one-sided-inverses)により $h: Y \to X$ は**[単射](@def-03-03-injective-surjective-bijective)**である。よって[濃度の大小比較の定義](@def-05-03-cardinal-comparison)より $\lvert Y \rvert \le \lvert X \rvert$ を得る。

これにより前半 @eq-06-01-cardinal-surjection の ($\Leftarrow$) が得られた。一方 ($\Rightarrow$) は[単射からの逆向きの全射の構成](@prp-05-03-comparison-basic-properties)により[選択公理](@def-06-01-axiom-of-choice)なしで既に証明されている。

**(2)** [標準射影](@def-04-03-canonical-projection) $\pi_R: X \to X / R$ は[つねに全射である](@prp-04-03-canonical-projection-properties)から、[全射の右逆写像の存在 (AC3)](@thm-06-01-ac-equivalences) により $\pi_R$ の[右逆写像](@def-03-03-inverses) $s: X / R \to X$ が存在する。すると[右逆写像の値域と完全代表系の関係](@prp-04-03-canonical-projection-properties)より $S = \operatorname{Im}(s) \subseteq X$ は $R$ の[完全代表系](@def-04-02-quotient-set)である。さらに (1) の後半を[全射](@def-03-03-injective-surjective-bijective) $\pi_R: X \to X / R$ に適用すれば、直ちに $\lvert X / R \rvert \le \lvert X \rvert$ を得る（あるいは[右逆写像](@def-03-03-inverses) $s: X / R \to X$ 自身が[単射](@def-03-03-injective-surjective-bijective)であることからも直接従う）。

**(3)** @eq-06-01-product-empty-iff の ($\Leftarrow$) は[空因子を含む直積の性質](@prp-03-04-basic-properties)により[選択公理](@def-06-01-axiom-of-choice)なしで既に証明されている。($\Rightarrow$) は[対偶の同値性](@thm-01-02-contrapositive)と[量化子の否定](@thm-01-03-quantifier-negation)より「$\bigl(\forall \lambda \in \Lambda,\; A_\lambda \neq \emptyset\bigr) \Rightarrow \prod_{\lambda \in \Lambda} A_\lambda \neq \emptyset$」と[同値](@def-01-01-biconditional)であり、これは[選択公理の表現 (AC2)](@thm-06-01-ac-equivalences)そのものである。さらに、すべての $\lambda \in \Lambda$ で $A_\lambda \neq \emptyset$ ならば[一般の直積の非空性 (AC2)](@thm-06-01-ac-equivalences)より $P = \prod_{\lambda \in \Lambda} A_\lambda \neq \emptyset$ となるため、[射影の全射性](@prp-03-04-projection-surjectivity)によりすべての $\mu \in \Lambda$ に対し第 $\mu$ [射影](@def-03-04-projection) $\pi_\mu: P \to A_\mu$ は[全射](@def-03-03-injective-surjective-bijective)である。

**(4)** $P_A = \prod_{\lambda \in \Lambda} A_\lambda,\; P_B = \prod_{\lambda \in \Lambda} B_\lambda,\; U_A = \bigcup_{\lambda \in \Lambda} A_\lambda,\; g = \prod_{\lambda \in \Lambda} g_\lambda: P_A \to P_B$ とおく。

* **【$\mathrm{AC} \Rightarrow$ 全射保存則】** すべての $\lambda \in \Lambda$ で $g_\lambda: A_\lambda \to B_\lambda$ が[全射](@def-03-03-injective-surjective-bijective)であると仮定し、任意の $y \in P_B$ をとる。任意の $\lambda \in \Lambda$ に対し $y(\lambda) \in B_\lambda$ であり、$g_\lambda$ の[全射性](@prp-03-03-fiber-characterization)より[ファイバー](@def-03-02-image-and-preimage)
  $$C_\lambda = g_\lambda^{-1}\bigl(\{y(\lambda)\}\bigr) \subseteq A_\lambda$$
  は空でない。よって[添字付き集合族](@def-02-04-set-family) $(C_\lambda)_{\lambda \in \Lambda}$ に[一般の直積の非空性 (AC2)](@thm-06-01-ac-equivalences) を適用すると、元 $x_0 \in \prod_{\lambda \in \Lambda} C_\lambda$ が存在する。$U_C = \bigcup_{\lambda \in \Lambda} C_\lambda$ とおくと、すべての $\lambda \in \Lambda$ で $C_\lambda \subseteq A_\lambda \subseteq U_A$ ゆえ $U_C \subseteq U_A$ である。そこで[包含写像](@def-03-01-basic-maps) $\iota: U_C \to U_A$ との[合成](@def-03-03-composition) $x = \iota \circ x_0: \Lambda \to U_A$ を考えると、$x \in U_A^\Lambda$ かつ任意の $\lambda \in \Lambda$ に対し $x(\lambda) = x_0(\lambda) \in C_\lambda \subseteq A_\lambda$ を満たすため $x \in P_A$ である。さらに任意の $\lambda \in \Lambda$ に対し、[直積写像の定義](@eq-03-04-product-map)と $x(\lambda) \in g_\lambda^{-1}(\{y(\lambda)\})$ より
  $$\bigl(g(x)\bigr)(\lambda) = g_\lambda\bigl(x(\lambda)\bigr) = y(\lambda)$$
  が成り立つから、[成分による相等条件](@prp-03-04-basic-properties)より $g(x) = y$ を得る。よって $g = \prod_{\lambda \in \Lambda} g_\lambda$ は[全射](@def-03-03-injective-surjective-bijective)である（なお $P_B = \emptyset$ のときは[空虚な真](@prp-02-01-vacuous-quantifiers)として成り立つ）。
* **【全射保存則 $\Rightarrow \mathrm{AC}$】** 逆に、この全射保存則が任意の[添字集合](@def-02-04-set-family) $\Lambda$ と[全射族](@def-03-03-injective-surjective-bijective)に対して成り立つと仮定し、[一般の直積の非空性 (AC2)](@thm-06-01-ac-equivalences) を導く。$(A_\lambda)_{\lambda \in \Lambda}$ を空でない[集合](@def-02-01-set-and-membership)からなる任意の[添字付き集合族](@def-02-04-set-family)とする。各 $\lambda \in \Lambda$ に対し単元集合 $B_\lambda = \{0\}$ と[定値写像](@def-03-01-basic-maps) $g_\lambda = c_0: A_\lambda \to \{0\}$ を定める。すべての $\lambda \in \Lambda$ で $A_\lambda \neq \emptyset$ であるから、各 $g_\lambda$ は値 $0$ をとる元を必ずもち、したがって**[全射](@def-03-03-injective-surjective-bijective)**である。仮定より[直積写像](@cor-03-04-product-maps-and-decomposition)
  $$g = \prod_{\lambda \in \Lambda} g_\lambda: \prod_{\lambda \in \Lambda} A_\lambda \to \prod_{\lambda \in \Lambda} \{0\}$$
  も[全射](@def-03-03-injective-surjective-bijective)である。ここで[終域](@def-03-01-map) $\prod_{\lambda \in \Lambda} \{0\}$ が空でないことを確認する：$\Lambda = \emptyset$ ならば[空積の性質](@prp-03-04-basic-properties)より $\prod_{\lambda \in \emptyset} \{0\} = \{(\emptyset, \emptyset, \emptyset)\} \neq \emptyset$ であり、$\Lambda \neq \emptyset$ ならば[定数族の直積と配置集合の関係](@prp-03-04-basic-properties)より $\prod_{\lambda \in \Lambda} \{0\} = \{0\}^\Lambda = \{c_0\} \neq \emptyset$ である。よって $\prod_{\lambda \in \Lambda} \{0\}$ は元 $y_0$ をもち、$g$ の[全射性](@def-03-03-injective-surjective-bijective)より $g(x) = y_0$ を満たす元 $x \in \prod_{\lambda \in \Lambda} A_\lambda$ が存在する。したがって $\prod_{\lambda \in \Lambda} A_\lambda \neq \emptyset$ であり、[選択公理と (AC2) の同値性](@thm-06-01-ac-equivalences)より $\mathrm{AC}$ が成り立つ。
:::

::: {.callout-note}
## 補足：有限の選択との対比、および全射による濃度比較（分割原理）に関する注意
1. **有限族の選択は[選択公理](@def-06-01-axiom-of-choice)不要:** 3.4 節の[有限族の選択関数の存在](@prp-03-04-choice-function-and-sections)で証明したとおり、空でない**有限個**の[集合](@def-02-01-set-and-membership) $A_1, \dots, A_n$ の[直積](@def-02-03-finite-cartesian-product)が非空であること、あるいは[終域](@def-03-01-map) $Y$ が[有限集合](@def-05-01-finite-and-infinite)である[全射](@def-03-03-injective-surjective-bijective) $f: X \to Y$ に[右逆写像](@def-03-03-inverses)が存在することは、[数学的帰納法](@prp-01-04-mathematical-induction)（と論理の規則）のみから[選択公理](@def-06-01-axiom-of-choice)なしで証明できる。[選択公理](@def-06-01-axiom-of-choice)が本質的に効いてくるのは、あくまで**無限個の[集合](@def-02-01-set-and-membership)から同時に元を選ぶ場面**である。
2. **「[全射の右逆写像 (AC3)](@thm-06-01-ac-equivalences)」と「[全射](@def-03-03-injective-surjective-bijective)から何らかの[単射](@def-03-03-injective-surjective-bijective)の存在（分割原理）」の微妙な違い:** [全射による濃度の大小の特徴づけ](@prp-06-01-ac-basic-consequences)では、[選択公理](@def-06-01-axiom-of-choice)から「[全射](@def-03-03-injective-surjective-bijective) $f: X \to Y$ が存在するならば[単射](@def-03-03-injective-surjective-bijective) $h: Y \to X$ が存在する（$\lvert Y \rvert \le \lvert X \rvert$）」を導いた。この結論だけを取り出した[命題](@def-01-01-proposition)（$f \circ h = \mathrm{id}_Y$ を要求せず、単に何らかの[単射](@def-03-03-injective-surjective-bijective) $Y \to X$ の存在だけを主張する[命題](@def-01-01-proposition)）を**分割原理**（Partition Principle）と呼ぶ。5.3 節の補足で触れたとおり、分割原理は ZF のみからは証明できない一方、「分割原理から一般の[選択公理](@def-06-01-axiom-of-choice) $\mathrm{AC}$ が導けるか」は1世紀以上にわたり集合論の代表的な未解決問題とされてきた（なお、2026 年 9 月 24 日付の原稿として 2026 年 10 月 6 日に公開されたプレプリントでは、ZF の無矛盾性のもとで分割原理は $\mathrm{AC}$ を導かないとする証明が主張されているが、専門家から検証上の懸念も指摘されており、決着の評価については今後の検証を待つ必要がある）。これに対し、[右逆写像](@def-03-03-inverses)の条件 $f \circ h = \mathrm{id}_Y$ まで課した[選択公理の表現 (AC3)](@thm-06-01-ac-equivalences) は $\mathrm{AC}$ と[同値](@def-01-01-biconditional)である。
:::

---

### 可算選択公理（$\mathrm{AC}_\omega$）とその役割

現代数学の多くの定理（とくに線形代数における任意次元の基底の存在、環論における極大イデアルの存在、位相空間論におけるチコノフの定理など）には一般の[選択公理](@def-06-01-axiom-of-choice) $\mathrm{AC}$（あるいは 6.2 節のツォルンの補題）が必要となる。一方で、[可算集合](@def-05-01-countable-set)の理論や初等的な実解析（数列の収束、関数の連続性、ルベーグ測度の可算加法性など）では、任意の巨大な[添字集合](@def-02-04-set-family) $\Lambda$ からの同時選択までは不要であり、**[添字集合](@def-02-04-set-family)が[可算集合](@def-05-01-countable-set) $\mathbb{N}$ の場合だけの選択**——**可算選択公理**——があれば十分なことが多い。

::: {#def-06-01-countable-choice}
## 可算選択公理（$\mathrm{AC}_\omega$）
次の主張を**可算選択公理**（Axiom of Countable Choice、略記 **$\mathrm{AC}_\omega$**）という。

> 自然数全体の[集合](@def-02-01-set-and-membership) $\mathbb{N}$ を[添字集合](@def-02-04-set-family)とする空でない[集合](@def-02-01-set-and-membership)の任意の列 $(A_n)_{n \in \mathbb{N}}$（すなわち $\forall n \in \mathbb{N},\; A_n \neq \emptyset$）に対して、[一般の直積集合](@def-03-04-general-cartesian-product) $\prod_{n \in \mathbb{N}} A_n$ は空でない（$\prod_{n \in \mathbb{N}} A_n \neq \emptyset$）。
:::

まず、一般の[選択公理](@def-06-01-axiom-of-choice)から[可算選択公理](@def-06-01-countable-choice)がただちに従うこと、および $\mathrm{AC}_\omega$ についても[選択公理の各表現](@thm-06-01-ac-equivalences)に対応する4つの[同値な表現](@def-01-01-biconditional)があることを確立しておこう。

::: {#prp-06-01-ac-omega-equivalences}
## 可算選択公理の同値な表現と $\mathrm{AC} \Rightarrow \mathrm{AC}_\omega$
[選択公理](@def-06-01-axiom-of-choice)（$\mathrm{AC}$）を仮定すれば[可算選択公理](@def-06-01-countable-choice)（$\mathrm{AC}_\omega$）が成り立つ。さらに、[選択公理](@def-06-01-axiom-of-choice)を含まない通常の集合論の枠組みにおいて、以下の4つの[命題](@def-01-01-proposition)は互いに[同値](@def-01-01-biconditional)である。

1. **[自然数添字の直積非空性](@def-06-01-countable-choice):** 空でない[集合](@def-02-01-set-and-membership)の任意の列 $(A_n)_{n \in \mathbb{N}}$ に対し $\prod_{n \in \mathbb{N}} A_n \neq \emptyset$ である。
2. **任意の[可算添字集合](@def-05-01-countable-set)の[直積非空性](@def-03-04-general-cartesian-product):** 任意の[可算集合](@def-05-01-countable-set) $\Lambda$ と、空でない[集合](@def-02-01-set-and-membership)からなる任意の[添字付き集合族](@def-02-04-set-family) $(A_\lambda)_{\lambda \in \Lambda}$ に対し $\prod_{\lambda \in \Lambda} A_\lambda \neq \emptyset$ である。
3. **[可算集合族](@def-05-01-countable-set)の[選択関数](@def-03-04-choice-function):** [空集合](@def-02-01-empty-set)を元にもたない任意の[可算集合族](@def-05-01-countable-set) $\mathcal{F}$ に対し、[選択関数](@def-03-04-choice-function) $c: \mathcal{F} \to \bigcup \mathcal{F}$ が存在する。
4. **[可算](@def-05-01-countable-set)な[終域](@def-03-01-map)をもつ[全射](@def-03-03-injective-surjective-bijective)の[右逆写像](@def-03-03-inverses):** [終域](@def-03-01-map) $Y$ が[可算集合](@def-05-01-countable-set)であるような任意の[全射](@def-03-03-injective-surjective-bijective) $f: X \to Y$ に対し、[右逆写像](@def-03-03-inverses) $h: Y \to X$ が存在する。
:::

::: {.proof}
$\mathrm{AC} \Rightarrow \mathrm{AC}_\omega$ は[選択公理の表現 (AC2)](@thm-06-01-ac-equivalences) において[添字集合](@def-02-04-set-family)を $\Lambda = \mathbb{N}$ ととることで直ちに従う。以下、(1)〜(4) の[同値性](@def-01-01-biconditional)を `(1) ⇔ (2)`、`(2) ⇔ (3)`、`(2) ⇔ (4)` によって示す。

* **【(2) $\Rightarrow$ (1)】** $\mathbb{N}$ は[可算集合](@def-05-01-countable-set)であるから自明である。
* **【(1) $\Rightarrow$ (2)】** $\Lambda$ を[可算集合](@def-05-01-countable-set)、$(A_\lambda)_{\lambda \in \Lambda}$ を空でない[集合](@def-02-01-set-and-membership)からなる[添字付き集合族](@def-02-04-set-family)とし、$U = \bigcup_{\lambda \in \Lambda} A_\lambda$ とおく。[単射による可算性の特徴づけ](@thm-05-01-countable-characterizations)により、[単射](@def-03-03-injective-surjective-bijective) $\alpha: \Lambda \to \mathbb{N}$ が存在する。各 $n \in \mathbb{N}$ に対し[集合](@def-02-01-set-and-membership) $B_n$ を
  $$B_n = \begin{cases} A_\lambda & \bigl(n \in \operatorname{Im}(\alpha) \text{ かつ } \alpha(\lambda) = n \text{ のとき}\bigr) \\ \{0\} & \bigl(n \notin \operatorname{Im}(\alpha) \text{ のとき}\bigr) \end{cases}$$
  と定める（$n \in \operatorname{Im}(\alpha)$ のとき $\alpha(\lambda) = n$ を満たす $\lambda \in \Lambda$ は $\alpha$ の[単射性](@def-03-03-injective-surjective-bijective)よりただ一つ定まるため well-defined である）。すべての $n \in \mathbb{N}$ に対し $B_n \neq \emptyset$ であるから、(1) により元 $y \in \prod_{n \in \mathbb{N}} B_n$ が存在する。任意の $\lambda \in \Lambda$ に対し $y(\alpha(\lambda)) \in B_{\alpha(\lambda)} = A_\lambda \subseteq U$ がただ一つ定まるから、[写像](@def-03-01-map) $x: \Lambda \to U,\; x(\lambda) = y(\alpha(\lambda))$（$\Lambda = \emptyset$ のときは[空写像](@prp-03-01-boundary-maps) $(\emptyset, \emptyset, \emptyset)$）は $\prod_{\lambda \in \Lambda} A_\lambda$ に属する。よって $\prod_{\lambda \in \Lambda} A_\lambda \neq \emptyset$ である。
* **【(2) $\Rightarrow$ (3)】** $\mathcal{F}$ を $\emptyset \notin \mathcal{F}$ なる[可算集合族](@def-05-01-countable-set)とする。$\Lambda = \mathcal{F}$ 上の[添字付き集合族](@def-02-04-set-family) $(A)_{A \in \mathcal{F}}$ に (2) を適用すると $\prod_{A \in \mathcal{F}} A \neq \emptyset$ であり、[選択関数と直積の対応](@prp-03-04-choice-function-and-sections)（前半）よりこれは $\mathcal{F}$ の[選択関数](@def-03-04-choice-function)の存在と一致する。
* **【(3) $\Rightarrow$ (2)】** $\Lambda$ を[可算集合](@def-05-01-countable-set)、$(A_\lambda)_{\lambda \in \Lambda}$ を空でない[集合](@def-02-01-set-and-membership)からなる[添字付き集合族](@def-02-04-set-family)とする。[値域](@def-03-01-map)の[集合族](@def-02-04-set-family) $\mathcal{F} = \{A_\lambda \mid \lambda \in \Lambda\}$ は、[写像](@def-03-01-map) $\Lambda \to \mathcal{F},\; \lambda \mapsto A_\lambda$ が[全射](@def-03-03-injective-surjective-bijective)であることから、[可算集合の全射像の可算性](@thm-05-01-countable-characterizations)により**[可算集合](@def-05-01-countable-set)**であり、かつ $\emptyset \notin \mathcal{F}$ である。よって (3) により $\mathcal{F}$ の[選択関数](@def-03-04-choice-function)が存在し、[選択関数と直積の対応](@prp-03-04-choice-function-and-sections)（後半）より $\prod_{\lambda \in \Lambda} A_\lambda \neq \emptyset$ を得る。
* **【(2) $\Rightarrow$ (4)】** [終域](@def-03-01-map) $Y$ が[可算集合](@def-05-01-countable-set)である[全射](@def-03-03-injective-surjective-bijective) $f: X \to Y$ をとる。[ファイバー族](@def-03-02-image-and-preimage) $(f^{-1}(\{y\}))_{y \in Y}$ はすべて空でないから、(2) より $\prod_{y \in Y} f^{-1}(\{y\}) \neq \emptyset$ であり、[全射の右逆写像と直積の対応](@prp-03-04-choice-function-and-sections)より $f$ の[右逆写像](@def-03-03-inverses)が存在する。
* **【(4) $\Rightarrow$ (2)】** $\Lambda$ を[可算集合](@def-05-01-countable-set)、$(A_\lambda)_{\lambda \in \Lambda}$ を空でない[集合](@def-02-01-set-and-membership)からなる[添字付き集合族](@def-02-04-set-family)とし、$U = \bigcup_{\lambda \in \Lambda} A_\lambda$ とおく。[直積集合](@def-02-03-cartesian-product) $\Lambda \times U$ の[部分集合](@def-02-01-subset)
  $$X = \bigl\{(\lambda, a) \in \Lambda \times U \;\big|\; a \in A_\lambda\bigr\}$$
  および[第1射影](@def-03-01-basic-maps)の[制限](@def-03-01-restriction-and-extension) $f: X \to \Lambda,\; (\lambda, a) \mapsto \lambda$ を考える。任意の $\lambda \in \Lambda$ に対し $A_\lambda \neq \emptyset$ よりある $a \in A_\lambda \subseteq U$ が存在し $(\lambda, a) \in X$ かつ $f(\lambda, a) = \lambda$ となるから、$f: X \to \Lambda$ は[可算](@def-05-01-countable-set)な[終域](@def-03-01-map) $\Lambda$ をもつ**[全射](@def-03-03-injective-surjective-bijective)**である。よって (4) より $f$ の[右逆写像](@def-03-03-inverses) $h: \Lambda \to X$（$f \circ h = \mathrm{id}_\Lambda$）が存在する。ここで[第2射影](@def-03-01-basic-maps)の[制限](@def-03-01-restriction-and-extension) $p_2: X \to U,\; (\lambda, a) \mapsto a$ との[合成](@def-03-03-composition) $x = p_2 \circ h: \Lambda \to U$ を考えると、任意の $\lambda \in \Lambda$ に対し $h(\lambda) \in X$ の第1成分は $f(h(\lambda)) = \lambda$、第2成分は $p_2(h(\lambda)) = x(\lambda)$ であるから $(\lambda, x(\lambda)) = h(\lambda) \in X$、すなわち $x(\lambda) \in A_\lambda$ が成り立つ（$\Lambda = \emptyset$ のときは $X = \emptyset,\; U = \emptyset,\; x = (\emptyset, \emptyset, \emptyset)$）。よって $x \in \prod_{\lambda \in \Lambda} A_\lambda$ であり $\prod_{\lambda \in \Lambda} A_\lambda \neq \emptyset$ を得る。
:::

それでは、5.1 節で保留していた2つの基本定理を、[可算選択公理](@def-06-01-countable-choice) $\mathrm{AC}_\omega$ のもとで完全に回収しよう。第1の定理は**一般の[可算和](@def-02-04-general-union-intersection)の[可算性](@def-05-01-countable-set)**である。

::: {#thm-06-01-ac-omega-countable-union}
## 可算選択公理のもとでの可算和の可算性（5.1 節の回収）
[可算選択公理](@def-06-01-countable-choice)（$\mathrm{AC}_\omega$）を仮定する。$\Lambda$ を[可算集合](@def-05-01-countable-set)とし、[添字付き集合族](@def-02-04-set-family) $(A_\lambda)_{\lambda \in \Lambda}$ のすべての成分 $A_\lambda$（$\lambda \in \Lambda$）が[可算集合](@def-05-01-countable-set)であるならば、[和集合](@def-02-04-general-union-intersection) $\bigcup_{\lambda \in \Lambda} A_\lambda$ も**[可算集合](@def-05-01-countable-set)**である。
:::

::: {.proof}
各 $\lambda \in \Lambda$ に対し、$A_\lambda$ から $\mathbb{N}$ への[単射全体](@def-03-03-injective-surjective-bijective)の[集合](@def-02-01-set-and-membership)
$$E_\lambda = \bigl\{f \in \mathbb{N}^{A_\lambda} \;\big|\; f \text{ は単射}\bigr\}$$
を考える。仮定より各 $A_\lambda$ は[可算集合](@def-05-01-countable-set)であるから、[単射による可算性の特徴づけ](@thm-05-01-countable-characterizations)により、すべての $\lambda \in \Lambda$ に対して $E_\lambda \neq \emptyset$ である。

ここで $\Lambda$ は[可算集合](@def-05-01-countable-set)であるから、[可算選択公理](@def-06-01-countable-choice) $\mathrm{AC}_\omega$（[可算選択公理の同値な表現](@prp-06-01-ac-omega-equivalences)）を[添字付き集合族](@def-02-04-set-family) $(E_\lambda)_{\lambda \in \Lambda}$ に適用すると、[一般の直積](@def-03-04-general-cartesian-product) $\prod_{\lambda \in \Lambda} E_\lambda$ は空でない。したがってある元 $(f_\lambda)_{\lambda \in \Lambda} \in \prod_{\lambda \in \Lambda} E_\lambda$ が存在し、すべての $\lambda \in \Lambda$ に対して $f_\lambda: A_\lambda \to \mathbb{N}$ は[単射](@def-03-03-injective-surjective-bijective)である。

こうして[単射族](@def-03-03-injective-surjective-bijective) $(f_\lambda: A_\lambda \to \mathbb{N})_{\lambda \in \Lambda}$ が得られたから、[列挙族を伴う可算和の可算性](@thm-05-01-countable-union)をそのまま適用することにより、[和集合](@def-02-04-general-union-intersection) $\bigcup_{\lambda \in \Lambda} A_\lambda$ が[可算集合](@def-05-01-countable-set)であることが直ちに従う。
:::

続いて、5.1 節の補足で予告した**デデキント無限集合**を正式に定義し、第2の定理——**[無限集合](@def-05-01-finite-and-infinite)とデデキント無限集合の[同値性](@def-01-01-biconditional)**——を証明しよう。

::: {#def-06-01-dedekind-infinite}
## デデキント無限集合
[集合](@def-02-01-set-and-membership) $X$ が自身の**[真部分集合](@def-02-01-subset)と[対等](@def-05-01-equinumerosity)**であるとき——すなわち、ある[真部分集合](@def-02-01-subset) $Y \subsetneq X$ が存在して $Y \approx X$ が成り立つとき——$X$ を**デデキント無限集合**（Dedekind-infinite set）という。デデキント無限集合でない[集合](@def-02-01-set-and-membership)を**デデキント有限集合**（Dedekind-finite set）という。
:::

次の定理の証明は、**従属選択公理や自然数上の再帰定理を暗黙に用いることなく、純粋に[可算選択公理](@def-06-01-countable-choice) $\mathrm{AC}_\omega$ のみで**「任意の[無限集合](@def-05-01-finite-and-infinite)が[可算無限部分集合](@def-05-01-countable-set)を含むこと（すなわち $\aleph_0 \le \lvert X \rvert$）」を導く見事な構成である。さらに、4条件のうちどの矢印に $\mathrm{AC}_\omega$ が使われ、どの矢印が[選択公理](@def-06-01-axiom-of-choice)なしで成り立つかも明確に確認しよう。

::: {#thm-06-01-infinite-iff-dedekind-infinite}
## 無限集合とデデキント無限集合の同値性（5.1 節の回収）
任意の[集合](@def-02-01-set-and-membership) $X$ に対し、以下の4つの条件を考える。

* **(a)** $X$ は[無限集合](@def-05-01-finite-and-infinite)である。
* **(b)** $\aleph_0 \le \lvert X \rvert$ である（すなわち[単射](@def-03-03-injective-surjective-bijective) $j: \mathbb{N} \to X$ が存在する）。
* **(c)** $X$ は[可算無限部分集合](@def-05-01-countable-set) $C \subseteq X$（$C \approx \mathbb{N}$）を含む。
* **(d)** $X$ は[デデキント無限集合](@def-06-01-dedekind-infinite)である。

このとき、以下が成り立つ。

1. [選択公理](@def-06-01-axiom-of-choice)を一切仮定せずに、$\text{(b)} \Longleftrightarrow \text{(c)} \Longrightarrow \text{(d)} \Longrightarrow \text{(a)}$ が成り立つ。
2. **[可算選択公理](@def-06-01-countable-choice)（$\mathrm{AC}_\omega$）を仮定すれば** $\text{(a)} \Longrightarrow \text{(b)}$ も成り立ち、したがって (a)〜(d) の4条件はすべて互いに[同値](@def-01-01-biconditional)である。特に、$\mathrm{AC}_\omega$ のもとで **$\aleph_0$ は最小の[無限濃度](@def-05-03-cardinal-comparison)である**（任意の[無限集合](@def-05-01-finite-and-infinite) $X$ に対し $\aleph_0 \le \lvert X \rvert$ が成り立つ）。
:::

::: {.proof}
**(1)（[選択公理](@def-06-01-axiom-of-choice)を用いない部分）**

* **【(b) $\Rightarrow$ (c)】** [単射](@def-03-03-injective-surjective-bijective) $j: \mathbb{N} \to X$ が存在すると仮定し、$C = \operatorname{Im}(j) \subseteq X$ とおく。$j$ の[終域](@def-03-01-map)を[値域](@def-03-01-map) $C$ に絞った[写像](@def-03-01-map) $j_0: \mathbb{N} \to C,\; n \mapsto j(n)$ は[単射](@def-03-03-injective-surjective-bijective)かつ[全射](@def-03-03-injective-surjective-bijective)（すなわち[全単射](@def-03-03-injective-surjective-bijective)）であるから、[対等の同値律](@prp-05-01-equinumerosity-properties)より $C \approx \mathbb{N}$ を得る。よって $C$ は $X$ の[可算無限部分集合](@def-05-01-countable-set)である。
* **【(c) $\Rightarrow$ (b)】** $X$ が[可算無限部分集合](@def-05-01-countable-set) $C \subseteq X$（$C \approx \mathbb{N}$）を含むとする。[対等の対称律](@prp-05-01-equinumerosity-properties)より[全単射](@def-03-03-injective-surjective-bijective) $\beta: \mathbb{N} \to C$ が存在する。[包含写像](@def-03-01-basic-maps) $\iota: C \to X$ は[単射](@def-03-03-injective-surjective-bijective)であるから、[合成写像](@def-03-03-composition) $j = \iota \circ \beta: \mathbb{N} \to X$ も[単射](@def-03-03-injective-surjective-bijective)（[単射の合成](@thm-03-03-composition-inj-surj)）である。よって $\aleph_0 = \lvert \mathbb{N} \rvert \le \lvert X \rvert$ である。
* **【(c) $\Rightarrow$ (d)】** [可算無限部分集合](@def-05-01-countable-set) $C \subseteq X$ と[全単射](@def-03-03-injective-surjective-bijective) $\beta: \mathbb{N} \to C$ をとる。$x_0 = \beta(1) \in C \subseteq X$ とおき、$Y = X \setminus \{x_0\}$ とおくと $x_0 \in X \setminus Y$ ゆえ $Y \subsetneq X$（[真部分集合](@def-02-01-subset)）である。ここで5.1 節の[自然数全体の無限性](@thm-05-01-finite-set-properties)の証明で用いた[全単射](@def-03-03-injective-surjective-bijective) $s: \mathbb{N} \to \mathbb{N} \setminus \{1\},\; s(n) = n + 1$ を考えると、$\beta$ の[制限](@def-03-01-restriction-and-extension)の[終域](@def-03-01-map)を $C \setminus \{x_0\}$ に絞った[写像](@def-03-01-map) $\beta_1: \mathbb{N} \setminus \{1\} \to C \setminus \{x_0\},\; m \mapsto \beta(m)$ は[全単射](@def-03-03-injective-surjective-bijective)である（実際 $\beta(1) = x_0$ かつ $\beta$ は[全単射](@def-03-03-injective-surjective-bijective)ゆえ）。よって[合成写像](@def-03-03-composition) $\beta_1 \circ s \circ \beta^{-1}: C \to C \setminus \{x_0\}$ は[全単射](@def-03-03-injective-surjective-bijective)（[全単射の合成](@thm-03-03-composition-inj-surj)）であり、$C \approx C \setminus \{x_0\}$ が成り立つ。

  さらに、[補元法則](@thm-02-02-basic-laws)より $X = C \cup (X \setminus C)$ かつ $C \cap (X \setminus C) = \emptyset$ であり、また $x_0 \in C$ ゆえ $Y = X \setminus \{x_0\} = (C \setminus \{x_0\}) \cup (X \setminus C)$ かつ $(C \setminus \{x_0\}) \cap (X \setminus C) = \emptyset$ である。$C \approx C \setminus \{x_0\}$ および $X \setminus C \approx X \setminus C$（[反射律](@def-04-01-fundamental-properties)）に対して[互いに素な和と対等の整合性](@prp-05-01-equinumerosity-properties)を適用すると、
  $$X = C \cup (X \setminus C) \;\approx\; (C \setminus \{x_0\}) \cup (X \setminus C) = Y$$
  を得る。よって $Y \approx X$ かつ $Y \subsetneq X$ であり、$X$ は[デデキント無限集合](@def-06-01-dedekind-infinite)である。
* **【(d) $\Rightarrow$ (a)】** [部分集合の有限性と元の個数の比較](@thm-05-01-finite-set-properties)により、任意の[有限集合](@def-05-01-finite-and-infinite)は自身のどの[真部分集合](@def-02-01-subset)とも[対等](@def-05-01-equinumerosity)にならない。[対偶の同値性](@thm-01-02-contrapositive)より、自身の[真部分集合](@def-02-01-subset)と[対等](@def-05-01-equinumerosity)な[集合](@def-02-01-set-and-membership)（[デデキント無限集合](@def-06-01-dedekind-infinite)）は[有限集合](@def-05-01-finite-and-infinite)ではない、すなわち[無限集合](@def-05-01-finite-and-infinite)である。

**(2)（$\mathrm{AC}_\omega$ を用いた【(a) $\Rightarrow$ (b)】の証明）**

[可算選択公理](@def-06-01-countable-choice) $\mathrm{AC}_\omega$ を仮定し、$X$ を[無限集合](@def-05-01-finite-and-infinite)とする。各自然数 $n \in \mathbb{N}$ に対し、[標準有限集合](@def-05-01-finite-and-infinite) $I_n = \{1, \dots, n\}$ から $X$ への[単射全体](@def-03-03-injective-surjective-bijective)の[集合](@def-02-01-set-and-membership)
$$E_n = \bigl\{f \in X^{I_n} \;\big|\; f \text{ は単射}\bigr\}$$
を考える。[有限集合と無限集合の濃度比較](@prp-05-03-comparison-basic-properties)（[選択公理](@def-06-01-axiom-of-choice)不要）より、すべての $n \in \mathbb{N}$ に対して $\lvert I_n \rvert < \lvert X \rvert$、とくに[単射](@def-03-03-injective-surjective-bijective) $I_n \to X$ が存在するから、すべての $n \in \mathbb{N}$ に対し $E_n \neq \emptyset$ である。

ここで[可算選択公理](@def-06-01-countable-choice) $\mathrm{AC}_\omega$ を列 $(E_n)_{n \in \mathbb{N}}$ に適用すると、[直積](@def-03-04-general-cartesian-product)の元 $(f_n)_{n \in \mathbb{N}} \in \prod_{n \in \mathbb{N}} E_n$ が存在する。すなわち、各 $n \in \mathbb{N}$ に対して[単射](@def-03-03-injective-surjective-bijective) $f_n: I_n \to X$ が同時に1つずつ選ばれている。各 $n \in \mathbb{N}$ に対し[値域](@def-03-01-map) $A_n = \operatorname{Im}(f_n) \subseteq X$ とおき、その[可算和](@def-02-04-general-union-intersection)
$$C = \bigcup_{n \in \mathbb{N}} A_n \subseteq X$$
を考える。

* **$C$ は[可算集合](@def-05-01-countable-set)である:** 各 $n \in \mathbb{N}$ に対し、$f_n$ の[終域](@def-03-01-map)を[値域](@def-03-01-map) $A_n$ に絞った[写像](@def-03-01-map) $\tilde{f}_n: I_n \to A_n,\; k \mapsto f_n(k)$ は[単射](@def-03-03-injective-surjective-bijective)かつ[全射](@def-03-03-injective-surjective-bijective)（すなわち[全単射](@def-03-03-injective-surjective-bijective)）であるから、[逆写像の存在と一意性](@thm-03-03-inverse-existence-uniqueness)により[逆写像](@def-03-03-inverses) $\tilde{f}_n^{-1}: A_n \to I_n$ が存在する。[包含写像](@def-03-01-basic-maps) $\iota_n: I_n \to \mathbb{N}$ と[合成](@def-03-03-composition)した[写像](@def-03-01-map) $g_n = \iota_n \circ \tilde{f}_n^{-1}: A_n \to \mathbb{N}$ はすべての $n \in \mathbb{N}$ で[単射](@def-03-03-injective-surjective-bijective)である。こうして明示的な[単射族](@def-03-03-injective-surjective-bijective) $(g_n: A_n \to \mathbb{N})_{n \in \mathbb{N}}$ が得られたから、[列挙族を伴う可算和の可算性](@thm-05-01-countable-union)（[選択公理](@def-06-01-axiom-of-choice)不要）により、$C = \bigcup_{n \in \mathbb{N}} A_n$ は**[可算集合](@def-05-01-countable-set)**である。
* **$C$ は[無限集合](@def-05-01-finite-and-infinite)である:** [背理法](@thm-01-04-inference-laws)のため $C$ が[有限集合](@def-05-01-finite-and-infinite)であると仮定し、その[元の個数](@thm-05-01-finite-set-properties)を $m = \lvert C \rvert \in \mathbb{N}_0$ とおく。いま $A_{m+1} = \operatorname{Im}(f_{m+1}) \subseteq C$ であり、[全単射](@def-03-03-injective-surjective-bijective) $\tilde{f}_{m+1}: I_{m+1} \to A_{m+1}$ より $A_{m+1} \approx I_{m+1}$、すなわち $A_{m+1}$ は[元の個数](@thm-05-01-finite-set-properties)が $\lvert A_{m+1} \rvert = m + 1$ の[有限集合](@def-05-01-finite-and-infinite)である。よって[部分集合の有限性と元の個数の比較](@thm-05-01-finite-set-properties)より
  $$m + 1 = \lvert A_{m+1} \rvert \le \lvert C \rvert = m$$
  となり[矛盾](@def-01-02-tautology-contradiction)する。したがって $C$ は[無限集合](@def-05-01-finite-and-infinite)である。

以上より $C \subseteq X$ は有限でない[可算集合](@def-05-01-countable-set)、すなわち**[可算無限集合](@def-05-01-countable-set)**（$C \approx \mathbb{N}$）である。よって条件 (c) が成り立ち、すでに (1) で証明した【(c) $\Rightarrow$ (b)】により $\aleph_0 \le \lvert X \rvert$ を得る。
:::

::: {.callout-note}
## コラム：選択原理の強さの階層（$\mathrm{AC} \Rightarrow \mathrm{DC} \Rightarrow \mathrm{AC}_\omega$）と位置づけ
[無限集合とデデキント無限集合の関係](@thm-06-01-infinite-iff-dedekind-infinite)の証明で、なぜ「$X$ から $a_1$ を選び、残りの $X \setminus \{a_1\}$ から $a_2$ を選び、……」という素朴な手順を使わず、わざわざ[単射](@def-03-03-injective-surjective-bijective)の[集合族](@def-02-04-set-family) $E_n = \{f \in X^{I_n} \mid f \text{ は単射}\}$ を持ち出したのだろうか。

素朴な手順では、第 $n + 1$ 歩目の選択肢の[集合](@def-02-01-set-and-membership) $X \setminus \{a_1, \dots, a_n\}$ が**直前までの選択結果 $a_1, \dots, a_n$ に依存して決まる**。このような「直前の選択結果に依存しながら[可算無限回](@def-05-01-countable-set)の選択を連鎖させる原理」は、**従属選択公理**（Axiom of Dependent Choice、略記 **$\mathrm{DC}$**）と呼ばれる：
> 空でない[集合](@def-02-01-set-and-membership) $X$ 上の[二項関係](@def-04-01-binary-relation) $R \subseteq X \times X$ が全域性 $\forall x \in X,\; \exists y \in X,\; x \mathrel{R} y$ を満たすならば、すべての $n \in \mathbb{N}$ に対して $x_n \mathrel{R} x_{n+1}$ を満たす無限列 $(x_n)_{n \in \mathbb{N}} \in X^{\mathbb{N}}$ が存在する。

公理的集合論では、ZF が無矛盾であるという仮定のもとで、選択原理の間に次のような**真に強さが異なる階層**が存在することが知られている。
$$\mathrm{AC} \;\Longrightarrow\; \mathrm{DC} \;\Longrightarrow\; \mathrm{AC}_\omega \;\Longrightarrow\; \begin{cases} \text{可算個の可算集合の和集合は可算集合} \\ \text{すべての無限集合はデデキント無限集合} \end{cases}$$
ここで各矢印の**逆はいずれも ZF では証明できない**（たとえば $\mathrm{AC}_\omega$ だけでは $\mathrm{DC}$ は証明できず、$\mathrm{DC}$ だけでは一般の $\mathrm{AC}$ は証明できない。また、右端の2命題はいずれも ZF からは証明できないが $\mathrm{AC}_\omega$ より真に弱い）。[無限集合とデデキント無限集合の関係](@thm-06-01-infinite-iff-dedekind-infinite)の証明で各 $n \in \mathbb{N}$ ごとに**互いに独立な**[単射](@def-03-03-injective-surjective-bijective)の[集合](@def-02-01-set-and-membership) $E_n$ を用意した工夫こそ、$\mathrm{DC}$ に頼らず一段弱い $\mathrm{AC}_\omega$ だけから結論を導くための核心的な仕掛けだったのである。

なお、[無限集合とデデキント無限集合の関係](@thm-06-01-infinite-iff-dedekind-infinite)では自然数上の再帰定理を暗黙に用いない本書の方針に従い $\text{(b)} \Leftrightarrow \text{(c)} \Rightarrow \text{(d)} \Rightarrow \text{(a)}$ のみを示したが、$\text{(d)} \Rightarrow \text{(b)}$ も自然数上の再帰定理を認めれば[選択公理](@def-06-01-axiom-of-choice)を一切使わずに成り立つ。実際、[全単射](@def-03-03-injective-surjective-bijective) $f: X \to Y$（$Y \subsetneq X$）に対し[包含写像](@def-03-01-basic-maps) $\iota: Y \to X$ と[合成](@def-03-03-composition)した[自己単射](@def-03-03-injective-surjective-bijective) $\tilde{f} = \iota \circ f: X \to X$（[値域](@def-03-01-map)は $\operatorname{Im}(\tilde{f}) = Y$）および固定した1元 $x_0 \in X \setminus Y$ を用いて、漸化式 $a(1) = x_0,\; a(n + 1) = \tilde{f}(a(n))$ で定まる列 $a: \mathbb{N} \to X$ を自然数上の再帰定理で構成すると、$a$ は[単射](@def-03-03-injective-surjective-bijective)である（もし $a(m) = a(n)$ かつ $m < n$ となる組が存在すれば最小の $m$ をとることで、$m = 1$ なら $x_0 = a(1) = a(n) = \tilde{f}(a(n - 1)) \in Y$ となって $x_0 \notin Y$ に[矛盾](@def-01-02-tautology-contradiction)し、$m \ge 2$ なら $\tilde{f}(a(m - 1)) = \tilde{f}(a(n - 1))$ と $\tilde{f}$ の[単射性](@def-03-03-injective-surjective-bijective)から $a(m - 1) = a(n - 1)$ を得て $m$ の最小性に[矛盾](@def-01-02-tautology-contradiction)する）。したがって $\text{(b)} \Leftrightarrow \text{(c)} \Leftrightarrow \text{(d)}$ 自体は[選択公理](@def-06-01-axiom-of-choice)不要であり、選択原理が本質的に関わるのは[無限集合](@def-05-01-finite-and-infinite)から[可算無限部分集合](@def-05-01-countable-set)や[デデキント無限性](@def-06-01-dedekind-infinite)を導く $\text{(a)} \Rightarrow \text{(b)}$［あるいは $\text{(a)} \Rightarrow \text{(d)}$］である。
:::

![選択原理の強さの階層と、可算選択公理による無限集合のデデキント無限性の証明構造](../../assets/figures/fig-06-01-choice-hierarchy-and-applications.svg){#fig-06-01-choice-hierarchy-and-applications}

<!-- FIGURE_SPEC
id: fig-06-01-choice-hierarchy-and-applications
output: assets/figures/fig-06-01-choice-hierarchy-and-applications.svg
type: svg
size: 960x450
description: |
  左右2パネル構成で、選択原理の強さの階層と、定理 6.3（無限集合 ⇔ デデキント無限）における AC_ω の証明構造を視覚化する。
  左パネル「(a) 選択原理の階層（ZF の枠組み上）」:
    上から下へ4段の角丸ボックスを縦に並べ、下向きの太矢印「⇒（ZF上で逆は証明不可）」で結ぶ:
      1段目（紫枠）: 選択公理 AC（任意の集合族・ツォルンの補題・整列可能定理）
      2段目（青枠）: 従属選択公理 DC（直前に依存する可算連鎖の選択）
      3段目（緑枠）: 可算選択公理 AC_ω（独立な可算族 (A_n)_{n∈ℕ} の同時選択）
      4段目（横並び2つの淡緑枠）: 「一般の可算和の可算性」「無限集合 ⇔ デデキント無限（ℵ_0 ≤ |X|）」
    最下部に灰色枠で独立して配置: 「有限族の選択・列挙族付き可算和・SB定理（ZF のみで証明可能・AC 不要）」。
  右パネル「(b) AC_ω による無限集合 X の可算無限部分集合 C の構成」:
    上段に独立な単射集合族 E_1, E_2, E_3, …（各 E_n = {単射 f: I_n → X} ≠ ∅）を横並びの袋として描き、AC_ω によって各袋から1つずつ f_1, f_2, f_3, … を同時に選び出す緑矢印を示す。
    中段に集合 X（大きな楕円）を描き、その内部に重なり得る有限像 A_1 = Im(f_1), A_2 = Im(f_2), A_3 = Im(f_3), … の和集合 C = ⋃ A_n ⊆ X を青い領域として描く。「単射族 g_n: A_n → ℕ が明示済 ⇒ C は可算、かつ |A_{m+1}| = m+1 より無限 ⇒ C ≈ ℕ」と注記。
    下段に C の元 β(1) → β(2) → β(3) → … を1つずつシフトさせ、X \ C の元を恒等写像で保つ全単射 X → X \ {β(1)} の矢印図を描き、「X ≈ X \ {β(1)}（デデキント無限）」と結ぶ。
labels:
  - "(a) 選択原理の強さの階層"
  - "(b) AC_ω からデデキント無限性を導く仕組み"
  - "AC（選択公理）"
  - "DC（従属選択公理）"
  - "AC_ω（可算選択公理）"
  - "一般の可算和の可算性"
  - "無限 ⇔ デデキント無限"
  - "ZF のみで成立（有限選択・SB定理 等）"
  - "E_1, E_2, E_3, …"
  - "f_n ∈ E_n（AC_ω で同時選択）"
  - "C = ⋃ Im(f_n) ≈ ℕ"
  - "X \\ C（恒等写像）"
  - "β(1) → β(2) → β(3) → …（シフト）"
style_notes: "白背景、クリーンな学術図表スタイル。左パネルは強さの階層を紫→青→緑→灰のグラデーションで視覚化し、右パネルは独立な袋 E_n からの同時選択が X 内部の可算無限部分集合 C とシフト全単射につながる流れを一目で追えるレイアウトにする。"
-->

選択原理の強さの階層と、[無限集合とデデキント無限集合の関係](@thm-06-01-infinite-iff-dedekind-infinite)における $\mathrm{AC}_\omega$ を用いた[可算無限部分集合](@def-05-01-countable-set) $C$ の構成・シフト構造を @fig-06-01-choice-hierarchy-and-applications に示した。前者は @fig-06-01-choice-hierarchy-and-applications の (a)、後者は @fig-06-01-choice-hierarchy-and-applications の (b) に対応する。

---

### 具体例・反例

[選択公理](@def-06-01-axiom-of-choice)（$\mathrm{AC}$）や[可算選択公理](@def-06-01-countable-choice)（$\mathrm{AC}_\omega$）が現代数学の具体場面でどのように働くか、そして「[選択公理](@def-06-01-axiom-of-choice)が本当に必要な場面」と「不要な場面」をどう見分けるかを、3つの代表的な例で確認しよう。

::: {#exm-06-01-ac-and-ac-omega-examples}
## 選択公理・可算選択公理の具体例と見分け方

1. **[商集合](@def-04-02-quotient-set) $\mathbb{R} / \mathbb{Q}$ の[完全代表系](@def-04-02-quotient-set)（ヴィタリ集合の原型：$\mathrm{AC}$ の適用例）:**
   実数全体の[集合](@def-02-01-set-and-membership) $\mathbb{R}$ 上の[二項関係](@def-04-01-binary-relation) $\sim$ を
   $$x \sim y \;\Longleftrightarrow\; x - y \in \mathbb{Q}$$
   によって定める。$x - x = 0 \in \mathbb{Q}$、$x - y \in \mathbb{Q} \Rightarrow y - x = -(x - y) \in \mathbb{Q}$、および $(x - y), (y - z) \in \mathbb{Q} \Rightarrow x - z = (x - y) + (y - z) \in \mathbb{Q}$ より、$\sim$ は $\mathbb{R}$ 上の**[同値関係](@def-04-02-equivalence-relation)**である（4.2 節の $\mathbb{R} / \mathbb{Z}$ の類似）。各実数 $x \in \mathbb{R}$ の[同値類](@def-04-02-equivalence-class)は $[x] = x + \mathbb{Q} = \{x + q \mid q \in \mathbb{Q}\}$ である。

   ここで[同値関係](@def-04-02-equivalence-relation)を半開区間 $I = [0, 1) \subseteq \mathbb{R}$ 上に[制限](@def-04-01-relation-operations)した[同値関係](@def-04-02-equivalence-relation) $R = ({\sim})\vert_I \in \operatorname{Eq}(I)$（[同値関係の制限](@prp-04-02-equivalence-basic-constructions)）を考える。任意の $x \in \mathbb{R}$ に対し、床関数を用いて $r = x - \lfloor x \rfloor \in [0, 1)$ とおくと $x - r = \lfloor x \rfloor \in \mathbb{Z} \subseteq \mathbb{Q}$ ゆえ $x \sim r$ であるから、$\mathbb{R} / {\sim}$ のすべての[同値類](@def-04-02-equivalence-class)が $[0, 1)$ の中に[代表元](@def-04-02-equivalence-class)をもつ。しかし、4.2 節の $\mathbb{Z} / m\mathbb{Z}$ や $\mathbb{R} / \mathbb{Z}$ とは異なり、各[同値類](@def-04-02-equivalence-class) $[x]_R = (x + \mathbb{Q}) \cap [0, 1)$ は $[0, 1)$ の中で稠密に分布し、とくに無理数 $x$ の[同値類](@def-04-02-equivalence-class)には[最小元](@def-04-04-max-min-maximal-minimal)も[最大元](@def-04-04-max-min-maximal-minimal)も存在しない（有理数の類のみ[最小元](@def-04-04-max-min-maximal-minimal) $0$ をもつが[最大元](@def-04-04-max-min-maximal-minimal)はもたない）。そのため、各[同値類](@def-04-02-equivalence-class)から[最小元](@def-04-04-max-min-maximal-minimal)や[最大元](@def-04-04-max-min-maximal-minimal)を取り出すといった単純な手順はそのままでは適用できない（なお、この事実自体は他の方法による[完全代表系](@def-04-02-quotient-set)の構成可能性を否定するものではないが、ZF が無矛盾であるという仮定のもとでは、[選択公理](@def-06-01-axiom-of-choice)を含まない ZF のみから $R$ の[完全代表系](@def-04-02-quotient-set)の存在を証明することはできないことが知られている）。

   そこで[選択公理](@def-06-01-axiom-of-choice)から従う[完全代表系の存在定理](@prp-06-01-ac-basic-consequences)を[同値関係](@def-04-02-equivalence-relation) $R \in \operatorname{Eq}([0, 1))$ に適用すると、各[同値類](@def-04-02-equivalence-class) $[x]_R$ からちょうど1点ずつを選んだ**[完全代表系](@def-04-02-quotient-set) $V \subseteq [0, 1)$** の存在が保証される。測度論（実解析）では、この[集合](@def-02-01-set-and-membership) $V$ を**ヴィタリ集合**（Vitali set）と呼び、実数直線上に「長さ（ルベーグ測度）を整合的に割り当てられない[部分集合](@def-02-01-subset)」が存在することを示す古典的な構成として名高い。

2. **実数関数の連続性と点列連続性の[同値性](@def-01-01-biconditional)における $\mathrm{AC}_\omega$ の役割:**
   高校数学で学んだ関数の連続性を、大学解析学の標準的な $\varepsilon$-$\delta$ 論法および数列の極限で簡潔に書き下してみよう。関数 $f: \mathbb{R} \to \mathbb{R}$ と点 $a \in \mathbb{R}$ について、次の2条件を考える。
   * **（連続性）** 任意の正の実数 $\varepsilon > 0$ に対し、ある正の実数 $\delta > 0$ が存在して、すべての $x \in \mathbb{R}$ に対し $\lvert x - a \rvert < \delta \Rightarrow \lvert f(x) - f(a) \rvert < \varepsilon$ が成り立つ。
   * **（点列連続性）** $a$ に収束する任意の実数列 $(x_n)_{n \in \mathbb{N}} \in \mathbb{R}^{\mathbb{N}}$（すなわち $\forall \delta > 0,\; \exists N \in \mathbb{N},\; \forall n \ge N,\; \lvert x_n - a \rvert < \delta$）に対し、数列 $(f(x_n))_{n \in \mathbb{N}}$ が $f(a)$ に収束する（すなわち $\forall \varepsilon > 0,\; \exists M \in \mathbb{N},\; \forall n \ge M,\; \lvert f(x_n) - f(a) \rvert < \varepsilon$）。

   まず「連続性 $\Rightarrow$ 点列連続性」は[選択公理](@def-06-01-axiom-of-choice)を一切使わずに証明できる（実際、任意の $\varepsilon > 0$ に対し連続性の $\delta > 0$ を1つとり、$\lim_{n \to \infty} x_n = a$ より $n \ge M$ で $\lvert x_n - a \rvert < \delta$ なる $M \in \mathbb{N}$ をとれば、$n \ge M$ で $\lvert f(x_n) - f(a) \rvert < \varepsilon$ を得る）。

   では逆向き「点列連続性 $\Rightarrow$ 連続性」を[対偶](@thm-01-02-contrapositive)で証明してみよう。$f$ が点 $a$ で連続でないと仮定すると、[量化子の否定](@thm-01-03-quantifier-negation)より、ある $\varepsilon_0 > 0$ が存在して、すべての $\delta > 0$ に対し「$\lvert x - a \rvert < \delta$ かつ $\lvert f(x) - f(a) \rvert \ge \varepsilon_0$」を満たす $x \in \mathbb{R}$ が存在する。とくに各自然数 $n \in \mathbb{N}$ に対して $\delta = \frac{1}{n} > 0$ ととれば、[集合](@def-02-01-set-and-membership)
   $$A_n = \left\{x \in \mathbb{R} \;\middle|\; \lvert x - a \rvert < \frac{1}{n} \;\land\; \lvert f(x) - f(a) \rvert \ge \varepsilon_0\right\}$$
   はすべての $n \in \mathbb{N}$ で空でない（$A_n \neq \emptyset$）。**まさにここで[可算選択公理](@def-06-01-countable-choice) $\mathrm{AC}_\omega$ を列 $(A_n)_{n \in \mathbb{N}}$ に適用する**ことで[一般の直積](@def-03-04-general-cartesian-product)の元 $\tilde{x} \in \prod_{n \in \mathbb{N}} A_n$（[終域](@def-03-01-map)は $U = \bigcup_{n \in \mathbb{N}} A_n \subseteq \mathbb{R}$）が得られ、[包含写像](@def-03-01-basic-maps) $\iota: U \to \mathbb{R}$ との[合成](@def-03-03-composition) $x = \iota \circ \tilde{x} \in \mathbb{R}^{\mathbb{N}}$ をとり各成分を $x_n = x(n) = \tilde{x}(n)$ とおくことで、すべての $n \in \mathbb{N}$ で $x_n \in A_n$ を満たす実数列 $(x_n)_{n \in \mathbb{N}} \in \mathbb{R}^{\mathbb{N}}$ が1つ構成される。この数列は任意の $\delta > 0$ に対し $\frac{1}{N} < \delta$ なる $N \in \mathbb{N}$ をとれば $n \ge N$ で $\lvert x_n - a \rvert < \frac{1}{n} \le \frac{1}{N} < \delta$ を満たすため $a$ に収束する一方、すべての $n \in \mathbb{N}$ で $\lvert f(x_n) - f(a) \rvert \ge \varepsilon_0$ であるため $f(a)$ には収束しない。よって $f$ は点 $a$ で点列連続ではない。

   このように、大学解析学の基本定理の証明にさりげなく現れる「各 $n \in \mathbb{N}$ について条件を満たす $x_n$ を1つとる」という一歩こそが、[可算選択公理](@def-06-01-countable-choice) $\mathrm{AC}_\omega$ の実践的な出番である。

3. **[選択公理](@def-06-01-axiom-of-choice)が不要な場面との見分け方（よくある誤解への注意）:**
   * **誤解1「無限個の[集合](@def-02-01-set-and-membership)から選ぶなら必ず[選択公理](@def-06-01-axiom-of-choice)が必要」:** 誤りである。たとえば 3.4 節の[選択関数の具体例](@exm-03-04-choice-function-examples)で見たように、(i) [集合](@def-02-01-set-and-membership)全体にあらかじめ[整列順序](@def-04-04-well-ordered-set)（[最小元](@def-04-04-max-min-maximal-minimal)をとる規則）が備わっている場合（$\mathcal{P}(\mathbb{N}) \setminus \{\emptyset\}$ の $\min A$、あるいは $\mathbb{Z}, \mathbb{Q}$ のように $\mathbb{N}$ との[全単射](@def-03-03-injective-surjective-bijective)を通じて[整列順序](@def-04-04-well-ordered-set)が入る場合）、および (ii) 各[集合](@def-02-01-set-and-membership)の構造から一様な規則で代表元を明示できる場合（任意の[非可算添字集合](@def-05-01-countable-set) $\Lambda$ 上の有界閉区間族 $([a_\lambda, b_\lambda])_{\lambda \in \Lambda}$（$a_\lambda \le b_\lambda$）や空でない有界開区間族 $((a_\lambda, b_\lambda))_{\lambda \in \Lambda}$（$a_\lambda < b_\lambda$）に対する中点 $\frac{a_\lambda + b_\lambda}{2}$、あるいは $\mathbb{R} / \mathbb{Z}$ における $x - \lfloor x \rfloor \in [0, 1)$）には、[添字集合](@def-02-04-set-family)がどれほど巨大な[無限集合](@def-05-01-finite-and-infinite)であっても[選択公理](@def-06-01-axiom-of-choice)は一切不要である。
   * **誤解2「有限回の選択でも[選択公理](@def-06-01-axiom-of-choice)が必要」:** 誤りである。有限個の空でない[集合](@def-02-01-set-and-membership) $A_1, \dots, A_n$ から1つずつ元を選ぶ操作は、[存在量化子](@def-01-03-quantifiers)の除去を有限回繰り返す（[数学的帰納法](@prp-01-04-mathematical-induction)）だけで正当化でき、[有限族の選択関数の存在](@prp-03-04-choice-function-and-sections)のとおり[選択公理](@def-06-01-axiom-of-choice)なしで成立する。
:::

---

### 演習問題

1. （[右逆写像](@def-03-03-inverses)と[完全代表系](@def-04-02-quotient-set)の具体構成および非一意性）以下のそれぞれについて答えよ。
   1. [全射](@def-03-03-injective-surjective-bijective) $f: \mathbb{Z} \to \mathbb{N}_0,\; f(n) = \lvert n \rvert$ に対し、相異なる[右逆写像](@def-03-03-inverses) $h_1, h_2: \mathbb{N}_0 \to \mathbb{Z}$ を具体的に2つ構成し、いずれも $f \circ h_i = \mathrm{id}_{\mathbb{N}_0}$ を満たすことを確認せよ。
   2. 整数全体の[集合](@def-02-01-set-and-membership) $\mathbb{Z}$ 上の法 $3$ の[合同関係](@exm-04-01-basic-relations) $\equiv_3$（4.1 節・4.2 節）に対し、[標準射影](@def-04-03-canonical-projection) $\pi_3: \mathbb{Z} \to \mathbb{Z} / 3\mathbb{Z}$ の相異なる2つの[右逆写像](@def-03-03-inverses)と、それぞれに対応する[完全代表系](@def-04-02-quotient-set) $S_1, S_2 \subseteq \mathbb{Z}$ を具体的に与えよ。
   3. 一般に、[全射](@def-03-03-injective-surjective-bijective) $f: X \to Y$ の[右逆写像](@def-03-03-inverses)が**ただ一つだけ**存在するための[必要十分条件](@def-01-02-necessary-sufficient)は、$f$ が[全単射](@def-03-03-injective-surjective-bijective)であることを（[選択公理](@def-06-01-axiom-of-choice)を用いずに）証明せよ。

2. （[一般の直積の射影](@def-03-04-projection)に対する[右逆写像](@def-03-03-inverses)の直接構成）空でない[集合](@def-02-01-set-and-membership)からなる[添字付き集合族](@def-02-04-set-family) $(A_\lambda)_{\lambda \in \Lambda}$（$\forall \lambda \in \Lambda,\; A_\lambda \neq \emptyset$）とその[直積集合](@def-03-04-general-cartesian-product) $P = \prod_{\lambda \in \Lambda} A_\lambda$ を考える。[選択公理の表現 (AC2)](@thm-06-01-ac-equivalences) を適用することで $P \neq \emptyset$ が成り立つとするとき（あるいは一般に $P \neq \emptyset$ のみを仮定するとき）、任意の添字 $\mu \in \Lambda$ に対し、第 $\mu$ [射影](@def-03-04-projection) $\pi_\mu: P \to A_\mu$ の[右逆写像](@def-03-03-inverses) $s_\mu: A_\mu \to P$（$\pi_\mu \circ s_\mu = \mathrm{id}_{A_\mu}$）を、[全射の右逆写像の存在 (AC3)](@thm-06-01-ac-equivalences) を経由せず $P$ の1元 $x_0 \in P$ と[写像の貼り合わせ](@prp-03-01-gluing-maps)から直接構成せよ。

3. （[写像の標準分解](@thm-04-03-canonical-decomposition)と一般化逆写像 $f \circ g \circ f = f$ の存在）次の[命題](@def-01-01-proposition)（フォン・ノイマン正則性）が[選択公理](@def-06-01-axiom-of-choice)（$\mathrm{AC}$）と[同値](@def-01-01-biconditional)であることを証明せよ。
   > 空でない任意の[集合](@def-02-01-set-and-membership) $X$ と任意の[集合](@def-02-01-set-and-membership) $Y$、および任意の[写像](@def-03-01-map) $f: X \to Y$ に対して、$f \circ g \circ f = f$ を満たす[写像](@def-03-01-map) $g: Y \to X$ が存在する。

   （ヒント：$\mathrm{AC}$ からの導出には 4.3 節の[写像の標準分解](@thm-04-03-canonical-decomposition) $f = \iota \circ \tilde{f} \circ \pi_{R_f}$ と、[全射](@def-03-03-injective-surjective-bijective) $\pi_{R_f}$ の[右逆写像](@def-03-03-inverses)および[単射](@def-03-03-injective-surjective-bijective) $\iota \circ \tilde{f}$ の[左逆写像](@def-03-03-inverses)（[左逆写像と単射の関係](@prp-03-03-one-sided-inverses)）を用いよ。逆向きには任意の[全射](@def-03-03-injective-surjective-bijective) $f: X \to Y$（$Y \neq \emptyset$）に適用して[全射の右逆写像の存在 (AC3)](@thm-06-01-ac-equivalences) を導け。）

4. （[可算選択公理](@def-06-01-countable-choice)と[上限](@def-04-04-bounds-and-sup-inf)に収束する点列の存在）[可算選択公理](@def-06-01-countable-choice)（$\mathrm{AC}_\omega$）を仮定する。実数集合 $\mathbb{R}$ の空でない[上に有界](@def-04-04-bounds-and-sup-inf)な[部分集合](@def-02-01-subset) $A \subseteq \mathbb{R}$ に対し、その[上限](@def-04-04-bounds-and-sup-inf)を $u = \sup_{\mathbb{R}} A \in \mathbb{R}$（高校数学・実数の連続性より存在するとする）とおく。このとき、すべての $n \in \mathbb{N}$ で $a_n \in A$ を満たし、かつ $u$ に収束する数列 $(a_n)_{n \in \mathbb{N}} \in A^{\mathbb{N}}$（すなわち $\forall \varepsilon > 0,\; \exists N \in \mathbb{N},\; \forall n \ge N,\; \lvert a_n - u \rvert < \varepsilon$）が存在することを証明せよ。

5. （[無限集合](@def-05-01-finite-and-infinite)に対する[有限集合](@def-05-01-finite-and-infinite)・[可算集合](@def-05-01-countable-set)の吸収と[有限部分集合](@def-05-01-finite-and-infinite)の削除）[可算選択公理](@def-06-01-countable-choice)（$\mathrm{AC}_\omega$）を仮定し、$X$ を任意の[無限集合](@def-05-01-finite-and-infinite)とする（なお、以下の結論は[選択公理](@def-06-01-axiom-of-choice)を仮定しなくても「[可算無限部分集合](@def-05-01-countable-set)を含む任意の[集合](@def-02-01-set-and-membership) $X$」に対してそのまま成り立つ）。このとき、任意の[有限集合](@def-05-01-finite-and-infinite) $F$ と任意の[可算集合](@def-05-01-countable-set) $C$ に対して以下を証明せよ。
   1. $X \cup C \approx X$（とくに $X \cup F \approx X$）
   2. $F \subseteq X$ ならば $X \setminus F \approx X$

6. （[二項関係](@def-04-01-binary-relation)の一意化原理と[選択公理](@def-06-01-axiom-of-choice)の[同値性](@def-01-01-biconditional)）[選択公理](@def-06-01-axiom-of-choice)を含まない通常の集合論の枠組みにおいて、次の[命題](@def-01-01-proposition)（**[二項関係](@def-04-01-binary-relation)の一意化原理**）が[選択公理](@def-06-01-axiom-of-choice)（$\mathrm{AC}$）と[同値](@def-01-01-biconditional)であることを証明せよ。
   > 任意の[集合](@def-02-01-set-and-membership) $X, Y$ と[部分集合](@def-02-01-subset) $R \subseteq X \times Y$ が条件 $\forall x \in X,\; \exists y \in Y,\; (x, y) \in R$ を満たすならば、[グラフ](@def-03-01-correspondence) $G_f \subseteq R$（すなわち $\forall x \in X,\; (x, f(x)) \in R$）を満たす[写像](@def-03-01-map) $f: X \to Y$ が存在する。

::: {.callout-tip collapse="true"}
## ヒント・解答方針

**問1**

* **(1)** たとえば $h_1: \mathbb{N}_0 \to \mathbb{Z}$ を $h_1(k) = k$、$h_2: \mathbb{N}_0 \to \mathbb{Z}$ を $h_2(k) = -k$ と定めれば、任意の $k \in \mathbb{N}_0$ に対し $(f \circ h_1)(k) = \lvert k \rvert = k$ かつ $(f \circ h_2)(k) = \lvert -k \rvert = k$ であり、$h_1(1) = 1 \neq -1 = h_2(1)$ より $h_1 \neq h_2$ である。
* **(2)** たとえば $s_1([0]_3) = 0,\; s_1([1]_3) = 1,\; s_1([2]_3) = 2$（[完全代表系](@def-04-02-quotient-set) $S_1 = \{0, 1, 2\}$）と、$s_2([0]_3) = 0,\; s_2([1]_3) = 1,\; s_2([2]_3) = -1$（[完全代表系](@def-04-02-quotient-set) $S_2 = \{-1, 0, 1\}$）が相異なる[右逆写像](@def-03-03-inverses)と[完全代表系](@def-04-02-quotient-set)を与える。
* **(3)** **($\Leftarrow$):** $f$ が[全単射](@def-03-03-injective-surjective-bijective)なら[逆写像](@def-03-03-inverses) $f^{-1}$ が唯一の[右逆写像](@def-03-03-inverses)である（[左右の逆写像の一致](@prp-03-03-one-sided-inverses)および[逆写像の存在と一意性](@thm-03-03-inverse-existence-uniqueness)）。
  **($\Rightarrow$):** $f: X \to Y$ の[右逆写像](@def-03-03-inverses)がただ一つ存在すると仮定し、その唯一の[右逆写像](@def-03-03-inverses)を $h: Y \to X$ とおく。[背理法](@thm-01-04-inference-laws)のため $f$ が[全単射](@def-03-03-injective-surjective-bijective)でない（すなわち[全射](@def-03-03-injective-surjective-bijective)だが[単射](@def-03-03-injective-surjective-bijective)でない）と仮定すると、ある $x_1, x_2 \in X$（$x_1 \neq x_2$）が存在して $f(x_1) = f(x_2) = y_0 \in Y$ を満たす。$h(y_0) \in X$ は $x_1, x_2$ の少なくとも一方とは異なるから、一般性を失わず $h(y_0) \neq x_1$ としてよい。ここで[写像](@def-03-01-map) $h': Y \to X$ を
  $$h'(y) = \begin{cases} x_1 & (y = y_0) \\ h(y) & (y \in Y \setminus \{y_0\}) \end{cases}$$
  と定めると（[写像の貼り合わせ](@prp-03-01-gluing-maps)）、$f(h'(y_0)) = f(x_1) = y_0$ および $y \neq y_0$ で $f(h'(y)) = f(h(y)) = y$ ゆえ $f \circ h' = \mathrm{id}_Y$ であり、しかも $h'(y_0) = x_1 \neq h(y_0)$ より $h' \neq h$ となる。これは $h$ が唯一の[右逆写像](@def-03-03-inverses)である仮定に[矛盾](@def-01-02-tautology-contradiction)する。よって $f$ は[単射](@def-03-03-injective-surjective-bijective)であり、したがって[全単射](@def-03-03-injective-surjective-bijective)である（なお、この[同値性](@def-01-01-biconditional)自体は[右逆写像](@def-03-03-inverses)の存在を[前件](@def-01-01-implication)に含むため[選択公理](@def-06-01-axiom-of-choice)不要である。さらに[選択公理](@def-06-01-axiom-of-choice)を仮定すれば、[全射](@def-03-03-injective-surjective-bijective)だが[単射](@def-03-03-injective-surjective-bijective)でない[写像](@def-03-01-map)は[選択公理の表現 (AC3)](@thm-06-01-ac-equivalences) により必ず[右逆写像](@def-03-03-inverses)をもつため、上の構成から[右逆写像](@def-03-03-inverses)が2つ以上存在することも直ちにわかる）。

**問2**

* 仮定より $P = \prod_{\lambda \in \Lambda} A_\lambda \neq \emptyset$ であるから、元 $x_0 \in P$ を1つ固定する。$U = \bigcup_{\lambda \in \Lambda} A_\lambda$ とおく。
* 任意の $a \in A_\mu$ に対し、3.4 節の[射影の全射性](@prp-03-04-projection-surjectivity)の証明とまったく同様に、$\Lambda = \{\mu\} \cup (\Lambda \setminus \{\mu\})$ 上で[定値写像](@def-03-01-basic-maps) $c_a: \{\mu\} \to U$ と[制限](@def-03-01-restriction-and-extension) $x_0\vert_{\Lambda \setminus \{\mu\}}: \Lambda \setminus \{\mu\} \to U$ を貼り合わせて（[写像の貼り合わせ](@prp-03-01-gluing-maps)）、
  $$x_a(\lambda) = \begin{cases} a & (\lambda = \mu) \\ x_0(\lambda) & (\lambda \in \Lambda \setminus \{\mu\}) \end{cases}$$
  を満たす唯一の[写像](@def-03-01-map) $x_a \in P$ を定める。
* 各 $a \in A_\mu$ に対して $x_a \in P$ はただ一つ定まるから、[写像](@def-03-01-map) $s_\mu: A_\mu \to P,\; s_\mu(a) = x_a$ は well-defined であり、任意の $a \in A_\mu$ に対して $(\pi_\mu \circ s_\mu)(a) = \pi_\mu(x_a) = x_a(\mu) = a$ を満たす。よって $\pi_\mu \circ s_\mu = \mathrm{id}_{A_\mu}$ である（このように、すでに1元 $x_0 \in P$ を固定してしまえば、$s_\mu$ の構成には追加の[選択公理](@def-06-01-axiom-of-choice)は不要である）。

**問3**

* **【$\mathrm{AC} \Rightarrow$ フォン・ノイマン正則性】** $X \neq \emptyset$ とし、任意の[写像](@def-03-01-map) $f: X \to Y$ の[標準分解](@thm-04-03-canonical-decomposition) $f = \iota \circ \tilde{f} \circ \pi_{R_f}$ を考える。[標準射影](@def-04-03-canonical-projection) $\pi_{R_f}: X \to X / R_f$ は[全射](@def-03-03-injective-surjective-bijective)であるから、[全射の右逆写像の存在 (AC3)](@thm-06-01-ac-equivalences)より[右逆写像](@def-03-03-inverses) $s: X / R_f \to X$（$\pi_{R_f} \circ s = \mathrm{id}_{X / R_f}$）が存在する。一方、[合成写像](@def-03-03-composition) $j = \iota \circ \tilde{f}: X / R_f \to Y$ は[全単射と単射の合成](@thm-03-03-composition-inj-surj)ゆえ[単射](@def-03-03-injective-surjective-bijective)であり、$X \neq \emptyset$ ゆえ $X / R_f \neq \emptyset$ である。よって[左逆写像と単射の関係](@prp-03-03-one-sided-inverses)により、$j$ は[左逆写像](@def-03-03-inverses) $r: Y \to X / R_f$（$r \circ j = \mathrm{id}_{X / R_f}$）をもつ。
  ここで $g = s \circ r: Y \to X$ とおくと、[合成写像の結合法則と単位律](@prp-03-03-composition-basic)より、
  $$f \circ g \circ f = (j \circ \pi_{R_f}) \circ (s \circ r) \circ (j \circ \pi_{R_f}) = j \circ (\pi_{R_f} \circ s) \circ (r \circ j) \circ \pi_{R_f} = j \circ \mathrm{id}_{X / R_f} \circ \mathrm{id}_{X / R_f} \circ \pi_{R_f} = j \circ \pi_{R_f} = f$$
  を得る。
* **【フォン・ノイマン正則性 $\Rightarrow$ (AC3)】** $f: X \to Y$ を任意の[全射](@def-03-03-injective-surjective-bijective)とする。$Y = \emptyset$ のときは、もし $X \neq \emptyset$ ならば[非空集合から空集合への写像の非存在](@prp-03-01-boundary-maps)より $\emptyset^X = \emptyset$ となって[写像](@def-03-01-map) $f: X \to \emptyset$ の存在に[矛盾](@def-01-02-tautology-contradiction)するため $X = \emptyset$ であり、[空写像](@prp-03-01-boundary-maps) $\mathrm{id}_\emptyset: \emptyset \to \emptyset$ が[右逆写像](@def-03-03-inverses)となる。$Y \neq \emptyset$ のときは[全射性](@def-03-03-injective-surjective-bijective)より $X \neq \emptyset$ であるから、仮定より $f \circ g \circ f = f$ を満たす[写像](@def-03-01-map) $g: Y \to X$ が存在する。任意の $y \in Y$ に対し、$f$ の[全射性](@def-03-03-injective-surjective-bijective)よりある $x \in X$ で $f(x) = y$ と書けるから、
  $$(f \circ g)(y) = (f \circ g)\bigl(f(x)\bigr) = (f \circ g \circ f)(x) = f(x) = y = \mathrm{id}_Y(y)$$
  が成り立つ。よって[写像の相等条件](@prp-03-01-map-equality)より $f \circ g = \mathrm{id}_Y$ となり、$g$ は $f$ の[右逆写像](@def-03-03-inverses)である。ゆえにすべての[全射](@def-03-03-injective-surjective-bijective)に[右逆写像](@def-03-03-inverses)が存在するから、[選択公理と (AC3) の同値性](@thm-06-01-ac-equivalences)より $\mathrm{AC}$ を得る。

**問4**

* 各自然数 $n \in \mathbb{N}$ に対し、[部分集合](@def-02-01-subset)
  $$A_n = \left\{a \in A \;\middle|\; u - \frac{1}{n} < a \le u\right\} \subseteq A$$
  を考える。$u = \sup_{\mathbb{R}} A$ は $A$ の[上界](@def-04-04-bounds-and-sup-inf)であるからすべての $a \in A$ で $a \le u$ が成り立つ。もしある $n \in \mathbb{N}$ で $A_n = \emptyset$ であると仮定すると、すべての $a \in A$ に対して $a \le u - \frac{1}{n}$ となり、$u - \frac{1}{n}$ が $A$ の[上界](@def-04-04-bounds-and-sup-inf)となって[最小上界性](@def-04-04-bounds-and-sup-inf)（[上限の定義](@def-04-04-bounds-and-sup-inf)）に[矛盾](@def-01-02-tautology-contradiction)する。したがってすべての $n \in \mathbb{N}$ に対し $A_n \neq \emptyset$ である。
* [可算選択公理](@def-06-01-countable-choice) $\mathrm{AC}_\omega$ を列 $(A_n)_{n \in \mathbb{N}}$ に適用すると、元 $\tilde{a} \in \prod_{n \in \mathbb{N}} A_n$（[終域](@def-03-01-map)は $U = \bigcup_{n \in \mathbb{N}} A_n \subseteq A$）が存在する。[包含写像](@def-03-01-basic-maps) $\iota: U \to A$ との[合成](@def-03-03-composition) $a = \iota \circ \tilde{a} \in A^{\mathbb{N}}$ をとり、各成分を $a_n = a(n) = \tilde{a}(n) \in A_n$ とおくことで、数列 $(a_n)_{n \in \mathbb{N}} \in A^{\mathbb{N}}$ を得る。
* 任意の $\varepsilon > 0$ に対し、アルキメデス性より $\frac{1}{N} < \varepsilon$ を満たす $N \in \mathbb{N}$ を1つとる。すると任意の $n \ge N$ に対し $u - \frac{1}{n} < a_n \le u$ ゆえ
  $$\lvert a_n - u \rvert = u - a_n < \frac{1}{n} \le \frac{1}{N} < \varepsilon$$
  が成り立つ。したがって $(a_n)_{n \in \mathbb{N}}$ は $u$ に収束する。

**問5**

* $\mathrm{AC}_\omega$ と[無限集合とデデキント無限集合の関係](@thm-06-01-infinite-iff-dedekind-infinite)により、[無限集合](@def-05-01-finite-and-infinite) $X$ は[可算無限部分集合](@def-05-01-countable-set) $S \subseteq X$（$S \approx \mathbb{N}$）を含む（以下の議論ではこの $S \subseteq X$ の存在のみを用い、追加の[選択公理](@def-06-01-axiom-of-choice)は不要である）。
* **(1)** $C' = C \setminus X$ とおくと、$C' \subseteq C$ は[可算集合](@def-05-01-countable-set)（[可算集合の部分集合の可算性](@thm-05-01-countable-characterizations)）であり、$X \cup C = X \cup C' = (X \setminus S) \cup (S \cup C')$ かつ $(X \setminus S) \cap (S \cup C') = \emptyset$ である。ここで $S \cup C'$ は2つの[可算集合](@def-05-01-countable-set)の和ゆえ[可算集合](@def-05-01-countable-set)（[有限個の可算集合の和集合の可算性](@thm-05-01-finite-ops-and-Q)）であり、かつ[無限部分集合](@def-05-01-finite-and-infinite) $S$ を含むから[可算無限集合](@def-05-01-countable-set)（[可算無限集合の判定](@thm-05-01-countable-characterizations)）、したがって $S \cup C' \approx \mathbb{N} \approx S$ を得る。[互いに素な和と対等の整合性](@prp-05-01-equinumerosity-properties)より、
  $$X \cup C = (X \setminus S) \cup (S \cup C') \;\approx\; (X \setminus S) \cup S = X$$
  である。[有限集合](@def-05-01-finite-and-infinite) $F$ は[可算集合](@def-05-01-countable-set)ゆえ、とくに $X \cup F \approx X$ が成り立つ。
* **(2)** $F \subseteq X$ を[有限集合](@def-05-01-finite-and-infinite)とし、$X' = X \setminus F$ とおく。まず $S' = S \setminus F \subseteq X'$ を考える。$S' \subseteq S$ は[可算集合](@def-05-01-countable-set)である一方、もし $S'$ が[有限集合](@def-05-01-finite-and-infinite)ならば $S = S' \cup (S \cap F)$ は2つの[有限集合](@def-05-01-finite-and-infinite)の[和集合](@def-02-02-union-intersection)となって[有限集合](@def-05-01-finite-and-infinite)となり（[部分集合と有限和の有限性](@thm-05-01-finite-set-properties)）、$S \approx \mathbb{N}$ が[無限集合](@def-05-01-finite-and-infinite)であることに[矛盾](@def-01-02-tautology-contradiction)する。したがって $S'$ は[可算無限部分集合](@def-05-01-countable-set)（$S' \approx \mathbb{N}$）であり、$X' = X \setminus F$ は[可算無限部分集合](@def-05-01-countable-set) $S'$ を含む。そこで (1) を[集合](@def-02-01-set-and-membership) $X'$ と[有限集合](@def-05-01-finite-and-infinite) $F$ に適用すると、
  $$X = (X \setminus F) \cup F = X' \cup F \;\approx\; X' = X \setminus F$$
  を得る。[対等の対称律](@prp-05-01-equinumerosity-properties)より $X \setminus F \approx X$ である。

**問6**

* **【$\mathrm{AC} \Rightarrow$ 一意化原理】** $R \subseteq X \times Y$ が $\forall x \in X,\; \exists y \in Y,\; (x, y) \in R$ を満たすと仮定する。各 $x \in X$ に対し断面 $R_x = \{y \in Y \mid (x, y) \in R\} \subseteq Y$ を定めると、仮定よりすべての $x \in X$ で $R_x \neq \emptyset$ である。[選択公理の表現 (AC2)](@thm-06-01-ac-equivalences) を族 $(R_x)_{x \in X}$ に適用すると、ある元 $f_0 \in \prod_{x \in X} R_x$ が存在する。[和集合](@def-02-04-general-union-intersection) $U = \bigcup_{x \in X} R_x \subseteq Y$ からの[包含写像](@def-03-01-basic-maps) $\iota: U \to Y$ との[合成](@def-03-03-composition) $f = \iota \circ f_0: X \to Y$ を考えると、任意の $x \in X$ に対し $f(x) = f_0(x) \in R_x$、すなわち $(x, f(x)) \in R$ が成り立つ。したがって $G_f \subseteq R$ である。
* **【一意化原理 $\Rightarrow \mathrm{AC}$】** 任意の[全射](@def-03-03-injective-surjective-bijective) $g: A \to B$ に対し、[逆関係](@def-04-01-relation-operations) $R = G_g^{-1} = \{(b, a) \in B \times A \mid g(a) = b\} \subseteq B \times A$ を考える。$g$ の[全射性](@def-03-03-injective-surjective-bijective)より $\forall b \in B,\; \exists a \in A,\; (b, a) \in R$ が成り立つから、一意化原理により $\forall b \in B,\; (b, h(b)) \in R$ すなわち $\forall b \in B,\; g(h(b)) = b$ を満たす[写像](@def-03-01-map) $h: B \to A$ が存在する。これは $g \circ h = \mathrm{id}_B$ を意味するから $h$ は $g$ の[右逆写像](@def-03-03-inverses)である。よってすべての[全射](@def-03-03-injective-surjective-bijective)に[右逆写像](@def-03-03-inverses)が存在するから、[選択公理と (AC3) の同値性](@thm-06-01-ac-equivalences)より $\mathrm{AC}$ を得る。
:::
