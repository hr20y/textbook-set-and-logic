## ツォルンの補題

### 導入

4.4 節で私たちは、半順序集合 $(X, \le)$ における**鎖**（全順序部分集合）・**上界**・**上限**・**極大元**といった基本概念を厳密に整備し、空でない**有限**半順序集合にはつねに少なくとも1つの極大元が存在することを証明した（@thm-04-04-max-and-maximal-properties の (5)）。

しかし、台集合 $X$ が**無限集合**になると、極大元の存在はもはや保証されない。たとえば通常の大小関係を備えた自然数集合 $(\mathbb{N}, \le)$ では、すべての元 $n \in \mathbb{N}$ に対して $n < n + 1$ が成り立つため極大元は1つも存在しない。同様に、実数の開区間 $((0, 1), \le)$ にも極大元はない。では、どのような条件を満たす半順序集合であれば、無限集合であっても必ず極大元が存在すると保証できるのだろうか。

$(\mathbb{N}, \le)$ や $((0, 1), \le)$ に極大元がない理由を振り返ると、そこには「どこまでも上へ伸び続け、集合の内部では上から抑えきれない鎖」が存在していることに気づく（$(\mathbb{N}, \le)$ では鎖 $\mathbb{N}$ 自身、$((0, 1), \le)$ では鎖 $\{1 - \frac{1}{n + 1} \mid n \in \mathbb{N}\}$ が $(0, 1)$ 内に上界をもたない）。裏を返せば、**「半順序集合 $(X, \le)$ のどの鎖をとっても、必ず $X$ の内部に上界をもつ」**——すなわち、どの方向へ一列に登り続けても途中で集合の外へ突き抜けることがなく、つねに上から抑えられる——ならば、やがて「それ以上は登れない行き止まり（極大元）」が必ず存在するはずである。この主張こそが、現代数学のあらゆる分野で最も頻繁に活躍する**ツォルンの補題**である。

前節（6.1 節）では選択公理（$\mathrm{AC}$）の5つの同値表現を確立した。実のところ、代数学（可換環の極大イデアルの存在）、解析学（ハーン＝バナッハの定理）、位相空間論（チコノフの定理）など大学数学の現場では、選択公理を直接そのまま使うよりも、**ツォルンの補題を経由して「極大な対象」の存在を示す**ほうが圧倒的に標準的である。

本節では、以下の4つの柱に沿ってツォルンの補題の理論と応用を完全に構築する。

1. **帰納的順序集合とツォルンの補題の定式化:** 4.4 節で予告した「空な鎖 $\emptyset$ を含む定式化」と「$X \neq \emptyset$ かつ空でない鎖」の同値性を回収し、鎖全体の半順序集合 $(\mathcal{C}(X), \subseteq)$ の構造を確立する。
2. **ブルバキ＝ヴィットの不動点定理と $\mathrm{AC} \Rightarrow \mathrm{ZL}$ の完全証明:** 公理的集合論の順序数や超限再帰に頼らず、選択公理不要の**ブルバキ＝ヴィットの不動点定理**を完全に証明したうえで、選択公理の表現 (AC5)（@thm-06-01-ac-equivalences）をただ1箇所だけ用いてツォルンの補題を導く。
3. **ツォルンの補題の標準応用:** 任意の指定元 $x_0$ 以上の極大元の存在（上集合版）を確立し、本書既出の概念のみで完結する2大応用定理——**ハウスドルフの極大原理**（およびツォルンの補題との同値性）と**シュピルラインの定理**（任意の半順序の全順序への拡張）——を証明する。
4. **具体例・反例と実践テンプレート:** ツォルンの補題を使う定石の4ステップを整理し、集合族における具体的な適用例、帰納性が破れる典型的な反例（とくに有限部分集合族 $(\mathcal{P}_{\mathrm{fin}}(\mathbb{N}), \subseteq)$）、および極大元の非一意性などの注意点を対比する。

---

### 帰納的順序集合とツォルンの補題

まず、ツォルンの補題の舞台となる**帰納的順序集合**を厳密に定義しよう。

::: {#def-06-02-inductive-poset}
## 帰納的順序集合
半順序集合 $(X, \le)$（@def-04-04-partial-order）が次の条件を満たすとき、$(X, \le)$ を**帰納的順序集合**（inductively ordered set）という。

> $(X, \le)$ の**任意の鎖** $C \subseteq X$（@def-04-04-total-order-and-chain の (4)、空集合 $C = \emptyset$ を含む）が、$X$ 内に少なくとも1つの**上界**（@def-04-04-bounds-and-sup-inf の (1)）をもつ。すなわち、
> $$\forall C \in \mathcal{P}(X),\; \bigl(C \text{ が } (X, \le) \text{ の鎖} \;\Longrightarrow\; \operatorname{UB}_X(C) \neq \emptyset\bigr)$$ {#eq-06-02-inductive-poset}
:::

4.4 節の補足で予告した「空な鎖 $\emptyset$ の扱い」と、本節の証明・応用の双方で主役となる「鎖全体の集合 $\mathcal{C}(X)$」の順序構造を、次の命題でまとめて確立しておこう。

::: {#prp-06-02-inductive-characterization-and-chains}
## 帰納的順序集合の同値条件と鎖全体の半順序構造
選択公理を用いずに、任意の半順序集合 $(X, \le)$ について以下が成り立つ。

1. **空な鎖の回収（4.4 節の回収）:** $(X, \le)$ が帰納的順序集合であるための必要十分条件は、次の2条件がともに成り立つことである。
   * **(i)** $X$ は空でない（$X \neq \emptyset$）。
   * **(ii)** $(X, \le)$ の任意の**空でない鎖** $C \subseteq X$（$C \neq \emptyset$）が $X$ 内に上界をもつ（$\operatorname{UB}_X(C) \neq \emptyset$）。
2. **鎖全体の集合 $\mathcal{C}(X)$ の鎖完備性:** 半順序集合 $(X, \le)$ のすべての鎖からなる集合族を
   $$\mathcal{C}(X) = \bigl\{C \in \mathcal{P}(X) \;\big|\; C \text{ は } (X, \le) \text{ の鎖}\bigr\} \subseteq \mathcal{P}(X)$$ {#eq-06-02-set-of-chains}
   とおき、包含関係 $\subseteq$ の制限（誘導順序）を入れた半順序集合 $(\mathcal{C}(X), \subseteq)$ を考える。このとき、
   * $\emptyset \in \mathcal{C}(X)$ であり、とくに $\mathcal{C}(X) \neq \emptyset$ である。
   * $(\mathcal{C}(X), \subseteq)$ の**任意の鎖** $\mathcal{K} \subseteq \mathcal{C}(X)$（$\mathcal{K} = \emptyset$ を含む）に対して、その和集合 $\bigcup \mathcal{K}$ は再び $(X, \le)$ の鎖である（$\bigcup \mathcal{K} \in \mathcal{C}(X)$）。
   * さらに、$\bigcup \mathcal{K}$ は $(\mathcal{C}(X), \subseteq)$ における $\mathcal{K}$ の**上限**である：
     $$\sup_{\mathcal{C}(X)} \mathcal{K} = \bigcup \mathcal{K}$$ {#eq-06-02-chain-of-chains-sup}
     とくに $(\mathcal{C}(X), \subseteq)$ はつねに**帰納的順序集合**である。
:::

::: {.proof}
**(1)** 4.4 節の補足で確認したとおり、空集合 $\emptyset \subseteq X$ はつねに $(X, \le)$ の鎖である。さらに 4.4 節の @prp-04-04-sup-inf-properties の (4) より $\operatorname{UB}_X(\emptyset) = X$ が成り立つから、
$$\operatorname{UB}_X(\emptyset) \neq \emptyset \;\Longleftrightarrow\; X \neq \emptyset$$
である。

* **($\Rightarrow$):** $(X, \le)$ が帰納的順序集合であると仮定する。空な鎖 $C = \emptyset$ に @eq-06-02-inductive-poset を適用すれば $\operatorname{UB}_X(\emptyset) \neq \emptyset$ すなわち $X \neq \emptyset$ を得（条件 (i)）、また任意の空でない鎖 $C \subseteq X$ に @eq-06-02-inductive-poset を適用すれば $\operatorname{UB}_X(C) \neq \emptyset$ を得る（条件 (ii)）。
* **($\Leftarrow$):** 条件 (i)・(ii) を仮定し、任意の鎖 $C \subseteq X$ をとる。場合分けの原理（@thm-01-04-inference-laws の (3)）により $C = \emptyset$ か $C \neq \emptyset$ かで分ける。$C = \emptyset$ のときは条件 (i) より $\operatorname{UB}_X(\emptyset) = X \neq \emptyset$ であり、$C \neq \emptyset$ のときは条件 (ii) より $\operatorname{UB}_X(C) \neq \emptyset$ である。よって $(X, \le)$ は帰納的順序集合である。

**(2)** $\mathcal{C}(X) \subseteq \mathcal{P}(X)$ への誘導順序 $\subseteq$ が半順序であることは @prp-04-04-induced-dual-product-orders の (1) より直ちに従う。また空集合 $\emptyset$ は空虚な真（@prp-02-01-vacuous-quantifiers の (1)）により $(X, \le)$ の鎖であるから $\emptyset \in \mathcal{C}(X)$、よって $\mathcal{C}(X) \neq \emptyset$ である。

次に、$\mathcal{K} \subseteq \mathcal{C}(X)$ を $(\mathcal{C}(X), \subseteq)$ の任意の鎖とし、$U = \bigcup \mathcal{K} \subseteq X$ とおく（$\mathcal{K} = \emptyset$ のときは @prp-02-04-empty-index の (1) より $U = \emptyset \in \mathcal{C}(X)$）。任意の2元 $x, y \in U$ をとる。一般の和集合の定義（@def-02-04-general-union-intersection の (1)）より、ある $C_1, C_2 \in \mathcal{K}$ が存在して $x \in C_1$ かつ $y \in C_2$ が成り立つ。ここで $\mathcal{K}$ は $(\mathcal{C}(X), \subseteq)$ の鎖であるから、比較可能性 @eq-04-04-chain より
$$C_1 \subseteq C_2 \;\lor\; C_2 \subseteq C_1$$
が成り立つ。場合分けの原理を用いる。

* $C_1 \subseteq C_2$ のとき：$x \in C_1 \subseteq C_2$ かつ $y \in C_2$ である。$C_2 \in \mathcal{K} \subseteq \mathcal{C}(X)$ は $(X, \le)$ の鎖であるから $x \le y \lor y \le x$ を得る。
* $C_2 \subseteq C_1$ のとき：$x \in C_1$ かつ $y \in C_2 \subseteq C_1$ である。$C_1 \in \mathcal{K} \subseteq \mathcal{C}(X)$ は $(X, \le)$ の鎖であるから $x \le y \lor y \le x$ を得る。

いずれの場合も $x \le y \lor y \le x$ が成り立つから、$U = \bigcup \mathcal{K}$ は $(X, \le)$ の鎖、すなわち $U \in \mathcal{C}(X)$ である。

最後に @eq-06-02-chain-of-chains-sup を検証する。一般の和集合の包含と最小性（@prp-02-04-basic-properties の (1)・(2)）より、任意の $C \in \mathcal{K}$ に対して $C \subseteq U$ であり（すなわち $U \in \operatorname{UB}_{\mathcal{C}(X)}(\mathcal{K})$）、さらに任意の $B \in \operatorname{UB}_{\mathcal{C}(X)}(\mathcal{K})$（すなわち $B \in \mathcal{C}(X)$ かつ $\forall C \in \mathcal{K},\; C \subseteq B$）に対して $U = \bigcup \mathcal{K} \subseteq B$ が成り立つ。したがって上限の定義（@def-04-04-bounds-and-sup-inf の (3)）より $\sup_{\mathcal{C}(X)} \mathcal{K} = U = \bigcup \mathcal{K}$ である。とくに任意の鎖 $\mathcal{K} \subseteq \mathcal{C}(X)$ が上界 $U \in \mathcal{C}(X)$ をもつため、$(\mathcal{C}(X), \subseteq)$ は帰納的順序集合である。
:::

@prp-06-02-inductive-characterization-and-chains の (1) により、**空集合 $(\emptyset, \emptyset)$ は帰納的順序集合ではない**ことが明確になる（空集合には極大元が存在しないため、もし「空でない鎖はすべて上界をもつ」とだけ定義して $X \neq \emptyset$ という非空性の条件を省いてしまうと、$(\emptyset, \emptyset)$ がツォルンの補題の反例になってしまう）。以上の準備のもと、**ツォルンの補題**を正式に定式化しよう。

::: {#def-06-02-zorns-lemma}
## ツォルンの補題（$\mathrm{ZL}$）
次の主張を**ツォルンの補題**（Zorn's Lemma、略記 **$\mathrm{ZL}$**）という。

> 任意の帰納的順序集合 $(X, \le)$（@def-06-02-inductive-poset）は、少なくとも1つの**極大元**（@def-04-04-max-min-maximal-minimal の (3)）をもつ。すなわち、
> $$\exists m \in X,\; \forall x \in X,\; (m \le x \Rightarrow x = m)$$ {#eq-06-02-zorn-conclusion}
> が成り立つ。
:::

::: {.callout-note}
## 補足：用語の歴史と「帰納的順序集合」の文献上の流儀
1. **なぜ「定理」ではなく「補題」と呼ばれるのか:** ツォルンの補題と実質的に同値な最大原理は、フェリックス・ハウスドルフ（1914 年）やカジミェシュ・クラトフスキー（1922 年）によって先に定式化されていた。1935 年にマックス・ツォルン（Max Zorn）が代数学の諸定理（体の拡大や環のイデアルなど）を統一的に証明するための道具（"maximum principle"）としてこの形を提唱し、のちにジョン・テューキー（1940 年）らが「ツォルンの補題」と呼んだ名称が定着した。選択公理と同値な基本原理（公理または大定理）でありながら、代数学・解析学の証明で「極大元を1つ取り出す補助命題」として繰り返し使われる実用性ゆえに「補題」の名で親しまれている。
2. **「帰納的順序集合」の2つの流儀:** 文献によっては「任意の鎖が上界をもつ」半順序集合を帰納的順序集合と呼ぶ流儀（本書の定義、ブルバキ等）と、「$X \neq \emptyset$ かつ任意の空でない鎖が**上限 $\sup$** をもつ」（あるいは「空な鎖を含む任意の鎖が上限 $\sup$ をもつ」）というより強い条件を課す流儀（あるいは「鎖完備半順序集合」と区別する流儀）がある。ツォルンの補題の仮定としては「上界」だけで十分であり、応用では「鎖の上界（たとえば和集合）が再び集合に属する」ことだけを示せばよいため、上界のみを課す本書の定義が最も使い勝手がよい。
:::

帰納的順序集合とツォルンの補題の直感的イメージ、および帰納性が破れて極大元が存在しない反例との対比を @fig-06-02-inductive-and-zorn に示す。

![帰納的順序集合とツォルンの補題の直感的構造、および非帰納的反例との対比](../../assets/figures/fig-06-02-inductive-and-zorn.svg){#fig-06-02-inductive-and-zorn}

<!-- FIGURE_SPEC
id: fig-06-02-inductive-and-zorn
output: assets/figures/fig-06-02-inductive-and-zorn.svg
type: svg
size: 960x450
description: |
  左右2パネル構成で、帰納的順序集合におけるツォルンの補題の直感と、仮定が破れる反例を視覚化する。
  左パネル「(a) 帰納的順序集合とツォルンの補題」:
    下から上へ枝分かれして広がる半順序集合 X の模式図を描く。
    左側の枝に沿う鎖 C（青丸の列と青い上昇矢印）に対して、その上に緑丸の上界 u（∀c ∈ C, c ≤ u）が存在する様子を示す。
    枝の最上部には2つの行き止まり（極大元 m_1, m_2）を橙枠の強調ノードとして配置し、「どの鎖も X 内に上界をもつ ⇒ 極大元 m が少なくとも1つ存在（最大元や一意性は保証されない）」と注記する。
  右パネル「(b) 帰納的でない反例（極大元なし）」:
    上下2段で2つの典型反例を描く:
      上段「(ℕ, ≤)（鎖に上界なし）」: 1 → 2 → 3 → 4 → … と右へ果てしなく伸びる鎖を描き、右端に赤破線矢印で「鎖 ℕ 自体に上界がない ⇒ 極大元なし」。
      下段「(P_fin(ℕ), ⊆)（和集合が族の外へ飛び出す）」:
        枠内に有限部分集合の鎖 {1} ⊊ {1, 2} ⊊ {1, 2, 3} ⊊ … を青丸で描き、その極限の和集合 ℕ = ⋃ {1, …, n} を枠の外側（赤い破線枠）に配置する。
        「和集合 ℕ は無限集合のため P_fin(ℕ) の外に出る ⇒ 族内に上界なし・極大元なし」と赤注記する。
labels:
  - "(a) 帰納的順序集合とツォルンの補題"
  - "(b) 帰納的でない反例（極大元なし）"
  - "鎖 C"
  - "上界 u ∈ X"
  - "極大元 m_1"
  - "極大元 m_2"
  - "(ℕ, ≤): 上界なし"
  - "(P_fin(ℕ), ⊆): 鎖の和集合 ℕ が族外"
  - "{1} ⊊ {1, 2} ⊊ {1, 2, 3} ⊊ …"
  - "⋃ = ℕ ∉ P_fin(ℕ)"
style_notes: "白背景、クリーンな学術図表スタイル。左パネルは鎖を青、上界を緑、極大元を橙で強調。右パネルは族の境界線をはっきり描き、和集合 ℕ が枠外へ飛び出す視覚的対比を明快にする。"
-->

---

### ブルバキ＝ヴィットの不動点定理と選択公理からの証明

選択公理（$\mathrm{AC}$）からツォルンの補題（$\mathrm{ZL}$）を証明する際、もし「$x_0 < x_1 < x_2 < \cdots$ と上界をとりながら超限的に登り続ける」という素朴な説明にとどめると、公理的集合論における順序数と超限再帰定理が必要になってしまう。しかし実は、**選択公理を一切使わずに成り立つ純粋な順序論の不動点定理（ブルバキ＝ヴィットの不動点定理）**を先に証明してしまえば、順序数も超限再帰も一切用いず、4.4 節までの道具と選択公理 (AC5) だけから完全に厳密かつ見通しよく $\mathrm{AC} \Rightarrow \mathrm{ZL}$ を証明することができる。

まず、この不動点定理の主役となる**膨張写像**を定義しよう。

::: {#def-06-02-inflationary-map}
## 膨張写像
半順序集合 $(P, \le)$ に対し、写像 $F: P \to P$ がすべての $x \in P$ に対して
$$x \le F(x)$$ {#eq-06-02-inflationary}
を満たすとき、$F$ を $(P, \le)$ 上の**膨張写像**（inflationary map / progressive map）という。また、$F(m) = m$ を満たす元 $m \in P$ を $F$ の**不動点**（fixed point）という。
:::

注目すべきことに、膨張写像には「順序保存性（$x \le y \Rightarrow F(x) \le F(y)$）」を一切仮定しない。それでも、**空でない**半順序集合であって空でないすべての鎖が上限をもつものの上では、膨張写像は必ず不動点をもつ。

::: {#thm-06-02-bourbaki-witt}
## ブルバキ＝ヴィットの不動点定理（選択公理不要）
選択公理を用いずに、以下が成り立つ。

空でない半順序集合 $(P, \le)$ が「$P$ の任意の**空でない鎖** $C \subseteq P$ が $P$ 内に**上限** $\sup_P C$ をもつ」という条件を満たし、$F: P \to P$ を $(P, \le)$ 上の任意の膨張写像（@def-06-02-inflationary-map）とする。このとき、任意の基準元 $a \in P$ に対して、
$$a \le m \quad\text{かつ}\quad F(m) = m$$ {#eq-06-02-bourbaki-witt-fixed-point}
を満たす不動点 $m \in P$ が少なくとも1つ存在する。
:::

::: {.proof}
基準元 $a \in P$ を1つ固定する。2.4 節の継承的集合（コラム）と同じ発想で、「$a$ を含み、$F$ の適用と空でない鎖の上限をとる操作について閉じた最小の部分集合 $M$」を構成し、その $M$ 自身が1本の鎖になることを示す。

部分集合 $A \subseteq P$ が次の3条件をすべて満たすとき、$A$ を**許容部分集合**（admissible subset）と呼ぶことにする。

* **(A1)** $a \in A$
* **(A2)** $\forall x \in A,\; F(x) \in A$
* **(A3)** $A$ の任意の空でない鎖 $C \subseteq A$ に対して $\sup_P C \in A$

許容部分集合全体の族を
$$\mathcal{A} = \bigl\{A \in \mathcal{P}(P) \;\big|\; A \text{ は許容部分集合}\bigr\} \subseteq \mathcal{P}(P)$$
とおく。台集合 $P$ 自身は明らかに (A1)〜(A3) を満たすから $P \in \mathcal{A}$ であり、とくに $\mathcal{A} \neq \emptyset$ である。そこで一般の共通部分（@def-02-04-general-union-intersection の (2)）
$$M = \bigcap \mathcal{A} = \bigl\{x \in P \;\big|\; \forall A \in \mathcal{A},\; x \in A\bigr\} \subseteq P$$
を定義する。まず **$M \in \mathcal{A}$（すなわち $M$ 自身が最小の許容部分集合であること）**を確認する。

* **(A1):** すべての $A \in \mathcal{A}$ で $a \in A$ であるから $a \in M$。
* **(A2):** 任意の $x \in M$ をとると、すべての $A \in \mathcal{A}$ で $x \in A$ ゆえ $F(x) \in A$ であり、したがって $F(x) \in M$。
* **(A3):** $C \subseteq M$ を空でない鎖とすると、任意の $A \in \mathcal{A}$ に対し $C \subseteq M \subseteq A$（@prp-02-04-basic-properties の (1)）ゆえ $C$ は $A$ の空でない鎖でもあり、$\sup_P C \in A$ を得る。よって $\sup_P C \in M$。

以上より $M \in \mathcal{A}$ であり、したがって**任意の許容部分集合 $A \in \mathcal{A}$ について $M \subseteq A$**（とくに $A \subseteq M$ かつ $A \in \mathcal{A}$ ならば $A = M$）が成り立つ。以下、4つのステップで証明を完成させる（@fig-06-02-bourbaki-witt-and-zorn-proof の (a)）。

**【ステップ 1：$a$ は $M$ の最小元である（$\forall x \in M,\; a \le x$）】**
部分集合 $A_0 = \{x \in M \mid a \le x\} \subseteq M$ が許容部分集合であることを示す。

* **(A1):** $a \in M$ かつ反射律より $a \le a$ であるから $a \in A_0$。
* **(A2):** $x \in A_0$ とすると $x \in M$ かつ $a \le x$ である。$M \in \mathcal{A}$ より $F(x) \in M$ であり、膨張性 $x \le F(x)$ と推移律より $a \le F(x)$ を得る。よって $F(x) \in A_0$。
* **(A3):** $C \subseteq A_0$ を空でない鎖とする。$C \subseteq A_0 \subseteq M$ かつ $M \in \mathcal{A}$ より $\sup_P C \in M$ である。また $C \neq \emptyset$ よりある元 $c_0 \in C \subseteq A_0$ が存在し、$a \le c_0$ かつ $c_0 \le \sup_P C$ であるから推移律より $a \le \sup_P C$ を得る。よって $\sup_P C \in A_0$。

したがって $A_0 \in \mathcal{A}$ であり、$M$ の最小性より $M \subseteq A_0 \subseteq M$ すなわち $A_0 = M$ を得る。ゆえにすべての $x \in M$ に対し $a \le x$ が成り立つ。

**【ステップ 2：極端元 $c$ による $M$ の二分】**
元 $c \in M$ が
$$\forall x \in M,\; \bigl(x < c \;\Longrightarrow\; F(x) \le c\bigr)$$ {#eq-06-02-extreme-element}
を満たすとき、$c$ を $M$ の**極端元**（extreme element）と呼び、極端元全体の集合を
$$E = \bigl\{c \in M \;\big|\; \forall x \in M,\; (x < c \Rightarrow F(x) \le c)\bigr\} \subseteq M$$
とおく。任意の極端元 $c \in E$ を1つ固定し、部分集合
$$M_c = \bigl\{x \in M \;\big|\; x \le c \;\lor\; F(c) \le x\bigr\} \subseteq M$$
が許容部分集合であることを示す。

* **(A1):** $a \in M$ であり、ステップ 1 より $a \le c$ であるから $a \in M_c$。
* **(A2):** 任意の $x \in M_c$ をとる。$x \in M$ かつ $M \in \mathcal{A}$ より $F(x) \in M$ である。定義より $x \le c \lor F(c) \le x$ であり、$x \le c \Leftrightarrow (x < c \lor x = c)$ であるから、場合分けの原理（@thm-01-04-inference-laws の (3)）により3つの場合に分ける。
  * $x < c$ のとき：$c \in E$ の定義 @eq-06-02-extreme-element より $F(x) \le c$ を得、よって $F(x) \in M_c$。
  * $x = c$ のとき：$F(x) = F(c)$ であり、反射律より $F(c) \le F(x)$ を得、よって $F(x) \in M_c$。
  * $F(c) \le x$ のとき：膨張性 $x \le F(x)$ と推移律より $F(c) \le F(x)$ を得、よって $F(x) \in M_c$。
  いずれの場合も $F(x) \in M_c$ である。
* **(A3):** $C \subseteq M_c$ を空でない鎖とし、$s = \sup_P C$ とおく。$C \subseteq M_c \subseteq M$ かつ $M \in \mathcal{A}$ より $s \in M$ である。排中律（@thm-01-02-basic-laws の (7)）と量化子の否定法則（@thm-01-03-quantifier-negation）により2つの場合に分ける。
  * **場合 1（$\forall y \in C,\; y \le c$ のとき）:** $c \in \operatorname{UB}_P(C)$ であるから、上限の最小性（@def-04-04-bounds-and-sup-inf の (3)-(ii)）より $s = \sup_P C \le c$ を得、よって $s \in M_c$。
  * **場合 2（$\exists y_0 \in C,\; y_0 \not\le c$ のとき）:** $y_0 \in C \subseteq M_c$ かつ $y_0 \not\le c$ であるから、$M_c$ の定義より $F(c) \le y_0$ が成り立つ。また $y_0 \in C$ より $y_0 \le \sup_P C = s$ であるから、推移律より $F(c) \le s$ を得、よって $s \in M_c$。

したがって $M_c \in \mathcal{A}$ であり、$M$ の最小性より **$M_c = M$** を得る。すなわち、任意の極端元 $c \in E$ と任意の $x \in M$ に対して
$$x \le c \;\lor\; F(c) \le x$$ {#eq-06-02-extreme-dichotomy}
が成り立つ。

**【ステップ 3：$M$ のすべての元は極端元である（$E = M$）】**
$E \subseteq M$ 自身が許容部分集合であることを示す。

* **(A1):** $a \in M$ である。任意の $x \in M$ に対し、ステップ 1 より $a \le x$ が成り立つから、もし $x < a$（すなわち $x \le a \land x \neq a$）ならば反対称律より $x = a$ となって矛盾する。よって $x < a$ を満たす $x \in M$ は存在せず、条件 @eq-06-02-extreme-element は空虚な真（@prp-02-01-vacuous-quantifiers）として成り立つ。ゆえに $a \in E$。
* **(A2):** 任意の $c \in E$ をとる。$c \in M \in \mathcal{A}$ より $F(c) \in M$ である。$F(c) \in E$ を示すため、任意の $x \in M$ に対し $x < F(c)$ と仮定する。$c \in E$ であるからステップ 2 の @eq-06-02-extreme-dichotomy より $x \le c \lor F(c) \le x$ が成り立つ。もし $F(c) \le x$ であるとすると、仮定 $x < F(c)$（とくに $x \le F(c) \land x \neq F(c)$）と反対称律から $x = F(c)$ となり矛盾する。よって $x \le c$ でなければならない。
  * $x < c$ のとき：$c \in E$ より $F(x) \le c$ であり、膨張性 $c \le F(c)$ と推移律から $F(x) \le F(c)$ を得る。
  * $x = c$ のとき：$F(x) = F(c)$ であり、反射律より $F(x) \le F(c)$ を得る。
  いずれにせよ $F(x) \le F(c)$ が成り立つから、$F(c) \in E$ である。
* **(A3):** $C \subseteq E$ を空でない鎖とし、$s = \sup_P C$ とおく。$C \subseteq E \subseteq M$ かつ $M \in \mathcal{A}$ より $s \in M$ である。$s \in E$ を示すため、任意の $x \in M$ に対し $x < s$ と仮定する。
  まず、もしすべての $c \in C$ に対して $c \le x$ であると仮定すると、$x \in \operatorname{UB}_P(C)$ となるから上限の最小性より $s = \sup_P C \le x$ を得、仮定 $x < s$ と反対称律から矛盾が生じる。したがって背理法と量化子の否定法則（@thm-01-03-quantifier-negation）より、ある元 $c_0 \in C$ が存在して $c_0 \not\le x$ が成り立つ。
  いま $c_0 \in C \subseteq E$ であるから、ステップ 2 の @eq-06-02-extreme-dichotomy を $c_0$ に適用すると $x \le c_0 \lor F(c_0) \le x$ を得る。ここで、もし $F(c_0) \le x$ ならば膨張性 $c_0 \le F(c_0)$ と推移律より $c_0 \le x$ となり $c_0 \not\le x$ に矛盾する。よって $x \le c_0$ である。さらに、もし $x = c_0$ ならば反射律より $c_0 \le x$ となり再び $c_0 \not\le x$ に矛盾するから、$x \neq c_0$ すなわち **$x < c_0$** を得る。
  すると $c_0 \in E$ の定義 @eq-06-02-extreme-element より $F(x) \le c_0$ が従い、さらに $c_0 \in C$ より $c_0 \le \sup_P C = s$ であるから、推移律により **$F(x) \le s$** を得る。以上より $s \in E$ である。

したがって $E \in \mathcal{A}$ であり、$M$ の最小性より **$E = M$** を得る。

**【ステップ 4：$M$ は空でない鎖であり、$m = \sup_P M$ が求める不動点である】**
任意の2元 $x, y \in M$ をとる。ステップ 3 より $y \in E$ であるから、ステップ 2 の @eq-06-02-extreme-dichotomy より $x \le y \lor F(y) \le x$ が成り立つ。後者では膨張性 $y \le F(y)$ と推移律より $y \le x$ が従うから、いずれにせよ $x \le y \lor y \le x$ である。よって $M$ は $(P, \le)$ の鎖であり、$a \in M$ ゆえ空でない。

定理の仮定より、空でない鎖 $M \subseteq P$ は上限 $m = \sup_P M \in P$ をもつ。$M \in \mathcal{A}$ の条件 (A3) より $m \in M$ であり、さらに条件 (A2) より $F(m) \in M$ である。いま $m = \sup_P M$ は $M$ の上界であるから $F(m) \in M$ に対して $F(m) \le m$ が成り立つ。一方、$F$ は膨張写像であるから $m \le F(m)$ も成り立つ。よって反対称律により **$F(m) = m$** を得る。さらに $a \in M$ かつ $m \in \operatorname{UB}_P(M)$ より **$a \le m$** も同時に成り立つ。
:::

::: {.callout-note}
## 補足：クナスター＝タルスキの不動点定理（5.3 節）との構造比較
本書では2つの代表的な順序論的不動点定理を、いずれも**選択公理を一切使わずに**証明した。両者の仮定と役割の対比はきわめて鮮やかである。

| 項目 | クナスター＝タルスキ（5.3 節 @lem-05-03-knaster-tarski-powerset） | ブルバキ＝ヴィット（6.2 節 @thm-06-02-bourbaki-witt） |
|---|---|---|
| 舞台となる半順序集合 | $(\mathcal{P}(A), \subseteq)$（任意の部分集合が $\sup, \inf$ をもつ） | **空でない**半順序集合 $(P, \le)$ であって空でない鎖がすべて $\sup$ をもつもの |
| 写像 $F$ に課す条件 | **順序保存性**（$X \subseteq Y \Rightarrow F(X) \subseteq F(Y)$）のみ（膨張性は不要） | **膨張性**（$x \le F(x)$）のみ（順序保存性は不要） |
| 本書での主たる応用 | シュレーダー＝ベルンシュタインの定理（AC 不要） | 選択公理 (AC5) と組み合わせたツォルンの補題の証明 |

また、@thm-06-02-bourbaki-witt の証明における「条件 (A1)〜(A3) を満たす部分集合すべての共通部分 $M = \bigcap \mathcal{A}$」という構成は、2.4 節コラムで「$1$ を含み $+1$ で閉じた最小の部分集合 $H_0 = \bigcap \mathcal{H}$」として自然数 $\mathbb{N}$ を特徴づけた手法の、任意の順序集合への一般化になっている（直感的には、$M$ は $a$ から始めて $F$ の適用と鎖の上限をとる操作を超限的に繰り返して得られる1本の鎖を、順序数を用いずに「外からの共通部分」で一挙に切り出した集合である）。
:::

いよいよ、選択公理（$\mathrm{AC}$）からツォルンの補題（$\mathrm{ZL}$）を導く本節の主定理を証明しよう。ブルバキ＝ヴィットの不動点定理がすでに手元にある今、証明は驚くほど明快であり、しかも**選択公理の出番がただ1箇所に局所化される**様子が一目でわかる。

::: {#thm-06-02-ac-implies-zorn}
## 選択公理からツォルンの補題の導出（$\mathrm{AC} \Rightarrow \mathrm{ZL}$）
選択公理（$\mathrm{AC}$：@def-06-01-axiom-of-choice）を仮定すれば、ツォルンの補題（$\mathrm{ZL}$：@def-06-02-zorns-lemma）が成り立つ。すなわち、任意の帰納的順序集合 $(X, \le)$ は少なくとも1つの極大元をもつ。
:::

::: {.proof}
$(X, \le)$ を任意の帰納的順序集合とし、背理法（@thm-01-04-inference-laws の (4)）のため、**$(X, \le)$ には極大元が1つも存在しない**と仮定する。

$(X, \le)$ の鎖全体の半順序集合 $(\mathcal{C}(X), \subseteq)$（@prp-06-02-inductive-characterization-and-chains の (2)）を考える。各鎖 $C \in \mathcal{C}(X)$ に対して、$C$ の**真の上界**（strict upper bound）全体の集合を
$$S(C) = \bigl\{y \in X \;\big|\; \forall c \in C,\; c < y\bigr\} \subseteq X$$ {#eq-06-02-strict-upper-bounds}
とおく。まず、**すべての鎖 $C \in \mathcal{C}(X)$ に対して $S(C) \neq \emptyset$ である**ことを示す。

* $(X, \le)$ は帰納的順序集合であるから、鎖 $C$ は $X$ 内に少なくとも1つの上界 $u \in X$（$\forall c \in C,\; c \le u$）をもつ（$C = \emptyset$ のときも @prp-06-02-inductive-characterization-and-chains の (1) より $X \neq \emptyset$ ゆえ上界 $u \in X$ が存在する）。
* 背理法の仮定より $u$ は $(X, \le)$ の極大元ではないから、極大元の定義 @eq-04-04-maximal の否定により、ある元 $v \in X$ が存在して $u < v$（すなわち $u \le v \land u \neq v$）を満たす。
* すると任意の $c \in C$ に対して $c \le u$ かつ $u < v$ が成り立つから、混合推移律（@eq-04-04-mixed-transitivity）より $c < v$ を得る（$C = \emptyset$ のときは空虚な真）。よって $v \in S(C)$ であり、$S(C) \neq \emptyset$ である。

したがって、すべての $C \in \mathcal{C}(X)$ に対して $S(C) \in \mathcal{P}(X) \setminus \{\emptyset\}$ が成り立つ。

**ここで選択公理をただ一度だけ用いる。** @thm-06-01-ac-equivalences の同値表現 **(AC5)** を集合 $X$ に適用すると、選択関数 $g: \mathcal{P}(X) \setminus \{\emptyset\} \to X$（$\forall A \in \mathcal{P}(X) \setminus \{\emptyset\},\; g(A) \in A$）が存在する。この $g$ を用いて、各 $C \in \mathcal{C}(X)$ に集合
$$F(C) = C \cup \bigl\{g\bigl(S(C)\bigr)\bigr\} \subseteq X$$ {#eq-06-02-chain-stepping-map}
を対応させる規則 $F: \mathcal{C}(X) \to \mathcal{C}(X)$ を考える（@fig-06-02-bourbaki-witt-and-zorn-proof の (b)）。以下、$F$ の3つの性質を検証する。

1. **$F$ の well-defined 性（$\forall C \in \mathcal{C}(X),\; F(C) \in \mathcal{C}(X)$）:** 任意の $C \in \mathcal{C}(X)$ をとり $v = g(S(C)) \in S(C)$ とおく。任意の2元 $x, y \in C \cup \{v\}$ をとると、以下の4通りの場合分けによりつねに $x \le y \lor y \le x$ が成り立つ。
   * $x \in C$ かつ $y \in C$ のとき：$C$ は鎖であるから $x \le y \lor y \le x$。
   * $x \in C$ かつ $y = v$ のとき：$v \in S(C)$ より $x < v$、したがって $x \le v = y$。
   * $x = v$ かつ $y \in C$ のとき：$v \in S(C)$ より $y < v$、したがって $y \le v = x$。
   * $x = v$ かつ $y = v$ のとき：反射律より $x \le y$。
   よって $F(C) = C \cup \{v\}$ は $(X, \le)$ の鎖、すなわち $F(C) \in \mathcal{C}(X)$ である。
2. **$F$ は $(\mathcal{C}(X), \subseteq)$ 上の膨張写像である:** 任意の $C \in \mathcal{C}(X)$ に対し $C \subseteq C \cup \{g(S(C))\} = F(C)$ である（@prp-02-02-inclusion-and-operations の (1)）。
3. **$F$ は不動点をもたない:** 任意の $C \in \mathcal{C}(X)$ に対し $v = g(S(C)) \in S(C)$ とおく。もし $v \in C$ であると仮定すると、真上界集合の定義 @eq-06-02-strict-upper-bounds を $c = v \in C$ に適用して $v < v$ を得るが、これは狭義半順序の非反射律（@prp-04-04-weak-strict-correspondence）に矛盾する。したがって $v \notin C$ である一方 $v \in C \cup \{v\} = F(C)$ であるから、外延性の原理（@def-02-01-set-equality）より $F(C) \neq C$（すなわち $C \subsetneq F(C)$）である。ゆえに $F$ には不動点が1つも存在しない。

ところが、@prp-06-02-inductive-characterization-and-chains の (2) により、$(\mathcal{C}(X), \subseteq)$ は空でない半順序集合（$\emptyset \in \mathcal{C}(X)$）であり、かつ任意の空でない鎖 $\mathcal{K} \subseteq \mathcal{C}(X)$ が上限 $\sup_{\mathcal{C}(X)} \mathcal{K} = \bigcup \mathcal{K} \in \mathcal{C}(X)$ をもつ。したがって**ブルバキ＝ヴィットの不動点定理**（@thm-06-02-bourbaki-witt、基準元 $a = \emptyset \in \mathcal{C}(X)$）により、膨張写像 $F: \mathcal{C}(X) \to \mathcal{C}(X)$ は少なくとも1つの不動点 $F(C^*) = C^*$ をもたなければならず、上の (3) と矛盾する。

よって背理法により、帰納的順序集合 $(X, \le)$ は少なくとも1つの極大元をもつ。
:::

実戦の応用では、「単にどこかに極大元がある」だけでなく、「**あらかじめ与えた元 $x_0 \in X$ 以上にある極大元**が存在する」（たとえば「与えられた鎖を含む極大な鎖が存在する」「与えられた半順序を含む全順序が存在する」など）という強化形が極めてよく使われる。これはツォルンの補題から直ちに導かれる系である。

::: {#cor-06-02-zorn-above-element}
## 指定元以上の極大元の存在（上集合版ツォルンの補題）
ツォルンの補題（$\mathrm{ZL}$：@def-06-02-zorns-lemma）を仮定する（なお、選択公理を用いずに $\mathrm{ZL}$ 自身と同値である）。

任意の帰納的順序集合 $(X, \le)$ と任意の元 $x_0 \in X$ に対して、
$$x_0 \le m \quad\text{かつ}\quad m \text{ は } (X, \le) \text{ の極大元}$$ {#eq-06-02-zorn-above-element}
を満たす元 $m \in X$ が少なくとも1つ存在する。
:::

::: {.proof}
$x_0 \in X$ 以上の元からなる**上集合**（upper set）
$$X_{\ge x_0} = \bigl\{x \in X \;\big|\; x_0 \le x\bigr\} \subseteq X$$ {#eq-06-02-upper-set}
に誘導順序 $\le\vert_{X_{\ge x_0}}$ を入れた部分順序集合 $(X_{\ge x_0}, \le\vert_{X_{\ge x_0}})$ を考える。

* **$(X_{\ge x_0}, \le\vert_{X_{\ge x_0}})$ は帰納的順序集合である:** まず反射律より $x_0 \le x_0$ ゆえ $x_0 \in X_{\ge x_0}$、したがって $X_{\ge x_0} \neq \emptyset$ である。次に $C \subseteq X_{\ge x_0}$ を任意の空でない鎖とする。$C$ は $(X, \le)$ の鎖でもあるから、$(X, \le)$ の帰納性により $X$ 内に上界 $u \in X$（$\forall c \in C,\; c \le u$）が存在する。ここで $C \neq \emptyset$ よりある元 $c_0 \in C \subseteq X_{\ge x_0}$ が存在し、$x_0 \le c_0$ かつ $c_0 \le u$ が成り立つから、推移律により $x_0 \le u$ すなわち $u \in X_{\ge x_0}$ を得る。よって $u$ は $X_{\ge x_0}$ 内における $C$ の上界である。したがって @prp-06-02-inductive-characterization-and-chains の (1) より $(X_{\ge x_0}, \le\vert_{X_{\ge x_0}})$ は帰納的順序集合である。
* **極大元の存在と $X$ 全体での極大性:** ツォルンの補題（$\mathrm{ZL}$）を $(X_{\ge x_0}, \le\vert_{X_{\ge x_0}})$ に適用すると、少なくとも1つの極大元 $m \in X_{\ge x_0}$ が存在する。定義より $x_0 \le m$ である。さらに任意の $y \in X$ に対し $m \le y$ と仮定すると、$x_0 \le m$ と $m \le y$ から推移律により $x_0 \le y$ すなわち $y \in X_{\ge x_0}$ を得る。よって $m$ の $X_{\ge x_0}$ における極大性から $y = m$ が従う。したがって $m$ は $(X, \le)$ 自身の極大元である。

（なお、逆にこの主張が成り立てば、任意の帰納的順序集合 $(X, \le)$ は $X \neq \emptyset$ ゆえ元 $x_0 \in X$ を1つとることで極大元が得られるため、$\mathrm{ZL}$ と完全に同値である。）
:::

ブルバキ＝ヴィットの不動点定理の証明構造と、選択公理 (AC5) を1箇所だけ用いてツォルンの補題を導く背理法の仕組みを @fig-06-02-bourbaki-witt-and-zorn-proof に示す。

![ブルバキ＝ヴィットの不動点定理と選択公理からツォルンの補題を導く証明の仕組み](../../assets/figures/fig-06-02-bourbaki-witt-and-zorn-proof.svg){#fig-06-02-bourbaki-witt-and-zorn-proof}

<!-- FIGURE_SPEC
id: fig-06-02-bourbaki-witt-and-zorn-proof
output: assets/figures/fig-06-02-bourbaki-witt-and-zorn-proof.svg
type: svg
size: 960x460
description: |
  左右2パネル構成で、ブルバキ＝ヴィットの不動点定理の内部構造と、AC から ZL への背理法証明を視覚化する。
  左パネル「(a) ブルバキ＝ヴィットの不動点定理（AC 不要）」:
    下から上へ伸びる最小の許容部分集合 M = ⋂ A（青い太線軸）を描く。
    最下端に基準元 a を配置し、a → F(a) → F(F(a)) → … → sup C → F(sup C) → … と上へ登る様子を矢印と丸点で示す。
    途中の極端元 c ∈ E と F(c) の間に「空き領域（x ≤ c または F(c) ≤ x の二分 M = M_c）」を紫のブラケットで示し、すべての元が極端元（E = M）ゆえ M が1本の鎖になることを注記。
    最上端に m = sup M ∈ M を緑の強調丸で描き、自己ループ矢印「m ≤ F(m) ≤ m ⇒ F(m) = m（不動点）」を示す。
  右パネル「(b) AC ⇒ ツォルンの補題（背理法のフロー）」:
    上から下へ4段の角丸ボックスを矢印で結ぶフローチャート:
      1段目: 帰納的順序集合 (X, ≤) に極大元がないと仮定
      2段目: 各鎖 C ∈ C(X) の上界 u は極大でない ⇒ 真上界集合 S(C) = {y ∈ X | ∀c ∈ C, c < y} ≠ ∅
      3段目（赤枠・AC 使用箇所を明示）: 選択公理 (AC5) の選択関数 g で膨張写像 F(C) = C ∪ {g(S(C))} ∈ C(X) を定義（選択公理を使うのはここ1箇所のみ！）
      4段目: g(S(C)) ∉ C より C ⊊ F(C)（不動点なし）だが、(C(X), ⊆) は鎖完備ゆえブルバキ＝ヴィットの定理（左パネル）と矛盾！
labels:
  - "(a) ブルバキ＝ヴィットの不動点定理（AC 不要）"
  - "(b) AC ⇒ ツォルンの補題（背理法）"
  - "最小の許容部分集合 M = ⋂ A（鎖になる）"
  - "基準元 a = min M"
  - "極端元 c: x ≤ c または F(c) ≤ x"
  - "上限 m = sup M: F(m) = m"
  - "極大元なしと仮定"
  - "真上界集合 S(C) ≠ ∅"
  - "AC (AC5) により F(C) = C ∪ {g(S(C))}"
  - "C ⊊ F(C)（不動点なし）⇒ 矛盾！"
style_notes: "白背景、クリーンな学術図表スタイル。左パネルは許容部分集合 M を青、極端元の二分構造を紫、不動点 m を緑で整理。右パネルは選択公理を使う3段目ボックスだけを赤系枠で目立たせ、AC の役割の局所性を一目で伝える。"
-->

---

### ツォルンの補題の標準応用

ツォルンの補題を具体的な数学の問題に適用するときには、ほぼ毎回同じ**「実践 4 ステップの定石」**が現れる。

::: {.callout-note}
## ツォルンの補題の実践 4 ステップテンプレート
「ある性質 $\Phi$ を満たす**極大な対象**（あるいは望ましい全体構造）が存在する」ことを示したいとき、次の4段階で議論を組み立てる。

1. **半順序集合 $(\mathcal{F}, \subseteq)$ の設定:** 求める対象の部分的な近似（条件 $\Phi$ を満たす部分集合・部分順序・部分写像など）全体の集合 $\mathcal{F}$ を定め、包含関係 $\subseteq$（あるいは自然な拡張順序）を入れる。
2. **帰納性の検証（最も重要）:** @prp-06-02-inductive-characterization-and-chains の (1) により、
   * **(i) 非空性:** $\mathcal{F} \neq \emptyset$（空集合 $\emptyset$ や出発点 $x_0$ が $\mathcal{F}$ に属すること）を確認する。
   * **(ii) 空でない鎖の上界:** 任意の空でない鎖 $\mathcal{K} \subseteq \mathcal{F}$ に対して、$\mathcal{F}$ 内に上界が存在することを確認する（包含順序 $\subseteq$ では、和集合 $U = \bigcup \mathcal{K}$ が再び $\mathcal{F}$ に属することを示すのが最も標準的な十分条件である；ただし一般には、和集合 $\bigcup \mathcal{K}$ 自身が $\mathcal{F}$ に属さなくても、$\bigcup \mathcal{K} \subseteq B$ を満たす何らかの元 $B \in \mathcal{F}$ が存在すれば上界となる）。
3. **ツォルンの補題の適用:** $\mathrm{ZL}$（または指定元 $x_0$ を含めたいときは @cor-06-02-zorn-above-element）により、極大元 $M \in \mathcal{F}$ を1つ得る。
4. **極大性からの結論導出（背理法）:** $M$ が目的の性質（全順序性・全域性など）を満たさないと仮定し、$M$ に1元（または少しの構造）を付け加えた真の拡大 $M \subsetneq M' \in \mathcal{F}$ を構成して、$M$ の極大性に矛盾を導く。
:::

このテンプレートの威力を、本書既出の概念だけで完全に厳密証明できる2つの古典的定理——**ハウスドルフの極大原理**と**シュピルラインの定理**——で実演しよう。

まず第1の応用は、任意の半順序集合において「それ以上1元も付け加えられない極大な鎖」の存在を主張する**ハウスドルフの極大原理**である。さらに注目すべきことに、この原理は単なる帰結ではなく**ツォルンの補題自身と完全に同値**である。

::: {#thm-06-02-hausdorff-maximal-principle}
## ハウスドルフの極大原理とツォルンの補題の同値性
選択公理を含まない通常の集合論の枠組みにおいて、ツォルンの補題（$\mathrm{ZL}$：@def-06-02-zorns-lemma）と次の命題（**ハウスドルフの極大原理**、Hausdorff Maximal Principle）は互いに同値である。

> 任意の半順序集合 $(X, \le)$ とその任意の鎖 $C_0 \subseteq X$ に対して、$C_0 \subseteq M$ を満たし、かつ包含関係 $\subseteq$ に関して**極大な鎖** $M \in \mathcal{C}(X)$（すなわち任意の鎖 $C \in \mathcal{C}(X)$ に対し $M \subseteq C \Rightarrow C = M$）が存在する。
:::

::: {.proof}
**【$\mathrm{ZL} \Rightarrow$ ハウスドルフの極大原理】** $(X, \le)$ を任意の半順序集合、$C_0 \in \mathcal{C}(X)$ を任意の鎖とする。@prp-06-02-inductive-characterization-and-chains の (2) により、鎖全体の半順序集合 $(\mathcal{C}(X), \subseteq)$ は帰納的順序集合である。したがって、上集合版ツォルンの補題（@cor-06-02-zorn-above-element）を $(\mathcal{C}(X), \subseteq)$ と $C_0 \in \mathcal{C}(X)$ に適用すれば、$C_0 \subseteq M$ を満たす $(\mathcal{C}(X), \subseteq)$ の極大元 $M \in \mathcal{C}(X)$ が直ちに得られる。

**【ハウスドルフの極大原理 $\Rightarrow \mathrm{ZL}$】** $(X, \le)$ を任意の帰納的順序集合とする。空集合 $C_0 = \emptyset$ は $(X, \le)$ の鎖であるから、ハウスドルフの極大原理により包含関係に関して極大な鎖 $M \in \mathcal{C}(X)$ が存在する。

$(X, \le)$ は帰納的順序集合であるから、鎖 $M$ は $X$ 内に少なくとも1つの上界 $u \in X$（$\forall x \in M,\; x \le u$）をもつ。この $u$ が $(X, \le)$ の極大元であることを示す。任意の $y \in X$ をとり、$u \le y$ と仮定する。

* まず $M \cup \{y\}$ が $(X, \le)$ の鎖であることを確認する。任意の $x \in M$ に対し、$u$ の上界性より $x \le u$ であり、仮定 $u \le y$ と推移律から $x \le y$ を得る。したがって $M \cup \{y\}$ の任意の2元は（両方 $M$ の元なら $M$ が鎖であることから、一方が $y$ なら $x \le y$ から、両方 $y$ なら反射律から）比較可能であり、$M \cup \{y\} \in \mathcal{C}(X)$ である。
* ここで $M \subseteq M \cup \{y\}$ であるから、$M$ の $(\mathcal{C}(X), \subseteq)$ における極大性より $M \cup \{y\} = M$、したがって $y \in M$ を得る。
* $u$ は $M$ の上界かつ $y \in M$ であるから $y \le u$ が成り立つ。仮定 $u \le y$ と合わせて反対称律より $y = u$ を得る。

以上より $\forall y \in X,\; (u \le y \Rightarrow y = u)$ であり、$u$ は $(X, \le)$ の極大元である（なお、$y = u$ を上と同様に適用すれば $u \in M$ すなわち $u = \max M$ であることもわかる）。よって $\mathrm{ZL}$ が成り立つ。
:::

続いて第2の応用として、4.4 節の半順序と全順序の理論を締めくくる美しい基本定理——**シュピルラインの定理**（1930 年）——を証明しよう。任意の半順序集合は、既存の大小関係を一切壊すことなく、比較不能なペアに順序を付け足して**全順序集合へ拡張できる**。有限集合であればトポロジカルソート（数学的帰納法）で1組ずつ並べられるが、任意の無限集合に対してはこの定理がツォルンの補題の標準的な実践例となる。

::: {#thm-06-02-szpilrajn-extension}
## シュピルラインの定理（半順序の全順序への拡張）
ツォルンの補題（$\mathrm{ZL}$：@def-06-02-zorns-lemma）を仮定する。

任意の集合 $X$ とその上の任意の半順序 $R \in \operatorname{PO}(X)$（@def-04-04-partial-order）に対して、$R \subseteq T$ を満たす $X$ 上の**全順序** $T \in \operatorname{PO}(X)$（@def-04-04-total-order-and-chain の (2)）が少なくとも1つ存在する。
:::

::: {.proof}
実践 4 ステップテンプレートに沿って証明する。

**【ステップ 1：半順序集合 $(\mathcal{P}_R, \subseteq)$ の設定】**
$R$ を含む $X$ 上の半順序全体の集合を
$$\mathcal{P}_R = \bigl\{S \in \operatorname{PO}(X) \;\big|\; R \subseteq S\bigr\} \subseteq \mathcal{P}(X \times X)$$
とおき、包含関係 $\subseteq$ の制限による半順序集合 $(\mathcal{P}_R, \subseteq)$ を考える。

**【ステップ 2：$(\mathcal{P}_R, \subseteq)$ の帰納性の検証】**
まず $R \in \operatorname{PO}(X)$ かつ $R \subseteq R$ より $R \in \mathcal{P}_R$ であるから、$\mathcal{P}_R \neq \emptyset$ である。次に、$\mathcal{K} \subseteq \mathcal{P}_R$ を任意の空でない鎖とし、和集合 $U = \bigcup \mathcal{K} \subseteq X \times X$ が $\mathcal{P}_R$ に属することを検証する。

* **$R \subseteq U$:** $\mathcal{K} \neq \emptyset$ よりある $S_0 \in \mathcal{K} \subseteq \mathcal{P}_R$ が存在し、$R \subseteq S_0 \subseteq \bigcup \mathcal{K} = U$ である（@prp-02-04-basic-properties の (1) と包含の推移律）。
* **反射律:** $R \in \operatorname{PO}(X)$ の反射律より $\Delta_X \subseteq R$（@thm-04-01-set-theoretic-characterization の (1)）であるから、$\Delta_X \subseteq R \subseteq U$ となり $U$ は反射的である。
* **反対称律:** 任意の $x, y \in X$ に対し $(x, y) \in U$ かつ $(y, x) \in U$ と仮定する。和集合の定義より、ある $S_1, S_2 \in \mathcal{K}$ が存在して $(x, y) \in S_1$ かつ $(y, x) \in S_2$ が成り立つ。$\mathcal{K}$ は包含関係に関する鎖であるから $S_1 \subseteq S_2$ または $S_2 \subseteq S_1$ である。$S_1 \subseteq S_2$ なら $(x, y), (y, x) \in S_2$ となり $S_2 \in \operatorname{PO}(X)$ の反対称律より $x = y$ を得、$S_2 \subseteq S_1$ なら $(x, y), (y, x) \in S_1$ となり $S_1$ の反対称律より $x = y$ を得る。よって $U$ は反対称的である。
* **推移律:** 任意の $x, y, z \in X$ に対し $(x, y) \in U$ かつ $(y, z) \in U$ と仮定する。ある $S_1, S_2 \in \mathcal{K}$ が存在して $(x, y) \in S_1$ かつ $(y, z) \in S_2$ となる。$\mathcal{K}$ が鎖であることから $S_1 \subseteq S_2$ または $S_2 \subseteq S_1$ であり、大きい方を $S^* \in \{S_1, S_2\} \subseteq \mathcal{K}$ とおけば $(x, y), (y, z) \in S^*$ である。$S^* \in \operatorname{PO}(X)$ の推移律より $(x, z) \in S^* \subseteq U$ を得る。よって $U$ は推移的である。

以上より $U \in \mathcal{P}_R$ であり、すべての $S \in \mathcal{K}$ に対し $S \subseteq U$ であるから $U$ は $\mathcal{P}_R$ 内での $\mathcal{K}$ の上界である。ゆえに @prp-06-02-inductive-characterization-and-chains の (1) より $(\mathcal{P}_R, \subseteq)$ は帰納的順序集合である。

**【ステップ 3：ツォルンの補題の適用】**
ツォルンの補題（$\mathrm{ZL}$）を $(\mathcal{P}_R, \subseteq)$ に適用すると、包含関係に関して極大な元 $T \in \mathcal{P}_R$ が存在する。定義より $T$ は $R \subseteq T$ を満たす $X$ 上の半順序である。

**【ステップ 4：$T$ が全順序であることの証明（背理法）】**
背理法のため、$T$ は全順序でないと仮定する。すると全順序律 @eq-04-04-total-order の否定により、$T$ に関して比較不能な2元 $a, b \in X$——すなわち
$$(a, b) \notin T \quad\text{かつ}\quad (b, a) \notin T$$ {#eq-06-02-szpilrajn-incomparable}
を満たす $a, b \in X$——が存在する。ここで $a$ を $b$ の下に置きたいが、単に1組の順序対 $(a, b)$ だけを追加した $T \cup \{(a, b)\}$ では、$(x, a) \in T$ や $(b, y) \in T$ を満たす元に対して推移律が保たれない可能性がある。そこで、$a$ 以下の元と $b$ 以上の元の組を一括して補った二項関係
$$T' = T \cup W, \qquad W = \bigl\{(x, y) \in X \times X \;\big|\; (x, a) \in T \land (b, y) \in T\bigr\}$$ {#eq-06-02-szpilrajn-extension-rel}
を定義する。まず、$T$ の反射律より $(a, a) \in T$ かつ $(b, b) \in T$ であるから $(a, b) \in W \subseteq T'$ であり、一方 @eq-06-02-szpilrajn-incomparable より $(a, b) \notin T$ であるから **$T \subsetneq T'$**（かつ $R \subseteq T \subsetneq T'$）である。以下、$T' \in \operatorname{PO}(X)$ であることを検証する。

* **反射律:** $\Delta_X \subseteq T \subseteq T'$ より成立。
* **反対称律:** 任意の $x, y \in X$ に対し $(x, y) \in T'$ かつ $(y, x) \in T'$ と仮定する。$T' = T \cup W$ より4つの場合に分ける。
  * $(x, y) \in T$ かつ $(y, x) \in T$ のとき：$T$ の反対称律より $x = y$。
  * $(x, y) \in T$ かつ $(y, x) \in W$ のとき：$(y, a) \in T$ かつ $(b, x) \in T$ である。すると $(b, x) \in T,\; (x, y) \in T,\; (y, a) \in T$ に対して $T$ の推移律を2回適用すれば $(b, a) \in T$ を得るが、これは @eq-06-02-szpilrajn-incomparable に矛盾する（したがってこの場合は起こらない）。
  * $(x, y) \in W$ かつ $(y, x) \in T$ のとき：$x$ と $y$ を入れ替えた直前の場合とまったく同様に $(b, a) \in T$ を得て矛盾する。
  * $(x, y) \in W$ かつ $(y, x) \in W$ のとき：$(b, y) \in T$ かつ $(y, a) \in T$ より $T$ の推移律から $(b, a) \in T$ を得て再び矛盾する。
  よっていずれにせよ $x = y$ であり、$T'$ は反対称的である。
* **推移律:** 任意の $x, y, z \in X$ に対し $(x, y) \in T'$ かつ $(y, z) \in T'$ と仮定する。$T' = T \cup W$ より4つの場合に分ける。
  * $(x, y) \in T$ かつ $(y, z) \in T$ のとき：$T$ の推移律より $(x, z) \in T \subseteq T'$。
  * $(x, y) \in T$ かつ $(y, z) \in W$ のとき：$(y, a) \in T$ かつ $(b, z) \in T$ である。$(x, y) \in T$ と $(y, a) \in T$ から $T$ の推移律より $(x, a) \in T$ を得るから、$(b, z) \in T$ と合わせて $(x, z) \in W \subseteq T'$。
  * $(x, y) \in W$ かつ $(y, z) \in T$ のとき：$(x, a) \in T$ かつ $(b, y) \in T$ である。$(b, y) \in T$ と $(y, z) \in T$ から $T$ の推移律より $(b, z) \in T$ を得るから、$(x, a) \in T$ と合わせて $(x, z) \in W \subseteq T'$。
  * $(x, y) \in W$ かつ $(y, z) \in W$ のとき：$(x, a) \in T$ かつ $(b, z) \in T$ より直ちに $(x, z) \in W \subseteq T'$（なお、$(b, y) \in T \land (y, a) \in T$ より $(b, a) \in T$ となってそもそもこの場合は起こらない）。
  よっていずれの場合も $(x, z) \in T'$ であり、$T'$ は推移的である。

以上より $T' \in \mathcal{P}_R$ かつ $T \subsetneq T'$ となり、$T$ の $\mathcal{P}_R$ における極大性に矛盾する。したがって背理法により $T$ は $R \subseteq T$ を満たす $X$ 上の全順序である。
:::

---

### 具体例・反例

ツォルンの補題を集合族の具体的な問題に適用する例、仮定（帰納性）をうっかり外したときに破綻する典型反例、そして結論を拡大解釈してはならない注意点を、3つの代表的な例と反例で確かめよう。

::: {#exm-06-02-zorn-applications-and-counterexamples}
## ツォルンの補題の具体例・非帰納的反例・注意点

1. **集合族への応用：対ごとに互いに素な極大部分族の存在**
   任意の集合族 $\mathcal{G}$（たとえば実数直線上の開区間の族や、任意の集合のべき集合の部分族）を考える。$\mathcal{G}$ の部分族 $\mathcal{D} \subseteq \mathcal{G}$ が**対ごとに互いに素**（相異なる任意の $A, B \in \mathcal{D}$ に対し $A \cap B = \emptyset$：@def-02-04-pairwise-disjoint）であるような部分族全体の集合
   $$\mathcal{F} = \bigl\{\mathcal{D} \in \mathcal{P}(\mathcal{G}) \;\big|\; \mathcal{D} \text{ は対ごとに互いに素}\bigr\}$$
   に包含関係 $\subseteq$ を入れる。ツォルンの補題（$\mathrm{ZL}$）を仮定するとき、次の主張が実践 4 ステップで直ちに示される。

   > 任意の集合族 $\mathcal{G}$ に対し、対ごとに互いに素な部分族 $\mathcal{M} \subseteq \mathcal{G}$ であって、包含関係に関して極大なものが少なくとも1つ存在する（さらに、対ごとに互いに素な任意の部分族 $\mathcal{D}_0 \subseteq \mathcal{G}$ はそのような極大部分族 $\mathcal{M} \supseteq \mathcal{D}_0$ へ拡張できる）。とくに、任意の $G \in \mathcal{G} \setminus \mathcal{M}$ に対して、$G \cap M \neq \emptyset$ を満たす $M \in \mathcal{M}$ が存在する。

   * **ステップ 1（半順序集合）:** 上の $(\mathcal{F}, \subseteq)$ を考える。
   * **ステップ 2（帰納性の検証）:** 空な集合族 $\emptyset$ は空虚な真により対ごとに互いに素（@def-02-04-pairwise-disjoint）であるから $\emptyset \in \mathcal{F}$、すなわち $\mathcal{F} \neq \emptyset$ である。次に $\mathcal{K} \subseteq \mathcal{F}$ を任意の空でない鎖とし、和集合 $\mathcal{U} = \bigcup \mathcal{K} \subseteq \mathcal{G}$ をとる。相異なる任意の2元 $A, B \in \mathcal{U}$ に対し、和集合の定義よりある $\mathcal{D}_1, \mathcal{D}_2 \in \mathcal{K}$ が存在して $A \in \mathcal{D}_1$ かつ $B \in \mathcal{D}_2$ である。$\mathcal{K}$ は鎖であるから $\mathcal{D}_1 \subseteq \mathcal{D}_2$ または $\mathcal{D}_2 \subseteq \mathcal{D}_1$ であり、大きい方を $\mathcal{D}^* \in \{\mathcal{D}_1, \mathcal{D}_2\} \subseteq \mathcal{K} \subseteq \mathcal{F}$ とおけば $A, B \in \mathcal{D}^*$ となる。$\mathcal{D}^*$ は対ごとに互いに素かつ $A \neq B$ であるから $A \cap B = \emptyset$ を得る。よって $\mathcal{U} \in \mathcal{F}$ であり、$(\mathcal{F}, \subseteq)$ は帰納的順序集合である。
   * **ステップ 3（$\mathrm{ZL}$ の適用）:** ツォルンの補題（あるいは $\mathcal{D}_0 \in \mathcal{F}$ を含めるときは @cor-06-02-zorn-above-element）により、極大元 $\mathcal{M} \in \mathcal{F}$ が存在する。
   * **ステップ 4（極大性の帰結）:** 任意の $G \in \mathcal{G} \setminus \mathcal{M}$ をとる。もしすべての $M \in \mathcal{M}$ に対して $G \cap M = \emptyset$ であると仮定すると、$\mathcal{M}' = \mathcal{M} \cup \{G\} \subseteq \mathcal{G}$ は再び対ごとに互いに素（$\mathcal{M}' \in \mathcal{F}$）かつ $\mathcal{M} \subsetneq \mathcal{M}'$ となり、$\mathcal{M}$ の極大性に矛盾する。よって背理法により、ある $M \in \mathcal{M}$ が存在して $G \cap M \neq \emptyset$ が成り立つ（なお、もし $\emptyset \in \mathcal{G}$ であれば $\emptyset$ はすべての集合と交わりが空であるため、対偶より $\emptyset \notin \mathcal{G} \setminus \mathcal{M}$ すなわち $\emptyset \in \mathcal{M}$ となる）。

2. **帰納性が破れる典型反例（極大元が存在しない例）:**
   * **反例 (i) $(\mathbb{N}, \le)$ や $((0, 1), \le)$:** 全順序集合自身が一本の鎖をなし、集合内に上界をもたないため帰納的ではなく、極大元も存在しない。
   * **反例 (ii) 有限部分集合族 $(\mathcal{P}_{\mathrm{fin}}(\mathbb{N}), \subseteq)$ および一般の無限集合 $X$ の $(\mathcal{P}_{\mathrm{fin}}(X), \subseteq)$（最もよくある落とし穴）:** まず $X = \mathbb{N}$ とし、有限部分集合全体 $\mathcal{P}_{\mathrm{fin}}(\mathbb{N})$ に包含関係 $\subseteq$ を入れる。昇鎖 $\mathcal{K} = \{I_n \mid n \in \mathbb{N}\}$（$I_n = \{1, \dots, n\} \in \mathcal{P}_{\mathrm{fin}}(\mathbb{N})$）を考えると、その和集合は $\bigcup \mathcal{K} = \mathbb{N}$ であり、**$\mathbb{N}$ は無限集合であるため $\mathcal{P}_{\mathrm{fin}}(\mathbb{N})$ に属さない**（@fig-06-02-inductive-and-zorn の (b)）。実際、もしある $F \in \mathcal{P}_{\mathrm{fin}}(\mathbb{N})$ が $\mathcal{K}$ の上界なら $\mathbb{N} = \bigcup \mathcal{K} \subseteq F$ となり、@thm-05-01-finite-set-properties の (2) より $\mathbb{N}$ が有限集合となって矛盾する。したがって $(\mathcal{P}_{\mathrm{fin}}(\mathbb{N}), \subseteq)$ は帰納的ではない（同じ議論は可算無限部分集合を含む任意の集合 $X$ で選択公理なしに成り立つ）。また一般の無限集合 $X$ についても、任意の $F \in \mathcal{P}_{\mathrm{fin}}(X)$ に対し $F \neq X$ ゆえ $x \in X \setminus F$ をとれば $F \subsetneq F \cup \{x\} \in \mathcal{P}_{\mathrm{fin}}(X)$ となるため選択公理なしで**極大元が存在しない**ことが示され、さらに可算選択公理 $\mathrm{AC}_\omega$ のもとでは $X$ が可算無限部分集合 $C \subseteq X$ を含む（6.1 節 @thm-06-01-infinite-iff-dedekind-infinite）ため上と同様の昇鎖で非帰納性を直接実証できる（あるいは $\mathrm{ZL}$ の対偶からも直ちに非帰納性が従う）。ツォルンの補題の適用において、包含順序で鎖の和集合 $\bigcup \mathcal{K}$ を上界の候補にとる場合には、$\bigcup \mathcal{K}$ が外側のべき集合 $\mathcal{P}(X)$ ではなく**考えている対象族 $\mathcal{F}$ 自身に属する**こと（あるいは一般に $\bigcup \mathcal{K} \subseteq B$ なる上界 $B \in \mathcal{F}$ が族内に存在すること）を厳密に検証しなければならない理由がここにある。なお、包含順序において鎖の和集合が $\mathcal{F}$ に属することは帰納性の十分条件であって必要条件ではない（たとえば $\mathcal{F} = \{I_n \mid n \in \mathbb{N}\} \cup \{\mathbb{N}_0\}$ は最大元 $\mathbb{N}_0$ をもつため帰納的だが、鎖 $\{I_n \mid n \in \mathbb{N}\}$ の和集合 $\mathbb{N}$ は $\mathcal{F}$ に属さない）。
   * **反例 (iii) 空集合 $(\emptyset, \emptyset)$:** 空でない鎖が存在しないため「空でない鎖はすべて上界をもつ」は空虚な真として成り立つが、空な鎖 $\emptyset$ が上界をもたないため @def-06-02-inductive-poset の意味で帰納的ではなく、極大元も存在しない。

3. **ツォルンの補題が保証しない性質（極大元の非一意性・最大元の非存在）:**
   ツォルンの補題が保証するのは、あくまで**「極大元が少なくとも1つ存在する」**ことだけである。
   * たとえば $X = \{1, 2, 3\}$ に対し $\mathcal{F} = \mathcal{P}(X) \setminus \{X\}$ は有限ゆえ帰納的順序集合であるが、極大元は $\{1, 2\}, \{1, 3\}, \{2, 3\}$ の3つ存在し、最大元は存在しない。
   * @thm-06-02-szpilrajn-extension（シュピルラインの定理）でも、比較不能な2元 $a, b$ をもつ半順序に対しては、$a < b$ とする全順序拡張と $b < a$ とする全順序拡張の少なくとも2通り以上が存在し（演習問題 5）、極大元は一意ではない。
   * 上の (1) の例でも、$\mathcal{G} = \{\{1, 2\}, \{2, 3\}, \{3, 4\}\}$ における対ごとに互いに素な極大部分族は $\mathcal{M}_1 = \{\{1, 2\}, \{3, 4\}\}$（$2$ 元）と $\mathcal{M}_2 = \{\{2, 3\}\}$（$1$ 元）の2つ存在し、極大元は一意でないだけでなく元の個数さえ一致しない。
:::

::: {.callout-note}
## 展望：現代数学におけるツォルンの補題のその他の代表的応用と次節への予告
本節で証明したハウスドルフの極大原理やシュピルラインの定理のほかにも、ツォルンの補題は大学数学の諸分野で次のような基本定理の土台となっている（いずれも本書では非スコープの専門構造を要するため名称の紹介にとどめる）。

* **代数学（クルルの定理）:** 単位元 $1 \neq 0$ をもつ任意の可換環は少なくとも1つの極大イデアルをもつ（真のイデアル全体の族に包含関係を入れる；$1 \notin I$ という条件が鎖の和集合で保たれることが鍵）。
* **関数解析学（ハーン＝バナッハの定理）:** ノルム空間の部分空間上の有界線形汎関数は、ノルムを保ったまま空間全体へ拡張できる（部分拡張の族にグラフの包含を入れる）。
* **位相空間論（チコノフの定理・極大フィルターの存在）:** 任意のコンパクト空間族の直積空間はコンパクトである（なおチコノフの定理も $\mathrm{AC}$ と同値であることが知られている）。

そして次節（6.3 節）では、いよいよ選択公理の3本目の柱である**整列可能定理**（「任意の集合は整列順序をもち得る」）を**ツォルンの補題から証明**し、さらに整列可能定理から選択公理を導くことで、**選択公理 $\Leftrightarrow$ ツォルンの補題 $\Leftrightarrow$ 整列可能定理**の三者同値性を完結させ、第5章から保留していた**濃度の比較可能性**（任意の2集合 $A, B$ に対し $\lvert A \rvert \le \lvert B \rvert$ または $\lvert B \rvert \le \lvert A \rvert$）を証明する。
:::

---

### 演習問題

1. （帰納的順序集合の判定と極大元の有無）次の (1)〜(4) の各半順序集合については、帰納的順序集合であるか否かを判定して証明し（非帰納的な場合は上界をもたない具体的な鎖を明示せよ）、あわせて極大元の有無も答えよ。さらに (5) については括弧内の指示に従え。
   1. 実数の半開区間 $X_1 = (0, 1]$ に通常の大小関係 $\le$ を入れた半順序集合 $((0, 1], \le)$
   2. 実数の開区間 $X_2 = (0, 1)$ に通常の大小関係 $\le$ を入れた半順序集合 $((0, 1), \le)$
   3. 自然数集合 $\mathbb{N}$ の**補集合が無限集合**である部分集合全体 $\mathcal{F}_3 = \{A \in \mathcal{P}(\mathbb{N}) \mid \mathbb{N} \setminus A \text{ は無限集合}\}$ に包含関係 $\subseteq$ を入れた半順序集合 $(\mathcal{F}_3, \subseteq)$
   4. 固定した元 $1 \in \mathbb{N}$ を含まない部分集合全体 $\mathcal{F}_4 = \{A \in \mathcal{P}(\mathbb{N}) \mid 1 \notin A\}$ に包含関係 $\subseteq$ を入れた半順序集合 $(\mathcal{F}_4, \subseteq)$
   5. 実数集合 $\mathbb{R}$ の可算部分集合全体 $\mathcal{F}_5 = \{A \in \mathcal{P}(\mathbb{R}) \mid A \text{ は可算集合}\}$ に包含関係 $\subseteq$ を入れた半順序集合 $(\mathcal{F}_5, \subseteq)$（まず極大元が存在しないことを直接示し、ツォルンの補題 $\mathrm{ZL}$ の対偶から $(\mathcal{F}_5, \subseteq)$ が帰納的順序集合でないことを結論せよ）

2. （双対ツォルンの補題と「有限鎖の上界」の反例）
   1. **双対ツォルンの補題:** 4.4 節の双対原理（@prp-04-04-induced-dual-product-orders の (2) および @thm-04-04-max-and-maximal-properties の (1)）を用いて、ツォルンの補題（$\mathrm{ZL}$）から次の主張を導け。
      > 半順序集合 $(X, \le)$ の任意の鎖 $C \subseteq X$（空な鎖を含む）が $X$ 内に**下界**（@def-04-04-bounds-and-sup-inf の (2)）をもつならば、$(X, \le)$ は少なくとも1つの**極小元**をもつ。さらに任意の $x_0 \in X$ に対し $m \le x_0$ なる極小元 $m \in X$ が存在する。
   2. ツォルンの補題の仮定「任意の鎖が上界をもつ」を、「$X \neq \emptyset$ かつ任意の**有限な鎖**が上界をもつ」に弱めた命題は成り立つか。成り立つなら証明し、成り立たないなら具体的な反例を挙げよ。

3. （タイヒミュラー＝テューキーの補題：有限特性をもつ集合族）集合 $X$ のべき集合の部分集合（集合族）$\mathcal{F} \subseteq \mathcal{P}(X)$ が次の条件を満たすとき、$\mathcal{F}$ は**有限特性**（finite character）をもつという。
   $$\forall A \in \mathcal{P}(X),\; \Bigl(A \in \mathcal{F} \;\Longleftrightarrow\; \bigl(\forall F \in \mathcal{P}_{\mathrm{fin}}(X),\; F \subseteq A \Rightarrow F \in \mathcal{F}\bigr)\Bigr)$$
   すなわち、部分集合 $A \subseteq X$ が $\mathcal{F}$ に属することと、$A$ のすべての有限部分集合 $F \subseteq A$ が $\mathcal{F}$ に属することが同値であるとする。このとき、ツォルンの補題（$\mathrm{ZL}$）を仮定して以下を証明せよ。
   1. $\mathcal{F} \subseteq \mathcal{P}(X)$ が有限特性をもち、かつ $\mathcal{F} \neq \emptyset$ であるならば、$(\mathcal{F}, \subseteq)$ は帰納的順序集合であり、したがって包含関係に関して極大な元 $M \in \mathcal{F}$ が存在する（**タイヒミュラー＝テューキーの補題**、Teichmüller–Tukey Lemma）。
   2. 任意の半順序集合 $(X, \le)$ の鎖全体の集合 $\mathcal{C}(X) \subseteq \mathcal{P}(X)$（@prp-06-02-inductive-characterization-and-chains の (2)）、および任意の集合族 $\mathcal{G}$ に対する「対ごとに互いに素な部分族全体 $\mathcal{F} \subseteq \mathcal{P}(\mathcal{G})$」（@exm-06-02-zorn-applications-and-counterexamples の (1)）はいずれも有限特性をもつことを確認し、(1) から直ちに極大な鎖および極大な対ごとに互いに素な部分族の存在が従うことを確かめよ。

4. （ツォルンの補題から選択公理への直接導出：$\mathrm{ZL} \Rightarrow \mathrm{AC}$）6.3 節では整列可能定理を経由して三者の同値性を証明するが、ツォルンの補題（$\mathrm{ZL}$）から選択公理の同値表現 **(AC3) 全射の右逆写像の存在**（@thm-06-01-ac-equivalences）を直接導くこともできる。任意の全射 $f: X \to Y$ に対して、直積 $Y \times X$ の部分集合の族
   $$\mathcal{S} = \Bigl\{R \in \mathcal{P}(Y \times X) \;\Big|\; \bigl(\forall (y, x) \in R,\; f(x) = y\bigr) \;\land\; \bigl(\forall y \in Y,\; \forall x_1, x_2 \in X,\; ((y, x_1) \in R \land (y, x_2) \in R \Rightarrow x_1 = x_2)\bigr)\Bigr\}$$
   （直感的には、$Y$ の部分集合上で定義された「部分右逆写像」のグラフ全体）に包含関係 $\subseteq$ を入れる。
   1. $(\mathcal{S}, \subseteq)$ が帰納的順序集合であることを証明せよ。
   2. $\mathrm{ZL}$ によって得られる極大元 $M \in \mathcal{S}$ が全域性 $\forall y \in Y,\; \exists x \in X,\; (y, x) \in M$ を満たすことを背理法で示し、$h = (Y, X, M): Y \to X$ が $f$ の右逆写像であることを証明せよ（これにより選択公理 $\mathrm{AC}$ が導かれる）。

5. （シュピルラインの定理の精密化と半順序の全順序による特徴づけ）ツォルンの補題（$\mathrm{ZL}$）を仮定し、任意の集合 $X$ 上の任意の半順序 $R \in \operatorname{PO}(X)$ を考える。$X$ 上の全順序全体の集合を $\operatorname{TO}(X) \subseteq \operatorname{PO}(X)$ と書く。
   1. 任意の比較不能な2元 $a, b \in X$（$(a, b) \notin R$ かつ $(b, a) \notin R$）に対して、$R \subseteq T_1$ かつ $(a, b) \in T_1$ を満たす全順序 $T_1 \in \operatorname{TO}(X)$、および $R \subseteq T_2$ かつ $(b, a) \in T_2$ を満たす全順序 $T_2 \in \operatorname{TO}(X)$ がともに存在することを証明せよ。（ヒント：@thm-06-02-szpilrajn-extension の証明で用いた関係 $R' = R \cup \{(x, y) \in X \times X \mid (x, a) \in R \land (b, y) \in R\}$ にシュピルラインの定理を適用せよ。）
   2. (1) を用いて、任意の半順序 $R \in \operatorname{PO}(X)$ は「$R$ を含むすべての全順序の共通部分」に一致すること、すなわち
      $$R = \bigcap \bigl\{T \in \operatorname{TO}(X) \;\big|\; R \subseteq T\bigr\}$$
      を証明せよ。

6. （ブルバキ＝ヴィットの不動点定理とクナスター＝タルスキの不動点定理の仮定の独立性）以下のそれぞれを満たす具体的な半順序集合 $(P, \le)$ と写像 $F: P \to P$ を構成し、検証せよ。
   1. 空でない鎖がすべて上限をもつ半順序集合 $(P, \le)$ 上の**膨張写像** $F: P \to P$ であって、**順序保存写像ではない**もの（すなわちブルバキ＝ヴィットの定理は適用できるが、クナスター＝タルスキの定理の仮定は満たさない例）。
   2. べき集合 $(\mathcal{P}(A), \subseteq)$ 上の**順序保存写像** $F: \mathcal{P}(A) \to \mathcal{P}(A)$ であって、**膨張写像ではない**もの（すなわちクナスター＝タルスキの定理は適用できるが、ブルバキ＝ヴィットの定理の仮定は満たさない例）。
   3. 空でない半順序集合 $(P, \le)$ とその上の膨張写像 $F: P \to P$ であって、**不動点を1つももたない**もの（鎖の上限の存在仮定を外すとブルバキ＝ヴィットの定理が破れる反例）。

::: {.callout-tip collapse="true"}
## ヒント・解答方針

**問1**

* **(1) $((0, 1], \le)$:** **帰納的順序集合であり、極大元（最大元）$1$ をもつ。** 実際、任意の鎖 $C \subseteq (0, 1]$（空集合を含む）に対し、$1 \in (0, 1]$ がすべての $c \in C$ について $c \le 1$ を満たす上界となる。
* **(2) $((0, 1), \le)$:** **帰納的ではなく、極大元をもたない。** 鎖 $C = (0, 1)$ 自身をとると、任意の $u \in (0, 1)$ に対し $u < \frac{u + 1}{2} \in (0, 1) = C$ であるから、$u$ は $C$ の上界でない（なお、可算鎖 $C' = \{1 - \frac{1}{n+1} \mid n \in \mathbb{N}\}$ をとる場合は、任意の $u \in (0, 1)$ に対し $1 - u > 0$ よりアルキメデス性から $\frac{1}{n+1} < 1 - u$ なる $n \in \mathbb{N}$ をとれば $u < 1 - \frac{1}{n+1} \in C'$ となるため、やはり $(0, 1)$ 内に上界をもたない）。また、任意の $u \in (0, 1)$ に対し $u < \frac{u + 1}{2} \in (0, 1)$ であるから、極大元も存在しない。
* **(3) $(\mathcal{F}_3, \subseteq)$:** **帰納的ではなく、極大元をもたない。** 各 $n \in \mathbb{N}$ に対し $A_n = \{1, 2, \dots, n\} \in \mathcal{F}_3$（補集合 $\{n+1, n+2, \dots\}$ は無限集合）とおく。すると $\mathcal{K} = \{A_n \mid n \in \mathbb{N}\}$ は $(\mathcal{F}_3, \subseteq)$ の鎖であるが、任意の上界 $B \in \mathcal{F}_3$ は $\mathbb{N} = \bigcup_{n \in \mathbb{N}} A_n \subseteq B$ すなわち $B = \mathbb{N}$ を満たさねばならず、$\mathbb{N} \setminus \mathbb{N} = \emptyset$（有限集合）ゆえ $\mathbb{N} \notin \mathcal{F}_3$ となり矛盾する。また任意の $A \in \mathcal{F}_3$ に対し $\mathbb{N} \setminus A$ は無限集合ゆえ元 $k \in \mathbb{N} \setminus A$ を1つとれば $A \subsetneq A \cup \{k\}$ かつ $\mathbb{N} \setminus (A \cup \{k\}) = (\mathbb{N} \setminus A) \setminus \{k\}$ も依然として無限集合（@thm-05-01-finite-set-properties）ゆえ $A \cup \{k\} \in \mathcal{F}_3$ となり、極大元は存在しない。
* **(4) $(\mathcal{F}_4, \subseteq)$:** **帰納的順序集合であり、唯一の極大元（最大元）$\mathbb{N} \setminus \{1\}$ をもつ。** 実際、$\emptyset \in \mathcal{F}_4$ ゆえ $\mathcal{F}_4 \neq \emptyset$ であり、任意の空でない鎖 $\mathcal{K} \subseteq \mathcal{F}_4$ に対して、すべての $A \in \mathcal{K}$ で $1 \notin A$ であるから $1 \notin \bigcup \mathcal{K}$、よって $\bigcup \mathcal{K} \in \mathcal{F}_4$ が上界となる（さらに $\mathbb{N} \setminus \{1\} \in \mathcal{F}_4$ 自身がすべての元の上界・最大元である）。
* **(5) $(\mathcal{F}_5, \subseteq)$:** **極大元をもたず、したがって（ツォルンの補題 $\mathrm{ZL}$ のもとで）帰納的順序集合ではない。** 実際、任意の $A \in \mathcal{F}_5$（すなわち $\mathbb{R}$ の可算部分集合）に対し、$\mathbb{R}$ は非可算集合（@thm-05-02-reals-uncountable）であるから $A \neq \mathbb{R}$、よってある元 $r \in \mathbb{R} \setminus A$ が存在する。このとき $A \cup \{r\}$ も可算集合（@thm-05-01-finite-ops-and-Q の (2)）ゆえ $A \cup \{r\} \in \mathcal{F}_5$ かつ $A \subsetneq A \cup \{r\}$ である。よって $(\mathcal{F}_5, \subseteq)$ に極大元は存在しない。ゆえにツォルンの補題（@def-06-02-zorns-lemma）の対偶より $(\mathcal{F}_5, \subseteq)$ は帰納的順序集合ではない（なお、6.3 節の整列可能定理を用いると、可算部分集合のみからなり和集合が非可算となる非可算鎖を具体的に構成できる。一方、可算鎖の和集合は $\mathrm{AC}_\omega$ のもとで可算にとどまるため、これは「可算鎖の上界」だけでは極大元が保証されない好例でもある）。

**問2**

* **(1)** 半順序集合 $(X, \le)$ の任意の鎖 $C \subseteq X$ が下界をもつとする。逆順序集合 $(X, \ge)$（@prp-04-04-induced-dual-product-orders の (2)）では、鎖の定義 @eq-04-04-chain は対称であるため $(X, \ge)$ の鎖は $(X, \le)$ の鎖と完全に一致する。また 4.4 節 @prp-04-04-sup-inf-properties の (1) より $(X, \le)$ における $C$ の下界は $(X, \ge)$ における $C$ の上界に一致するから、$(X, \ge)$ は帰納的順序集合である。よってツォルンの補題（および @cor-06-02-zorn-above-element）を $(X, \ge)$ に適用すると、極大元 $m$（指定元 $x_0$ に対しては $x_0 \ge m$ なる極大元 $m$）が存在する。@thm-04-04-max-and-maximal-properties の (1) の双対原理より、この $m$ は $(X, \le)$ の極小元（かつ $m \le x_0$）である。
* **(2)** **成り立たない。** たとえば $(\mathbb{N}, \le)$ は $\mathbb{N} \neq \emptyset$ であり、任意の空でない有限な鎖 $C = \{n_1, \dots, n_k\} \subseteq \mathbb{N}$ は最大元 $\max C \in \mathbb{N}$（@thm-04-04-max-and-maximal-properties の (5)）を上界にもつ（空な鎖も $1 \in \mathbb{N}$ を上界にもつ）。しかし $(\mathbb{N}, \le)$ に極大元は存在しない。（同様に $(\mathcal{P}_{\mathrm{fin}}(\mathbb{N}), \subseteq)$ も、任意の空でない有限鎖 $\{F_1, \dots, F_k\}$ は最大元 $\max \{F_1, \dots, F_k\} = \bigcup_{i=1}^k F_i \in \mathcal{P}_{\mathrm{fin}}(\mathbb{N})$ を上界にもち、空な鎖 $\emptyset$ も $\emptyset \in \mathcal{P}_{\mathrm{fin}}(\mathbb{N})$ を上界にもつが、極大元をもたない。）

**問3**

* **(1)** 仮定より $\mathcal{F} \neq \emptyset$ である。任意の空でない鎖 $\mathcal{K} \subseteq \mathcal{F}$ をとり、$U = \bigcup \mathcal{K} \subseteq X$ が $\mathcal{F}$ に属することを有限特性によって示す。任意の有限部分集合 $F \subseteq U$ をとる。
  * $F = \emptyset$ のとき：$\mathcal{K} \neq \emptyset$ よりある $A_0 \in \mathcal{K} \subseteq \mathcal{F}$ が存在し、$\emptyset \subseteq A_0$ であるから、$A_0 \in \mathcal{F}$ の有限特性（$\Rightarrow$ 方向）により $\emptyset \in \mathcal{F}$ を得る。
  * $F \neq \emptyset$ のとき：$F = \{x_1, \dots, x_n\}$（$n \in \mathbb{N}$）と表せる。各 $x_i \in U = \bigcup \mathcal{K}$ に対し $x_i \in A_i$ なる $A_i \in \mathcal{K}$ が存在する。$\{A_1, \dots, A_n\} \subseteq \mathcal{K}$ は空でない有限の鎖であるから @thm-04-04-max-and-maximal-properties の (5) より最大元 $A^* = \max \{A_1, \dots, A_n\} \in \mathcal{K} \subseteq \mathcal{F}$ が存在する。するとすべての $i$ で $x_i \in A_i \subseteq A^*$ ゆえ $F \subseteq A^*$ であり、$A^* \in \mathcal{F}$ の有限特性（$\Rightarrow$ 方向）より $F \in \mathcal{F}$ を得る。
  よって $U$ のすべての有限部分集合 $F \subseteq U$ が $F \in \mathcal{F}$ を満たすから、有限特性（$\Leftarrow$ 方向）より $U \in \mathcal{F}$ である。したがって $(\mathcal{F}, \subseteq)$ は帰納的順序集合であり、$\mathrm{ZL}$ より極大元 $M \in \mathcal{F}$ が存在する。
* **(2)**
  * **$\mathcal{C}(X)$ の有限特性:** 任意の $C \subseteq X$ に対し、($\Rightarrow$) $C \in \mathcal{C}(X)$ ならばその任意の有限部分集合 $F \subseteq C$ も2元がすべて比較可能ゆえ $F \in \mathcal{C}(X)$ である。($\Leftarrow$) $C$ のすべての有限部分集合 $F \subseteq C$ が $F \in \mathcal{C}(X)$ を満たすとする。任意の $x, y \in C$ に対し、2元以下の部分集合 $F = \{x, y\} \subseteq C$ は有限であるから $F \in \mathcal{C}(X)$ であり、したがって $x \le y \lor y \le x$ が成り立つ。よって $C \in \mathcal{C}(X)$ である。さらに $\emptyset \in \mathcal{C}(X)$ ゆえ $\mathcal{C}(X) \neq \emptyset$ であり、(1) より極大な鎖の存在が直ちに従う。
  * **$\mathcal{F}$ の有限特性:** 任意の $\mathcal{D} \subseteq \mathcal{G}$ に対し、($\Rightarrow$) $\mathcal{D} \in \mathcal{F}$ ならば任意の有限部分族 $\mathcal{E} \subseteq \mathcal{D}$ も対ごとに互いに素ゆえ $\mathcal{E} \in \mathcal{F}$ である。($\Leftarrow$) $\mathcal{D}$ のすべての有限部分族 $\mathcal{E} \subseteq \mathcal{D}$ が $\mathcal{E} \in \mathcal{F}$ を満たすとする。任意の相異なる $A, B \in \mathcal{D}$ に対し、2元部分族 $\mathcal{E} = \{A, B\} \subseteq \mathcal{D}$ は有限であるから $\mathcal{E} \in \mathcal{F}$ であり、よって $A \cap B = \emptyset$ を得る。したがって $\mathcal{D} \in \mathcal{F}$ である。さらに $\emptyset \in \mathcal{F}$ ゆえ $\mathcal{F} \neq \emptyset$ であり、(1) より極大な対ごとに互いに素な部分族の存在が直ちに従う。

**問4**

* **(1)** 空集合 $\emptyset \subseteq Y \times X$ は2条件をともに空虚な真として満たすから $\emptyset \in \mathcal{S}$、すなわち $\mathcal{S} \neq \emptyset$ である。次に $\mathcal{K} \subseteq \mathcal{S}$ を任意の空でない鎖とし、$U = \bigcup \mathcal{K} \subseteq Y \times X$ とおく。
  * 任意の $(y, x) \in U$ に対し、ある $R \in \mathcal{K} \subseteq \mathcal{S}$ が存在して $(y, x) \in R$ であるから $f(x) = y$ が成り立つ。
  * 任意の $y \in Y$ と $x_1, x_2 \in X$ に対し $(y, x_1) \in U$ かつ $(y, x_2) \in U$ と仮定すると、ある $R_1, R_2 \in \mathcal{K}$ が存在して $(y, x_1) \in R_1$ かつ $(y, x_2) \in R_2$ である。$\mathcal{K}$ は鎖であるから $R_1 \subseteq R_2$ または $R_2 \subseteq R_1$ であり、大きい方を $R^* \in \mathcal{K} \subseteq \mathcal{S}$ とおけば $(y, x_1), (y, x_2) \in R^*$ となる。$R^* \in \mathcal{S}$ の一価性条件より $x_1 = x_2$ を得る。
  よって $U \in \mathcal{S}$ であり、$(\mathcal{S}, \subseteq)$ は帰納的順序集合である。
* **(2)** $\mathrm{ZL}$ より極大元 $M \in \mathcal{S}$ が存在する。全域性を背理法で示す：ある $y_0 \in Y$ が存在して「すべての $x \in X$ に対し $(y_0, x) \notin M$」と仮定する。$f: X \to Y$ は全射であるから、ある $x_0 \in X$ が存在して $f(x_0) = y_0$ を満たす。そこで $M' = M \cup \{(y_0, x_0)\} \subseteq Y \times X$ とおくと、$(y_0, x_0) \notin M$ より $M \subsetneq M'$ である。さらに $M' \in \mathcal{S}$ であることを確認する：
  * 任意の $(y, x) \in M'$ は、$(y, x) \in M$ なら $f(x) = y$、$(y, x) = (y_0, x_0)$ なら $f(x_0) = y_0$ を満たす。
  * $(y, x_1), (y, x_2) \in M'$ とする。$y \neq y_0$ なら両方 $M$ に属するから $M \in \mathcal{S}$ より $x_1 = x_2$。$y = y_0$ なら仮定より $M$ に第1成分が $y_0$ の対は含まれないから $(y_0, x_1) = (y_0, x_0) = (y_0, x_2)$、よって $x_1 = x_0 = x_2$。
  したがって $M' \in \mathcal{S}$ かつ $M \subsetneq M'$ となり、$M$ の極大性に矛盾する。ゆえに背理法により $\forall y \in Y,\; \exists x \in X,\; (y, x) \in M$ が成り立つ。$M \in \mathcal{S}$ の一価性と合わせて $\forall y \in Y,\; \exists! x \in X,\; (y, x) \in M$ であるから、三つ組 $h = (Y, X, M)$ は写像 $h: Y \to X$（@def-03-01-map）であり、任意の $y \in Y$ に対し $(y, h(y)) \in M$ ゆえ $f(h(y)) = y$、すなわち $f \circ h = \mathrm{id}_Y$ を満たす右逆写像である。よって (AC3) が成り立ち、@thm-06-01-ac-equivalences より $\mathrm{AC}$ を得る。

**問5**

* **(1)** $(a, b) \notin R$ かつ $(b, a) \notin R$ とする。@thm-06-02-szpilrajn-extension のステップ 4 とまったく同じ構成により、
  $$R' = R \cup \bigl\{(x, y) \in X \times X \;\big|\; (x, a) \in R \land (b, y) \in R\bigr\}$$
  は $R \subseteq R'$ かつ $(a, b) \in R'$ を満たす $X$ 上の半順序（$R' \in \operatorname{PO}(X)$）である。この半順序 $R'$ にシュピルラインの定理（@thm-06-02-szpilrajn-extension）を適用すると、$R' \subseteq T_1$ を満たす全順序 $T_1 \in \operatorname{TO}(X)$ が存在する。このとき $R \subseteq R' \subseteq T_1$ かつ $(a, b) \in R' \subseteq T_1$ である。$a$ と $b$ の役割を入れ替えて同じ議論を行えば、$R \subseteq T_2$ かつ $(b, a) \in T_2$ を満たす全順序 $T_2 \in \operatorname{TO}(X)$ も得られる。
* **(2)** $\mathcal{T}_R = \{T \in \operatorname{TO}(X) \mid R \subseteq T\}$ とおく。シュピルラインの定理より $\mathcal{T}_R \neq \emptyset$ であり、共通部分 $I = \bigcap \mathcal{T}_R$ が定義される。
  * **($R \subseteq I$):** すべての $T \in \mathcal{T}_R$ で $R \subseteq T$ であるから、共通部分の最大性（@prp-02-04-basic-properties の (3)）より $R \subseteq \bigcap \mathcal{T}_R = I$ である。
  * **($I \subseteq R$):** 対偶（@thm-01-02-contrapositive）で示すため、任意の $(a, b) \in (X \times X) \setminus R$（すなわち $(a, b) \notin R$）をとる。場合分けする。
    * $(b, a) \in R$ のとき：任意の $T \in \mathcal{T}_R$（$\mathcal{T}_R \neq \emptyset$ より1つ存在する）について $(b, a) \in R \subseteq T$ である。また $(a, b) \notin R$ かつ $R$ は反射的ゆえ $a \neq b$ であるから、$T$ の反対称律より $(a, b) \notin T$ となり、したがって $(a, b) \notin I$ である。
    * $(b, a) \notin R$ のとき：$a$ と $b$ は $R$ に関して比較不能（とくに $a \neq b$）であるから、(1) より $R \subseteq T_2$ かつ $(b, a) \in T_2$ を満たす全順序 $T_2 \in \mathcal{T}_R$ が存在する。$T_2$ の反対称律と $a \neq b$ より $(a, b) \notin T_2$ であり、したがって $(a, b) \notin I$ である。
    いずれにせよ $(a, b) \notin I$ であるから、対偶より $I \subseteq R$ を得る。よって $R = I = \bigcap \mathcal{T}_R$ である。

**問6**

* **(1)** たとえば3元全順序集合 $P = \{1, 2, 3\}$（通常の大小関係 $\le$；有限全順序ゆえ空でない任意の鎖が最大元＝上限をもつ）上で、$F(1) = 3,\; F(2) = 2,\; F(3) = 3$ と定める。すべての $x \in P$ で $x \le F(x)$（$1 \le 3,\; 2 \le 2,\; 3 \le 3$）ゆえ $F$ は**膨張写像**である（不動点は $2, 3$）。しかし $1 \le 2$ であるのに $F(1) = 3 \not\le 2 = F(2)$ であるから、$F$ は**順序保存写像ではない**。
* **(2)** たとえば $A = \{1\}$ 上のべき集合 $\mathcal{P}(A) = \{\emptyset, \{1\}\}$（包含関係 $\subseteq$）上で、定値写像 $F(X) = \emptyset$（すべての $X \in \mathcal{P}(A)$ に対し $F(X) = \emptyset$）を定める。任意の $X \subseteq Y$ で $F(X) = \emptyset \subseteq \emptyset = F(Y)$ ゆえ $F$ は**順序保存写像**である（唯一の不動点は $\emptyset$）。しかし $\{1\} \nsubseteq \emptyset = F(\{1\})$ であるから、$F$ は**膨張写像ではない**。
* **(3)** たとえば $(P, \le) = (\mathbb{N}, \le)$（通常の大小関係）上で $F(n) = n + 1$ と定める。すべての $n \in \mathbb{N}$ で $n \le n + 1 = F(n)$ ゆえ $F$ は膨張写像であるが、すべての $n \in \mathbb{N}$ で $n \neq n + 1$ ゆえ不動点を1つももたない（実際、空でない鎖 $\mathbb{N} \subseteq \mathbb{N}$ は上限をもたない）。
:::
