## 濃度の大小とベルンシュタインの定理

### 導入

ここまでの2つの節で、私たちは[集合](@def-02-01-set-and-membership)の「要素の多さ」を[全単射](@def-03-03-injective-surjective-bijective)の存在によって捉える[対等関係](@def-05-01-equinumerosity) $A \approx B$ を軸に、[有限集合](@def-05-01-finite-and-infinite)・[可算集合](@def-05-01-countable-set)（5.1 節）と[非可算集合](@def-05-01-countable-set)・[カントールの定理](@thm-05-02-cantors-theorem)（5.2 節）の理論を築いてきた。そこでは、$\mathbb{N} \approx \mathbb{Z} \approx \mathbb{Q}$ が同じ[可算無限](@def-05-01-countable-set)の大きさに収まる一方、$\{0, 1\}^{\mathbb{N}} \approx \mathcal{P}(\mathbb{N})$ や $\mathbb{R}$ は $\mathbb{N}$ よりも本質的に大きいこと、さらに任意の[集合](@def-02-01-set-and-membership) $A$ に対して $A$ から $\mathcal{P}(A)$ への[単射](@def-03-03-injective-surjective-bijective)は存在するが[全射](@def-03-03-injective-surjective-bijective)は存在しないこと（$A \not\approx \mathcal{P}(A)$）を証明した。

しかし、5.2 節を終えた時点で、まだ2つの大きな課題が残されている。

第1に、「$A$ と $B$ の大きさが等しい（$A \approx B$）」という関係だけでなく、**「$A$ の大きさは $B$ の大きさ以下である（$\lvert A \rvert \le \lvert B \rvert$）」**および**「$A$ の大きさは $B$ の大きさより真に小さい（$\lvert A \rvert < \lvert B \rvert$）」**という大小比較の言葉を厳密に定義する必要がある。第2に、具体的な2つの[集合](@def-02-01-set-and-membership)（たとえば閉区間 $[0, 1]$ と開区間 $(0, 1)$、あるいは実数全体 $\mathbb{R}$ と[べき集合](@def-02-03-power-set) $\mathcal{P}(\mathbb{N})$）が[対等](@def-05-01-equinumerosity)であることを示す際、双方向の[全単射](@def-03-03-injective-surjective-bijective)を直接書き下すのはしばしば煩雑である。もし「$A$ から $B$ への[単射](@def-03-03-injective-surjective-bijective)と $B$ から $A$ への[単射](@def-03-03-injective-surjective-bijective)がともに存在すれば、必ず[全単射](@def-03-03-injective-surjective-bijective) $A \to B$ が存在する」という**[反対称律](@def-04-01-fundamental-properties)**が成り立つなら、2つの[単射](@def-03-03-injective-surjective-bijective)を見つけるだけで[対等性](@def-05-01-equinumerosity)が直ちに確定するはずである。

この強力な定理こそ、集合論の基本定理の1つである**シュレーダー＝ベルンシュタインの定理**である。本節では、第5章全体の方針に従い**選択公理および自然数上の再帰定理を暗黙に用いることなく**、以下の3つの柱に沿って濃度の大小比較の理論を完成させる。

1. **濃度の大小比較:** [単射](@def-03-03-injective-surjective-bijective)の存在によって $\lvert A \rvert \le \lvert B \rvert$ および $\lvert A \rvert < \lvert B \rvert$ を厳密に定義し、[有限集合](@def-05-01-finite-and-infinite)の[元の個数](@thm-05-01-finite-set-properties)・[可算集合](@def-05-01-countable-set)・[カントールの定理](@thm-05-02-cantors-theorem)との整合性、および[全射](@def-03-03-injective-surjective-bijective)との関係（選択公理との境界）を整理する。
2. **シュレーダー＝ベルンシュタインの定理:** [べき集合](@def-02-03-power-set)上の単調写像に対する**不動点定理**（クナスター＝タルスキの不動点定理のべき集合版）を補題として確立し、そこからシュレーダー＝ベルンシュタインの定理と挟み撃ちの原理・狭義不等号の[推移律](@def-04-01-fundamental-properties)・[商集合](@def-04-02-quotient-set)上の[半順序構造](@def-04-04-partial-order)を完全に厳密に導く。
3. **濃度の基本性質と連続体濃度 $\mathfrak{c}$:** 可算濃度 $\aleph_0$ と連続体濃度 $\mathfrak{c}$ を導入し、集合演算の単調性と[配置集合](@def-03-01-set-of-maps)の指数法則（カリー化など）を証明したうえで、5.2 節の予告を回収して $\mathbb{R} \approx \{0, 1\}^{\mathbb{N}} \approx \mathcal{P}(\mathbb{N}) \approx [a, b] \approx \mathbb{R}^n \approx \mathbb{N}^{\mathbb{N}} \approx \mathbb{R}^{\mathbb{N}} \approx \mathbb{R} \setminus \mathbb{Q}$ を一挙に確立し、第6章（選択公理と濃度の比較可能性）へ橋渡しする。

---

### 濃度の大小比較

2つの[集合](@def-02-01-set-and-membership) $A, B$ について「$A$ の大きさが $B$ の大きさ以下である」ことを、$A$ を $B$ の中に重複なく埋め込めること——すなわち[単射](@def-03-03-injective-surjective-bijective)の存在——によって定義しよう。

::: {#def-05-03-cardinal-comparison}
## 濃度の大小比較
任意の[集合](@def-02-01-set-and-membership) $A, B$ に対し、以下の関係記法を定める。

1. **$A$ と $B$ の濃度が等しい:** $A$ と $B$ が[対等](@def-05-01-equinumerosity)（$A \approx B$）であることを、
   $$\lvert A \rvert = \lvert B \rvert$$ {#eq-05-03-cardinal-eq}
   とも表記する（[否定](@def-01-01-negation) $A \not\approx B$ を $\lvert A \rvert \neq \lvert B \rvert$ と書く）。
2. **$A$ の濃度は $B$ の濃度以下:** $A$ から $B$ への**[単射](@def-03-03-injective-surjective-bijective)** $f: A \to B$ が存在するとき、「$A$ の濃度は $B$ の濃度以下である」といい、
   $$\lvert A \rvert \le \lvert B \rvert \qquad\text{（または } \lvert B \rvert \ge \lvert A \rvert \text{）}$$ {#eq-05-03-cardinal-le}
   と表記する。[単射](@def-03-03-injective-surjective-bijective) $A \to B$ が存在しないことを $\lvert A \rvert \not\le \lvert B \rvert$ と書く。
3. **$A$ の濃度は $B$ の濃度より真に小さい:** $\lvert A \rvert \le \lvert B \rvert$ かつ $\lvert A \rvert \neq \lvert B \rvert$ が成り立つとき——すなわち、$A$ から $B$ への[単射](@def-03-03-injective-surjective-bijective)は存在するが、$A$ から $B$ への[全単射](@def-03-03-injective-surjective-bijective)は存在しないとき——「$A$ の濃度は $B$ の濃度より真に小さい」といい、
   $$\lvert A \rvert < \lvert B \rvert \qquad\text{（または } \lvert B \rvert > \lvert A \rvert \text{）}$$ {#eq-05-03-cardinal-lt}
   と表記する。
:::

::: {.callout-note}
## 記法の位置づけ：略記規約としての $\lvert A \rvert$ と別記法 $A \preceq B$
`SYLLABUS.md` で述べたとおり、本書は公理的集合論（ZFC）における基数の公理的構成（始順序数やスコットのトリックなど）には立ち入らない。したがって、[無限集合](@def-05-01-finite-and-infinite)を含む一般の[集合](@def-02-01-set-and-membership) $A$ に対して「$\lvert A \rvert$ という対象そのものを[集合](@def-02-01-set-and-membership)として構成する」のではなく、**$\lvert A \rvert = \lvert B \rvert$, $\lvert A \rvert \le \lvert B \rvert$, $\lvert A \rvert < \lvert B \rvert$ という式全体を、[集合](@def-02-01-set-and-membership) $A, B$ の間の関係（それぞれ[全単射](@def-03-03-injective-surjective-bijective)の存在、[単射](@def-03-03-injective-surjective-bijective)の存在、[単射](@def-03-03-injective-surjective-bijective)の存在かつ[全単射](@def-03-03-injective-surjective-bijective)の非存在）を表す略記規約**として厳密に定義する。

$A, B$ がともに[有限集合](@def-05-01-finite-and-infinite)である場合には、これらの関係は 5.1 節で定義した[元の個数](@thm-05-01-finite-set-properties) $\lvert A \rvert, \lvert B \rvert \in \mathbb{N}_0$ の通常の大小関係と完全に一致する。なお、文献によっては[単射](@def-03-03-injective-surjective-bijective)の存在を $A \preceq B$、厳密な大小を $A \prec B$ と表記する流儀もあるが、本書では[有限集合](@def-05-01-finite-and-infinite)の[元の個数](@thm-05-01-finite-set-properties) $\lvert A \rvert$ との統一性および大学数学の標準表記にあわせて $\lvert A \rvert \le \lvert B \rvert, \lvert A \rvert < \lvert B \rvert$ を主記法とする（4.4 節の[抽象半順序](@def-04-04-partial-order) $\le, <$ とは文脈で区別される）。
:::

まず、シュレーダー＝ベルンシュタインの定理を用いる前の段階で、定義だけから直ちに導かれる[濃度の大小比較](@def-05-03-cardinal-comparison)の基本性質をまとめて確認しよう。

::: {#prp-05-03-comparison-basic-properties}
## 濃度の大小比較の基本性質
任意の[集合](@def-02-01-set-and-membership) $A, B, C, A', B'$ に対し、以下が成り立つ。

1. **[反射律](@def-04-01-fundamental-properties)と[推移律](@def-04-01-fundamental-properties):**
   * $\lvert A \rvert \le \lvert A \rvert$
   * $(\lvert A \rvert \le \lvert B \rvert \land \lvert B \rvert \le \lvert C \rvert) \;\Longrightarrow\; \lvert A \rvert \le \lvert C \rvert$
2. **[対等](@def-05-01-equinumerosity)との整合性:** $\lvert A \rvert = \lvert A' \rvert$ かつ $\lvert B \rvert = \lvert B' \rvert$ であると仮定する。このとき、
   $$\lvert A \rvert \le \lvert B \rvert \;\Longleftrightarrow\; \lvert A' \rvert \le \lvert B' \rvert, \qquad \lvert A \rvert < \lvert B \rvert \;\Longleftrightarrow\; \lvert A' \rvert < \lvert B' \rvert$$
3. **[包含関係](@def-02-01-subset)・[空集合](@def-02-01-empty-set)との整合性:**
   * $A \subseteq B \;\Longrightarrow\; \lvert A \rvert \le \lvert B \rvert$
   * $\lvert \emptyset \rvert \le \lvert A \rvert$、および $\lvert A \rvert \le \lvert \emptyset \rvert \;\Longleftrightarrow\; A = \emptyset$
4. **[有限集合](@def-05-01-finite-and-infinite)・[無限集合](@def-05-01-finite-and-infinite)・[可算集合](@def-05-01-countable-set)・[カントールの定理](@thm-05-02-cantors-theorem)との整合性:**
   * **(i) [有限集合](@def-05-01-finite-and-infinite):** [有限集合](@def-05-01-finite-and-infinite) $A, B$ に対し、[単射](@def-03-03-injective-surjective-bijective) $A \to B$ が存在すること（[濃度の大小比較の定義](@def-05-03-cardinal-comparison)における $\lvert A \rvert \le \lvert B \rvert$）は、5.1 節で定めた[元の個数](@thm-05-01-finite-set-properties) $m = \lvert A \rvert \in \mathbb{N}_0$ と $n = \lvert B \rvert \in \mathbb{N}_0$ が通常の整数順序で $m \le n$ を満たすことと[同値](@def-01-01-biconditional)である（同様に厳密不等号 $<$ も一致する）。
   * **(ii) [有限集合](@def-05-01-finite-and-infinite)と[無限集合](@def-05-01-finite-and-infinite):** 任意の[有限集合](@def-05-01-finite-and-infinite) $F$ と任意の[無限集合](@def-05-01-finite-and-infinite) $X$ に対し、$\lvert F \rvert < \lvert X \rvert$ が成り立つ。
   * **(iii) [可算集合](@def-05-01-countable-set):** 任意の[集合](@def-02-01-set-and-membership) $A$ に対し、「$A$ が[可算集合](@def-05-01-countable-set) $\Leftrightarrow \lvert A \rvert \le \lvert \mathbb{N} \rvert$」および「$A$ が[可算無限集合](@def-05-01-countable-set) $\Leftrightarrow \lvert A \rvert = \lvert \mathbb{N} \rvert$」が成り立つ。
   * **(iv) [カントールの定理](@thm-05-02-cantors-theorem)の再定式化:** 任意の[集合](@def-02-01-set-and-membership) $A$ に対し、
     $$\lvert A \rvert < \lvert \mathcal{P}(A) \rvert = \lvert \{0, 1\}^A \rvert$$ {#eq-05-03-cantor-inequality}
     が成り立つ。
5. **[全射](@def-03-03-injective-surjective-bijective)との関係（[単射](@def-03-03-injective-surjective-bijective)から[全射](@def-03-03-injective-surjective-bijective)へ）:** $A \neq \emptyset$ かつ $\lvert A \rvert \le \lvert B \rvert$ であるならば、**[全射](@def-03-03-injective-surjective-bijective) $r: B \to A$ が存在する**。
:::

::: {.proof}
**(1)** [恒等写像](@def-03-01-basic-maps) $\mathrm{id}_A: A \to A$ は[単射](@def-03-03-injective-surjective-bijective)であるから $\lvert A \rvert \le \lvert A \rvert$ である。また $\lvert A \rvert \le \lvert B \rvert$ かつ $\lvert B \rvert \le \lvert C \rvert$ と仮定すると、[単射](@def-03-03-injective-surjective-bijective) $f: A \to B$ と[単射](@def-03-03-injective-surjective-bijective) $g: B \to C$ が存在する。[単射の合成](@thm-03-03-composition-inj-surj)により $g \circ f: A \to C$ は[単射](@def-03-03-injective-surjective-bijective)であるから $\lvert A \rvert \le \lvert C \rvert$ を得る。

**(2)** $\lvert A \rvert = \lvert A' \rvert$ かつ $\lvert B \rvert = \lvert B' \rvert$ より、[対等の同値律](@prp-05-01-equinumerosity-properties)から[全単射](@def-03-03-injective-surjective-bijective)（特に[単射](@def-03-03-injective-surjective-bijective)）$\alpha: A' \to A$ および $\beta: B \to B'$ が存在する。$\lvert A \rvert \le \lvert B \rvert$ ならば[単射](@def-03-03-injective-surjective-bijective) $f: A \to B$ が存在し、[合成写像](@def-03-03-composition) $\beta \circ f \circ \alpha: A' \to B'$ は[単射](@def-03-03-injective-surjective-bijective)（[単射の合成](@thm-03-03-composition-inj-surj)）であるから $\lvert A' \rvert \le \lvert B' \rvert$ を得る。対称性より逆向き $\lvert A' \rvert \le \lvert B' \rvert \Rightarrow \lvert A \rvert \le \lvert B \rvert$ も成り立つ。さらに、[対等の同値律](@prp-05-01-equinumerosity-properties)により $A \approx B \Leftrightarrow A' \approx B'$、すなわち $\lvert A \rvert \neq \lvert B \rvert \Leftrightarrow \lvert A' \rvert \neq \lvert B' \rvert$ であるから、$\lvert A \rvert < \lvert B \rvert \Leftrightarrow \lvert A' \rvert < \lvert B' \rvert$ も直ちに従う。

**(3)** $A \subseteq B$ のとき、[包含写像](@def-03-01-basic-maps) $\iota: A \to B,\; a \mapsto a$ は[単射](@def-03-03-injective-surjective-bijective)であるから $\lvert A \rvert \le \lvert B \rvert$ を得る。特に任意の[集合](@def-02-01-set-and-membership) $A$ に対し $\emptyset \subseteq A$（[空集合の最小性](@prp-02-01-empty-set-properties)）ゆえ $\lvert \emptyset \rvert \le \lvert A \rvert$ である。また $\lvert A \rvert \le \lvert \emptyset \rvert \Leftrightarrow A = \emptyset$ について、($\Leftarrow$) は[反射律](@def-04-01-fundamental-properties) $\lvert \emptyset \rvert \le \lvert \emptyset \rvert$ そのものであり、($\Rightarrow$) は[対偶](@thm-01-02-contrapositive)で示す：$A \neq \emptyset$ ならば[非空集合から空集合への写像の非存在](@prp-03-01-boundary-maps)より $\emptyset^A = \emptyset$ ゆえ $A$ から $\emptyset$ への[写像](@def-03-01-map)自体が存在せず、したがって[単射](@def-03-03-injective-surjective-bijective)も存在しない（$\lvert A \rvert \not\le \lvert \emptyset \rvert$）。

**(4)**

* **(i)** [有限集合](@def-05-01-finite-and-infinite) $A, B$ の[元の個数](@thm-05-01-finite-set-properties)をそれぞれ $m, n \in \mathbb{N}_0$ とおく（$A \approx I_m,\; B \approx I_n$）。(2) により、[単射](@def-03-03-injective-surjective-bijective) $A \to B$ の存在は[単射](@def-03-03-injective-surjective-bijective) $I_m \to I_n$ の存在と[同値](@def-01-01-biconditional)である。
  * [単射](@def-03-03-injective-surjective-bijective) $I_m \to I_n$ が存在すれば、[鳩の巣原理](@lem-05-01-pigeonhole-and-finite-subsets)より $m \le n$ である。
  * 逆に $m \le n$ ならば、[無限集合の定義](@def-05-01-finite-and-infinite)より $I_m \subseteq I_n$ であるから、(3) より[単射](@def-03-03-injective-surjective-bijective) $I_m \to I_n$（[包含写像](@def-03-01-basic-maps)）が存在する。
  また[有限集合の元の個数の一意性](@thm-05-01-finite-set-properties)より $A \approx B \Leftrightarrow m = n$ であるから、「[単射](@def-03-03-injective-surjective-bijective) $A \to B$ が存在かつ $A \not\approx B$」$\Leftrightarrow (m \le n \land m \neq n) \Leftrightarrow m < n$ も一致する。
* **(ii)** $F$ を[有限集合](@def-05-01-finite-and-infinite)、$X$ を[無限集合](@def-05-01-finite-and-infinite)とする。ある $n \in \mathbb{N}_0$ に対し $F \approx I_n$ である。まず、任意の $k \in \mathbb{N}_0$ に対して[単射](@def-03-03-injective-surjective-bijective) $I_k \to X$ が存在することを、$k \in \mathbb{N}_0$ に関する[数学的帰納法](@prp-01-04-mathematical-induction)（$0$ 開始版）で証明する。
  * **[基底段階](@prp-01-04-mathematical-induction)（$k = 0$）:** $I_0 = \emptyset \subseteq X$ ゆえ (3) より[単射](@def-03-03-injective-surjective-bijective) $I_0 \to X$（[空写像](@prp-03-01-boundary-maps)）が存在する。
  * **[帰納段階](@prp-01-04-mathematical-induction):** $k \in \mathbb{N}_0$ に対して[単射](@def-03-03-injective-surjective-bijective) $f: I_k \to X$ が存在すると仮定する。$f$ の[終域](@def-03-01-map)を[値域](@def-03-01-map) $\operatorname{Im}(f) \subseteq X$ に絞った[写像](@def-03-01-map) $I_k \to \operatorname{Im}(f)$ は[全単射](@def-03-03-injective-surjective-bijective)であるから $\operatorname{Im}(f) \approx I_k$、すなわち $\operatorname{Im}(f)$ は[有限集合](@def-05-01-finite-and-infinite)である。もし $\operatorname{Im}(f) = X$ ならば $X \approx I_k$ となり、$X$ が[無限集合](@def-05-01-finite-and-infinite)である仮定（[無限集合の定義](@def-05-01-finite-and-infinite)）に[矛盾](@def-01-02-tautology-contradiction)する。よって $\operatorname{Im}(f) \subsetneq X$、すなわち $X \setminus \operatorname{Im}(f) \neq \emptyset$ であるから、ある元 $x_0 \in X \setminus \operatorname{Im}(f)$ が存在する。ここで $I_{k+1} = I_k \cup \{k + 1\}$ かつ $I_k \cap \{k + 1\} = \emptyset$ であるから、[写像の貼り合わせ](@prp-03-01-gluing-maps)により
    $$f'(j) = \begin{cases} f(j) & (j \in I_k) \\ x_0 & (j = k + 1) \end{cases}$$
    を満たす[写像](@def-03-01-map) $f': I_{k+1} \to X$ が定まる。任意の $j_1, j_2 \in I_{k+1}$ に対し $f'(j_1) = f'(j_2)$ と仮定すると、$x_0 \notin \operatorname{Im}(f)$ ゆえ「$j_1, j_2 \in I_k$」か「$j_1 = j_2 = k + 1$」のいずれかであり、前者でも $f$ の[単射性](@def-03-03-injective-surjective-bijective)から $j_1 = j_2$ を得る。よって $f': I_{k+1} \to X$ は[単射](@def-03-03-injective-surjective-bijective)である。

  以上より特に $k = n$ に対して[単射](@def-03-03-injective-surjective-bijective) $I_n \to X$ が存在するため $\lvert I_n \rvert \le \lvert X \rvert$ であり、$F \approx I_n$ と (2) より $\lvert F \rvert \le \lvert X \rvert$ を得る。さらに、もし $F \approx X$ ならば[対等の推移律](@prp-05-01-equinumerosity-properties)より $X \approx I_n$ となって $X$ の[無限性](@def-05-01-finite-and-infinite)に[矛盾](@def-01-02-tautology-contradiction)するから $\lvert F \rvert \neq \lvert X \rvert$ である。したがって $\lvert F \rvert < \lvert X \rvert$ を得る。
* **(iii)** [単射による可算性の特徴づけ](@thm-05-01-countable-characterizations)より「$A$ が[可算集合](@def-05-01-countable-set) $\Leftrightarrow$ [単射](@def-03-03-injective-surjective-bijective) $A \to \mathbb{N}$ が存在する $\Leftrightarrow \lvert A \rvert \le \lvert \mathbb{N} \rvert$」であり、また[可算無限集合の定義](@def-05-01-countable-set)より「$A$ が[可算無限集合](@def-05-01-countable-set) $\Leftrightarrow A \approx \mathbb{N} \Leftrightarrow \lvert A \rvert = \lvert \mathbb{N} \rvert$」である。
* **(iv)** [カントールの定理](@thm-05-02-cantors-theorem)より、[単射](@def-03-03-injective-surjective-bijective) $A \to \mathcal{P}(A)$ が存在し（すなわち $\lvert A \rvert \le \lvert \mathcal{P}(A) \rvert$）、かつ $A \not\approx \mathcal{P}(A)$（すなわち $\lvert A \rvert \neq \lvert \mathcal{P}(A) \rvert$）であるから $\lvert A \rvert < \lvert \mathcal{P}(A) \rvert$ である。また[べき集合と2値配置集合の対等性](@prp-05-02-powerset-and-binary-maps)より $\mathcal{P}(A) \approx \{0, 1\}^A$、すなわち $\lvert \mathcal{P}(A) \rvert = \lvert \{0, 1\}^A \rvert$ である。

**(5)** $A \neq \emptyset$ かつ $\lvert A \rvert \le \lvert B \rvert$ と仮定すると、[単射](@def-03-03-injective-surjective-bijective) $f: A \to B$ が存在する。$A \neq \emptyset$ であるから、[左逆写像と単射の関係](@prp-03-03-one-sided-inverses)により $f$ は[左逆写像](@def-03-03-inverses) $r: B \to A$（$r \circ f = \mathrm{id}_A$）をもつ。この等式は「$f$ が $r$ の[右逆写像](@def-03-03-inverses)である」ことを意味するから、[右逆写像と全射の関係](@prp-03-03-one-sided-inverses)により $r: B \to A$ は[全射](@def-03-03-injective-surjective-bijective)である。
:::

::: {.callout-note}
## 注意：全射による濃度比較と選択公理（第6章 6.1 節への接続）
[単射からの逆向きの全射の構成](@prp-05-03-comparison-basic-properties)により、空でない[集合](@def-02-01-set-and-membership) $A$ に対しては「[単射](@def-03-03-injective-surjective-bijective) $A \to B$ の存在 $\Rightarrow$ [全射](@def-03-03-injective-surjective-bijective) $B \to A$ の存在」が選択公理なしで成り立つ（$A = \emptyset$ のときは $B \neq \emptyset$ なら[全射](@def-03-03-injective-surjective-bijective) $B \to \emptyset$ が存在しないため $A \neq \emptyset$ の仮定が必要である）。

では逆向き——**「[全射](@def-03-03-injective-surjective-bijective) $g: B \to A$ が存在するならば、[単射](@def-03-03-injective-surjective-bijective) $f: A \to B$ が存在する（すなわち $\lvert A \rvert \le \lvert B \rvert$）」**——はどうだろうか？
$B = \mathbb{N}$ の場合（5.1 節の[全射による可算性の特徴づけ](@thm-05-01-countable-characterizations)）には、$\mathbb{N}$ の[整列性](@thm-04-04-natural-numbers-well-ordering)を用いて $f(a) = \min g^{-1}(\{a\})$ と $g$ の[右逆写像](@def-03-03-inverses)を明示できたため、選択公理なしで[単射](@def-03-03-injective-surjective-bijective) $f: A \to \mathbb{N}$ の存在が従った。一般の[集合](@def-02-01-set-and-membership) $B$ に対しても、与えられた[全射](@def-03-03-injective-surjective-bijective) $g: B \to A$ の各空でない[ファイバー](@def-03-02-image-and-preimage) $g^{-1}(\{a\}) \subseteq B$ から1つずつ元を選んで[右逆写像](@def-03-03-inverses) $f: A \to B$（$g \circ f = \mathrm{id}_A$）を構成できれば、[左逆写像と単射の関係](@prp-03-03-one-sided-inverses)より $f$ は[単射](@def-03-03-injective-surjective-bijective)となる。この「任意の[全射](@def-03-03-injective-surjective-bijective) $g: B \to A$ が[右逆写像](@def-03-03-inverses)をもつ」という[命題](@def-01-01-proposition)は**選択公理**と[同値](@def-01-01-biconditional)である（3.3 節の予告のとおり、第6章 6.1 節で証明する）。なお、$g \circ f = \mathrm{id}_A$ を課さず単に「[全射](@def-03-03-injective-surjective-bijective) $B \to A$ が存在するならば何らかの[単射](@def-03-03-injective-surjective-bijective) $A \to B$ が存在する（すなわち $\lvert A \rvert \le \lvert B \rvert$）」と弱めた[命題](@def-01-01-proposition)は、[右逆写像](@def-03-03-inverses)の存在とは異なる条件であるが、こちらも ZF のみからは証明できないことが知られている（一方で選択公理のもとでは[右逆写像](@def-03-03-inverses)の存在から直ちに成り立つ）。そのため、本書では第5章において[濃度の大小比較](@def-05-03-cardinal-comparison)を**[単射](@def-03-03-injective-surjective-bijective)の存在**のみによって定義し、選択公理への依存を避けている。
:::

---

### シュレーダー＝ベルンシュタインの定理

[濃度の大小比較の基本性質](@prp-05-03-comparison-basic-properties)として、[濃度の大小関係](@def-05-03-cardinal-comparison) $\le$ が**[反射律](@def-04-01-fundamental-properties)**と**[推移律](@def-04-01-fundamental-properties)**を満たすことを見た。4.4 節の[半順序](@def-04-04-partial-order)の定義を思い起こすと、残る1つの公理は**[反対称律](@def-04-01-fundamental-properties)**——すなわち、
$$\bigl(\lvert A \rvert \le \lvert B \rvert \;\land\; \lvert B \rvert \le \lvert A \rvert\bigr) \;\Longrightarrow\; \lvert A \rvert = \lvert B \rvert$$
である。[単射](@def-03-03-injective-surjective-bijective) $f: A \to B$ と[単射](@def-03-03-injective-surjective-bijective) $g: B \to A$ はそれぞれ互いに独立に与えられた勝手な[写像](@def-03-01-map)であり、$g$ が $f$ の[逆写像](@def-03-03-inverses)になっている保証はまったくない。それでもなお、$f$ と $g$ の情報を巧みに切り貼りすることで必ず[全単射](@def-03-03-injective-surjective-bijective) $h: A \to B$ を構成できるというのが、**シュレーダー＝ベルンシュタインの定理**である。

この定理を、選択公理も自然数上の再帰定理も一切使わずに、驚くほど見通しよく証明するための鍵が、[べき集合](@def-02-03-power-set)上の単調写像に対する次の**不動点定理**（バナッハ＝クナスター＝タルスキの不動点定理のべき集合版）である。

::: {#lem-05-03-knaster-tarski-powerset}
## べき集合上の単調写像の不動点定理
$A$ を任意の[集合](@def-02-01-set-and-membership)（[空集合](@def-02-01-empty-set)を含む）とし、[写像](@def-03-01-map) $\Gamma: \mathcal{P}(A) \to \mathcal{P}(A)$ が[包含関係](@def-02-01-subset)に関して**単調**（すなわち任意の $X, Y \in \mathcal{P}(A)$ に対し $X \subseteq Y \Rightarrow \Gamma(X) \subseteq \Gamma(Y)$）であると仮定する。このとき、$\Gamma(M) = M$ を満たす[部分集合](@def-02-01-subset) $M \in \mathcal{P}(A)$（$\Gamma$ の**不動点**）が存在する。

より詳しく、2つの[部分集合族](@def-02-04-set-family)
$$\mathcal{F}_{\mathrm{pre}} = \{X \in \mathcal{P}(A) \mid \Gamma(X) \subseteq X\}, \qquad \mathcal{F}_{\mathrm{post}} = \{X \in \mathcal{P}(A) \mid X \subseteq \Gamma(X)\}$$ {#eq-05-03-pre-post-families}
に対し、
$$X_* = \bigcap \mathcal{F}_{\mathrm{pre}}, \qquad X^* = \bigcup \mathcal{F}_{\mathrm{post}}$$ {#eq-05-03-least-greatest-fixedpoints}
とおくと、以下が成り立つ。

1. $X_*$ は $\Gamma$ の**最小不動点**である。すなわち $\Gamma(X_*) = X_*$ であり、かつ $\Gamma(M) = M$ を満たす任意の[部分集合](@def-02-01-subset) $M \in \mathcal{P}(A)$ に対して $X_* \subseteq M$ が成り立つ。
2. $X^*$ は $\Gamma$ の**最大不動点**である。すなわち $\Gamma(X^*) = X^*$ であり、かつ $\Gamma(M) = M$ を満たす任意の[部分集合](@def-02-01-subset) $M \in \mathcal{P}(A)$ に対して $M \subseteq X^*$ が成り立つ。
:::

::: {.proof}
**(1)** まず $\mathcal{F}_{\mathrm{pre}} \neq \emptyset$ を確認する。$\Gamma(A) \in \mathcal{P}(A)$ より $\Gamma(A) \subseteq A$ であるから $A \in \mathcal{F}_{\mathrm{pre}}$ であり、したがって $\mathcal{F}_{\mathrm{pre}}$ は空でない[集合族](@def-02-04-set-family)である。よって[一般の共通部分](@def-02-04-general-union-intersection) $X_* = \bigcap \mathcal{F}_{\mathrm{pre}}$ が[全体集合](@def-02-02-universal-and-complement)の選択によらず well-defined に定まり、$A \in \mathcal{F}_{\mathrm{pre}}$ より $X_* \subseteq A$、すなわち $X_* \in \mathcal{P}(A)$ である（4.4 節の[べき集合における上限と下限の特徴づけ](@prp-04-04-sup-inf-properties)の言葉では、$X_* = \inf_{\mathcal{P}(A)} \mathcal{F}_{\mathrm{pre}}$ である）。

以下、$\Gamma(X_*) \subseteq X_*$ および $X_* \subseteq \Gamma(X_*)$ を順に証明する。

* **($\Gamma(X_*) \subseteq X_*$):** 任意の $X \in \mathcal{F}_{\mathrm{pre}}$ をとる。[一般の共通部分の包含関係](@prp-02-04-basic-properties)より $X_* \subseteq X$ である。$\Gamma$ の単調性と $X \in \mathcal{F}_{\mathrm{pre}}$ の定義より、
  $$\Gamma(X_*) \subseteq \Gamma(X) \subseteq X$$
  が成り立つ。これがすべての $X \in \mathcal{F}_{\mathrm{pre}}$ に対して成り立つから、[一般の共通部分の最大性](@prp-02-04-basic-properties)により
  $$\Gamma(X_*) \subseteq \bigcap \mathcal{F}_{\mathrm{pre}} = X_*$$
  を得る。
* **($X_* \subseteq \Gamma(X_*)$):** いま示した $\Gamma(X_*) \subseteq X_*$ に、再び $\Gamma$ の単調性を適用すると
  $$\Gamma\bigl(\Gamma(X_*)\bigr) \subseteq \Gamma(X_*)$$
  を得る。これは $\Gamma(X_*) \in \mathcal{F}_{\mathrm{pre}}$ を意味する。よって再び[一般の共通部分の包含関係](@prp-02-04-basic-properties)により
  $$X_* = \bigcap \mathcal{F}_{\mathrm{pre}} \subseteq \Gamma(X_*)$$
  を得る。

[包含関係の反対称律](@prp-02-01-inclusion-properties)より **$\Gamma(X_*) = X_*$** である。さらに $\Gamma(M) = M$ を満たす任意の $M \in \mathcal{P}(A)$ については、[反射律](@def-04-01-fundamental-properties)より $\Gamma(M) \subseteq M$ ゆえ $M \in \mathcal{F}_{\mathrm{pre}}$ であり、したがって $X_* = \bigcap \mathcal{F}_{\mathrm{pre}} \subseteq M$ が成り立つ。よって $X_*$ は $\Gamma$ の最小不動点である。

**(2)** [空集合の最小性](@prp-02-01-empty-set-properties)より $\emptyset \subseteq \Gamma(\emptyset)$ であるから $\emptyset \in \mathcal{F}_{\mathrm{post}}$ であり、$X^* = \bigcup \mathcal{F}_{\mathrm{post}} \in \mathcal{P}(A)$ が定まる（[べき集合における上限と下限の特徴づけ](@prp-04-04-sup-inf-properties)の言葉では $X^* = \sup_{\mathcal{P}(A)} \mathcal{F}_{\mathrm{post}}$）。

* **($X^* \subseteq \Gamma(X^*)$):** 任意の $X \in \mathcal{F}_{\mathrm{post}}$ に対し、[一般の和集合の包含関係](@prp-02-04-basic-properties)より $X \subseteq X^*$ である。$\Gamma$ の単調性と $X \in \mathcal{F}_{\mathrm{post}}$ の定義より $X \subseteq \Gamma(X) \subseteq \Gamma(X^*)$ が成り立つ。これがすべての $X \in \mathcal{F}_{\mathrm{post}}$ で成り立つから、[一般の和集合の最小性](@prp-02-04-basic-properties)により
  $$X^* = \bigcup \mathcal{F}_{\mathrm{post}} \subseteq \Gamma(X^*)$$
  を得る。
* **($\Gamma(X^*) \subseteq X^*$):** 上の[包含](@def-02-01-subset) $X^* \subseteq \Gamma(X^*)$ に再び $\Gamma$ の単調性を適用すると $\Gamma(X^*) \subseteq \Gamma\bigl(\Gamma(X^*)\bigr)$ を得る。これは $\Gamma(X^*) \in \mathcal{F}_{\mathrm{post}}$ を意味するから、[一般の和集合の包含関係](@prp-02-04-basic-properties)より $\Gamma(X^*) \subseteq \bigcup \mathcal{F}_{\mathrm{post}} = X^*$ を得る。

[反対称律](@def-04-01-fundamental-properties)より **$\Gamma(X^*) = X^*$** である。さらに $\Gamma(M) = M$ を満たす任意の $M \in \mathcal{P}(A)$ は $M \subseteq \Gamma(M)$ ゆえ $M \in \mathcal{F}_{\mathrm{post}}$ であり、$M \subseteq \bigcup \mathcal{F}_{\mathrm{post}} = X^*$ を満たす。よって $X^*$ は $\Gamma$ の最大不動点である。
:::

それでは、[べき集合上の単調写像の不動点定理](@lem-05-03-knaster-tarski-powerset)を用いて**シュレーダー＝ベルンシュタインの定理**を証明しよう。[単射](@def-03-03-injective-surjective-bijective) $f: A \to B$ と[単射](@def-03-03-injective-surjective-bijective) $g: B \to A$ に対し、[写像](@def-03-01-map) $\Gamma(X) = A \setminus g\bigl(B \setminus f(X)\bigr)$ の[不動点](@lem-05-03-knaster-tarski-powerset) $M$ をとれば、$A$ と $B$ が自動的に「$f$ で結ぶ部分」と「$g^{-1}$ で結ぶ部分」の2つにきれいに切り分けられる。

::: {#thm-05-03-schroder-bernstein}
## シュレーダー＝ベルンシュタインの定理（カントール＝ベルンシュタインの定理）
任意の[集合](@def-02-01-set-and-membership) $A, B$ に対し、
$$\bigl(\lvert A \rvert \le \lvert B \rvert \;\land\; \lvert B \rvert \le \lvert A \rvert\bigr) \;\Longrightarrow\; \lvert A \rvert = \lvert B \rvert$$ {#eq-05-03-schroder-bernstein}
が成り立つ。すなわち、[単射](@def-03-03-injective-surjective-bijective) $f: A \to B$ と[単射](@def-03-03-injective-surjective-bijective) $g: B \to A$ がともに存在するならば、[全単射](@def-03-03-injective-surjective-bijective) $h: A \to B$ が存在する（$A \approx B$）。
:::

::: {.proof}
[単射](@def-03-03-injective-surjective-bijective) $f: A \to B$ および[単射](@def-03-03-injective-surjective-bijective) $g: B \to A$ が与えられているとする。[写像](@def-03-01-map) $\Gamma: \mathcal{P}(A) \to \mathcal{P}(A)$ を、各[部分集合](@def-02-01-subset) $X \in \mathcal{P}(A)$ に対し
$$\Gamma(X) = A \setminus g\bigl(B \setminus f(X)\bigr)$$ {#eq-05-03-sb-operator}
によって定める（任意の $X \subseteq A$ に対し $f(X) \subseteq B$、$B \setminus f(X) \subseteq B$、$g\bigl(B \setminus f(X)\bigr) \subseteq A$ であるから $\Gamma(X) \subseteq A$、すなわち $\Gamma$ は well-defined である）。

**第1段階（$\Gamma$ の単調性と[不動点](@lem-05-03-knaster-tarski-powerset)の取得）:** 任意の $X, Y \in \mathcal{P}(A)$ に対し $X \subseteq Y$ と仮定する。[像の単調性](@prp-03-02-basic-properties)および[差集合の単調性](@prp-02-02-inclusion-and-operations)を交互に適用すると、
$$\begin{aligned}
X \subseteq Y
&\;\Longrightarrow\; f(X) \subseteq f(Y) \\
&\;\Longrightarrow\; B \setminus f(Y) \subseteq B \setminus f(X) \\
&\;\Longrightarrow\; g\bigl(B \setminus f(Y)\bigr) \subseteq g\bigl(B \setminus f(X)\bigr) \\
&\;\Longrightarrow\; A \setminus g\bigl(B \setminus f(X)\bigr) \subseteq A \setminus g\bigl(B \setminus f(Y)\bigr)
\end{aligned}$$
すなわち $\Gamma(X) \subseteq \Gamma(Y)$ が成り立つ。したがって $\Gamma: \mathcal{P}(A) \to \mathcal{P}(A)$ は[単調写像](@lem-05-03-knaster-tarski-powerset)であり、[べき集合上の単調写像の不動点定理](@lem-05-03-knaster-tarski-powerset)により $\Gamma(M) = M$ を満たす[部分集合](@def-02-01-subset) $M \in \mathcal{P}(A)$（たとえば[最小不動点](@lem-05-03-knaster-tarski-powerset) $X_*$ または[最大不動点](@lem-05-03-knaster-tarski-powerset) $X^*$）が存在する。

**第2段階（$A$ と $B$ の[互いに素](@def-02-02-union-intersection)な和への分解と[全単射](@def-03-03-injective-surjective-bijective)の貼り合わせ）:**
$$N = B \setminus f(M) \subseteq B$$
とおく。$M$ は $\Gamma$ の[不動点](@lem-05-03-knaster-tarski-powerset)であるから $M = \Gamma(M) = A \setminus g(N)$ である。ここで $g(N) \subseteq A$ に対し、[全体集合](@def-02-02-universal-and-complement) $A$ における[二重補集合の法則](@thm-02-02-basic-laws)を適用すると、
$$A \setminus M = A \setminus \bigl(A \setminus g(N)\bigr) = g(N)$$ {#eq-05-03-sb-partition}
を得る。したがって、[全体集合](@def-02-02-universal-and-complement) $A, B$ における[補元法則](@thm-02-02-basic-laws)により、
$$A = M \cup g(N) \quad \bigl(M \cap g(N) = \emptyset\bigr), \qquad B = f(M) \cup N \quad \bigl(f(M) \cap N = \emptyset\bigr)$$
という[互いに素](@def-02-02-union-intersection)な[和集合](@def-02-02-union-intersection)への分解が得られる（なお $M = \emptyset$ や $N = \emptyset$ となる場合もあるため、空でないブロックを要求する 4.2 節の「[分割](@def-04-02-partition)」とは区別する）。

ここで、[単射](@def-03-03-injective-surjective-bijective) $f, g$ の[定義域](@def-03-01-map)と[終域](@def-03-01-map)をそれぞれの[部分集合](@def-02-01-subset)へ絞った2つの[写像](@def-03-01-map)
$$f_1: M \to f(M),\;\; a \mapsto f(a), \qquad g_2: N \to g(N),\;\; b \mapsto g(b)$$
を考える。$f, g$ が[単射](@def-03-03-injective-surjective-bijective)であることから $f_1, g_2$ はともに[単射](@def-03-03-injective-surjective-bijective)であり、[像の定義](@def-03-02-image-and-preimage)よりともに[全射](@def-03-03-injective-surjective-bijective)であるから、$f_1, g_2$ はいずれも**[全単射](@def-03-03-injective-surjective-bijective)**である。よって[逆写像の存在と一意性](@thm-03-03-inverse-existence-uniqueness)により、それぞれの[逆写像](@def-03-03-inverses)
$$f_1^{-1}: f(M) \to M, \qquad g_2^{-1}: g(N) \to N$$
が存在する（$M = \emptyset$ や $N = \emptyset$ のときも[空写像](@prp-03-01-boundary-maps)の[逆写像](@def-03-03-inverses)として[矛盾](@def-01-02-tautology-contradiction)なく定まる）。

[包含写像](@def-03-01-basic-maps) $\iota_{f(M)}: f(M) \to B$、$\iota_N: N \to B$ および $\iota_M: M \to A$、$\iota_{g(N)}: g(N) \to A$ を用いて、2つの[互いに素](@def-02-02-union-intersection)な[和集合](@def-02-02-union-intersection) $A = M \cup g(N)$ および $B = f(M) \cup N$ 上にそれぞれ[写像の貼り合わせ](@prp-03-01-gluing-maps)（[共通部分](@def-02-02-union-intersection)が空であるため一致条件は[空虚な真](@prp-02-01-vacuous-quantifiers)として成り立つ）を適用すると、
$$h: A \to B, \quad h(a) = \begin{cases} f(a) & (a \in M) \\ g_2^{-1}(a) & (a \in g(N)) \end{cases}, \qquad k: B \to A, \quad k(b) = \begin{cases} f_1^{-1}(b) & (b \in f(M)) \\ g(b) & (b \in N) \end{cases}$$ {#eq-05-03-sb-bijection}
を満たす[写像](@def-03-01-map) $h: A \to B$ および $k: B \to A$ が well-defined に定まる。

**第3段階（$h$ の[全単射性](@def-03-03-injective-surjective-bijective)の確認）:** 任意の $a \in A = M \cup g(N)$ に対し、

* $a \in M$ のとき：$h(a) = f(a) = f_1(a) \in f(M)$ であるから、$(k \circ h)(a) = f_1^{-1}(f_1(a)) = a$。
* $a \in g(N)$ のとき：$h(a) = g_2^{-1}(a) \in N$ であるから、$(k \circ h)(a) = g\bigl(g_2^{-1}(a)\bigr) = g_2\bigl(g_2^{-1}(a)\bigr) = a$。

また任意の $b \in B = f(M) \cup N$ に対し、

* $b \in f(M)$ のとき：$k(b) = f_1^{-1}(b) \in M$ であるから、$(h \circ k)(b) = f\bigl(f_1^{-1}(b)\bigr) = f_1\bigl(f_1^{-1}(b)\bigr) = b$。
* $b \in N$ のとき：$k(b) = g(b) = g_2(b) \in g(N)$ であるから、$(h \circ k)(b) = g_2^{-1}(g_2(b)) = b$。

（$A = \emptyset$ や $B = \emptyset$ のときも[全称条件](@def-01-03-quantifiers)は[空虚な真](@prp-02-01-vacuous-quantifiers)として成り立つ。）したがって[写像の相等条件](@prp-03-01-map-equality)により $k \circ h = \mathrm{id}_A$ かつ $h \circ k = \mathrm{id}_B$ が成り立ち、[逆写像の存在と一意性](@thm-03-03-inverse-existence-uniqueness)により $h: A \to B$ は**[全単射](@def-03-03-injective-surjective-bijective)**である。ゆえに $A \approx B$、すなわち $\lvert A \rvert = \lvert B \rvert$ が証明された。
:::

[シュレーダー＝ベルンシュタインの定理](@thm-05-03-schroder-bernstein)が確立されたことで、[濃度の大小比較](@def-05-03-cardinal-comparison)には「挟み撃ちの原理」や「狭義不等号の[推移律](@def-04-01-fundamental-properties)」、そして第4章の[商集合](@def-04-02-quotient-set)・[半順序](@def-04-04-partial-order)と直結する次の基本帰結が直ちに手に入る。

::: {#cor-05-03-bernstein-consequences}
## シュレーダー＝ベルンシュタインの定理の帰結
任意の[集合](@def-02-01-set-and-membership) $A, B, C$ に対し、以下が成り立つ。

1. **挟み撃ちの原理:** $\lvert A \rvert \le \lvert B \rvert \le \lvert C \rvert$ かつ $\lvert A \rvert = \lvert C \rvert$ であるならば、$\lvert A \rvert = \lvert B \rvert = \lvert C \rvert$ である。特に、[包含列](@def-02-01-subset) $A \subseteq B \subseteq C$ において $A \approx C$ ならば $A \approx B \approx C$ である。
2. **狭義不等号の[推移律](@def-04-01-fundamental-properties)・[非反射律](@def-04-01-fundamental-properties)・[非対称律](@prp-04-04-weak-strict-correspondence):**
   * $\lvert A \rvert < \lvert A \rvert$ は成り立たない（[非反射律](@def-04-01-fundamental-properties)）。
   * $\lvert A \rvert < \lvert B \rvert \;\Longrightarrow\; \lvert B \rvert \not\le \lvert A \rvert$（特に $\lvert A \rvert < \lvert B \rvert \Rightarrow \neg(\lvert B \rvert < \lvert A \rvert)$：[非対称律](@prp-04-04-weak-strict-correspondence)）。
   * $(\lvert A \rvert < \lvert B \rvert \land \lvert B \rvert \le \lvert C \rvert) \;\Longrightarrow\; \lvert A \rvert < \lvert C \rvert$、および $(\lvert A \rvert \le \lvert B \rvert \land \lvert B \rvert < \lvert C \rvert) \;\Longrightarrow\; \lvert A \rvert < \lvert C \rvert$（特に $<$ の[推移律](@def-04-01-fundamental-properties)）。
3. **固定された[集合族](@def-02-04-set-family)上の[商集合](@def-04-02-quotient-set)における[半順序構造](@def-04-04-partial-order)（第4章の回収）:** 任意の固定された[集合族](@def-02-04-set-family) $\mathcal{U}$ に対し、[対等](@def-05-01-equinumerosity)による[同値関係](@def-04-02-equivalence-relation) $\approx$（[対等の同値律](@prp-05-01-equinumerosity-properties)）の[商集合](@def-04-02-quotient-set) $\mathcal{U} / {\approx}$ 上の[二項関係](@def-04-01-binary-relation) $\le$ を
   $$[A]_\approx \le [B]_\approx \;\Longleftrightarrow\; \lvert A \rvert \le \lvert B \rvert \qquad (A, B \in \mathcal{U})$$
   によって定めると、この関係は[代表元](@def-04-02-equivalence-class)の選び方によらず well-defined であり、$(\mathcal{U} / {\approx},\; \le)$ は**[半順序集合](@def-04-04-partial-order)**をなす。
:::

::: {.proof}
**(1)** $\lvert A \rvert \le \lvert B \rvert \le \lvert C \rvert$ かつ $\lvert A \rvert = \lvert C \rvert$ と仮定する。[濃度の大小比較と対等の整合性](@prp-05-03-comparison-basic-properties)より $\lvert B \rvert \le \lvert C \rvert = \lvert A \rvert$ であるから、$\lvert A \rvert \le \lvert B \rvert$ とあわせて[シュレーダー＝ベルンシュタインの定理](@thm-05-03-schroder-bernstein)により $\lvert A \rvert = \lvert B \rvert$ を得、[推移律](@def-04-01-fundamental-properties)より $\lvert B \rvert = \lvert C \rvert$ も従う。後半の[包含列](@def-02-01-subset)については、[濃度の大小比較と包含関係・空集合の整合性](@prp-05-03-comparison-basic-properties)より $A \subseteq B \subseteq C \Rightarrow \lvert A \rvert \le \lvert B \rvert \le \lvert C \rvert$ であるから前半より直ちに従う。

**(2)**

* **[非反射律](@def-04-01-fundamental-properties):** $\lvert A \rvert < \lvert A \rvert$ は $\lvert A \rvert \neq \lvert A \rvert$ を含むが、[対等の同値律](@prp-05-01-equinumerosity-properties)より $\lvert A \rvert = \lvert A \rvert$ であるから成り立たない。
* **$\lvert A \rvert < \lvert B \rvert \Rightarrow \lvert B \rvert \not\le \lvert A \rvert$:** [背理法](@thm-01-04-inference-laws)のため $\lvert A \rvert < \lvert B \rvert$ かつ $\lvert B \rvert \le \lvert A \rvert$ と仮定する。定義より $\lvert A \rvert \le \lvert B \rvert$ かつ $\lvert A \rvert \neq \lvert B \rvert$ であるが、$\lvert A \rvert \le \lvert B \rvert$ と $\lvert B \rvert \le \lvert A \rvert$ から[シュレーダー＝ベルンシュタインの定理](@thm-05-03-schroder-bernstein)により $\lvert A \rvert = \lvert B \rvert$ となり[矛盾](@def-01-02-tautology-contradiction)する。よって $\lvert B \rvert \not\le \lvert A \rvert$ である（特に $\lvert B \rvert < \lvert A \rvert$ も成り立たない）。
* **狭義不等号と広義不等号の[推移律](@def-04-01-fundamental-properties):** $\lvert A \rvert < \lvert B \rvert$ かつ $\lvert B \rvert \le \lvert C \rvert$ と仮定する。まず[濃度の大小関係の反射律と推移律](@prp-05-03-comparison-basic-properties)より $\lvert A \rvert \le \lvert C \rvert$ である。もし $\lvert A \rvert = \lvert C \rvert$ であると仮定すると、(1)（挟み撃ちの原理）により $\lvert A \rvert = \lvert B \rvert$ となり $\lvert A \rvert < \lvert B \rvert$ に[矛盾](@def-01-02-tautology-contradiction)する。したがって $\lvert A \rvert \neq \lvert C \rvert$ であり、$\lvert A \rvert < \lvert C \rvert$ を得る。$\lvert A \rvert \le \lvert B \rvert \land \lvert B \rvert < \lvert C \rvert \Rightarrow \lvert A \rvert < \lvert C \rvert$ もまったく同様に (1) から導かれる。

**(3)** $A \approx A'$ かつ $B \approx B'$ ならば[濃度の大小比較と対等の整合性](@prp-05-03-comparison-basic-properties)より $\lvert A \rvert \le \lvert B \rvert \Leftrightarrow \lvert A' \rvert \le \lvert B' \rvert$ であるから、関係 $[A]_\approx \le [B]_\approx$ は[代表元](@def-04-02-equivalence-class)の選び方によらず well-defined である。[反射律](@def-04-01-fundamental-properties)と[推移律](@def-04-01-fundamental-properties)は[濃度の大小関係の対応する性質](@prp-05-03-comparison-basic-properties)から直ちに従う。さらに[反対称律](@def-04-01-fundamental-properties)は、$[A]_\approx \le [B]_\approx$ かつ $[B]_\approx \le [A]_\approx$ ならば $\lvert A \rvert \le \lvert B \rvert$ かつ $\lvert B \rvert \le \lvert A \rvert$ であるから[シュレーダー＝ベルンシュタインの定理](@thm-05-03-schroder-bernstein)により $A \approx B$、すなわち[同値類の相等条件](@thm-04-02-equivalence-class-properties)より $[A]_\approx = [B]_\approx$ を得ることで成立する。よって $(\mathcal{U} / {\approx},\; \le)$ は[半順序集合](@def-04-04-partial-order)である。
:::

::: {.callout-note}
## 補足：反復鎖（ピンポン構造）による直感的理解と不動点の書き換え
[シュレーダー＝ベルンシュタインの定理](@thm-05-03-schroder-bernstein)の証明では、作用素 $\Gamma(X) = A \setminus g\bigl(B \setminus f(X)\bigr)$ の[不動点](@lem-05-03-knaster-tarski-powerset) $M$ を抽象的にとった。実は、$g$ の[単射性](@def-03-03-injective-surjective-bijective)と[単射による差集合の像の公式](@prp-03-03-image-preimage-characterization)を用いると、任意の $X \subseteq A$ に対して $g\bigl(B \setminus f(X)\bigr) = g(B) \setminus g(f(X))$ が成り立つ。したがって $g(f(X)) \subseteq g(B) \subseteq A$ より、[集合演算の法則](@thm-02-02-basic-laws)から
$$\Gamma(X) = A \setminus \bigl(g(B) \setminus g(f(X))\bigr) = \bigl(A \setminus g(B)\bigr) \cup g\bigl(f(X)\bigr)$$ {#eq-05-03-sb-operator-alt}
と書き換えられる！

この右辺を見ると、[不動点](@lem-05-03-knaster-tarski-powerset) $M$ の正体が鮮やかに浮かび上がる（$A$ と $B$ が共通の元をもつ場合も含め、以下では $A$ 側の元と $B$ 側の元を役割によって区別して考える。形式的には直和 $(A \times \{0\}) \cup (B \times \{1\})$ 上の点として区別する）。$C_0 = A \setminus g(B)$ は「$B$ からの矢印 $g$ が届かない $A$ 側の元たち」である。これらに対しては $g^{-1}$ を定義できないため、必ず $f$ を使って $B$ へ送るしかない。すると $f(C_0) \subseteq B$ が $f$ によって占有されるから、$C_1 = g(f(C_0))$ に属する $A$ 側の元も $g^{-1}$ で戻すわけにはいかず、やはり $f$ を使って $B$ へ送るしかない。この連鎖を $C_0 \xrightarrow{f} f(C_0) \xrightarrow{g} C_1 \xrightarrow{f} f(C_1) \xrightarrow{g} C_2 \to \cdots$ と反復して得られる[和集合](@def-02-04-general-union-intersection) $C = \bigcup_{n=0}^{\infty} C_n$ が、まさに**[最小不動点](@lem-05-03-knaster-tarski-powerset) $X_*$** に一致する（演習問題 3 で証明する）。対称に、$B \setminus f(A)$（「$A$ からの矢印 $f$ が届かない $B$ 側の元たち」）から $g$ と $f$ を交互にたどって得られる鎖（$B$ 側で始まる鎖）に属する **$A$ 側の元** に対しては、始点の $B$ 側の元が $f$ の[像](@def-03-02-image-and-preimage)に属さないため、本節の貼り合わせ構成では必ず $g_2^{-1}$ を使って戻すしかなく、どの[不動点](@lem-05-03-knaster-tarski-powerset) $M \subseteq A$ にも含まれない（選択の自由度はない）。一方、どちらの端点にも行き当たらない**両方向に無限に続く鎖**や**閉ループ**については、**各鎖（連結成分）ごとに一括して**「その鎖に属する $A$ 側の元をすべて $f$ で送る（$M$ に含める）」か「すべて $g_2^{-1}$ で戻す（$M$ から除く）」かを選ぶ自由度が残っている。[最小不動点](@lem-05-03-knaster-tarski-powerset) $X_*$ はこれら自由度のある無限鎖・閉ループの $A$ 側の元をすべて $g_2^{-1}$ で戻す選択（$A$ 側で始まる鎖の $A$ 側の元のみを $f$ で送る選択）、[最大不動点](@lem-05-03-knaster-tarski-powerset) $X^*$ はそれらをすべて $f$ で送る選択（$B$ 側で始まる鎖の $A$ 側の元のみを $g_2^{-1}$ で戻す選択）に対応している。

[べき集合上の単調写像の不動点定理](@lem-05-03-knaster-tarski-powerset)を経由した本節の主証明は、この「無限回の反復列 $C_n$ の存在（再帰定理）」や「軌道の4分類」をすべて1本の[不動点](@lem-05-03-knaster-tarski-powerset)議論に凝縮し、完全な厳密さと簡潔さを両立させている。
:::

![シュレーダー＝ベルンシュタインの定理における互いに素な和への分解と反復鎖による直感的理解](../../assets/figures/fig-05-03-schroder-bernstein.svg){#fig-05-03-schroder-bernstein}

<!-- FIGURE_SPEC
id: fig-05-03-schroder-bernstein
output: assets/figures/fig-05-03-schroder-bernstein.svg
type: svg
size: 960x450
description: |
  左右2パネル構成で、シュレーダー＝ベルンシュタインの定理の不動点による互いに素な和への分解と、反復鎖（ピンポン構造）の直感を視覚化する。
  左パネル「(a) 不動点 M = Γ(M) による互いに素な和への分解と全単射 h の貼り合わせ」:
    左に集合 A を表す縦長楕円、右に集合 B を表す縦長楕円を描く。
    A を上下2つの互いに素な領域に分けて示す：上側を青系網掛けの M、下側を緑系網掛けの A \ M = g(N)。
    B を上下2つの互いに素な領域に分けて示す：上側を青系網掛けの f(M)、下側を緑系網掛けの N = B \ f(M)。
    上側 M から f(M) へ太い青右向き矢印「f（全単射 f_1）」を描く。
    下側 N から g(N) へ細い灰左向き点線矢印「g（全単射 g_2）」と、それと逆向きの太い緑右向き矢印「g_2^{-1}（h の下側定義）」を描く。
    下部に式「h(a) = f(a) (a ∈ M),  g_2^{-1}(a) (a ∈ A \ M) ⇒ 全単射 h: A → B」を注記。
  右パネル「(b) 最小不動点 X_* の直感：反復鎖（ピンポン構造）」:
    左列に A の部分集合 C_0 = A \ g(B), C_1 = g(f(C_0)), C_2 = g(f(C_1)), … を上から縦にブロック配置し、右列に B の部分集合 f(C_0), f(C_1), f(C_2), … を配置する。
    C_0 ──f──▶ f(C_0) ──g──▶ C_1 ──f──▶ f(C_1) ──g──▶ C_2 ──f──▶ … とジグザグに進む青矢印（f）と橙破線矢印（g）を描く。
    C_0 の左側に「g の像の外（必ず f で送る）」と赤系ラベルを添え、C_0 ∪ C_1 ∪ C_2 ∪ … 全体を青い点線枠で囲んで「最小不動点 X_* = ⋃ C_n（f を使う領域）」と示す。
    最下段に残り領域 A \ X_* と B \ f(X_*) を緑枠で描き、「残りの元はすべて g^{-1} で一意に対応（安全に戻れる）」と注記。
labels:
  - "(a) 不動点 M による分解と貼り合わせ"
  - "(b) 最小不動点 X_* の反復鎖（ピンポン構造）"
  - "M"
  - "A \\ M = g(N)"
  - "f(M)"
  - "N = B \\ f(M)"
  - "h = f"
  - "h = g_2^{-1}"
  - "C_0 = A \\ g(B)"
  - "f(C_0)"
  - "C_1 = g(f(C_0))"
  - "f(C_1)"
  - "X_* = ⋃ C_n"
style_notes: "白背景、クリーンな学術図表スタイル。左パネルは M→f(M) を青、g(N)→N を緑で明瞭に色分けし、右パネルはジグザグのピンポン矢印が交差せず見やすいレイアウトにする。"
-->

[シュレーダー＝ベルンシュタインの定理](@thm-05-03-schroder-bernstein)における[互いに素](@def-02-02-union-intersection)な和への分解を @fig-05-03-schroder-bernstein の (a) に、反復鎖（ピンポン構造）の視覚的イメージを @fig-05-03-schroder-bernstein の (b) に示した。

---

### 濃度の基本性質と連続体濃度

ここまでの道具がすべて揃ったところで、最も重要な2つの[無限濃度](@def-05-03-cardinal-comparison)に標準的な記号を与え、集合演算と[濃度](@def-05-03-cardinal-comparison)の基本法則、そして実数集合 $\mathbb{R}$ が属する**連続体濃度**の世界を完全に解明しよう。

::: {#def-05-03-aleph0-and-continuum}
## 可算濃度 $\aleph_0$ と連続体濃度 $\mathfrak{c}$
以下の2つの標準記号を導入する（[濃度の大小比較の定義](@def-05-03-cardinal-comparison)の略記規約に従い、任意の[集合](@def-02-01-set-and-membership) $A$ に対して $\lvert A \rvert = \aleph_0$ は $A \approx \mathbb{N}$ を、$\lvert A \rvert \le \aleph_0$ は $\lvert A \rvert \le \lvert \mathbb{N} \rvert$ を意味するものとし、$\mathfrak{c}$ についても同様とする）。

1. **可算濃度（アレフ・ゼロ）:** 自然数全体の[集合](@def-02-01-set-and-membership) $\mathbb{N}$ の[濃度](@def-05-03-cardinal-comparison)を
   $$\aleph_0 = \lvert \mathbb{N} \rvert$$ {#eq-05-03-aleph0}
   と表記する（$\aleph$ はヘブライ文字のアレフ）。すなわち、$\lvert A \rvert = \aleph_0 \Leftrightarrow A$ は[可算無限集合](@def-05-01-countable-set)、$\lvert A \rvert \le \aleph_0 \Leftrightarrow A$ は[可算集合](@def-05-01-countable-set)である。
2. **連続体濃度:** 実数全体の[集合](@def-02-01-set-and-membership) $\mathbb{R}$ の[濃度](@def-05-03-cardinal-comparison)を
   $$\mathfrak{c} = \lvert \mathbb{R} \rvert$$ {#eq-05-03-continuum}
   と表記する（$\mathfrak{c}$ はフラクトゥール体の c で continuum に由来する）。
:::

5.2 節の[実数集合の非可算性](@thm-05-02-reals-uncountable)より $\mathbb{R}$ は[非可算集合](@def-05-01-countable-set)であり、しかも $\mathbb{N} \subseteq \mathbb{R}$ であるから、直ちに
$$\aleph_0 < \mathfrak{c}$$
が成り立つ。さらに $\mathfrak{c}$ が $\lvert \mathcal{P}(\mathbb{N}) \rvert = \lvert \{0, 1\}^{\mathbb{N}} \rvert$ に厳密に一致すること、そして $\mathbb{R}^n$ や $\mathbb{R}^{\mathbb{N}}$ まで同じ[連続体濃度](@def-05-03-aleph0-and-continuum) $\mathfrak{c}$ に収まることを鮮やかに導くため、まず集合演算における[濃度](@def-05-03-cardinal-comparison)の単調性と[配置集合](@def-03-01-set-of-maps)の指数法則を証明しておこう。

::: {#prp-05-03-cardinal-monotonicity-and-laws}
## 集合演算における濃度の単調性と指数法則
任意の[集合](@def-02-01-set-and-membership) $A, A', B, B', C$ に対し、以下が成り立つ。

1. **単調性:** $\lvert A \rvert \le \lvert A' \rvert$ かつ $\lvert B \rvert \le \lvert B' \rvert$ であると仮定する。このとき次が成り立つ。
   * **(i) [互いに素](@def-02-02-union-intersection)な[和集合](@def-02-02-union-intersection):** $A \cap B = \emptyset$ かつ $A' \cap B' = \emptyset$ ならば、$\lvert A \cup B \rvert \le \lvert A' \cup B' \rvert$。
   * **(ii) [直積集合](@def-02-03-cartesian-product):** $\lvert A \times B \rvert \le \lvert A' \times B' \rvert$。
   * **(iii) [べき集合](@def-02-03-power-set):** $\lvert \mathcal{P}(A) \rvert \le \lvert \mathcal{P}(A') \rvert$。
   * **(iv) [配置集合](@def-03-01-set-of-maps):** **$A' = \emptyset$ または $B' \neq \emptyset$** であるならば、$\lvert B^A \rvert \le \lvert (B')^{A'} \rvert$。
2. **[配置集合](@def-03-01-set-of-maps)の指数法則:** 任意の[集合](@def-02-01-set-and-membership) $A, B, C$ に対し、以下の[対等関係](@def-05-01-equinumerosity)（したがって[濃度](@def-05-03-cardinal-comparison)の等式）が成り立つ。
   * **(i) 和の指数法則:** $A \cap B = \emptyset$ ならば、
     $$C^{A \cup B} \approx C^A \times C^B$$ {#eq-05-03-exp-sum}
   * **(ii) べきのべき（カリー化）:**
     $$(C^B)^A \approx C^{A \times B}$$ {#eq-05-03-exp-currying}
   * **(iii) 積のべき:**
     $$(B \times C)^A \approx B^A \times C^A$$ {#eq-05-03-exp-product}
:::

::: {.proof}
**(1)** 仮定より[単射](@def-03-03-injective-surjective-bijective) $f: A \to A'$ および[単射](@def-03-03-injective-surjective-bijective) $g: B \to B'$ が存在する。

* **(i)** [包含写像](@def-03-01-basic-maps) $\iota_{A'}: A' \to A' \cup B'$、$\iota_{B'}: B' \to A' \cup B'$ と[合成](@def-03-03-composition)し、[互いに素](@def-02-02-union-intersection)な[和集合](@def-02-02-union-intersection) $A \cup B$ 上で[写像の貼り合わせ](@prp-03-01-gluing-maps)により
  $$h: A \cup B \to A' \cup B', \qquad h(x) = \begin{cases} f(x) & (x \in A) \\ g(x) & (x \in B) \end{cases}$$
  を定める。任意の $x_1, x_2 \in A \cup B$ に対し $h(x_1) = h(x_2)$ と仮定する。$x_1 \in A$ かつ $x_2 \in B$ ならば $h(x_1) = f(x_1) \in A'$ かつ $h(x_2) = g(x_2) \in B'$ となり $A' \cap B' = \emptyset$ に[矛盾](@def-01-02-tautology-contradiction)する（逆も同様）。よって「$x_1, x_2 \in A$」または「$x_1, x_2 \in B$」であり、それぞれの[単射性](@def-03-03-injective-surjective-bijective)より $x_1 = x_2$ を得る。よって $h$ は[単射](@def-03-03-injective-surjective-bijective)であり $\lvert A \cup B \rvert \le \lvert A' \cup B' \rvert$。
* **(ii)** [写像](@def-03-01-map) $\Psi: A \times B \to A' \times B'$ を $\Psi(a, b) = \bigl(f(a), g(b)\bigr)$ と定める。$\Psi(a_1, b_1) = \Psi(a_2, b_2)$ ならば[順序対の相等条件](@thm-02-03-ordered-pair-equality)より $f(a_1) = f(a_2)$ かつ $g(b_1) = g(b_2)$、$f, g$ の[単射性](@def-03-03-injective-surjective-bijective)より $a_1 = a_2$ かつ $b_1 = b_2$、すなわち $(a_1, b_1) = (a_2, b_2)$ を得る。よって $\Psi$ は[単射](@def-03-03-injective-surjective-bijective)であり $\lvert A \times B \rvert \le \lvert A' \times B' \rvert$。
* **(iii)** [写像](@def-03-01-map) $\widehat{f}: \mathcal{P}(A) \to \mathcal{P}(A')$ を[部分集合の像](@def-03-02-image-and-preimage) $\widehat{f}(S) = f(S)$ で定める。$\widehat{f}(S_1) = \widehat{f}(S_2)$、すなわち $f(S_1) = f(S_2)$ と仮定すると、$f$ が[単射](@def-03-03-injective-surjective-bijective)であることから[像と逆像による単射の特徴づけ](@prp-03-03-image-preimage-characterization)を用いて
  $$S_1 = f^{-1}\bigl(f(S_1)\bigr) = f^{-1}\bigl(f(S_2)\bigr) = S_2$$
  を得る。よって $\widehat{f}$ は[単射](@def-03-03-injective-surjective-bijective)であり $\lvert \mathcal{P}(A) \rvert \le \lvert \mathcal{P}(A') \rvert$。
* **(iv)** $A = \emptyset$ の場合と $A \neq \emptyset$ の場合に分ける。
  * **$A = \emptyset$ のとき:** $B^\emptyset = \{(\emptyset, B, \emptyset)\}$ は[空写像](@prp-03-01-boundary-maps)ただ1元からなる単元集合である（[空写像の存在と一意性](@prp-03-01-boundary-maps)）。一方、仮定「$A' = \emptyset$ または $B' \neq \emptyset$」より、$A' = \emptyset$ なら[空写像](@prp-03-01-boundary-maps) $(\emptyset, B', \emptyset) \in (B')^{A'}$ が存在し、$B' \neq \emptyset$ ならある $b'_0 \in B'$ に対する[定値写像](@def-03-01-basic-maps) $c_{b'_0} \in (B')^{A'}$ が存在する。したがっていずれにせよ $(B')^{A'} \neq \emptyset$ であり、元 $w_0 \in (B')^{A'}$ を1つ固定して $(\emptyset, B, \emptyset) \mapsto w_0$ と定めれば[単射](@def-03-03-injective-surjective-bijective) $B^\emptyset \to (B')^{A'}$ を得る。
  * **$A \neq \emptyset$ のとき:** $f: A \to A'$ は[単射](@def-03-03-injective-surjective-bijective)かつ $A \neq \emptyset$ であるから、[左逆写像と単射の関係](@prp-03-03-one-sided-inverses)により[左逆写像](@def-03-03-inverses) $r: A' \to A$（$r \circ f = \mathrm{id}_A$）が存在する。[写像](@def-03-01-map) $\Theta: B^A \to (B')^{A'}$ を
    $$\Theta(u) = g \circ u \circ r \qquad (u \in B^A)$$
    と定める（$B = \emptyset$ のときは $B^A = \emptyset$ ゆえ[空写像](@prp-03-01-boundary-maps) $\emptyset \to (B')^{A'}$ となり自動的に[単射](@def-03-03-injective-surjective-bijective)）。任意の $u_1, u_2 \in B^A$ に対し $\Theta(u_1) = \Theta(u_2)$、すなわち $g \circ u_1 \circ r = g \circ u_2 \circ r$ と仮定すると、右から $f$ を[合成](@def-03-03-composition)して[合成写像の結合法則と単位律](@prp-03-03-composition-basic)から
    $$g \circ u_1 = g \circ u_1 \circ \mathrm{id}_A = g \circ u_1 \circ (r \circ f) = g \circ u_2 \circ (r \circ f) = g \circ u_2$$
    を得る。したがって任意の $a \in A$ に対し $g(u_1(a)) = g(u_2(a))$ であり、$g$ の[単射性](@def-03-03-injective-surjective-bijective)から $u_1(a) = u_2(a)$ である。よって[写像の相等条件](@prp-03-01-map-equality)より $u_1 = u_2$ であり、$\Theta$ は[単射](@def-03-03-injective-surjective-bijective)である。

**(2)**

* **(i)（和の指数法則）:** $A \cap B = \emptyset$ とする。[写像](@def-03-01-map) $\Phi: C^{A \cup B} \to C^A \times C^B$ を[制限写像](@def-03-01-restriction-and-extension)によって $\Phi(h) = (h|_A,\; h|_B)$ と定める。一方、任意の $(u, v) \in C^A \times C^B$ に対し、$A \cap B = \emptyset$ ゆえ[共通部分](@def-02-02-union-intersection)上での一致条件が[空虚な真](@prp-02-01-vacuous-quantifiers)として成り立つため、[写像の貼り合わせ](@prp-03-01-gluing-maps)により $h|_A = u$ かつ $h|_B = v$ を満たす[写像](@def-03-01-map) $h \in C^{A \cup B}$ がただ一つ存在する。この唯一の $h$ を $\Psi(u, v)$ と定める。定義より任意の $(u, v) \in C^A \times C^B$ に対し $(\Phi \circ \Psi)(u, v) = (\Psi(u, v)|_A, \Psi(u, v)|_B) = (u, v)$ であり、任意の $h \in C^{A \cup B}$ に対し $h$ 自身が $(h|_A, h|_B)$ の共通拡張ゆえ一意性から $(\Psi \circ \Phi)(h) = h$ である。よって[逆写像の存在と一意性](@thm-03-03-inverse-existence-uniqueness)により $\Phi$ は[全単射](@def-03-03-injective-surjective-bijective)であり $C^{A \cup B} \approx C^A \times C^B$ を得る。
* **(ii)（カリー化）:** [写像](@def-03-01-map) $\Phi: (C^B)^A \to C^{A \times B}$ および $\Psi: C^{A \times B} \to (C^B)^A$ を次のように定める。
  * 任意の $F \in (C^B)^A$ に対し、[写像](@def-03-01-map) $\Phi(F): A \times B \to C$ を $\bigl(\Phi(F)\bigr)(a, b) = \bigl(F(a)\bigr)(b)$（$(a, b) \in A \times B$）で定める（$A = \emptyset$ または $B = \emptyset$ のときは $A \times B = \emptyset$ ゆえ $\Phi(F)$ は唯一の[空写像](@prp-03-01-boundary-maps) $(\emptyset, C, \emptyset) \in C^\emptyset$ となる）。
  * 任意の $h \in C^{A \times B}$ に対し、各 $a \in A$ ごとに[写像](@def-03-01-map) $h_a: B \to C$ を $h_a(b) = h(a, b)$（$b \in B$）で定め（$B = \emptyset$ のときは $h_a = (\emptyset, C, \emptyset) \in C^\emptyset$）、[写像](@def-03-01-map) $\Psi(h): A \to C^B$ を $\bigl(\Psi(h)\bigr)(a) = h_a$（$a \in A$）で定める（$A = \emptyset$ のときは $\Psi(h)$ は唯一の[空写像](@prp-03-01-boundary-maps) $(\emptyset, C^B, \emptyset) \in (C^B)^\emptyset$ となる）。

  任意の $h \in C^{A \times B}$ に対し、任意の $(a, b) \in A \times B$ で $\bigl((\Phi \circ \Psi)(h)\bigr)(a, b) = \bigl((\Psi(h))(a)\bigr)(b) = h_a(b) = h(a, b)$ が成り立つ（$A \times B = \emptyset$ のときは[空虚な真](@prp-02-01-vacuous-quantifiers)）から、[写像の相等条件](@prp-03-01-map-equality)より $\Phi \circ \Psi = \mathrm{id}_{C^{A \times B}}$ である。逆に任意の $F \in (C^B)^A$ に対し、任意の $a \in A$ と任意の $b \in B$ で $\bigl(((\Psi \circ \Phi)(F))(a)\bigr)(b) = \bigl(\Phi(F)\bigr)(a, b) = \bigl(F(a)\bigr)(b)$ が成り立つ（$B = \emptyset$ のときは両者とも唯一の[空写像](@prp-03-01-boundary-maps) $(\emptyset, C, \emptyset)$ として一致し、$A = \emptyset$ のときは両者とも唯一の[空写像](@prp-03-01-boundary-maps) $(\emptyset, C^B, \emptyset)$ として一致する）から、[写像の相等条件](@prp-03-01-map-equality)より $(\Psi \circ \Phi)(F) = F$、すなわち $\Psi \circ \Phi = \mathrm{id}_{(C^B)^A}$ である。よって[逆写像の存在と一意性](@thm-03-03-inverse-existence-uniqueness)により $\Phi$ は[全単射](@def-03-03-injective-surjective-bijective)であり $(C^B)^A \approx C^{A \times B}$ を得る。
* **(iii)（積のべき）:** [射影](@def-03-01-basic-maps) $\pi_1: B \times C \to B$、$\pi_2: B \times C \to C$ を用いて、[写像](@def-03-01-map) $\Theta: (B \times C)^A \to B^A \times C^A$ を $\Theta(h) = (\pi_1 \circ h,\; \pi_2 \circ h)$ と定める。逆向きに、任意の $(u, v) \in B^A \times C^A$ に対し[写像](@def-03-01-map) $\Xi(u, v): A \to B \times C$ を $\bigl(\Xi(u, v)\bigr)(a) = \bigl(u(a), v(a)\bigr)$（$a \in A$；$A = \emptyset$ のときは[空写像](@prp-03-01-boundary-maps)）で定める。すると任意の $h \in (B \times C)^A$ と任意の $a \in A$ に対し $\bigl((\Xi \circ \Theta)(h)\bigr)(a) = \bigl(\pi_1(h(a)), \pi_2(h(a))\bigr) = h(a)$、また任意の $(u, v) \in B^A \times C^A$ に対し $(\Theta \circ \Xi)(u, v) = (u, v)$ が成り立つ（$A = \emptyset$ のときは[空写像の存在と一意性](@prp-03-01-boundary-maps)より両辺一致する）。よって[逆写像の存在と一意性](@thm-03-03-inverse-existence-uniqueness)により $\Theta$ は[全単射](@def-03-03-injective-surjective-bijective)であり $(B \times C)^A \approx B^A \times C^A$ を得る。
:::

いよいよ本節のクライマックス——5.2 節の予告をすべて回収し、[シュレーダー＝ベルンシュタインの定理](@thm-05-03-schroder-bernstein)と[指数法則](@prp-05-03-cardinal-monotonicity-and-laws)を用いて**[連続体濃度](@def-05-03-aleph0-and-continuum) $\mathfrak{c}$** の驚くべき広がりを証明しよう。

::: {.callout-note}
## 前提の補足：有理数の稠密性
実数 $x$ を有理数の下切片 $\{q \in \mathbb{Q} \mid q < x\}$ で区別するために、高校数学・初等解析学の基本性質である**有理数の稠密性**（「任意の2実数 $x < y$ の間には必ず有理数 $q$ が存在する」）を用いる。これは実数のアルキメデス性（任意の実数に対しそれより大きい自然数が存在する）と床関数 $\lfloor \cdot \rfloor$（任意の実数 $t$ に対し $\lfloor t \rfloor \in \mathbb{Z}$ かつ $\lfloor t \rfloor \le t < \lfloor t \rfloor + 1$）から次のように直ちに確認できる。

$x < y$ とすると $y - x > 0$ ゆえ、$\frac{1}{y - x} < m$（すなわち $m(y - x) > 1$）を満たす自然数 $m \in \mathbb{N}$ を1つとれる。整数 $k = \lfloor mx \rfloor + 1 \in \mathbb{Z}$ とおけば、
$$mx < \lfloor mx \rfloor + 1 = k \le mx + 1 < mx + m(y - x) = my$$
が成り立つから、$m > 0$ で割って $q = \frac{k}{m} \in \mathbb{Q}$ とおくと **$x < q < y$** を得る。
:::

::: {#thm-05-03-continuum-cardinality}
## 連続体濃度 $\mathfrak{c}$ の基本等式と代表例
以下の[集合](@def-02-01-set-and-membership)はいずれも**[連続体濃度](@def-05-03-aleph0-and-continuum) $\mathfrak{c} = \lvert \mathbb{R} \rvert$** をもつ（すなわち、互いにすべて[対等](@def-05-01-equinumerosity)である）。

1. **実数集合・2値無限列・自然数の[べき集合](@def-02-03-power-set):**
   $$\mathbb{R} \approx \{0, 1\}^{\mathbb{N}} \approx \mathcal{P}(\mathbb{N})$$ {#eq-05-03-continuum-powerset}
2. **すべての非退化区間および半直線:** 任意の実数 $a < b$ に対し、開区間 $(a, b)$、半開区間 $[a, b)$・$(a, b]$、閉区間 $[a, b]$、および半直線 $(a, \infty), [a, \infty), (-\infty, b), (-\infty, b]$ はすべて $\mathbb{R}$ と[対等](@def-05-01-equinumerosity)である。
3. **有限次元ユークリッド空間および数列空間:**
   * 任意の次元 $n \in \mathbb{N}$ に対し、$\mathbb{R}^n \approx \mathbb{R}$（特に平面 $\mathbb{R}^2$ と直線 $\mathbb{R}$ は[対等](@def-05-01-equinumerosity)である）。
   * 自然数列空間 $\mathbb{N}^{\mathbb{N}}$ および実数列空間 $\mathbb{R}^{\mathbb{N}}$ に対し、$\mathbb{N}^{\mathbb{N}} \approx \mathbb{R}^{\mathbb{N}} \approx \mathbb{R}$。
4. **[可算部分集合](@def-05-01-countable-set)を除いた実数集合:** $\mathbb{R}$ の任意の[可算部分集合](@def-05-01-countable-set) $C \subseteq \mathbb{R}$ に対し、
   $$\mathbb{R} \setminus C \approx \mathbb{R}$$ {#eq-05-03-reals-minus-countable}
   が成り立つ。特に、無理数集合 $\mathbb{R} \setminus \mathbb{Q}$ は[連続体濃度](@def-05-03-aleph0-and-continuum) $\mathfrak{c}$ をもつ。
:::

::: {.proof}
**(1)** すでに[べき集合と2値配置集合の対等性](@prp-05-02-powerset-and-binary-maps)より $\mathcal{P}(\mathbb{N}) \approx \{0, 1\}^{\mathbb{N}}$ であるから、[シュレーダー＝ベルンシュタインの定理](@thm-05-03-schroder-bernstein)を用いるために、$\lvert \{0, 1\}^{\mathbb{N}} \rvert \le \lvert \mathbb{R} \rvert$ および $\lvert \mathbb{R} \rvert \le \lvert \mathcal{P}(\mathbb{N}) \rvert$ の2つの不等式を示せばよい。

* **($\lvert \{0, 1\}^{\mathbb{N}} \rvert \le \lvert \mathbb{R} \rvert$):** [2値無限列から開区間への単射の構成](@lem-05-02-binary-to-interval-injection)により[単射](@def-03-03-injective-surjective-bijective) $\Phi: \{0, 1\}^{\mathbb{N}} \to (0, 1)$ が存在する。[包含写像](@def-03-01-basic-maps) $\iota: (0, 1) \to \mathbb{R}$ も[単射](@def-03-03-injective-surjective-bijective)であるから、[合成写像](@def-03-03-composition) $\iota \circ \Phi: \{0, 1\}^{\mathbb{N}} \to \mathbb{R}$ は[単射](@def-03-03-injective-surjective-bijective)（[単射の合成](@thm-03-03-composition-inj-surj)）であり、$\lvert \{0, 1\}^{\mathbb{N}} \rvert \le \lvert \mathbb{R} \rvert$ を得る。
* **($\lvert \mathbb{R} \rvert \le \lvert \mathcal{P}(\mathbb{N}) \rvert$):** [写像](@def-03-01-map) $\Delta: \mathbb{R} \to \mathcal{P}(\mathbb{Q})$ を、各実数 $x \in \mathbb{R}$ に有理数の下切片（デデキント切断の左組）
  $$\Delta(x) = \{q \in \mathbb{Q} \mid q < x\} \subseteq \mathbb{Q}$$
  を対応させる規則として定める（well-defined）。$\Delta$ が[単射](@def-03-03-injective-surjective-bijective)であることを[対偶](@thm-01-02-contrapositive)で示す。任意の $x, y \in \mathbb{R}$ に対し $x \neq y$ と仮定すると、$(\mathbb{R}, \le)$ の[全順序性](@def-04-04-total-order-and-chain)より一般性を失わず $x < y$ としてよい。有理数の稠密性（直前の補足）より $x < q < y$ を満たす有理数 $q \in \mathbb{Q}$ が存在する。すると $q < y$ ゆえ $q \in \Delta(y)$ である一方、$q > x$ ゆえ $q \notin \Delta(x)$ であるから、[外延性の原理](@def-02-01-set-equality)より $\Delta(x) \neq \Delta(y)$ を得る。よって $\Delta: \mathbb{R} \to \mathcal{P}(\mathbb{Q})$ は[単射](@def-03-03-injective-surjective-bijective)であり、$\lvert \mathbb{R} \rvert \le \lvert \mathcal{P}(\mathbb{Q}) \rvert$ である。

  ここで[有理数全体の可算無限性](@thm-05-01-finite-ops-and-Q)より $\mathbb{Q} \approx \mathbb{N}$ であるから、[べき集合と対等の整合性](@prp-05-01-equinumerosity-properties)により $\mathcal{P}(\mathbb{Q}) \approx \mathcal{P}(\mathbb{N})$ である。したがって[濃度の大小比較と対等の整合性](@prp-05-03-comparison-basic-properties)より $\lvert \mathbb{R} \rvert \le \lvert \mathcal{P}(\mathbb{N}) \rvert = \lvert \{0, 1\}^{\mathbb{N}} \rvert$ を得る。

以上より $\lvert \{0, 1\}^{\mathbb{N}} \rvert \le \lvert \mathbb{R} \rvert$ かつ $\lvert \mathbb{R} \rvert \le \lvert \{0, 1\}^{\mathbb{N}} \rvert$ が成り立つから、[シュレーダー＝ベルンシュタインの定理](@thm-05-03-schroder-bernstein)により $\mathbb{R} \approx \{0, 1\}^{\mathbb{N}} \approx \mathcal{P}(\mathbb{N})$ を得る。

**(2)** 任意の実数 $a < b$ に対し、5.1 節の @exm-05-01-cardinality-examples の (2) で証明した[全単射](@def-03-03-injective-surjective-bijective) $f(x) = \ln\frac{x}{1 - x}$ により $(0, 1) \approx \mathbb{R}$、さらに 5.2 節の[実数集合の非可算性](@thm-05-02-reals-uncountable)の証明で構成した1次関数 $\ell(x) = a + (b - a)x$ により $(0, 1) \approx (a, b)$ であるから、[対等の推移律](@prp-05-01-equinumerosity-properties)より $(a, b) \approx \mathbb{R}$ である。

いま $J$ を $[a, b), (a, b], [a, b], (a, \infty), [a, \infty), (-\infty, b), (-\infty, b]$ のいずれとしても、$a < b$ より[包含列](@def-02-01-subset)
$$(a, b) \subseteq J \subseteq \mathbb{R}$$
が成り立つ（単独の $b \in \mathbb{R}$ に対する半直線 $(-\infty, b), (-\infty, b]$ でも $b - 1 < b$ ととれば $(b - 1, b) \subseteq J \subseteq \mathbb{R}$ を得る）。両端が $(a, b) \approx \mathbb{R}$ であるから、[濃度の挟み撃ちの原理](@cor-05-03-bernstein-consequences)により直ちに $J \approx \mathbb{R}$ を得る。

**(3)**

* **($\mathbb{R}^n \approx \mathbb{R}$):** まず $n = 2$ の場合を示す。正の偶数全体 $E = 2\mathbb{N}$ と正の奇数全体 $O = 2\mathbb{N} - 1$ は $E \cap O = \emptyset,\; E \cup O = \mathbb{N}$ を満たし、[全単射](@def-03-03-injective-surjective-bijective) $k \mapsto 2k$ および $k \mapsto 2k - 1$ により $E \approx \mathbb{N}$ かつ $O \approx \mathbb{N}$ である。したがって (1)、[和の指数法則](@prp-05-03-cardinal-monotonicity-and-laws)、および[直積・配置集合と対等の整合性](@prp-05-01-equinumerosity-properties)と[推移律](@def-04-01-fundamental-properties)から、
  $$\mathbb{R}^2 = \mathbb{R} \times \mathbb{R} \approx \{0, 1\}^{\mathbb{N}} \times \{0, 1\}^{\mathbb{N}} \approx \{0, 1\}^E \times \{0, 1\}^O \approx \{0, 1\}^{E \cup O} = \{0, 1\}^{\mathbb{N}} \approx \mathbb{R}$$
  を得る。一般の $n \in \mathbb{N}$ については[数学的帰納法](@prp-01-04-mathematical-induction)で従う：$n = 1$ では $\mathbb{R}^1 = \mathbb{R}$ であり、$n = k$ で $\mathbb{R}^k \approx \mathbb{R}$ ならば $\mathbb{R}^{k+1} = \mathbb{R}^k \times \mathbb{R} \approx \mathbb{R} \times \mathbb{R} = \mathbb{R}^2 \approx \mathbb{R}$ である。
* **($\mathbb{R}^{\mathbb{N}} \approx \mathbb{N}^{\mathbb{N}} \approx \mathbb{R}$):** まず (1)、[べきのべきの指数法則](@prp-05-03-cardinal-monotonicity-and-laws)、[自然数の順序対全体の可算無限性](@prp-05-01-Z-and-NxN-countable)（$\mathbb{N} \times \mathbb{N} \approx \mathbb{N}$）、および[配置集合と対等の整合性](@prp-05-01-equinumerosity-properties)により、
  $$\mathbb{R}^{\mathbb{N}} \approx \bigl(\{0, 1\}^{\mathbb{N}}\bigr)^{\mathbb{N}} \approx \{0, 1\}^{\mathbb{N} \times \mathbb{N}} \approx \{0, 1\}^{\mathbb{N}} \approx \mathbb{R}$$
  を得る。次に、$\lvert \{0, 1\} \rvert \le \lvert \mathbb{N} \rvert \le \lvert \mathbb{R} \rvert$（$\{0, 1\} \approx \{1, 2\} \subseteq \mathbb{N} \subseteq \mathbb{R}$）および $\mathbb{N} \neq \emptyset,\; \mathbb{R} \neq \emptyset$ に対し、[配置集合の濃度の単調性](@prp-05-03-cardinal-monotonicity-and-laws)を適用すると、
  $$\lvert \{0, 1\}^{\mathbb{N}} \rvert \le \lvert \mathbb{N}^{\mathbb{N}} \rvert \le \lvert \mathbb{R}^{\mathbb{N}} \rvert$$
  が成り立つ。両端が $\lvert \{0, 1\}^{\mathbb{N}} \rvert = \lvert \mathbb{R}^{\mathbb{N}} \rvert = \lvert \mathbb{R} \rvert$ であるから、[濃度の挟み撃ちの原理](@cor-05-03-bernstein-consequences)により $\mathbb{N}^{\mathbb{N}} \approx \mathbb{R}$ を得る。

**(4)** $C \subseteq \mathbb{R}$ を任意の[可算部分集合](@def-05-01-countable-set)とする。[包含関係](@def-02-01-subset) $\mathbb{R} \setminus C \subseteq \mathbb{R}$ より $\lvert \mathbb{R} \setminus C \rvert \le \lvert \mathbb{R} \rvert$ は明らかであるから、逆向きの不等式 $\lvert \mathbb{R} \rvert \le \lvert \mathbb{R} \setminus C \rvert$ を示せば[シュレーダー＝ベルンシュタインの定理](@thm-05-03-schroder-bernstein)より結論を得る。

(3) より $\mathbb{R} \approx \mathbb{R}^2 = \mathbb{R} \times \mathbb{R}$ であるから、[全単射](@def-03-03-injective-surjective-bijective) $\psi: \mathbb{R} \to \mathbb{R} \times \mathbb{R}$ を1つ固定する。[第1射影](@def-03-01-basic-maps) $\pi_1: \mathbb{R} \times \mathbb{R} \to \mathbb{R}$ との[合成](@def-03-03-composition)による[像](@def-03-02-image-and-preimage) $S = (\pi_1 \circ \psi)(C) \subseteq \mathbb{R}$ を考える。$\pi_1 \circ \psi: \mathbb{R} \to \mathbb{R}$ の[定義域](@def-03-01-map)を $C$ に[制限](@def-03-01-restriction-and-extension)し、さらに[終域](@def-03-01-map)を[値域](@def-03-01-map) $S$ に絞った[写像](@def-03-01-map) $q: C \to S,\; c \mapsto (\pi_1 \circ \psi)(c)$ は[全射](@def-03-03-injective-surjective-bijective)であり $C$ は[可算集合](@def-05-01-countable-set)であるから、[可算集合の全射像の可算性](@thm-05-01-countable-characterizations)により $S$ は[可算集合](@def-05-01-countable-set)である。一方、$\mathbb{R}$ は[非可算集合](@def-05-01-countable-set)（[実数集合の非可算性](@thm-05-02-reals-uncountable)）であるから $S \neq \mathbb{R}$、すなわち $\mathbb{R} \setminus S \neq \emptyset$ である。よってある実数 $x_0 \in \mathbb{R} \setminus S$ が存在する。

このとき、任意の $y \in \mathbb{R}$ に対して $(x_0, y) \notin \psi(C)$ である（実際、もしある $c \in C$ で $\psi(c) = (x_0, y)$ ならば $x_0 = \pi_1(\psi(c)) \in S$ となり[矛盾](@def-01-02-tautology-contradiction)する）。$\psi$ は[全単射](@def-03-03-injective-surjective-bijective)であるから、任意の $y \in \mathbb{R}$ に対し $\psi^{-1}(x_0, y) \in \mathbb{R} \setminus C$ が成り立つ。したがって[写像](@def-03-01-map)
$$j: \mathbb{R} \to \mathbb{R} \setminus C, \qquad j(y) = \psi^{-1}(x_0, y)$$
は well-defined であり、さらに $j(y_1) = j(y_2) \Rightarrow (x_0, y_1) = \psi(j(y_1)) = \psi(j(y_2)) = (x_0, y_2) \Rightarrow y_1 = y_2$（[順序対の相等条件](@thm-02-03-ordered-pair-equality)）より**[単射](@def-03-03-injective-surjective-bijective)**である。ゆえに $\lvert \mathbb{R} \rvert \le \lvert \mathbb{R} \setminus C \rvert$ を得、[シュレーダー＝ベルンシュタインの定理](@thm-05-03-schroder-bernstein)より $\mathbb{R} \setminus C \approx \mathbb{R}$ が証明された。特に有理数集合 $\mathbb{Q}$ は[可算集合](@def-05-01-countable-set)（[有理数全体の可算無限性](@thm-05-01-finite-ops-and-Q)）であるから、無理数集合は $\mathbb{R} \setminus \mathbb{Q} \approx \mathbb{R}$ である（同様に 5.2 節演習問題 5 の実代数的数全体 $\mathbb{A}_{\mathbb{R}}$ も[可算集合](@def-05-01-countable-set)ゆえ、超越数全体も $\mathbb{R} \setminus \mathbb{A}_{\mathbb{R}} \approx \mathbb{R}$ である）。
:::

::: {.callout-note}
## 補足：濃度の算術（和・積・べき）のまとめ
[対等と演算の整合性](@prp-05-01-equinumerosity-properties)および[単調性と指数法則](@prp-05-03-cardinal-monotonicity-and-laws)を土台にすると、[集合](@def-02-01-set-and-membership)の[濃度](@def-05-03-cardinal-comparison)に対して**和・積・べき**の3つの演算を次のように自然に書き表せる（[互いに素](@def-02-02-union-intersection)でない $A, B$ の和には直和 $A \sqcup B = (A \times \{0\}) \cup (B \times \{1\})$ を用いる）。
$$\lvert A \rvert + \lvert B \rvert = \lvert A \sqcup B \rvert, \qquad \lvert A \rvert \cdot \lvert B \rvert = \lvert A \times B \rvert, \qquad \lvert B \rvert^{\lvert A \rvert} = \lvert B^A \rvert$$
この記法を用いると、第5章全体で証明した主な結果とその応用は次のような印象的な公式群として整理される。

* **[可算濃度](@def-05-03-aleph0-and-continuum) $\aleph_0$ の計算:** 任意の $n \in \mathbb{N}$ に対し、
  $$n + \aleph_0 = \aleph_0, \qquad \aleph_0 + \aleph_0 = \aleph_0, \qquad n \cdot \aleph_0 = \aleph_0, \qquad \aleph_0 \cdot \aleph_0 = \aleph_0, \qquad \aleph_0^n = \aleph_0$$
* **[連続体濃度](@def-05-03-aleph0-and-continuum) $\mathfrak{c}$ と指数計算:** 任意の $n \in \mathbb{N}$ に対し、
  $$2^{\aleph_0} = \aleph_0^{\aleph_0} = \mathfrak{c}^{\aleph_0} = \mathfrak{c}, \qquad \aleph_0 + \mathfrak{c} = \mathfrak{c} + \mathfrak{c} = \aleph_0 \cdot \mathfrak{c} = \mathfrak{c} \cdot \mathfrak{c} = \mathfrak{c}^n = \mathfrak{c}$$
* **[カントールの定理](@thm-05-02-cantors-theorem)による上昇:** 任意の[集合](@def-02-01-set-and-membership) $A$ に対し $\lvert A \rvert < 2^{\lvert A \rvert} = \lvert \mathcal{P}(A) \rvert$ であり、特に
  $$0 < 1 < 2 < \cdots < \aleph_0 < \mathfrak{c} = 2^{\aleph_0} < 2^{\mathfrak{c}} = \mathfrak{c}^{\mathfrak{c}} = \lvert \mathbb{R}^{\mathbb{R}} \rvert < 2^{2^{\mathfrak{c}}} < \cdots$$
  という終わりなき階層が連なる。
:::

::: {.callout-note}
## コラム：濃度の比較可能性（第6章への予告）と連続体仮説
本節で証明した[シュレーダー＝ベルンシュタインの定理](@thm-05-03-schroder-bernstein)によって、[濃度の大小関係](@def-05-03-cardinal-comparison) $\le$ は[反射律](@def-04-01-fundamental-properties)・[反対称律](@def-04-01-fundamental-properties)・[推移律](@def-04-01-fundamental-properties)を満たす**[半順序](@def-04-04-partial-order)**であることが確定した（[濃度の商集合の半順序性](@cor-05-03-bernstein-consequences)）。ここで、2つの歴史的な大問題が自然に姿を現す。

1. **[濃度](@def-05-03-cardinal-comparison)の比較可能性（[全順序性](@def-04-04-total-order-and-chain)・三分律）と選択公理（第6章 6.3 節へ）:**
   任意の2つの[集合](@def-02-01-set-and-membership) $A, B$ に対し、つねに「$\lvert A \rvert \le \lvert B \rvert$ または $\lvert B \rvert \le \lvert A \rvert$」が成り立つか（[同値](@def-01-01-biconditional)に、「$\lvert A \rvert < \lvert B \rvert$」「$\lvert A \rvert = \lvert B \rvert$」「$\lvert B \rvert < \lvert A \rvert$」のちょうど1つが成り立つか）？
   意外なことに、この**[濃度](@def-05-03-cardinal-comparison)の比較可能性定理**は選択公理を含まない公理系 ZF からは証明できず、実は**選択公理および整列可能定理と[論理的に同値](@def-01-02-logical-equivalence)**である（ハルトークスの定理を鍵として、第6章 6.3 節で厳密に証明する）。本節で扱った[集合](@def-02-01-set-and-membership)どうしがきれいに比較できたのは、それらが $\mathbb{N}$ や $\mathcal{P}(\mathbb{N})$ などの具体的な構造を介して[単射](@def-03-03-injective-surjective-bijective)を明示できたからにほかならない。

2. **連続体仮説（Continuum Hypothesis, CH）:**
   私たちは $\aleph_0 < \mathfrak{c}$ すなわち $\lvert \mathbb{N} \rvert < \lvert \mathbb{R} \rvert$ を証明した。では、**$\mathbb{N}$ と $\mathbb{R}$ の中間の[濃度](@def-05-03-cardinal-comparison)をもつ[集合](@def-02-01-set-and-membership)**——すなわち $\aleph_0 < \lvert A \rvert < \mathfrak{c}$ を満たす[集合](@def-02-01-set-and-membership) $A$（たとえば $\mathbb{R}$ の[部分集合](@def-02-01-subset)）——は存在するだろうか？
   「そのような中間の[濃度](@def-05-03-cardinal-comparison)は存在しない（つまり $\mathfrak{c} = 2^{\aleph_0}$ は $\aleph_0$ のすぐ次の[無限濃度](@def-05-03-cardinal-comparison)である）」という予想が、カントールが提唱しヒルベルトの第1問題にも掲げられた**連続体仮説（CH）**である。20世紀数学の最も劇的な成果の1つとして、クルト・ゲーデル（1940 年）が「ZF が無矛盾ならば ZFC＋CH も無矛盾である」ことを、ポール・コーエン（1963 年）が「ZF が無矛盾ならば ZFC＋$\neg$CH も無矛盾である」ことを証明し、**連続体仮説は標準的な集合論 ZFC から独立（証明も反証も不可能）である**ことが確定した。
:::

![連続体濃度を共有する集合群の挟み撃ち関係と、濃度の大小の全体階層](../../assets/figures/fig-05-03-cardinal-hierarchy-and-continuum.svg){#fig-05-03-cardinal-hierarchy-and-continuum}

<!-- FIGURE_SPEC
id: fig-05-03-cardinal-hierarchy-and-continuum
output: assets/figures/fig-05-03-cardinal-hierarchy-and-continuum.svg
type: svg
size: 960x460
description: |
  左右2パネル構成で、連続体濃度 c に合流する挟み撃ち構造と、濃度の全体階層マップを視覚化する。
  左パネル「(a) 連続体濃度 𝔠 の確立と挟み撃ちネットワーク」:
    中央に「𝔠 = |ℝ|」の強調円／ノードを置き、周囲に主要集合を配置して矢印で結ぶ:
      左上: {0, 1}^ℕ ≈ P(ℕ)
      右向き緑矢印（単射 Φ: {0, 1}^ℕ → (0, 1) ⊆ ℝ）で ℝ へ接続。
      ℝ から下向き青矢印（デデキント切断型単射 Δ: ℝ → P(ℚ) ≈ P(ℕ)）で P(ℕ) へ戻り、
      中央に「シュレーダー＝ベルンシュタインの定理 ⇒ ℝ ≈ {0, 1}^ℕ ≈ P(ℕ)」の赤枠バッジを置く。
    下部に連続体濃度 𝔠 の仲間たちをグループ枠で表示：
      ・区間: (a, b), [a, b), [a, b]（挟み撃ち）
      ・空間と数列: ℝ^n, ℕ^ℕ, ℝ^ℕ（指数法則・カリー化）
      ・除去・置換: ℝ \ ℚ, Bij(ℕ)
  右パネル「(b) 濃度の全体階層と第6章・連続体仮説への展望」:
    下から上へ階段状に4つの階層バーを並べる:
      1段目（灰青）: 有限濃度  0 < 1 < 2 < … < n < …
      2段目（青）: 可算濃度 ℵ_0 = |ℕ| = |ℤ| = |ℚ| = |P_fin(ℕ)|
      3段目（緑）: 連続体濃度 𝔠 = 2^{ℵ_0} = |ℝ| = |P(ℕ)| = |ℝ^n| = |ℝ^ℕ|
      4段目（紫）: 2^{𝔠} = |P(ℝ)| = |ℝ^ℝ| < 2^{2^{𝔠}} < …（終わりなき上昇）
    2段目と3段目の間の縦矢印横に点線吹き出し「中間の濃度は存在するか？ → 連続体仮説（ZFC から独立）」。
    3段目と4段目の間の縦矢印横にも「各段は代表例（中間に別の濃度がないとは限らない）」と小注を添え、図示した濃度が必ずしも直後の連続する濃度ではないことを明確にする。
    右余白に縦の括弧または補足ボックス「任意の2集合の比較可能性（全順序性）は選択公理と同値（第6章 6.3 節）」。
labels:
  - "(a) 連続体濃度 𝔠 の挟み撃ち構造"
  - "(b) 濃度の全体階層マップ"
  - "{0, 1}^ℕ ≈ P(ℕ)"
  - "単射 Φ"
  - "単射 Δ（稠密性）"
  - "SB定理で一致"
  - "有限: 0 < 1 < 2 < …"
  - "ℵ_0 = |ℕ| = |ℤ| = |ℚ|"
  - "𝔠 = 2^{ℵ_0} = |ℝ| = |ℝ^n|"
  - "2^{𝔠} = |P(ℝ)| = |ℝ^ℝ|"
  - "連続体仮説 (CH): ZFC から独立"
  - "全体の比較可能性 ⇔ 選択公理（第6章）"
style_notes: "白背景、クリーンな学術図表スタイル。左パネルは双方向単射のループを視認しやすく強調し、右パネルは階層が下から上へ広がる構成で文字の重なりを避ける。"
-->

[連続体濃度](@def-05-03-aleph0-and-continuum) $\mathfrak{c}$ を共有する代表的な集合群の挟み撃ち関係と、[濃度の大小](@def-05-03-cardinal-comparison)の全体階層を @fig-05-03-cardinal-hierarchy-and-continuum に示した。

---

### 具体例・反例

本節の定理群（とくに[シュレーダー＝ベルンシュタインの定理](@thm-05-03-schroder-bernstein)と[指数法則](@prp-05-03-cardinal-monotonicity-and-laws)）の威力、および[無限濃度](@def-05-03-cardinal-comparison)で陥りやすい落とし穴（反例）を具体例で確認しよう。

::: {#exm-05-03-bernstein-and-cardinal-examples}
## ベルンシュタインの定理と濃度計算の具体例および注意すべき反例

1. **$[0, 1] \approx (0, 1)$：[シュレーダー＝ベルンシュタインの定理](@thm-05-03-schroder-bernstein)の威力 vs 直接[全単射](@def-03-03-injective-surjective-bijective)の構成:**
   * **[シュレーダー＝ベルンシュタインの定理](@thm-05-03-schroder-bernstein)による証明（2行）:** [包含写像](@def-03-01-basic-maps) $(0, 1) \to [0, 1]$ および1次写像 $g: [0, 1] \to (0, 1),\; g(x) = \frac{x + 1}{3}$（[値域](@def-03-01-map)は $[\frac{1}{3}, \frac{2}{3}] \subseteq (0, 1)$）がいずれも[単射](@def-03-03-injective-surjective-bijective)であるから、[シュレーダー＝ベルンシュタインの定理](@thm-05-03-schroder-bernstein)より直ちに $[0, 1] \approx (0, 1)$ である。
   * **参考：直接の[全単射](@def-03-03-injective-surjective-bijective)構成（ヒルベルトホテル型のシフト）:** 定理を使わずに[全単射](@def-03-03-injective-surjective-bijective) $h: [0, 1] \to (0, 1)$ を手で書き下すには、開区間 $(0, 1)$ の中に[可算無限列](@def-05-01-countable-set) $S = \bigl\{\frac{1}{n} \;\big|\; n \in \mathbb{N},\; n \ge 2\bigr\} = \bigl\{\frac{1}{2}, \frac{1}{3}, \frac{1}{4}, \dots\bigr\}$ を確保し、端点 $0, 1$ をこの列の先頭へ押し込んで残りを2つずつずらす規則
     $$h(0) = \frac{1}{2}, \qquad h(1) = \frac{1}{3}, \qquad h\!\left(\frac{1}{n}\right) = \frac{1}{n + 2} \;\; (n \ge 2), \qquad h(x) = x \;\; \bigl(x \in (0, 1) \setminus S\bigr)$$
     を工夫しなければならない。[シュレーダー＝ベルンシュタインの定理](@thm-05-03-schroder-bernstein)がいかに見通しと計算効率を劇的に高めるかが実感できる。

2. **実数値関数全体の[集合](@def-02-01-set-and-membership) $\mathbb{R}^{\mathbb{R}}$ の正確な[濃度](@def-05-03-cardinal-comparison)（$\mathbb{R}^{\mathbb{R}} \approx \mathcal{P}(\mathbb{R})$）:**
   5.2 節の @exm-05-02-uncountable-and-cantor-examples の (3) では $\mathbb{R} \not\approx \mathbb{R}^{\mathbb{R}}$ であることまでを示したが、本節の道具を使うと **$\mathbb{R}^{\mathbb{R}}$ の正確な[濃度](@def-05-03-cardinal-comparison)が $\lvert \mathcal{P}(\mathbb{R}) \rvert = 2^{\mathfrak{c}}$ に等しい**ことまで直ちに確定する。
   実際、[包含](@def-02-01-subset) $\mathbb{R} \approx \mathbb{R} \times \{1\} \subseteq \mathbb{R} \times \mathbb{N} \subseteq \mathbb{R} \times \mathbb{R} \approx \mathbb{R}$（[ユークリッド空間と数列空間の濃度](@thm-05-03-continuum-cardinality)）に対して[濃度の挟み撃ちの原理](@cor-05-03-bernstein-consequences)を適用すると **$\mathbb{R} \times \mathbb{N} \approx \mathbb{R}$** を得る。したがって[実数集合と自然数のべき集合の対等性](@thm-05-03-continuum-cardinality)、[べきのべきの指数法則](@prp-05-03-cardinal-monotonicity-and-laws)、[配置集合と対等の整合性](@prp-05-01-equinumerosity-properties)、および[べき集合と2値配置集合の対等性](@prp-05-02-powerset-and-binary-maps)より、
   $$\mathbb{R}^{\mathbb{R}} \approx \bigl(\{0, 1\}^{\mathbb{N}}\bigr)^{\mathbb{R}} \approx \{0, 1\}^{\mathbb{R} \times \mathbb{N}} \approx \{0, 1\}^{\mathbb{R}} \approx \mathcal{P}(\mathbb{R})$$
   が成り立つ。よって[カントールの定理](@thm-05-02-cantors-theorem)（@eq-05-03-cantor-inequality）とあわせて $\lvert \mathbb{R} \rvert < \lvert \mathbb{R}^{\mathbb{R}} \rvert = \lvert \mathcal{P}(\mathbb{R}) \rvert$ である。

3. **自然数の置換（[全単射](@def-03-03-injective-surjective-bijective)）全体の[集合](@def-02-01-set-and-membership) $\operatorname{Bij}(\mathbb{N})$ の[濃度](@def-05-03-cardinal-comparison)（$\operatorname{Bij}(\mathbb{N}) \approx \mathbb{R}$）:**
   [集合](@def-02-01-set-and-membership) $X$ から $X$ 自身への[全単射全体](@def-03-03-injective-surjective-bijective)の[集合](@def-02-01-set-and-membership)を $\operatorname{Bij}(X) = \{f \in X^X \mid f \text{ は全単射}\}$ と表記しよう。$X = \mathbb{N}$ の場合、$\operatorname{Bij}(\mathbb{N}) \subseteq \mathbb{N}^{\mathbb{N}}$ であるから、[濃度の大小比較と包含関係・空集合の整合性](@prp-05-03-comparison-basic-properties)と[ユークリッド空間と数列空間の濃度](@thm-05-03-continuum-cardinality)により $\lvert \operatorname{Bij}(\mathbb{N}) \rvert \le \lvert \mathbb{N}^{\mathbb{N}} \rvert = \mathfrak{c}$ である。
   逆に、各 $u \in \{0, 1\}^{\mathbb{N}}$ に対し、自然数の隣接対 $(2k - 1, 2k)$（$k \in \mathbb{N}$）ごとに「$u(k) = 1$ なら入れ替え、$u(k) = 0$ なら固定する」[写像](@def-03-01-map) $f_u: \mathbb{N} \to \mathbb{N}$ を、
   $$f_u(2k - 1) = \begin{cases} 2k - 1 & (u(k) = 0) \\ 2k & (u(k) = 1) \end{cases}, \qquad f_u(2k) = \begin{cases} 2k & (u(k) = 0) \\ 2k - 1 & (u(k) = 1) \end{cases} \qquad (k \in \mathbb{N})$$
   と定める。任意の $k \in \mathbb{N}$ で $f_u(f_u(2k - 1)) = 2k - 1$ かつ $f_u(f_u(2k)) = 2k$、すなわち $f_u \circ f_u = \mathrm{id}_{\mathbb{N}}$ であるから、[逆写像の存在と一意性](@thm-03-03-inverse-existence-uniqueness)により $f_u \in \operatorname{Bij}(\mathbb{N})$ である。さらに $f_u = f_v$ ならば各 $k \in \mathbb{N}$ で $f_u(2k - 1) = f_v(2k - 1)$ より $u(k) = v(k)$、すなわち $u = v$ であるから、[写像](@def-03-01-map) $u \mapsto f_u$ は[単射](@def-03-03-injective-surjective-bijective) $\{0, 1\}^{\mathbb{N}} \to \operatorname{Bij}(\mathbb{N})$ を与える。したがって $\mathfrak{c} = \lvert \{0, 1\}^{\mathbb{N}} \rvert \le \lvert \operatorname{Bij}(\mathbb{N}) \rvert \le \mathfrak{c}$ となり、[シュレーダー＝ベルンシュタインの定理](@thm-05-03-schroder-bernstein)（[挟み撃ちの原理](@cor-05-03-bernstein-consequences)）より **$\operatorname{Bij}(\mathbb{N}) \approx \mathbb{R}$**（すなわち $\lvert \operatorname{Bij}(\mathbb{N}) \rvert = \mathfrak{c}$）を得る。

4. **反例（注意すべき落とし穴）：[空集合](@def-02-01-empty-set)における[配置集合](@def-03-01-set-of-maps)の単調性の破綻と、[無限濃度](@def-05-03-cardinal-comparison)における狭義不等号の吸収:**
   * **[配置集合](@def-03-01-set-of-maps)の単調性における境界条件（[配置集合の濃度の単調性](@prp-05-03-cardinal-monotonicity-and-laws)）:** 仮定「$A' = \emptyset$ または $B' \neq \emptyset$」は省けない。実際、$A = \emptyset,\; A' = \{1\},\; B = \emptyset,\; B' = \emptyset$ とおくと、$\lvert A \rvert \le \lvert A' \rvert$ かつ $\lvert B \rvert \le \lvert B' \rvert$ が成り立つにもかかわらず、$B^A = \emptyset^\emptyset = \{(\emptyset, \emptyset, \emptyset)\}$（[空写像の存在と一意性](@prp-03-01-boundary-maps)）は1元集合であるのに対し、$(B')^{A'} = \emptyset^{\{1\}} = \emptyset$（[非空集合から空集合への写像の非存在](@prp-03-01-boundary-maps)）は[空集合](@def-02-01-empty-set)であるため、
     $$\lvert B^A \rvert = 1 \;>\; 0 = \lvert (B')^{A'} \rvert$$
     と不等号が逆転する（$0^0 = 1 > 0 = 0^1$ に対応）。
   * **[無限濃度](@def-05-03-cardinal-comparison)では狭義不等号 $<$ が和・積で保存されない（吸収現象）:** [有限集合](@def-05-01-finite-and-infinite)（自然数）では $m < n \Rightarrow m + k < n + k$、および $k \ge 1$ なら $mk < nk$ が成り立つ。しかし[無限濃度](@def-05-03-cardinal-comparison)ではこの直感が破れる。たとえば $\lvert \mathbb{N} \rvert < \lvert \mathbb{R} \rvert$ であるが、直和 $\sqcup$ に関する[包含列](@def-02-01-subset)
     $$\mathbb{R} \approx \mathbb{R} \times \{1\} \subseteq (\mathbb{N} \times \{0\}) \cup (\mathbb{R} \times \{1\}) = \mathbb{N} \sqcup \mathbb{R} \subseteq (\mathbb{R} \times \{0\}) \cup (\mathbb{R} \times \{1\}) = \mathbb{R} \sqcup \mathbb{R} \subseteq \mathbb{R} \times \mathbb{R} \approx \mathbb{R}$$
     に[濃度の挟み撃ちの原理](@cor-05-03-bernstein-consequences)を適用すると $\lvert \mathbb{N} \sqcup \mathbb{R} \rvert = \lvert \mathbb{R} \sqcup \mathbb{R} \rvert = \mathfrak{c}$ が得られ、[直積](@def-02-03-cartesian-product)についても
     $$\lvert \mathbb{N} \times \mathbb{R} \rvert = \mathfrak{c} = \lvert \mathbb{R} \times \mathbb{R} \rvert, \qquad \lvert \mathbb{N} \sqcup \mathbb{R} \rvert = \mathfrak{c} = \lvert \mathbb{R} \sqcup \mathbb{R} \rvert \qquad (\text{すなわち } \aleph_0 \cdot \mathfrak{c} = \mathfrak{c} \cdot \mathfrak{c},\;\; \aleph_0 + \mathfrak{c} = \mathfrak{c} + \mathfrak{c})$$
     となって、大きい[無限濃度](@def-05-03-cardinal-comparison) $\mathfrak{c}$ に小さい[濃度](@def-05-03-cardinal-comparison) $\aleph_0$ が吸収されて**等号になってしまう**。したがって、[無限濃度](@def-05-03-cardinal-comparison)の不等式変形では「$\le$ の単調性」を基本とし、狭義不等号 $<$ の成立には必ず[カントールの定理](@thm-05-02-cantors-theorem)や[背理法](@thm-01-04-inference-laws)などの厳密な論拠を要する。
:::

---

### 演習問題

1. （[シュレーダー＝ベルンシュタインの定理](@thm-05-03-schroder-bernstein)の応用）次の各[集合](@def-02-01-set-and-membership)がいずれも[連続体濃度](@def-05-03-aleph0-and-continuum) $\mathfrak{c}$ をもつこと（すなわち $\mathbb{R}$ と[対等](@def-05-01-equinumerosity)であること）を、[シュレーダー＝ベルンシュタインの定理](@thm-05-03-schroder-bernstein)（または[挟み撃ちの原理](@cor-05-03-bernstein-consequences)）を用いて証明せよ。
   1. $(0, 1] \cup [2, 3)$
   2. 平面上の閉単位円板 $D = \{(x, y) \in \mathbb{R}^2 \mid x^2 + y^2 \le 1\}$
   3. 複素数全体の[集合](@def-02-01-set-and-membership) $\mathbb{C} = \{x + iy \mid x, y \in \mathbb{R}\}$ および $\mathbb{R} \setminus \mathbb{Z}$

2. （[シュレーダー＝ベルンシュタインの定理](@thm-05-03-schroder-bernstein)の構成の具体的トレース）[集合](@def-02-01-set-and-membership) $A = [0, 1]$、$B = (0, 1)$ に対し、[単射](@def-03-03-injective-surjective-bijective) $f: A \to B$ と[単射](@def-03-03-injective-surjective-bijective) $g: B \to A$ を
   $$f(x) = \frac{x + 1}{3} \quad (x \in [0, 1]), \qquad g(y) = y \quad (y \in (0, 1))$$
   と定める。作用素 $\Gamma(X) = A \setminus g\bigl(B \setminus f(X)\bigr)$（$X \subseteq [0, 1]$）について、以下を求めよ。
   1. @eq-05-03-sb-operator-alt を用いて $\Gamma(X)$ を明示的な式で書き下せ。
   2. $C_0 = A \setminus g(B) = \{0, 1\}$、$C_{n+1} = g\bigl(f(C_n)\bigr)$（$n \in \mathbb{N}_0$）とするとき、$C_1, C_2$ の元を具体的に列挙せよ。
   3. [和集合](@def-02-04-general-union-intersection) $M = \bigcup_{n=0}^{\infty} C_n$ が $\Gamma(M) = M$ を満たすことを確かめ、この[不動点](@lem-05-03-knaster-tarski-powerset) $M$ に対して @eq-05-03-sb-bijection が与える[全単射](@def-03-03-injective-surjective-bijective) $h: [0, 1] \to (0, 1)$ を具体的に書き下せ。

3. （反復和と[最小不動点](@lem-05-03-knaster-tarski-powerset)の一致）[シュレーダー＝ベルンシュタインの定理](@thm-05-03-schroder-bernstein)の設定（[単射](@def-03-03-injective-surjective-bijective) $f: A \to B$、[単射](@def-03-03-injective-surjective-bijective) $g: B \to A$、および $\Gamma(X) = A \setminus g\bigl(B \setminus f(X)\bigr)$）において、漸化式
   $$C_0 = A \setminus g(B), \qquad C_{n+1} = g\bigl(f(C_n)\bigr) \qquad (n \in \mathbb{N}_0)$$
   を満たす[集合列](@def-02-04-set-family) $(C_n)_{n \in \mathbb{N}_0}$ を考え（素朴集合論の枠組みで自然数上の再帰的定義により定まるものとする）、$C = \bigcup_{n \in \mathbb{N}_0} C_n \subseteq A$ とおく。
   1. @eq-05-03-sb-operator-alt を証明し、さらに[像と一般の和集合の関係](@thm-03-02-image-operations)を用いて $\Gamma(C) = C$（すなわち $C$ は $\Gamma$ の[不動点](@lem-05-03-knaster-tarski-powerset)）であることを証明せよ。
   2. 任意の $X \in \mathcal{F}_{\mathrm{pre}} = \{X \in \mathcal{P}(A) \mid \Gamma(X) \subseteq X\}$ に対し、[数学的帰納法](@prp-01-04-mathematical-induction)によってすべての $n \in \mathbb{N}_0$ で $C_n \subseteq X$ が成り立つことを示し、$C$ が[べき集合上の単調写像の不動点定理](@lem-05-03-knaster-tarski-powerset)の**[最小不動点](@lem-05-03-knaster-tarski-powerset) $X_*$** に厳密に一致することを証明せよ。

4. （関数空間・[有限部分集合族](@def-02-04-set-family)・[同値関係集合](@def-04-02-equivalence-relation)の[濃度](@def-05-03-cardinal-comparison)）以下を（選択公理を使わずに）証明せよ。
   1. $\mathbb{Z}^{\mathbb{N}} \approx \mathbb{Q}^{\mathbb{N}} \approx \mathbb{R}$。
   2. 実数集合 $\mathbb{R}$ の[有限部分集合](@def-05-01-finite-and-infinite)全体の[集合](@def-02-01-set-and-membership) $\mathcal{P}_{\mathrm{fin}}(\mathbb{R})$ は[連続体濃度](@def-05-03-aleph0-and-continuum) $\mathfrak{c}$ をもつ（$\mathcal{P}_{\mathrm{fin}}(\mathbb{R}) \approx \mathbb{R}$）。
   3. 自然数集合 $\mathbb{N}$ 上の[同値関係全体の集合](@def-04-02-equivalence-relation) $\operatorname{Eq}(\mathbb{N})$ および[分割全体の集合](@def-04-02-partition) $\operatorname{Part}(\mathbb{N})$（4.2 節）は、いずれも[連続体濃度](@def-05-03-aleph0-and-continuum) $\mathfrak{c}$ をもつ（$\operatorname{Eq}(\mathbb{N}) \approx \operatorname{Part}(\mathbb{N}) \approx \mathbb{R}$）。

5. （連続関数空間 $C(\mathbb{R}, \mathbb{R})$ の[濃度](@def-05-03-cardinal-comparison)）$\mathbb{R}$ 上の実数値連続関数全体の[集合](@def-02-01-set-and-membership)を $C(\mathbb{R}, \mathbb{R}) = \{f \in \mathbb{R}^{\mathbb{R}} \mid f \text{ は } \mathbb{R} \text{ 上で連続}\}$ とおく。高校数学・初等解析学の事実「2つの連続関数 $f, g \in C(\mathbb{R}, \mathbb{R})$ がすべての有理数 $q \in \mathbb{Q}$ に対して $f(q) = g(q)$ を満たすならば、すべての実数 $x \in \mathbb{R}$ に対して $f(x) = g(x)$ である」を前提として、以下を証明せよ。
   1. $C(\mathbb{R}, \mathbb{R}) \approx \mathbb{R}$（すなわち $\lvert C(\mathbb{R}, \mathbb{R}) \rvert = \mathfrak{c}$）。
   2. 不連続な実数値関数全体の[集合](@def-02-01-set-and-membership) $\mathbb{R}^{\mathbb{R}} \setminus C(\mathbb{R}, \mathbb{R})$ の[濃度](@def-05-03-cardinal-comparison)は $\lvert \mathcal{P}(\mathbb{R}) \rvert = 2^{\mathfrak{c}}$ であり、特に $\lvert C(\mathbb{R}, \mathbb{R}) \rvert < \lvert \mathbb{R}^{\mathbb{R}} \setminus C(\mathbb{R}, \mathbb{R}) \rvert$ である（ヒント：@exm-05-03-bernstein-and-cardinal-examples の (2) と同様に $\mathcal{P}(\mathbb{R}) \approx \mathcal{P}(\mathbb{R}) \times \mathcal{P}(\mathbb{R})$ を示し、[可算部分集合を除いた実数集合の濃度](@thm-05-03-continuum-cardinality)と同じ[射影](@def-03-01-basic-maps)の論法を用いよ）。

6. （[無限集合](@def-05-01-finite-and-infinite)の吸収法則）$A$ を $A \approx A \times A$ かつ $A$ が[無限集合](@def-05-01-finite-and-infinite)であるような[集合](@def-02-01-set-and-membership)とする（たとえば $A = \mathbb{N}$ や $A = \mathbb{R}$ がこの条件を満たす）。このとき、任意の[集合](@def-02-01-set-and-membership) $B$ について以下を証明せよ。
   1. $B \neq \emptyset$ かつ $\lvert B \rvert \le \lvert A \rvert$ であるならば、$\lvert A \times B \rvert = \lvert A \rvert$（すなわち $A \times B \approx A$）である。
   2. $\lvert B \rvert \le \lvert A \rvert$ であるならば、$\lvert A \cup B \rvert = \lvert A \rvert$（すなわち $A \cup B \approx A$）である。（ヒント：まず $A$ は[無限集合](@def-05-01-finite-and-infinite)ゆえ $\lvert I_2 \rvert \le \lvert A \rvert$ であることを[有限集合と無限集合の濃度比較](@prp-05-03-comparison-basic-properties)から得て、$A \cup B$ から $A \times I_2$ への[単射](@def-03-03-injective-surjective-bijective)を構成し、(1) を適用せよ。）

::: {.callout-tip collapse="true"}
## ヒント・解答方針

**問1**

* **(1)** 開区間 $(0, 1)$ は $(0, 1) \subseteq (0, 1] \cup [2, 3) \subseteq \mathbb{R}$ を満たす。[非退化区間と半直線の濃度](@thm-05-03-continuum-cardinality)より $(0, 1) \approx \mathbb{R}$ であるから、[濃度の挟み撃ちの原理](@cor-05-03-bernstein-consequences)により $(0, 1] \cup [2, 3) \approx \mathbb{R}$ を得る。
* **(2)** 任意の実数 $x \in (0, 1)$ に対し $(x, 0) \in D$（$x^2 + 0^2 = x^2 < 1$）であるから、[写像](@def-03-01-map) $x \mapsto (x, 0)$ は[単射](@def-03-03-injective-surjective-bijective) $(0, 1) \to D$ を与える。一方 $D \subseteq \mathbb{R}^2$ であるから $\lvert (0, 1) \rvert \le \lvert D \rvert \le \lvert \mathbb{R}^2 \rvert$ が成り立つ。[連続体濃度の基本等式](@thm-05-03-continuum-cardinality)より $\lvert (0, 1) \rvert = \lvert \mathbb{R}^2 \rvert = \mathfrak{c}$ であるから、[挟み撃ちの原理](@cor-05-03-bernstein-consequences)より $D \approx \mathbb{R}$ を得る。
* **(3)** 複素数平面 $\mathbb{C}$ は[写像](@def-03-01-map) $\mathbb{R}^2 \to \mathbb{C},\; (x, y) \mapsto x + iy$ により[全単射対応](@def-03-03-injective-surjective-bijective)するから $\mathbb{C} \approx \mathbb{R}^2 \approx \mathbb{R}$（[ユークリッド空間と数列空間の濃度](@thm-05-03-continuum-cardinality)）。また $\mathbb{Z} \subseteq \mathbb{R}$ は[可算集合](@def-05-01-countable-set)（[整数全体の可算無限性](@prp-05-01-Z-and-NxN-countable)）であるから、[可算部分集合を除いた実数集合の濃度](@thm-05-03-continuum-cardinality)により直ちに $\mathbb{R} \setminus \mathbb{Z} \approx \mathbb{R}$ を得る（あるいは $(0, 1) \subseteq \mathbb{R} \setminus \mathbb{Z} \subseteq \mathbb{R}$ への挟み撃ちでも即座に従う）。

**問2**

* **(1)** $g: (0, 1) \to [0, 1]$ は[包含写像](@def-03-01-basic-maps)であるから $g(B) = (0, 1)$、したがって $A \setminus g(B) = [0, 1] \setminus (0, 1) = \{0, 1\}$ であり、また任意の $X \subseteq [0, 1]$ に対し $g(f(X)) = f(X) = \bigl\{\frac{x + 1}{3} \;\big|\; x \in X\bigr\}$ である。よって @eq-05-03-sb-operator-alt より
  $$\Gamma(X) = \{0, 1\} \cup \left\{\frac{x + 1}{3} \;\middle|\; x \in X\right\}$$
  となる。
* **(2)** $C_0 = \{0, 1\}$ より、
  $$C_1 = f(C_0) = \left\{\frac{1}{3},\; \frac{2}{3}\right\}, \qquad C_2 = f(C_1) = \left\{\frac{4}{9},\; \frac{5}{9}\right\}$$
  である（一般に $C_n = \bigl\{\frac{3^n - 1}{2 \cdot 3^n},\; \frac{3^n + 1}{2 \cdot 3^n}\bigr\}$ となり、$n \to \infty$ で中央の $\frac{1}{2}$ へ両側から近づく）。
* **(3)** [像と一般の和集合の関係](@thm-03-02-image-operations)より $f(M) = f\!\left(\bigcup_{n=0}^{\infty} C_n\right) = \bigcup_{n=0}^{\infty} f(C_n) = \bigcup_{n=0}^{\infty} C_{n+1} = \bigcup_{k=1}^{\infty} C_k$ であるから、$\Gamma(M) = C_0 \cup f(M) = C_0 \cup \bigcup_{k=1}^{\infty} C_k = \bigcup_{n=0}^{\infty} C_n = M$ を得る。この[不動点](@lem-05-03-knaster-tarski-powerset) $M$ に対しては $g$ が[包含写像](@def-03-01-basic-maps)ゆえ $g_2^{-1}(x) = x$ であり、@eq-05-03-sb-bijection が与える[全単射](@def-03-03-injective-surjective-bijective) $h: [0, 1] \to (0, 1)$ は
  $$h(x) = \begin{cases} \dfrac{x + 1}{3} & (x \in M) \\[6pt] x & \bigl(x \in [0, 1] \setminus M\bigr) \end{cases}$$
  となる。

**問3**

* **(1)** 任意の $X \subseteq A$ に対し、$g: B \to A$ は[単射](@def-03-03-injective-surjective-bijective)であるから[単射による差集合の像の公式](@prp-03-03-image-preimage-characterization)より $g\bigl(B \setminus f(X)\bigr) = g(B) \setminus g(f(X))$ である。$g(f(X)) \subseteq g(B) \subseteq A$ であるから、任意の $a \in A$ に対し
  $$a \in \Gamma(X) \;\Longleftrightarrow\; a \notin \bigl(g(B) \setminus g(f(X))\bigr) \;\Longleftrightarrow\; \neg\bigl(a \in g(B) \land a \notin g(f(X))\bigr) \;\Longleftrightarrow\; a \notin g(B) \lor a \in g(f(X))$$
  （[ド・モルガンの法則](@thm-01-02-basic-laws)）が成り立ち、$\Gamma(X) = \bigl(A \setminus g(B)\bigr) \cup g(f(X))$（@eq-05-03-sb-operator-alt）を得る。
  次に $C = \bigcup_{n \in \mathbb{N}_0} C_n$ に $\Gamma$ を適用すると、[像と一般の和集合](@thm-03-02-image-operations)を $f$ と $g$ に順に適用して
  $$g\bigl(f(C)\bigr) = g\!\left(\bigcup_{n \in \mathbb{N}_0} f(C_n)\right) = \bigcup_{n \in \mathbb{N}_0} g\bigl(f(C_n)\bigr) = \bigcup_{n \in \mathbb{N}_0} C_{n+1}$$
  を得るから、$\Gamma(C) = C_0 \cup \bigcup_{n \in \mathbb{N}_0} C_{n+1} = \bigcup_{n \in \mathbb{N}_0} C_n = C$ である。
* **(2)** まず (1) より $C$ は $\Gamma$ の[不動点](@lem-05-03-knaster-tarski-powerset)であるから、[べき集合上の単調写像の不動点定理](@lem-05-03-knaster-tarski-powerset)の最小性より $X_* \subseteq C$ である。逆に、任意の $X \in \mathcal{F}_{\mathrm{pre}}$（すなわち $\Gamma(X) = C_0 \cup g(f(X)) \subseteq X$）をとる。すべての $n \in \mathbb{N}_0$ に対し $C_n \subseteq X$ が成り立つことを $n$ に関する[数学的帰納法](@prp-01-04-mathematical-induction)で示す。
  * $n = 0$: $C_0 \subseteq C_0 \cup g(f(X)) = \Gamma(X) \subseteq X$。
  * [帰納段階](@prp-01-04-mathematical-induction)：$C_k \subseteq X$ と仮定すると、[像の単調性](@prp-03-02-basic-properties)より $C_{k+1} = g(f(C_k)) \subseteq g(f(X)) \subseteq \Gamma(X) \subseteq X$。
  よって[一般の和集合の最小性](@prp-02-04-basic-properties)より $C = \bigcup_{n \in \mathbb{N}_0} C_n \subseteq X$ である。これがすべての $X \in \mathcal{F}_{\mathrm{pre}}$ で成り立つから、[一般の共通部分の最大性](@prp-02-04-basic-properties)より $C \subseteq \bigcap \mathcal{F}_{\mathrm{pre}} = X_*$ を得る。[反対称律](@prp-02-01-inclusion-properties)より $C = X_*$ である。

**問4**

* **(1)** $\mathbb{N} \approx \mathbb{Z} \approx \mathbb{Q}$（[整数全体の可算無限性](@prp-05-01-Z-and-NxN-countable)および[有理数全体の可算無限性](@thm-05-01-finite-ops-and-Q)）であるから、[配置集合と対等の整合性](@prp-05-01-equinumerosity-properties)および[ユークリッド空間と数列空間の濃度](@thm-05-03-continuum-cardinality)により $\mathbb{Z}^{\mathbb{N}} \approx \mathbb{Q}^{\mathbb{N}} \approx \mathbb{N}^{\mathbb{N}} \approx \mathbb{R}$ である。
* **(2)** 下からの評価：[単元集合写像](@thm-05-02-cantors-theorem) $\mathbb{R} \to \mathcal{P}_{\mathrm{fin}}(\mathbb{R}),\; x \mapsto \{x\}$ は[単射](@def-03-03-injective-surjective-bijective)ゆえ $\lvert \mathbb{R} \rvert \le \lvert \mathcal{P}_{\mathrm{fin}}(\mathbb{R}) \rvert$ である。
  上からの評価：各空でない[有限部分集合](@def-05-01-finite-and-infinite) $F \in \mathcal{P}_{\mathrm{fin}}(\mathbb{R})$（$n = \lvert F \rvert \in \mathbb{N}$）に対し、[計数写像](@def-03-01-map) $c_F: F \to I_n,\; x \mapsto \bigl\lvert \{y \in F \mid y \le x\} \bigr\rvert$ を考える。$(\mathbb{R}, \le)$ は[全順序集合](@def-04-04-total-order-and-chain)であるから、$x_1 < x_2$ ならば $\{y \in F \mid y \le x_1\} \subsetneq \{y \in F \mid y \le x_2\}$（$x_2$ が右辺のみに属する）となり[部分集合の有限性と元の個数の比較](@thm-05-01-finite-set-properties)より $c_F(x_1) < c_F(x_2)$、よって $c_F$ は[単射](@def-03-03-injective-surjective-bijective)である。さらに $\lvert F \rvert = \lvert I_n \rvert = n$ より[同じ個数の元をもつ有限集合間の写像の性質](@thm-05-01-finite-set-properties)から $c_F: F \to I_n$ は**[全単射](@def-03-03-injective-surjective-bijective)**であり[逆写像](@def-03-03-inverses) $c_F^{-1}: I_n \to F$ をもつ（$F$ の元を小さい順に並べた列に対応する）。そこで[写像](@def-03-01-map) $\Theta: \mathcal{P}_{\mathrm{fin}}(\mathbb{R}) \to \mathbb{N}_0 \times \mathbb{R}^{\mathbb{N}}$ を、$F = \emptyset$ には $(0, c_0)$（$c_0$ は $0$ への定値数列）を、$F \neq \emptyset$（$n = \lvert F \rvert \ge 1$）には $(n, u_F)$（ただし $u_F(k) = c_F^{-1}(k)$ ($1 \le k \le n$)、$u_F(k) = 0$ ($k > n$)）を対応させる規則として定める。すると任意の $F \in \mathcal{P}_{\mathrm{fin}}(\mathbb{R})$ は $(n, u_F)$ から $F = \{u_F(k) \mid k \in I_n\}$（$n = 0$ なら $\emptyset$）と一意に復元できるため、$\Theta$ は**[単射](@def-03-03-injective-surjective-bijective)**である。ここで $\mathbb{N}_0 \approx \mathbb{N}$、$\mathbb{R}^{\mathbb{N}} \approx \mathbb{R}$（[ユークリッド空間と数列空間の濃度](@thm-05-03-continuum-cardinality)）、および $\mathbb{N} \times \mathbb{R} \approx \mathbb{R}$（@exm-05-03-bernstein-and-cardinal-examples の (2)）より $\mathbb{N}_0 \times \mathbb{R}^{\mathbb{N}} \approx \mathbb{R}$ であるから $\lvert \mathcal{P}_{\mathrm{fin}}(\mathbb{R}) \rvert \le \lvert \mathbb{R} \rvert$ を得る。[シュレーダー＝ベルンシュタインの定理](@thm-05-03-schroder-bernstein)より $\mathcal{P}_{\mathrm{fin}}(\mathbb{R}) \approx \mathbb{R}$。
* **(3)** [同値関係と分割の基本定理](@thm-04-02-equivalence-partition-bijection)より $\operatorname{Eq}(\mathbb{N}) \approx \operatorname{Part}(\mathbb{N})$ であるから、$\operatorname{Eq}(\mathbb{N}) \approx \mathbb{R}$（すなわち $\operatorname{Part}(\mathbb{N}) \approx \mathcal{P}(\mathbb{N})$）を示せばよい。
  * **上からの評価:** $\operatorname{Eq}(\mathbb{N}) \subseteq \mathcal{P}(\mathbb{N} \times \mathbb{N})$ であり、$\mathbb{N} \times \mathbb{N} \approx \mathbb{N}$ より $\mathcal{P}(\mathbb{N} \times \mathbb{N}) \approx \mathcal{P}(\mathbb{N}) \approx \mathbb{R}$ であるから $\lvert \operatorname{Eq}(\mathbb{N}) \rvert \le \lvert \mathbb{R} \rvert$。
  * **下からの評価:** $\mathbb{N} \setminus \{1\} \approx \mathbb{N}$ ゆえ $\mathcal{P}(\mathbb{N} \setminus \{1\}) \approx \mathcal{P}(\mathbb{N}) \approx \mathbb{R}$ である。各[部分集合](@def-02-01-subset) $S \in \mathcal{P}(\mathbb{N} \setminus \{1\})$ に対し、$\mathbb{N}$ の[分割](@def-04-02-partition)
    $$\mathcal{D}_S = \bigl\{\{1\} \cup S\bigr\} \cup \bigl\{\{n\} \;\big|\; n \in (\mathbb{N} \setminus \{1\}) \setminus S\bigr\} \in \operatorname{Part}(\mathbb{N})$$
    を対応させる（$S$ の元をすべて $1$ と同じブロックに入れ、残りは1点ブロックにする）。$\mathcal{D}_S$ のブロックのうち $1$ を含む唯一のブロックは $\{1\} \cup S$ であり、そこから $S = (\{1\} \cup S) \setminus \{1\}$ が一意に復元できるため、$S \mapsto \mathcal{D}_S$ は[単射](@def-03-03-injective-surjective-bijective) $\mathcal{P}(\mathbb{N} \setminus \{1\}) \to \operatorname{Part}(\mathbb{N})$ である。よって $\lvert \mathbb{R} \rvert \le \lvert \operatorname{Part}(\mathbb{N}) \rvert = \lvert \operatorname{Eq}(\mathbb{N}) \rvert$ を得、[シュレーダー＝ベルンシュタインの定理](@thm-05-03-schroder-bernstein)より $\operatorname{Eq}(\mathbb{N}) \approx \operatorname{Part}(\mathbb{N}) \approx \mathbb{R}$。

**問5**

* **(1)** 各 $c \in \mathbb{R}$ に[定値関数](@def-03-01-basic-maps) $c_{\mathrm{const}}: \mathbb{R} \to \mathbb{R},\; x \mapsto c$（連続関数）を対応させる[写像](@def-03-01-map) $\mathbb{R} \to C(\mathbb{R}, \mathbb{R})$ は[単射](@def-03-03-injective-surjective-bijective)であるから $\lvert \mathbb{R} \rvert \le \lvert C(\mathbb{R}, \mathbb{R}) \rvert$ である。逆に、[制限写像](@def-03-01-restriction-and-extension) $\rho: C(\mathbb{R}, \mathbb{R}) \to \mathbb{R}^{\mathbb{Q}},\; f \mapsto f|_{\mathbb{Q}}$ を考える。$\rho(f) = \rho(g)$ ならばすべての $q \in \mathbb{Q}$ で $f(q) = g(q)$ であり、前提の事実よりすべての $x \in \mathbb{R}$ で $f(x) = g(x)$、すなわち $f = g$（[写像の相等条件](@prp-03-01-map-equality)）を得る。よって $\rho$ は[単射](@def-03-03-injective-surjective-bijective)である。ここで $\mathbb{Q} \approx \mathbb{N}$ より $\mathbb{R}^{\mathbb{Q}} \approx \mathbb{R}^{\mathbb{N}} \approx \mathbb{R}$（[ユークリッド空間と数列空間の濃度](@thm-05-03-continuum-cardinality)）であるから $\lvert C(\mathbb{R}, \mathbb{R}) \rvert \le \lvert \mathbb{R} \rvert$ を得る。[シュレーダー＝ベルンシュタインの定理](@thm-05-03-schroder-bernstein)より $C(\mathbb{R}, \mathbb{R}) \approx \mathbb{R}$ である。
* **(2)** まず @exm-05-03-bernstein-and-cardinal-examples の (2) より $\mathbb{R}^{\mathbb{R}} \approx \mathcal{P}(\mathbb{R})$ である。さらに $\mathbb{R} = (-\infty, 0) \cup [0, \infty)$ は[互いに素](@def-02-02-union-intersection)な2つの[連続体濃度](@def-05-03-aleph0-and-continuum)の[集合](@def-02-01-set-and-membership)の和（[非退化区間と半直線の濃度](@thm-05-03-continuum-cardinality)）であるから、[和の指数法則](@prp-05-03-cardinal-monotonicity-and-laws)と[べき集合と2値配置集合の対等性](@prp-05-02-powerset-and-binary-maps)により
  $$\mathcal{P}(\mathbb{R}) \approx \{0, 1\}^{\mathbb{R}} \approx \{0, 1\}^{(-\infty, 0)} \times \{0, 1\}^{[0, \infty)} \approx \{0, 1\}^{\mathbb{R}} \times \{0, 1\}^{\mathbb{R}} \approx \mathcal{P}(\mathbb{R}) \times \mathcal{P}(\mathbb{R})$$
  を得る。したがって[全単射](@def-03-03-injective-surjective-bijective) $\psi: \mathbb{R}^{\mathbb{R}} \to \mathcal{P}(\mathbb{R}) \times \mathcal{P}(\mathbb{R})$ を1つ固定し、$S = (\pi_1 \circ \psi)\bigl(C(\mathbb{R}, \mathbb{R})\bigr) \subseteq \mathcal{P}(\mathbb{R})$ とおく。もし $S = \mathcal{P}(\mathbb{R})$ であると仮定すると、[制限写像](@def-03-01-restriction-and-extension) $(\pi_1 \circ \psi)|_{C(\mathbb{R}, \mathbb{R})}: C(\mathbb{R}, \mathbb{R}) \to \mathcal{P}(\mathbb{R})$ が[全射](@def-03-03-injective-surjective-bijective)となるが、(1) より $C(\mathbb{R}, \mathbb{R}) \approx \mathbb{R}$ であるから[全射](@def-03-03-injective-surjective-bijective) $\mathbb{R} \to \mathcal{P}(\mathbb{R})$ が生じ、[カントールの定理](@thm-05-02-cantors-theorem)に[矛盾](@def-01-02-tautology-contradiction)する。よって $S \neq \mathcal{P}(\mathbb{R})$ であり、ある $X_0 \in \mathcal{P}(\mathbb{R}) \setminus S$ が存在する。すると任意の $Y \in \mathcal{P}(\mathbb{R})$ に対し $(X_0, Y) \notin \psi(C(\mathbb{R}, \mathbb{R}))$、すなわち $\psi^{-1}(X_0, Y) \in \mathbb{R}^{\mathbb{R}} \setminus C(\mathbb{R}, \mathbb{R})$ となり、[単射](@def-03-03-injective-surjective-bijective) $Y \mapsto \psi^{-1}(X_0, Y)$ が $\lvert \mathcal{P}(\mathbb{R}) \rvert \le \lvert \mathbb{R}^{\mathbb{R}} \setminus C(\mathbb{R}, \mathbb{R}) \rvert$ を与える。[包含](@def-02-01-subset) $\mathbb{R}^{\mathbb{R}} \setminus C(\mathbb{R}, \mathbb{R}) \subseteq \mathbb{R}^{\mathbb{R}} \approx \mathcal{P}(\mathbb{R})$ と[シュレーダー＝ベルンシュタインの定理](@thm-05-03-schroder-bernstein)より $\mathbb{R}^{\mathbb{R}} \setminus C(\mathbb{R}, \mathbb{R}) \approx \mathcal{P}(\mathbb{R})$ であり、[カントールの定理](@thm-05-02-cantors-theorem)から $\lvert C(\mathbb{R}, \mathbb{R}) \rvert = \lvert \mathbb{R} \rvert < \lvert \mathcal{P}(\mathbb{R}) \rvert = \lvert \mathbb{R}^{\mathbb{R}} \setminus C(\mathbb{R}, \mathbb{R}) \rvert$ を得る。

**問6**

* **(1)** $B \neq \emptyset$ よりある元 $b_0 \in B$ が存在するから、[写像](@def-03-01-map) $a \mapsto (a, b_0)$ は[単射](@def-03-03-injective-surjective-bijective) $A \to A \times B$ を与え、$\lvert A \rvert \le \lvert A \times B \rvert$ を得る。一方、$\lvert A \rvert \le \lvert A \rvert$ かつ $\lvert B \rvert \le \lvert A \rvert$ より[直積の濃度の単調性](@prp-05-03-cardinal-monotonicity-and-laws)から $\lvert A \times B \rvert \le \lvert A \times A \rvert = \lvert A \rvert$ を得る。よって[シュレーダー＝ベルンシュタインの定理](@thm-05-03-schroder-bernstein)より $\lvert A \times B \rvert = \lvert A \rvert$ である。
* **(2)** [包含](@def-02-01-subset) $A \subseteq A \cup B$ より $\lvert A \rvert \le \lvert A \cup B \rvert$ である。一方、仮定 $\lvert B \rvert \le \lvert A \rvert$ より[単射](@def-03-03-injective-surjective-bijective) $f: B \to A$ が存在する。$A \cup B = A \cup (B \setminus A)$（[互いに素](@def-02-02-union-intersection)）上で[写像](@def-03-01-map) $j: A \cup B \to A \times I_2$ を
  $$j(x) = \begin{cases} (x, 1) & (x \in A) \\ (f(x), 2) & (x \in B \setminus A) \end{cases}$$
  と定めると（[写像の貼り合わせ](@prp-03-01-gluing-maps)）、第2成分の区別と $f$ の[単射性](@def-03-03-injective-surjective-bijective)から $j$ は[単射](@def-03-03-injective-surjective-bijective)である。よって $\lvert A \cup B \rvert \le \lvert A \times I_2 \rvert$ である。ここで $I_2 = \{1, 2\}$ は空でない[有限集合](@def-05-01-finite-and-infinite)、$A$ は[無限集合](@def-05-01-finite-and-infinite)であるから[有限集合と無限集合の濃度比較](@prp-05-03-comparison-basic-properties)より $\lvert I_2 \rvert < \lvert A \rvert$（特に $\lvert I_2 \rvert \le \lvert A \rvert$）であり、(1) を $B = I_2$ に適用すると $\lvert A \times I_2 \rvert = \lvert A \rvert$ を得る。ゆえに $\lvert A \rvert \le \lvert A \cup B \rvert \le \lvert A \rvert$ となり、[シュレーダー＝ベルンシュタインの定理](@thm-05-03-schroder-bernstein)より $\lvert A \cup B \rvert = \lvert A \rvert$ である。（なお、「任意の[無限集合](@def-05-01-finite-and-infinite) $A$ に対して $A \approx A \times A$ が成り立つ」という[一般命題](@def-01-01-proposition)自体も、実は ZF 上で選択公理と[同値](@def-01-01-biconditional)であることが知られている。）
:::
