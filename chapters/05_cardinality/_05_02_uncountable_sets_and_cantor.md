## 非可算集合とカントールの定理

### 導入

前節 5.1 節では、[全単射](@def-03-03-injective-surjective-bijective)の存在によって[集合](@def-02-01-set-and-membership)の「大きさの一致」を表す[対等関係](@def-05-01-equinumerosity) $A \approx B$ を定義し、[有限集合](@def-05-01-finite-and-infinite)の厳密な理論のうえに[可算集合](@def-05-01-countable-set)の性質を展開した。そこで私たちが目撃したのは、自然数全体 $\mathbb{N}$ だけでなく、負の数を含む整数全体 $\mathbb{Z}$、2次元格子 $\mathbb{N} \times \mathbb{N}$、数直線上に稠密に分布する有理数全体 $\mathbb{Q}$、さらには空でない[可算集合](@def-05-01-countable-set)の（[写像表示](@def-03-01-map)による）有限列全体や整数係数多項式全体 $\mathbb{Z}[x]$ に至るまで、一見はるかに大きく思える[無限集合](@def-05-01-finite-and-infinite)が次々と $\mathbb{N}$ と同じ大きさ（[可算無限](@def-05-01-countable-set)）に収まってしまうという驚くべき事実であった。

ここで、きわめて自然な根本的疑問が生じる。**すべての[無限集合](@def-05-01-finite-and-infinite)は[可算無限集合](@def-05-01-countable-set)なのだろうか？ 言い換えれば、無限の「大きさ」は1種類しか存在しないのだろうか？**

1874 年、ゲオルク・カントールは実数全体の[集合](@def-02-01-set-and-membership) $\mathbb{R}$ が $\mathbb{N}$ と[対等](@def-05-01-equinumerosity)でない（すなわち**[非可算集合](@def-05-01-countable-set)**である）ことを証明し、無限にも異なる大きさの階層があることを世界で初めて明らかにした。さらに 1891 年には、今日**カントールの対角線論法**（Cantor's diagonal argument）として知られる驚くほど簡明かつ汎用的な論法を考案し、それを任意の[集合](@def-02-01-set-and-membership) $A$ とその[べき集合](@def-02-03-power-set) $\mathcal{P}(A)$ へ抽象化した**カントールの定理**を確立した。

本節では、次節 5.3 節（濃度の大小比較・ベルンシュタインの定理）や第6章（選択公理）を先取りすることなく、これまでの道具だけを用いて以下の3つの柱を厳密に証明する。

1. **2値無限列と[べき集合](@def-02-03-power-set)の[非可算性](@def-05-01-countable-set)（対角線論法の原型）:** 任意の[集合](@def-02-01-set-and-membership)に対する[対等関係](@def-05-01-equinumerosity) $\mathcal{P}(A) \approx \{0, 1\}^A$ を確立したうえで、実数の小数展開に伴う非一意性という技術的障害を避け、純粋に[集合](@def-02-01-set-and-membership)と[写像](@def-03-01-map)の枠組みで $\{0, 1\}^{\mathbb{N}}$（および $\mathcal{P}(\mathbb{N})$）が[非可算集合](@def-05-01-countable-set)であることを対角線論法によって証明する。
2. **実数集合 $\mathbb{R}$ の[非可算性](@def-05-01-countable-set):** $\{0, 1\}^{\mathbb{N}}$ から開区間 $(0, 1)$ への明示的な[単射](@def-03-03-injective-surjective-bijective) $\Phi$ を構成することで、開区間 $(0, 1)$・実数集合 $\mathbb{R}$・任意の開区間 $(a, b)$・無理数集合 $\mathbb{R} \setminus \mathbb{Q}$ の[非可算性](@def-05-01-countable-set)を完全に厳密に導く。あわせて、古典的な十進小数展開への直接の対角線論法と、$0.1000\dots = 0.0999\dots$ の非一意性を回避する仕組みを解説する。
3. **カントールの定理と無限の階層:** 対角線論法を任意の[集合](@def-02-01-set-and-membership) $A$ へ一般化したカントールの定理（[全射](@def-03-03-injective-surjective-bijective) $A \to \mathcal{P}(A)$ の非存在、特に $A \not\approx \mathcal{P}(A)$）を証明し、[べき集合](@def-02-03-power-set)の反復による終わりなき無限の階層と、すべての[集合](@def-02-01-set-and-membership)からなる[集合](@def-02-01-set-and-membership)（普遍集合）の非存在（カントールのパラドックス）を導く。

---

### 2値無限列とべき集合の非可算性：対角線論法の原型

実数直線 $\mathbb{R}$ の[非可算性](@def-05-01-countable-set)へ踏み込む前に、対角線論法の核心がもっとも純粋な形で現れる[集合](@def-02-01-set-and-membership)——$0$ と $1$ のみからなる無限列の全体 $\{0, 1\}^{\mathbb{N}}$、およびそれと[対等](@def-05-01-equinumerosity)な自然数の[べき集合](@def-02-03-power-set) $\mathcal{P}(\mathbb{N})$——を調べよう。

まず準備として、任意の[集合](@def-02-01-set-and-membership) $A$ の[べき集合](@def-02-03-power-set) $\mathcal{P}(A)$ と、$A$ から2元集合 $\{0, 1\}$ への[写像全体の集合](@def-03-01-set-of-maps)（[配置集合](@def-03-01-set-of-maps)）$\{0, 1\}^A$ が常に[対等](@def-05-01-equinumerosity)であることを、[特性関数](@def-03-01-basic-maps)を用いて厳密に証明しておく。

::: {#prp-05-02-powerset-and-binary-maps}
## べき集合と2値配置集合の対等性
任意の[集合](@def-02-01-set-and-membership) $A$（[空集合](@def-02-01-empty-set)を含む）に対し、[特性関数](@def-03-01-basic-maps)を対応させる[写像](@def-03-01-map)
$$\Xi: \mathcal{P}(A) \to \{0, 1\}^A, \qquad \Xi(S) = \chi_S \qquad \bigl(S \in \mathcal{P}(A)\bigr)$$ {#eq-05-02-powerset-binary-bijection}
は[全単射](@def-03-03-injective-surjective-bijective)である。したがって、
$$\mathcal{P}(A) \approx \{0, 1\}^A$$
が成り立つ。
:::

::: {.proof}
各[部分集合](@def-02-01-subset) $S \in \mathcal{P}(A)$ に対し、[特性関数](@def-03-01-basic-maps) $\chi_S: A \to \{0, 1\}$ は
$$\chi_S(a) = \begin{cases} 1 & (a \in S) \\ 0 & (a \in A \setminus S) \end{cases}$$
で定まる[写像](@def-03-01-map)であり $\chi_S \in \{0, 1\}^A$ であるから、$\Xi: \mathcal{P}(A) \to \{0, 1\}^A$ は well-defined である（$A = \emptyset$ のときも $\mathcal{P}(\emptyset) = \{\emptyset\}$ かつ $\{0, 1\}^{\emptyset} = \{(\emptyset, \{0, 1\}, \emptyset)\}$ であり、$\chi_\emptyset$ は唯一の[空写像](@prp-03-01-boundary-maps)となる：[空写像の存在と一意性](@prp-03-01-boundary-maps)）。

[逆向きの写像](@def-03-01-map) $\Upsilon: \{0, 1\}^A \to \mathcal{P}(A)$ を、[逆像](@def-03-02-image-and-preimage)によって
$$\Upsilon(u) = u^{-1}(\{1\}) = \{a \in A \mid u(a) = 1\} \qquad \bigl(u \in \{0, 1\}^A\bigr)$$
と定める（任意の $u \in \{0, 1\}^A$ に対し $u^{-1}(\{1\}) \subseteq A$ ゆえ well-defined）。

1. **$\Upsilon \circ \Xi = \mathrm{id}_{\mathcal{P}(A)}$ の確認:** 任意の $S \in \mathcal{P}(A)$ をとる。任意の $a \in A$ に対し、[特性関数](@def-03-01-basic-maps)の定義より
   $$a \in (\Upsilon \circ \Xi)(S) \;\Longleftrightarrow\; a \in \chi_S^{-1}(\{1\}) \;\Longleftrightarrow\; \chi_S(a) = 1 \;\Longleftrightarrow\; a \in S$$
   が成り立つ（$A = \emptyset$ のときは両辺とも $\emptyset$ として一致する）。したがって[外延性の原理](@def-02-01-set-equality)より $(\Upsilon \circ \Xi)(S) = S$ である。
2. **$\Xi \circ \Upsilon = \mathrm{id}_{\{0, 1\}^A}$ の確認:** 任意の $u \in \{0, 1\}^A$ をとり、$S = \Upsilon(u) = u^{-1}(\{1\}) \subseteq A$ とおく。[写像](@def-03-01-map) $(\Xi \circ \Upsilon)(u) = \chi_S$ と $u$ はともに[定義域](@def-03-01-map)が $A$、[終域](@def-03-01-map)が $\{0, 1\}$ である。任意の $a \in A$ に対し、$u(a) \in \{0, 1\}$ であるから、
   * $u(a) = 1$ のとき：$a \in u^{-1}(\{1\}) = S$ ゆえ $\chi_S(a) = 1 = u(a)$。
   * $u(a) = 0$ のとき：$u(a) \neq 1$ より $a \notin u^{-1}(\{1\}) = S$、すなわち $a \in A \setminus S$ ゆえ $\chi_S(a) = 0 = u(a)$。

   （$A = \emptyset$ のときは[全称条件](@def-01-03-quantifiers)が[空虚な真](@prp-02-01-vacuous-quantifiers)として成り立つ。）したがって[写像の相等条件](@prp-03-01-map-equality)より $(\Xi \circ \Upsilon)(u) = \chi_S = u$ である。

よって[写像の相等条件](@prp-03-01-map-equality)より $\Upsilon \circ \Xi = \mathrm{id}_{\mathcal{P}(A)}$ かつ $\Xi \circ \Upsilon = \mathrm{id}_{\{0, 1\}^A}$ が成り立ち、[逆写像の存在と一意性](@thm-03-03-inverse-existence-uniqueness)により $\Xi$ は[全単射](@def-03-03-injective-surjective-bijective)である。ゆえに $\mathcal{P}(A) \approx \{0, 1\}^A$ を得る。
:::

[べき集合と2値配置集合の対等性](@prp-05-02-powerset-and-binary-maps)により、自然数の[部分集合](@def-02-01-subset) $S \subseteq \mathbb{N}$ を1つ選ぶことは、無限の $0, 1$ 列 $u = (u(1), u(2), u(3), \dots) \in \{0, 1\}^{\mathbb{N}}$ を1つ選ぶことと完全に一対一に対応する。たとえば $2\mathbb{N} = \{2, 4, 6, \dots\}$ には $(0, 1, 0, 1, 0, 1, \dots)$ が対応する。

それでは、この無限列の全体 $\{0, 1\}^{\mathbb{N}}$ が自然数全体 $\mathbb{N}$ では決して数え尽くせないこと——すなわち、**最初の[非可算集合](@def-05-01-countable-set)の存在**——を対角線論法で証明しよう。

::: {#thm-05-02-binary-sequences-uncountable}
## 2値無限列 $\{0, 1\}^{\mathbb{N}}$ および $\mathcal{P}(\mathbb{N})$ の非可算性
以下が成り立つ。

1. 任意の[写像](@def-03-01-map) $f: \mathbb{N} \to \{0, 1\}^{\mathbb{N}}$ は**[全射](@def-03-03-injective-surjective-bijective)ではない**。
2. [集合](@def-02-01-set-and-membership) $\{0, 1\}^{\mathbb{N}}$ および自然数の[べき集合](@def-02-03-power-set) $\mathcal{P}(\mathbb{N})$ はいずれも**[非可算集合](@def-05-01-countable-set)**である（特に $\mathbb{N} \not\approx \{0, 1\}^{\mathbb{N}}$ かつ $\mathbb{N} \not\approx \mathcal{P}(\mathbb{N})$）。
:::

::: {.proof}
**(1)** [写像](@def-03-01-map) $f: \mathbb{N} \to \{0, 1\}^{\mathbb{N}}$ を任意にとる。各 $n \in \mathbb{N}$ に対し、$f(n)$ は $\mathbb{N}$ から $\{0, 1\}$ への[写像](@def-03-01-map)（すなわち $0, 1$ の無限列）であるから、その第 $n$ 成分 $(f(n))(n) \in \{0, 1\}$ がただ一つ定まる。そこで新しい[写像](@def-03-01-map) $u: \mathbb{N} \to \{0, 1\}$ を、各 $n \in \mathbb{N}$ に対して
$$u(n) = 1 - \bigl(f(n)\bigr)(n) = \begin{cases} 1 & \bigl((f(n))(n) = 0\bigr) \\ 0 & \bigl((f(n))(n) = 1\bigr) \end{cases}$$ {#eq-05-02-binary-diagonal}
と定める。任意の $n \in \mathbb{N}$ で $(f(n))(n) \in \{0, 1\}$ より $u(n) \in \{0, 1\}$ であるから、$u$ は well-defined であり $u \in \{0, 1\}^{\mathbb{N}}$ である。

ここで任意の $n \in \mathbb{N}$ をとる。定義式 @eq-05-02-binary-diagonal より、$(f(n))(n) = 0$ ならば $u(n) = 1 \neq 0 = (f(n))(n)$、$(f(n))(n) = 1$ ならば $u(n) = 0 \neq 1 = (f(n))(n)$ であるから、いずれにせよ
$$u(n) \neq \bigl(f(n)\bigr)(n)$$
が成り立つ。したがって[写像の相等条件](@prp-03-01-map-equality)の[対偶](@thm-01-02-contrapositive)により、すべての $n \in \mathbb{N}$ に対して $u \neq f(n)$ である。すなわち $u \notin \operatorname{Im}(f)$ であり、$\operatorname{Im}(f) \neq \{0, 1\}^{\mathbb{N}}$ を得る。よって[全射の特徴づけ](@prp-03-03-fiber-characterization)により $f$ は[全射](@def-03-03-injective-surjective-bijective)ではない。

**(2)** まず、[定値写像](@def-03-01-basic-maps) $c_0: \mathbb{N} \to \{0, 1\},\; n \mapsto 0$ は $\{0, 1\}^{\mathbb{N}}$ の元であるから $\{0, 1\}^{\mathbb{N}} \neq \emptyset$ である。[背理法](@thm-01-04-inference-laws)のため、$\{0, 1\}^{\mathbb{N}}$ が[可算集合](@def-05-01-countable-set)であると仮定しよう。すると $\{0, 1\}^{\mathbb{N}} \neq \emptyset$ より、[全射による可算性の特徴づけ](@thm-05-01-countable-characterizations)によって[全射](@def-03-03-injective-surjective-bijective) $f: \mathbb{N} \to \{0, 1\}^{\mathbb{N}}$ が存在することになるが、これは (1) に[矛盾](@def-01-02-tautology-contradiction)する。したがって $\{0, 1\}^{\mathbb{N}}$ は**[非可算集合](@def-05-01-countable-set)**である。

次に $\mathcal{P}(\mathbb{N})$ について考える。[べき集合と2値配置集合の対等性](@prp-05-02-powerset-and-binary-maps)より $\mathcal{P}(\mathbb{N}) \approx \{0, 1\}^{\mathbb{N}}$ であるから、[全単射](@def-03-03-injective-surjective-bijective)（特に[全射](@def-03-03-injective-surjective-bijective)）$\Xi: \mathcal{P}(\mathbb{N}) \to \{0, 1\}^{\mathbb{N}}$ が存在する。もし $\mathcal{P}(\mathbb{N})$ が[可算集合](@def-05-01-countable-set)であると仮定すると、[可算集合の全射像の可算性](@thm-05-01-countable-characterizations)により $\{0, 1\}^{\mathbb{N}}$ も[可算集合](@def-05-01-countable-set)となって[矛盾](@def-01-02-tautology-contradiction)する。よって $\mathcal{P}(\mathbb{N})$ も**[非可算集合](@def-05-01-countable-set)**である。[非可算集合](@def-05-01-countable-set)は定義より[可算無限集合](@def-05-01-countable-set)ではないから、特に $\mathbb{N} \not\approx \{0, 1\}^{\mathbb{N}}$ かつ $\mathbb{N} \not\approx \mathcal{P}(\mathbb{N})$ である。
:::

上の証明の美しさは、[写像](@def-03-01-map) $f$ の表を横に並べてみると一目で理解できる。第 $n$ 行に列 $f(n) = \bigl((f(n))(1), (f(n))(2), (f(n))(3), \dots\bigr)$ を書き並べた無限の表を思い浮かべたとき、@eq-05-02-binary-diagonal は表の**主対角線上の成分 $(f(1))(1), (f(2))(2), (f(3))(3), \dots$ をすべて反転させて新しい列 $u$ を作る操作**にほかならない。こうして作られた列 $u$ は、第 $1$ 行とは $1$ 列目で、第 $2$ 行とは $2$ 列目で、一般に第 $n$ 行とは $n$ 列目で必ず食い違うため、リストのどこにも現れ得ない。これが**[カントールの対角線論法](@thm-05-02-binary-sequences-uncountable)**の原型である。

---

### 実数集合 $\mathbb{R}$ の非可算性

次に、解析学の舞台である実数全体の[集合](@def-02-01-set-and-membership) $\mathbb{R}$ が[非可算集合](@def-05-01-countable-set)であることを証明しよう。

実数の十進小数展開を用いて直接対角線論法を適用する証明は広く知られているが、実はそこには **$0.1000\dots = 0.0999\dots$ のような小数表示の非一意性** という見落としやすい落とし穴がある。さらに、厳密に論じようとすると「任意の $x \in (0, 1)$ が十進展開をもつこと」自体の証明も必要になる。

そこで本書では、まず $\{0, 1\}^{\mathbb{N}}$ の各 $0, 1$ 列を「各桁が $4$ と $5$ のみからなる十進小数」へ対応させる**明示的な[単射](@def-03-03-injective-surjective-bijective) $\Phi: \{0, 1\}^{\mathbb{N}} \to (0, 1)$** を構成し、すでに純粋な集合論で証明済みの[2値無限列全体と自然数のべき集合の非可算性](@thm-05-02-binary-sequences-uncountable)へ帰着させるルートをとる。この方法には、① 実数の十進展開の存在性を仮定せずに完結する、② 次節 5.3 節でベルンシュタインの定理から $\mathcal{P}(\mathbb{N}) \approx \mathbb{R}$ を示す際にもこの[単射](@def-03-03-injective-surjective-bijective) $\Phi$ をそのまま再利用できる、という2つの大きな利点がある。

::: {.callout-note}
## 前提の補足：非負項無限級数の収束と無限等比級数
`SYLLABUS.md` の方針に従い、本書では実数 $\mathbb{R}$ の厳密な構成（デデキント切断や完備性の公理）には立ち入らない。2値無限列を開区間内の実数に対応させる際には、高校数学・初等解析学の標準的事実として次の2点を用いる。

1. **[有界](@def-04-04-bounds-and-sup-inf)な単調増加数列の収束:** すべての項が非負である実数の無限級数 $\sum_{k=1}^{\infty} a_k$（$a_k \ge 0$）において、部分和 $S_N = \sum_{k=1}^{N} a_k$ が[上に有界](@def-04-04-bounds-and-sup-inf)（ある定数 $M$ に対しすべての $N$ で $S_N \le M$）であれば、極限 $\lim_{N \to \infty} S_N \in \mathbb{R}$ がただ一つ定まり、すべての $N$ に対し $S_N \le \sum_{k=1}^{\infty} a_k \le M$ が成り立つ。また収束する2数列の差の極限は極限の差に等しく、弱不等号（$\ge$）は極限移行で保存される。
2. **無限等比級数の和の公式:** 任意の $m \in \mathbb{N}$ と $N > m$ に対し、等比数列の和の公式より
   $$\sum_{k = m + 1}^{N} \frac{1}{10^k} = \frac{1}{10^{m+1}} \cdot \frac{1 - 10^{-(N - m)}}{1 - 10^{-1}} = \frac{1}{9 \cdot 10^m}\left(1 - \frac{1}{10^{N - m}}\right) < \frac{1}{9 \cdot 10^m}$$
   であり、特に $\sum_{k=1}^{\infty} \frac{1}{10^k} = \frac{1}{9}$、$\sum_{k = m + 1}^{\infty} \frac{1}{10^k} = \frac{1}{9 \cdot 10^m}$ が成り立つ。
:::

::: {#lem-05-02-binary-to-interval-injection}
## $\{0, 1\}^{\mathbb{N}}$ から開区間 $(0, 1)$ への単射の構成
各 $u \in \{0, 1\}^{\mathbb{N}}$ に対し、無限級数
$$\Phi(u) = \sum_{k = 1}^{\infty} \frac{4 + u(k)}{10^k}$$ {#eq-05-02-binary-to-interval}
は開区間 $(0, 1)$ 内のただ一つの実数に収束し、これにより定まる[写像](@def-03-01-map) $\Phi: \{0, 1\}^{\mathbb{N}} \to (0, 1)$ は**[単射](@def-03-03-injective-surjective-bijective)**である。
:::

::: {.proof}
まず $\Phi$ の well-defined 性を確認する。任意の $u \in \{0, 1\}^{\mathbb{N}}$ と各 $N \in \mathbb{N}$ に対し、部分和を
$$S_N(u) = \sum_{k = 1}^{N} \frac{4 + u(k)}{10^k}$$
とおく。各 $k \in \mathbb{N}$ で $u(k) \in \{0, 1\}$ であるから $4 \le 4 + u(k) \le 5$ であり、各項は正の実数であって
$$\frac{4}{10^k} \le \frac{4 + u(k)}{10^k} \le \frac{5}{10^k}$$
を満たす。よって $S_N(u)$ は $N$ に関して単調増加であり、かつ等比級数の和の公式より任意の $N \in \mathbb{N}$ に対し
$$\frac{4}{9}\left(1 - \frac{1}{10^N}\right) = \sum_{k = 1}^{N} \frac{4}{10^k} \le S_N(u) \le \sum_{k = 1}^{N} \frac{5}{10^k} = \frac{5}{9}\left(1 - \frac{1}{10^N}\right) < \frac{5}{9}$$
が成り立つ。[上に有界](@def-04-04-bounds-and-sup-inf)な単調増加実数列はただ一つの実数極限をもつから、$\Phi(u) = \lim_{N \to \infty} S_N(u) \in \mathbb{R}$ が一意に定まり、$N \to \infty$ の極限移行により
$$0 < \frac{4}{9} \le \Phi(u) \le \frac{5}{9} < 1$$
すなわち $\Phi(u) \in (0, 1)$ を得る。ゆえに[写像](@def-03-01-map) $\Phi: \{0, 1\}^{\mathbb{N}} \to (0, 1)$ は well-defined である。

次に $\Phi$ の[単射性](@def-03-03-injective-surjective-bijective)を[対偶](@thm-01-02-contrapositive)で証明する。任意の $u, v \in \{0, 1\}^{\mathbb{N}}$ に対し $u \neq v$ と仮定する。[写像の相等条件](@prp-03-01-map-equality)の[対偶](@thm-01-02-contrapositive)により、2つの列の値が異なる添字の[集合](@def-02-01-set-and-membership)
$$D = \{k \in \mathbb{N} \mid u(k) \neq v(k)\} \subseteq \mathbb{N}$$
は空でない。$(\mathbb{N}, \le)$ の[整列性](@thm-04-04-natural-numbers-well-ordering)により、$D$ は[最小元](@def-04-04-max-min-maximal-minimal) $m = \min D \in \mathbb{N}$ をもつ。$u(m), v(m) \in \{0, 1\}$ かつ $u(m) \neq v(m)$ であるから、$u$ と $v$ の対称性より一般性を失わず **$u(m) = 1$ かつ $v(m) = 0$** と仮定してよい（すなわち $u(m) - v(m) = 1$）。

このとき、

* $1 \le k < m$ を満たすすべての $k$ に対しては、$m$ の最小性より $k \notin D$、すなわち $u(k) = v(k)$ であり、$u(k) - v(k) = 0$ である。
* $k > m$ を満たすすべての $k$ に対しては、$u(k), v(k) \in \{0, 1\}$ より $u(k) - v(k) \ge 0 - 1 = -1$ である。

したがって、任意の整数 $N \ge m$ に対する部分和の差を計算すると（$N = m$ のとき第2項の空和は $0$ とみなす）、
$$\begin{aligned}
S_N(u) - S_N(v)
&= \sum_{k = 1}^{N} \frac{u(k) - v(k)}{10^k}
= \frac{u(m) - v(m)}{10^m} + \sum_{k = m + 1}^{N} \frac{u(k) - v(k)}{10^k} \\
&\ge \frac{1}{10^m} - \sum_{k = m + 1}^{N} \frac{1}{10^k}
> \frac{1}{10^m} - \frac{1}{9 \cdot 10^m}
= \frac{8}{9 \cdot 10^m}
\end{aligned}$$
が成り立つ。$N \to \infty$ の極限をとると、収束列の差の極限および弱不等号の保存により
$$\Phi(u) - \Phi(v) = \lim_{N \to \infty} \bigl(S_N(u) - S_N(v)\bigr) \ge \frac{8}{9 \cdot 10^m} > 0$$ {#eq-05-02-injection-gap}
を得る。したがって $\Phi(u) \neq \Phi(v)$ であり、$\Phi: \{0, 1\}^{\mathbb{N}} \to (0, 1)$ は[単射](@def-03-03-injective-surjective-bijective)である。
:::

[2値無限列から開区間への単射の構成](@lem-05-02-binary-to-interval-injection)と[2値無限列全体と自然数のべき集合の非可算性](@thm-05-02-binary-sequences-uncountable)を組み合わせると、実数集合 $\mathbb{R}$ およびその重要な[部分集合](@def-02-01-subset)の[非可算性](@def-05-01-countable-set)が一気に証明される。

::: {#thm-05-02-reals-uncountable}
## 実数集合 $\mathbb{R}$ および関連集合の非可算性
以下はいずれも**[非可算集合](@def-05-01-countable-set)**である。

1. 開区間 $(0, 1)$。
2. 実数全体の[集合](@def-02-01-set-and-membership) $\mathbb{R}$、および任意の実数 $a < b$ に対する開区間 $(a, b)$。
3. 無理数全体の[集合](@def-02-01-set-and-membership) $\mathbb{R} \setminus \mathbb{Q}$。
:::

::: {.proof}
**(1)** [背理法](@thm-01-04-inference-laws)により、開区間 $(0, 1)$ が[可算集合](@def-05-01-countable-set)であると仮定する。すると[単射による可算性の特徴づけ](@thm-05-01-countable-characterizations)により、[単射](@def-03-03-injective-surjective-bijective) $h: (0, 1) \to \mathbb{N}$ が存在する。[先に構成した単射](@lem-05-02-binary-to-interval-injection) $\Phi: \{0, 1\}^{\mathbb{N}} \to (0, 1)$ と[合成](@def-03-03-composition)すると、$h \circ \Phi: \{0, 1\}^{\mathbb{N}} \to \mathbb{N}$ は[単射の合成](@thm-03-03-composition-inj-surj)ゆえ[単射](@def-03-03-injective-surjective-bijective)である。よって再び[単射による可算性の特徴づけ](@thm-05-01-countable-characterizations)により $\{0, 1\}^{\mathbb{N}}$ が[可算集合](@def-05-01-countable-set)となるが、これは[2値無限列全体と自然数のべき集合の非可算性](@thm-05-02-binary-sequences-uncountable)に[矛盾](@def-01-02-tautology-contradiction)する。したがって $(0, 1)$ は[非可算集合](@def-05-01-countable-set)である。

**(2)** まず、5.1 節の @exm-05-01-cardinality-examples の (2) で証明したとおり、$f(x) = \ln\frac{x}{1 - x}$ により $(0, 1) \approx \mathbb{R}$ である。もし $\mathbb{R}$ が[可算集合](@def-05-01-countable-set)であると仮定すると、[全単射](@def-03-03-injective-surjective-bijective)（特に[全射](@def-03-03-injective-surjective-bijective)）$f^{-1}: \mathbb{R} \to (0, 1)$ が存在するため、[可算集合の全射像の可算性](@thm-05-01-countable-characterizations)により $(0, 1)$ も[可算集合](@def-05-01-countable-set)となって (1) に[矛盾](@def-01-02-tautology-contradiction)する（あるいは $(0, 1) \subseteq \mathbb{R}$ より[可算集合の部分集合の可算性](@thm-05-01-countable-characterizations)の[対偶](@thm-01-02-contrapositive)からも直ちに従う）。よって $\mathbb{R}$ は[非可算集合](@def-05-01-countable-set)である。

次に、任意の実数 $a < b$ に対する開区間 $(a, b)$ について、[写像](@def-03-01-map)
$$\ell: (0, 1) \to (a, b), \quad \ell(x) = a + (b - a)x, \qquad \ell^{-1}: (a, b) \to (0, 1), \quad \ell^{-1}(y) = \frac{y - a}{b - a}$$
を考える。$b - a > 0$ より $0 < x < 1 \Leftrightarrow a < a + (b - a)x < b$ であり、$\ell^{-1} \circ \ell = \mathrm{id}_{(0, 1)}$ かつ $\ell \circ \ell^{-1} = \mathrm{id}_{(a, b)}$ が成り立つため[逆写像の存在と一意性](@thm-03-03-inverse-existence-uniqueness)により $\ell$ は[全単射](@def-03-03-injective-surjective-bijective)、すなわち $(0, 1) \approx (a, b)$ である。したがってもし $(a, b)$ が[可算集合](@def-05-01-countable-set)ならば、[全射](@def-03-03-injective-surjective-bijective) $\ell^{-1}: (a, b) \to (0, 1)$ により $(0, 1)$ も[可算集合](@def-05-01-countable-set)となって (1) に[矛盾](@def-01-02-tautology-contradiction)する。よって $(a, b)$ も[非可算集合](@def-05-01-countable-set)である。

**(3)** $\mathbb{Q} \subseteq \mathbb{R}$ であるから $\mathbb{R} = \mathbb{Q} \cup (\mathbb{R} \setminus \mathbb{Q})$ が成り立つ。[背理法](@thm-01-04-inference-laws)のため無理数集合 $\mathbb{R} \setminus \mathbb{Q}$ が[可算集合](@def-05-01-countable-set)であると仮定すると、有理数集合 $\mathbb{Q}$ も[可算集合](@def-05-01-countable-set)である（[有理数全体の可算無限性](@thm-05-01-finite-ops-and-Q)）から、[有限個の可算集合の和集合の可算性](@thm-05-01-finite-ops-and-Q)により $\mathbb{R} = \mathbb{Q} \cup (\mathbb{R} \setminus \mathbb{Q})$ が[可算集合](@def-05-01-countable-set)となり、(2) に[矛盾](@def-01-02-tautology-contradiction)する。よって無理数全体の[集合](@def-02-01-set-and-membership) $\mathbb{R} \setminus \mathbb{Q}$ は[非可算集合](@def-05-01-countable-set)である。
:::

::: {.callout-note}
## 補足：古典的な十進展開への直接の対角線論法と非一意性 $0.1000\dots = 0.0999\dots$ の回避
多くの教科書では、$(0, 1)$ の[非可算性](@def-05-01-countable-set)を次のように**十進小数展開に直接対角線論法を適用する**形で証明する（別証）。

1. $(0, 1)$ が[可算集合](@def-05-01-countable-set)であると仮定すると、$(0, 1) \neq \emptyset$ より[全射](@def-03-03-injective-surjective-bijective) $g: \mathbb{N} \to (0, 1)$ が存在する。
2. 各 $x \in (0, 1)$ には「末尾に $9$ が無限に続かない」十進小数展開 $x = 0.d_1 d_2 d_3 \dots = \sum_{k=1}^{\infty} \frac{d_k}{10^k}$（$d_k \in \{0, 1, \dots, 9\}$）が**ただ一つ**定まる。この一意な表現規則を採用することで、選択公理を用いることなくすべての $n \in \mathbb{N}$ に対する十進展開の族 $g(n) = 0.d_{n, 1} d_{n, 2} d_{n, 3} \dots$ が同時に一意に定まる。
3. 対角成分 $d_{n, n}$ に基づいて、新しい数字列 $(c_n)_{n \in \mathbb{N}}$ を
   $$c_n = \begin{cases} 4 & (d_{n, n} \neq 4) \\ 5 & (d_{n, n} = 4) \end{cases}$$
   と定め、実数 $c = 0.c_1 c_2 c_3 \dots = \sum_{k=1}^{\infty} \frac{c_k}{10^k} \in \bigl[\frac{4}{9}, \frac{5}{9}\bigr] \subseteq (0, 1)$ を作る。
4. 任意の $n \in \mathbb{N}$ に対し $c_n \neq d_{n, n}$ であり、さらに $c$ の各桁は **$4$ と $5$ のみ** からなる。もし $c = g(n) = \sum_{k=1}^{\infty} \frac{d_{n, k}}{10^k}$ が成り立つと仮定して最小の不一致位置 $m$ をとると、$c_m \in \{4, 5\}$ ゆえ $c_m$ と $d_{n, m}$ の差が $1$ 以上あるにもかかわらず、$k > m$ での残りの桁は $|c_k - d_{n, k}| \le 9$ である——ここで本当に[矛盾](@def-01-02-tautology-contradiction)を出すには、実は $c_k \in \{4, 5\}$ だから $c_m > d_{n, m}$ なら $c_k - d_{n, k} \ge 4 - 9 = -5$、$c_m < d_{n, m}$ なら $d_{n, k} - c_k \ge 0 - 5 = -5$ となり、いずれにせよ
   $$|c - g(n)| \ge \frac{1}{10^m} - \sum_{k = m + 1}^{\infty} \frac{5}{10^k} = \frac{1}{10^m} - \frac{5}{9 \cdot 10^m} = \frac{4}{9 \cdot 10^m} > 0$$
   と評価できる！ したがって $c$ は $g(n)$ のどの十進展開とも一致し得ず（すなわち $c \neq g(n)$）、$g$ の[全射性](@def-03-03-injective-surjective-bijective)に[矛盾](@def-01-02-tautology-contradiction)する。

このように、新しい数 $c$ の各桁を $0$ とも $9$ とも異なる2数字（たとえば $4$ と $5$）に限定する理由は、**十進展開の非一意性 $0.d_1 \dots d_m 000\dots = 0.d_1 \dots (d_m - 1) 999\dots$（ただし $d_m \ge 1$）に巻き込まれるのを確実に防ぐため**である。異なる数字列が同じ実数を表す場合、桁の違いだけから実数の違いを結論することはできない。本節の主証明（[2値無限列から開区間への単射の構成](@lem-05-02-binary-to-interval-injection) → [実数集合の非可算性](@thm-05-02-reals-uncountable)）は、この $4, 5$ の工夫を[単射](@def-03-03-injective-surjective-bijective) $\Phi$ として切り出し、さらに「一般の $x \in (0, 1)$ の十進展開の存在性」すら不要にした洗練版と位置づけられる。
:::

![2値無限列に対するカントールの対角線論法と、単射 Φ による開区間 (0, 1) への埋め込み](../../assets/figures/fig-05-02-diagonal-argument.svg){#fig-05-02-diagonal-argument}

<!-- FIGURE_SPEC
id: fig-05-02-diagonal-argument
output: assets/figures/fig-05-02-diagonal-argument.svg
type: svg
size: 960x450
description: |
  左右2パネル構成で、2値無限列に対する対角線論法と、{0, 1}^ℕ から (0, 1) への単射 Φ の仕組みを視覚化する。
  左パネル「(a) 2値無限列 {0, 1}^ℕ の対角線論法」:
    f(1), f(2), f(3), f(4), f(5), … の各行に 0 と 1 からなる無限列を格子表として並べる:
      f(1) = (0, 1, 1, 0, 1, …)  [第1成分 0 を青枠ハイライト]
      f(2) = (1, 1, 0, 1, 0, …)  [第2成分 1 を青枠ハイライト]
      f(3) = (0, 0, 0, 1, 1, …)  [第3成分 0 を青枠ハイライト]
      f(4) = (1, 0, 1, 1, 0, …)  [第4成分 1 を青枠ハイライト]
      f(5) = (0, 1, 0, 0, 0, …)  [第5成分 0 を青枠ハイライト]
    斜めの対角線 (f(n))(n) を薄い青帯で結び、その下に矢印「対角反転 u(n) = 1 - (f(n))(n)」を経て、
    新しい列 u = (1, 0, 1, 0, 1, …) を赤系強調ボックスで表示する。
    「第 n 成分で f(n) と必ず不一致 ⇒ u ∉ Im(f)（全射は存在しない）」と注記。
  右パネル「(b) 単射 Φ: {0, 1}^ℕ → (0, 1) の構成と非一意性の回避」:
    上部に2値列 u = (0, 1, 1, 0, 1, …) から各桁を 0→4, 1→5 に変換する緑矢印を描き、
    十進小数 Φ(u) = 0.45545… = Σ (4 + u(k)) / 10^k を示す。
    中段に開区間 (0, 1) の数直線（両端 0, 1 に白抜き丸）を描き、中央の区間 [4/9, 5/9] を緑帯で強調して Φ({0, 1}^ℕ) ⊆ [4/9, 5/9] ⊊ (0, 1) を示す。
    下部に単射性のギャップ評価図を描き、最小不一致位置 m（u(m)=1, v(m)=0）に対して
    |Φ(u) - Φ(v)| ≥ 8 / (9 · 10^m) > 0 となり 0.1000… = 0.0999… の衝突が起こらないことを注記。
labels:
  - "(a) 2値無限列 {0, 1}^ℕ の対角線論法"
  - "(b) 単射 Φ: {0, 1}^ℕ → (0, 1) と非一意性の回避"
  - "u(n) = 1 - (f(n))(n)"
  - "u ∉ Im(f)"
  - "0 ↦ 4,  1 ↦ 5"
  - "Φ(u) = Σ (4 + u(k)) / 10^k"
  - "[4/9, 5/9] ⊊ (0, 1)"
  - "|Φ(u) - Φ(v)| ≥ 8 / (9 · 10^m) > 0"
style_notes: "白背景、クリーンな学術図表スタイル。左パネルは対角成分を青、反転結果 u を赤で明瞭に対比し、右パネルは写像 Φ と閉区間 [4/9, 5/9] を緑で強調する。文字と枠線の重なりを避ける。"
-->

[対角線論法の原型](@thm-05-02-binary-sequences-uncountable)を @fig-05-02-diagonal-argument の (a) に、[単射](@def-03-03-injective-surjective-bijective) $\Phi: \{0, 1\}^{\mathbb{N}} \to (0, 1)$ による $4/5$ 十進制限の視覚的イメージを @fig-05-02-diagonal-argument の (b) に示した。

---

### カントールの定理と無限の階層

ここまでに示した[2値無限列全体と自然数のべき集合の非可算性](@thm-05-02-binary-sequences-uncountable)では、$\mathbb{N}$ から $\mathcal{P}(\mathbb{N}) \approx \{0, 1\}^{\mathbb{N}}$ への[全射](@def-03-03-injective-surjective-bijective)が存在しないことを証明した。この証明を[べき集合](@def-02-03-power-set) $\mathcal{P}(\mathbb{N})$ の言葉で読み直してみよう。

[写像](@def-03-01-map) $f: \mathbb{N} \to \mathcal{P}(\mathbb{N})$ が与えられたとき、各 $n \in \mathbb{N}$ に対応する $0, 1$ 列は[特性関数](@def-03-01-basic-maps) $\chi_{f(n)}$ であり、対角成分が $0$ であるとは「$n \notin f(n)$」、$1$ であるとは「$n \in f(n)$」を意味する。したがって対角成分を反転して得られる[部分集合](@def-02-01-subset) $D \in \mathcal{P}(\mathbb{N})$ は、ただ1行の式
$$D = \{n \in \mathbb{N} \mid n \notin f(n)\}$$
に集約される！ 驚くべきことに、この構成では**$\mathbb{N}$ が自然数全体の[集合](@def-02-01-set-and-membership)であること（自然数の順序や四則演算、[可算性](@def-05-01-countable-set)）を何ひとつ使っていない**。$\mathbb{N}$ をまったく任意の[集合](@def-02-01-set-and-membership) $A$ に置き換えても、証明はそのまま1文字も損なわれず成立する。これが集合論の金字塔、**カントールの定理**である。

::: {#thm-05-02-cantors-theorem}
## カントールの定理
任意の[集合](@def-02-01-set-and-membership) $A$（[空集合](@def-02-01-empty-set)を含む）に対し、以下が成り立つ。

1. $A$ から[べき集合](@def-02-03-power-set) $\mathcal{P}(A)$ への**[単射](@def-03-03-injective-surjective-bijective)**が存在する。
2. $A$ から[べき集合](@def-02-03-power-set) $\mathcal{P}(A)$ への**[全射](@def-03-03-injective-surjective-bijective)は存在しない**。
3. 特に、$A$ は自身の[べき集合](@def-02-03-power-set) $\mathcal{P}(A)$ および [2値配置集合](@def-03-01-set-of-maps) $\{0, 1\}^A$ のいずれとも[対等](@def-05-01-equinumerosity)でない。すなわち、
   $$A \not\approx \mathcal{P}(A) \qquad\text{かつ}\qquad A \not\approx \{0, 1\}^A$$ {#eq-05-02-cantors-theorem}
   が成り立つ。
:::

::: {.proof}
**(1)** [写像](@def-03-01-map) $j: A \to \mathcal{P}(A)$ を、各元 $a \in A$ に単元集合 $\{a\} \subseteq A$ を対応させる規則
$$j(a) = \{a\} \qquad (a \in A)$$
によって定める（任意の $a \in A$ に対し $\{a\} \subseteq A$ ゆえ $\{a\} \in \mathcal{P}(A)$ であり well-defined である。$A = \emptyset$ のときは[空写像](@prp-03-01-boundary-maps) $\emptyset \to \mathcal{P}(\emptyset)$ を定める）。任意の $a_1, a_2 \in A$ に対し $j(a_1) = j(a_2)$、すなわち $\{a_1\} = \{a_2\}$ と仮定する。すると $a_1 \in \{a_1\} = \{a_2\}$ であるから $a_1 = a_2$ を得る（$A = \emptyset$ のときは[単射条件](@def-03-03-injective-surjective-bijective)が[空虚な真](@prp-02-01-vacuous-quantifiers)として成り立つ）。よって $j: A \to \mathcal{P}(A)$ は[単射](@def-03-03-injective-surjective-bijective)である。

**(2)** $f: A \to \mathcal{P}(A)$ を任意の[写像](@def-03-01-map)とする。$A$ の[部分集合](@def-02-01-subset)（**対角集合**）$D \in \mathcal{P}(A)$ を[内包的記法](@eq-02-01-set-builder)により
$$D = \{a \in A \mid a \notin f(a)\}$$ {#eq-05-02-cantor-diagonal-set}
と定める（任意の $a \in A$ に対し $f(a)$ は $A$ の[部分集合](@def-02-01-subset)であるから[述語](@def-01-03-predicate) $a \notin f(a)$ は明確な[真理値](@def-01-01-proposition)をもち、$D \subseteq A$ すなわち $D \in \mathcal{P}(A)$ が well-defined に定まる）。

以下、$D \notin \operatorname{Im}(f)$ であることを[背理法](@thm-01-04-inference-laws)で証明する。もし $D \in \operatorname{Im}(f)$ であると仮定すると、ある元 $a_0 \in A$ が存在して
$$f(a_0) = D$$
が成り立つ（なお $A = \emptyset$ のときは、そもそも $a_0 \in \emptyset$ を満たす元が存在しないためこの時点で直ちに[矛盾](@def-01-02-tautology-contradiction)する：実際 $D = \emptyset \in \mathcal{P}(\emptyset) = \{\emptyset\}$ であるが $\operatorname{Im}(f) = \emptyset$ である）。

この元 $a_0 \in A$ が[集合](@def-02-01-set-and-membership) $D$ に属するかどうかを考える。@eq-05-02-cantor-diagonal-set の定義に $a = a_0$ を適用すると、
$$a_0 \in D \;\Longleftrightarrow\; a_0 \notin f(a_0)$$
が成り立つ。ここで仮定 $f(a_0) = D$ を右辺に代入すると、
$$a_0 \in D \;\Longleftrightarrow\; a_0 \notin D$$ {#eq-05-02-cantor-contradiction}
を得る。しかし[排中律と無矛盾律](@thm-01-02-basic-laws)により、[命題](@def-01-01-proposition)「$a_0 \in D$」とその[否定](@def-01-01-negation)「$a_0 \notin D$」は必ず一方が真で他方が偽であるから、@eq-05-02-cantor-contradiction は[矛盾](@def-01-02-tautology-contradiction)である（実際、$a_0 \in D$ なら $a_0 \notin D$ となり[矛盾](@def-01-02-tautology-contradiction)し、$a_0 \notin D$ なら $a_0 \in D$ となって[矛盾](@def-01-02-tautology-contradiction)する）。

よって $D \notin \operatorname{Im}(f)$ である。$D \in \mathcal{P}(A)$ より $\operatorname{Im}(f) \neq \mathcal{P}(A)$ であるから、[全射の特徴づけ](@prp-03-03-fiber-characterization)により $f$ は[全射](@def-03-03-injective-surjective-bijective)ではない。

**(3)** もし $A \approx \mathcal{P}(A)$ ならば、[全単射](@def-03-03-injective-surjective-bijective)（特に[全射](@def-03-03-injective-surjective-bijective)）$f: A \to \mathcal{P}(A)$ が存在することになり (2) に[矛盾](@def-01-02-tautology-contradiction)する。よって $A \not\approx \mathcal{P}(A)$ である。さらに[べき集合と2値配置集合の対等性](@prp-05-02-powerset-and-binary-maps)より $\mathcal{P}(A) \approx \{0, 1\}^A$ であるから、もし $A \approx \{0, 1\}^A$ ならば[対等の同値律](@prp-05-01-equinumerosity-properties)により $A \approx \mathcal{P}(A)$ となって[矛盾](@def-01-02-tautology-contradiction)する。よって $A \not\approx \{0, 1\}^A$ も成り立つ。
:::

[有限集合](@def-05-01-finite-and-infinite) $A$ に対しては、$|A| = n$ のとき $|\mathcal{P}(A)| = 2^n$ であり、すべての $n \in \mathbb{N}_0$ で $n < 2^n$ が成り立つため、[カントールの定理](@thm-05-02-cantors-theorem)は自明に見えるかもしれない。しかし[カントールの定理](@thm-05-02-cantors-theorem)の真価は、**$A$ がどのような[無限集合](@def-05-01-finite-and-infinite)であっても**、[べき集合](@def-02-03-power-set) $\mathcal{P}(A)$ をとる操作によって必ず「$A$ から[単射](@def-03-03-injective-surjective-bijective)はあるが[全射](@def-03-03-injective-surjective-bijective)（したがって[全単射](@def-03-03-injective-surjective-bijective)）は決して存在しない」真に大きな[集合](@def-02-01-set-and-membership)が生まれることを保証する点にある。

さらに、3.3 節の[片側逆写像と単射・全射の関係](@prp-03-03-one-sided-inverses)を[カントールの定理](@thm-05-02-cantors-theorem)と組み合わせると、選択公理やベルンシュタインの定理を一切使わずに、次の3つの重要な帰結が直ちに導かれる。

::: {#cor-05-02-infinite-hierarchy-and-no-universal-set}
## カントールの定理の帰結：無限の階層と普遍集合の非存在
以下が成り立つ。

1. **[単射](@def-03-03-injective-surjective-bijective)と[べき集合](@def-02-03-power-set)の[非全射性](@def-03-03-injective-surjective-bijective):** [集合](@def-02-01-set-and-membership) $A, B$ の間に[単射](@def-03-03-injective-surjective-bijective) $i: A \to B$ が存在するならば、$A$ から $\mathcal{P}(B)$ への**[全射](@def-03-03-injective-surjective-bijective)は存在しない**（特に $A \not\approx \mathcal{P}(B)$）。
2. **終わりなき無限の階層:** 任意の[集合](@def-02-01-set-and-membership) $A$ に対し、漸化式
   $$A_0 = A, \qquad A_{n + 1} = \mathcal{P}(A_n) \qquad (n \in \mathbb{N}_0)$$ {#eq-05-02-power-hierarchy}
   を満たす[集合列](@def-02-04-set-family) $(A_n)_{n \in \mathbb{N}_0}$ を考える（素朴集合論の枠組みでは自然数上の再帰的定義によってこの[集合列](@def-02-04-set-family)が一意に定まることを前提とする；厳密な存在と一意性の正当化には公理的集合論における再帰定理・置換公理が用いられるが、任意の固定された $N \in \mathbb{N}_0$ までの有限列 $(A_0, \dots, A_N)$ の存在と一意性自体は[数学的帰納法](@prp-01-04-mathematical-induction)のみで従う）。このとき任意の $m, n \in \mathbb{N}_0$ に対し、
   * $m < n$ ならば $A_m$ から $A_n$ への[全射](@def-03-03-injective-surjective-bijective)は存在しない。
   * $m \neq n$ ならば $A_m \not\approx A_n$ である。

   特に $A_0 = \mathbb{N}$ とすれば、$\mathbb{N},\; \mathcal{P}(\mathbb{N}),\; \mathcal{P}(\mathcal{P}(\mathbb{N})),\; \dots$ はどの2つも[対等](@def-05-01-equinumerosity)でない無限個の[集合](@def-02-01-set-and-membership)からなる階層をなす。
3. **すべての[集合](@def-02-01-set-and-membership)からなる[集合](@def-02-01-set-and-membership)（普遍集合）の非存在（カントールのパラドックス）:** すべての[集合](@def-02-01-set-and-membership)を元として含む[集合](@def-02-01-set-and-membership) $V$（すなわち任意の[集合](@def-02-01-set-and-membership) $X$ に対し $X \in V$ を満たす[集合](@def-02-01-set-and-membership) $V$）は**存在しない**。
:::

::: {.proof}
**(1)** [単射](@def-03-03-injective-surjective-bijective) $i: A \to B$ が存在すると仮定する。$A = \emptyset$ の場合と $A \neq \emptyset$ の場合に分ける。

* **$A = \emptyset$ のとき:** 任意の[写像](@def-03-01-map) $f: \emptyset \to \mathcal{P}(B)$ は[値域](@def-03-01-map)が $\operatorname{Im}(f) = \emptyset$ である。一方 $\emptyset \in \mathcal{P}(B)$ より $\mathcal{P}(B) \neq \emptyset$ であるから $\operatorname{Im}(f) \neq \mathcal{P}(B)$ であり、$f$ は[全射](@def-03-03-injective-surjective-bijective)ではない。
* **$A \neq \emptyset$ のとき:** [左逆写像と単射の関係](@prp-03-03-one-sided-inverses)により、[単射](@def-03-03-injective-surjective-bijective) $i: A \to B$ は[左逆写像](@def-03-03-inverses) $r: B \to A$（$r \circ i = \mathrm{id}_A$）をもつ。この関係は「$i$ が $r$ の[右逆写像](@def-03-03-inverses)である」ことを意味するから、[右逆写像と全射の関係](@prp-03-03-one-sided-inverses)により $r: B \to A$ は**[全射](@def-03-03-injective-surjective-bijective)**である。ここで[背理法](@thm-01-04-inference-laws)のため、[全射](@def-03-03-injective-surjective-bijective) $f: A \to \mathcal{P}(B)$ が存在すると仮定すると、[合成写像](@def-03-03-composition) $f \circ r: B \to \mathcal{P}(B)$ は[全射の合成](@thm-03-03-composition-inj-surj)ゆえ[全射](@def-03-03-injective-surjective-bijective)となる。しかしこれは[カントールの定理](@thm-05-02-cantors-theorem)に[矛盾](@def-01-02-tautology-contradiction)する。

したがっていずれの場合も $A$ から $\mathcal{P}(B)$ への[全射](@def-03-03-injective-surjective-bijective)は存在せず、特に[全単射](@def-03-03-injective-surjective-bijective)も存在しないから $A \not\approx \mathcal{P}(B)$ である。

**(2)** @eq-05-02-power-hierarchy を満たす[集合列](@def-02-04-set-family) $(A_n)_{n \in \mathbb{N}_0}$ について、まず任意の固定された $m \in \mathbb{N}_0$ と任意の $k \in \mathbb{N}_0$ に対し、[単射](@def-03-03-injective-surjective-bijective) $i_{m, m + k}: A_m \to A_{m + k}$ が存在することを $k$ に関する[数学的帰納法](@prp-01-04-mathematical-induction)（$0$ 開始版）で示す。

* $k = 0$ のとき：[恒等写像](@def-03-01-basic-maps) $\mathrm{id}_{A_m}: A_m \to A_m$ は[単射](@def-03-03-injective-surjective-bijective)である。
* $k$ で[単射](@def-03-03-injective-surjective-bijective) $i_{m, m + k}: A_m \to A_{m + k}$ が存在すると仮定すると、[カントールの定理](@thm-05-02-cantors-theorem)による[単射](@def-03-03-injective-surjective-bijective) $j: A_{m + k} \to \mathcal{P}(A_{m + k}) = A_{m + k + 1}$ と[合成](@def-03-03-composition)した $j \circ i_{m, m + k}: A_m \to A_{m + k + 1}$ も[単射](@def-03-03-injective-surjective-bijective)である（[単射の合成](@thm-03-03-composition-inj-surj)）。

よってすべての $m, k \in \mathbb{N}_0$ について[単射](@def-03-03-injective-surjective-bijective) $A_m \to A_{m + k}$ が存在する。

いま $m < n$ と仮定すると、$n - 1 \ge m$ であるから $k = (n - 1) - m \in \mathbb{N}_0$ とおくことで[単射](@def-03-03-injective-surjective-bijective) $A_m \to A_{n - 1}$ が存在する。したがって (1) を $A = A_m,\; B = A_{n - 1}$ に適用すると、$A_m$ から $\mathcal{P}(A_{n - 1}) = A_n$ への[全射](@def-03-03-injective-surjective-bijective)は存在せず、特に $A_m \not\approx A_n$ である。また $m > n$ のときは $n < m$ より $A_n \not\approx A_m$ であり、[対等の同値律](@prp-05-01-equinumerosity-properties)の[対偶](@thm-01-02-contrapositive)から $A_m \not\approx A_n$ を得る。よって $m \neq n \Rightarrow A_m \not\approx A_n$ である。

**(3)** [背理法](@thm-01-04-inference-laws)のため、すべての[集合](@def-02-01-set-and-membership)を元として含む[集合](@def-02-01-set-and-membership) $V$ が存在すると仮定する。任意の $S \in \mathcal{P}(V)$ は $V$ の[部分集合](@def-02-01-subset)（特に1つの[集合](@def-02-01-set-and-membership)）であるから、仮定より $S \in V$ である。よって $\mathcal{P}(V) \subseteq V$ が成り立つ。

すると[包含写像](@def-03-01-basic-maps) $\iota: \mathcal{P}(V) \to V,\; S \mapsto S$ は[単射](@def-03-03-injective-surjective-bijective)である。さらに $\emptyset \in \mathcal{P}(V)$ ゆえ $\mathcal{P}(V) \neq \emptyset$ であるから、[片側逆写像と単射・全射の関係](@prp-03-03-one-sided-inverses)により、$\iota$ の[左逆写像](@def-03-03-inverses) $r: V \to \mathcal{P}(V)$ が存在して $r$ は**[全射](@def-03-03-injective-surjective-bijective)**となる（実際、$r(x) = x$（$x \in \mathcal{P}(V)$）、$r(x) = \emptyset$（$x \in V \setminus \mathcal{P}(V)$）と明示的に定義すれば、任意の $S \in \mathcal{P}(V)$ で $r(S) = S$ より[全射](@def-03-03-injective-surjective-bijective)である）。しかし $V$ から $\mathcal{P}(V)$ への[全射](@def-03-03-injective-surjective-bijective) $r$ の存在は、[カントールの定理](@thm-05-02-cantors-theorem)に[矛盾](@def-01-02-tautology-contradiction)する。したがって、すべての[集合](@def-02-01-set-and-membership)を元として含む[集合](@def-02-01-set-and-membership) $V$ は存在しない。
:::

::: {.callout-note}
## コラム：カントールの定理とラッセルのパラドックスの深い一致、および 5.3 節への橋渡し
[普遍集合の非存在](@cor-05-02-infinite-hierarchy-and-no-universal-set)の証明で明示した[全射](@def-03-03-injective-surjective-bijective) $r: V \to \mathcal{P}(V)$（$x \in \mathcal{P}(V)$ なら $r(x) = x$、そうでなければ $r(x) = \emptyset$）に対し、[カントールの定理](@thm-05-02-cantors-theorem)の証明（@eq-05-02-cantor-diagonal-set）で構成される[対角集合](@thm-05-02-cantors-theorem) $D = \{x \in V \mid x \notin r(x)\}$ を書き下してみよう。任意の $x \in \mathcal{P}(V)$ に対して $r(x) = x$ であるから、すべての対象が[集合](@def-02-01-set-and-membership)である純粋な集合論の枠組み（任意の $x \in V$ の元も[集合](@def-02-01-set-and-membership)ゆえ $x \subseteq V$、すなわち $\mathcal{P}(V) = V$）では、$D$ はまさに
$$D = \{x \in V \mid x \notin x\}$$
となる！ これは 2.1 節のコラムで出会った**ラッセルのパラドックス**の[集合](@def-02-01-set-and-membership) $R = \{x \mid x \notin x\}$ そのものである。ラッセルのパラドックスは、[カントールの定理](@thm-05-02-cantors-theorem)における[対角線論法](@thm-05-02-binary-sequences-uncountable)を「[普遍集合](@cor-05-02-infinite-hierarchy-and-no-universal-set) $V$ 上の[恒等写像](@def-03-01-basic-maps)」に適用した特殊例にほかならない。

また、本節ではまだ「濃度の大小比較（$\le$ や $<$）」を正式には定義していないが、[カントールの定理](@thm-05-02-cantors-theorem)が告げているのは、直感的には「**どの[集合](@def-02-01-set-and-membership) $A$ に対しても $\mathcal{P}(A)$ は $A$ より真に大きな濃度をもち、最大の濃度は存在しない**」という壮大な事実である。さらに、ここまでに得た2つの[非可算集合](@def-05-01-countable-set) $\mathcal{P}(\mathbb{N}) \approx \{0, 1\}^{\mathbb{N}}$ と $\mathbb{R}$ については、本節で[単射](@def-03-03-injective-surjective-bijective) $\Phi: \{0, 1\}^{\mathbb{N}} \to (0, 1) \approx \mathbb{R}$ を構成した（[2値無限列から開区間への単射の構成](@lem-05-02-binary-to-interval-injection)）。実は逆向きの[単射](@def-03-03-injective-surjective-bijective) $\mathbb{R} \to \mathcal{P}(\mathbb{N})$ も容易に構成でき（たとえば各実数 $x$ をデデキント切断 $\{q \in \mathbb{Q} \mid q < x\} \in \mathcal{P}(\mathbb{Q}) \approx \mathcal{P}(\mathbb{N})$ へ送る[写像](@def-03-01-map)！）、次節 5.3 節で**シュレーダー＝ベルンシュタインの定理**を証明することで、ついに **$\mathbb{R} \approx \{0, 1\}^{\mathbb{N}} \approx \mathcal{P}(\mathbb{N})$**（連続体濃度）が厳密に確立される。
:::

![カントールの定理における対角集合 D の構成と、べき集合の反復による無限の階層](../../assets/figures/fig-05-02-cantors-theorem-and-hierarchy.svg){#fig-05-02-cantors-theorem-and-hierarchy}

<!-- FIGURE_SPEC
id: fig-05-02-cantors-theorem-and-hierarchy
output: assets/figures/fig-05-02-cantors-theorem-and-hierarchy.svg
type: svg
size: 960x450
description: |
  左右2パネル構成で、カントールの定理の証明構造と無限の階層を視覚化する。
  左パネル「(a) カントールの定理：対角集合 D = {a ∈ A | a ∉ f(a)}」:
    写像 f: A → P(A) に対し、縦に A の元 a_1, a_2, a_3, …, a_0、横に同じ A の元を並べた帰属判定表（○＝a_j ∈ f(a_i)、×＝a_j ∉ f(a_i)）を描く。
    対角セル (a_i, a_i) を青枠で強調し、その○/×をすべて反転させた行として D = {a ∈ A | a ∉ f(a)} を赤系ボックスで下に描く。
    「もし D = f(a_0) なら対角セル (a_0, a_0) で a_0 ∈ D ⇔ a_0 ∉ D（自己矛盾！）」と赤い警告吹き出しで示す。
    下部に小注「純粋集合論の普遍集合 V と恒等写像 f = id_V（P(V) = V）なら D = {x ∈ V | x ∉ x}（ラッセルのパラドックス）」を添える。
  右パネル「(b) べき集合の反復による終わりなき無限の階層」:
    左から右へ（または下から上へ階段状に）4段階のカードブロックを配置する:
      1段目（灰・薄青）: 有限集合 I_n（n = 0, 1, 2, …）
      2段目（青）: 可算無限集合 ℕ ≈ ℤ ≈ ℚ
      3段目（緑）: 非可算集合 P(ℕ) ≈ {0, 1}^ℕ ←（単射 Φ で ℝ へ接続；対等性は 5.3 節）
      4段目（紫）: さらに大きい非可算集合 P(P(ℕ)) → P(P(P(ℕ))) → …
    1段目 I_n と 2段目 ℕ の間は「包含写像 ι: I_n → ℕ は単射・全射なし（I_n ≉ ℕ；5.1 節）」として、べき集合の反復とは明確に区別した灰青矢印で結ぶ。
    2段目 ℕ → 3段目 P(ℕ) → 4段目 P(P(ℕ)) → … の無限集合のべき集合反復区間のみを、「べき集合の反復：単射 j: a ↦ {a} あり（緑実線矢印）」と「全射なし・非対等 ≉（赤×付き破線矢印；カントールの定理）」で結び、「最大の濃度は存在しない」と結ぶ。
labels:
  - "(a) カントールの定理の対角集合 D"
  - "(b) べき集合による無限の階層"
  - "D = {a ∈ A | a ∉ f(a)}"
  - "a_0 ∈ D ⇔ a_0 ∉ D（矛盾）"
  - "有限集合 I_n"
  - "包含 ι: I_n → ℕ（単射あり・全射なし）"
  - "可算無限: ℕ ≈ ℤ ≈ ℚ"
  - "非可算: P(ℕ) ≈ {0, 1}^ℕ（単射 Φ → ℝ）"
  - "P(P(ℕ)) → …（終わりなき階層）"
  - "べき集合の反復: j(a) = {a}（単射あり・全射なし ≉）"
style_notes: "白背景、クリーンな学術図表スタイル。左パネルは帰属表の対角セルと矛盾箇所を視認性高く強調し、右パネルは階層が上向きまたは右向きに果てしなく広がる構造を明快に表現する。"
-->

[カントールの定理](@thm-05-02-cantors-theorem)における[対角集合](@thm-05-02-cantors-theorem) $D$ の構成と、[べき集合](@def-02-03-power-set)の反復が生み出す終わりなき無限の階層を @fig-05-02-cantors-theorem-and-hierarchy に示した。

---

### 具体例・反例

本節の定理群を具体的な[集合](@def-02-01-set-and-membership)・関数空間へ適用し、あわせて十進対角線論法で陥りやすい落とし穴（反例）を確認しよう。

::: {#exm-05-02-uncountable-and-cantor-examples}
## 非可算集合とカントールの定理の具体例および注意すべき反例

1. **実数直線 $\mathbb{R}$ に付随する多様な[非可算集合](@def-05-01-countable-set):**
   閉区間 $[0, 1]$、半開区間 $[0, 1)$、および任意の次元 $n \in \mathbb{N}$ のユークリッド空間 $\mathbb{R}^n$ は、いずれも開区間 $(0, 1)$ からの[単射](@def-03-03-injective-surjective-bijective)をもつ（$[0, 1], [0, 1)$ および $n = 1$ の $\mathbb{R}^1 = \mathbb{R}$ へは[包含写像](@def-03-01-basic-maps)、$n \ge 2$ の $\mathbb{R}^n$ へは $x \mapsto (x, 0, \dots, 0)$）。もしこれらが[可算集合](@def-05-01-countable-set)ならば、[可算集合の部分集合の継承性](@thm-05-01-countable-characterizations)（あるいは[単射による特徴づけ](@thm-05-01-countable-characterizations)）により $(0, 1)$ も[可算集合](@def-05-01-countable-set)となって[開区間の非可算性](@thm-05-02-reals-uncountable)に[矛盾](@def-01-02-tautology-contradiction)する。したがって、これらの[集合](@def-02-01-set-and-membership)はすべて**[非可算集合](@def-05-01-countable-set)**である。一方、有理数全体 $\mathbb{Q}$ は[可算無限集合](@def-05-01-countable-set)であり、$\mathbb{R} \setminus \mathbb{Q}$ が[非可算集合](@def-05-01-countable-set)であることから、数直線上の「圧倒的多数」の実数は無理数であることが集合論的に裏づけられる（さらに演習問題 5 では、有理数を含む「実代数的数」全体ですら[可算](@def-05-01-countable-set)であり、**超越数**が[非可算個](@def-05-01-countable-set)存在することも証明する）。

2. **有限から無限への断絶：$\mathcal{P}_{\mathrm{fin}}(\mathbb{N})$ と $\mathcal{P}_{\infty}(\mathbb{N})$（5.1 節の回収）:**
   5.1 節の[有限列全体と有限部分集合全体の可算性](@cor-05-01-finite-sequences-and-subsets)では、$\mathbb{N}$ の**[有限部分集合](@def-05-01-finite-and-infinite)全体** $\mathcal{P}_{\mathrm{fin}}(\mathbb{N})$ および2元集合 $\{0, 1\}$ の**有限列全体** $\bigcup_{n \in \mathbb{N}_0} \{0, 1\}^{I_n}$ がいずれも[可算無限集合](@def-05-01-countable-set)であることを証明した。これに対し本節の[2値無限列全体と自然数のべき集合の非可算性](@thm-05-02-binary-sequences-uncountable)により、**すべての[部分集合](@def-02-01-subset)** $\mathcal{P}(\mathbb{N})$ および**無限列全体** $\{0, 1\}^{\mathbb{N}}$ は[非可算集合](@def-05-01-countable-set)である（5.1 節 @exm-05-01-cardinality-examples の (4) の予告を回収）。
   さらに、$\mathbb{N}$ の**[無限部分集合全体](@def-05-01-finite-and-infinite)**を $\mathcal{P}_{\infty}(\mathbb{N}) = \mathcal{P}(\mathbb{N}) \setminus \mathcal{P}_{\mathrm{fin}}(\mathbb{N})$ とおくと、$\mathcal{P}(\mathbb{N}) = \mathcal{P}_{\mathrm{fin}}(\mathbb{N}) \cup \mathcal{P}_{\infty}(\mathbb{N})$ であり $\mathcal{P}_{\mathrm{fin}}(\mathbb{N})$ は[可算集合](@def-05-01-countable-set)であるから、無理数集合とまったく同じ論法（[有限個の可算集合の和集合の可算性](@thm-05-01-finite-ops-and-Q)の[対偶](@thm-01-02-contrapositive)）により $\mathcal{P}_{\infty}(\mathbb{N})$ は**[非可算集合](@def-05-01-countable-set)**である。

3. **数列空間と実数値関数空間 $\mathbb{R}^{\mathbb{R}}$:**
   * 自然数列全体の[集合](@def-02-01-set-and-membership) $\mathbb{N}^{\mathbb{N}}$ や実数列全体の[集合](@def-02-01-set-and-membership) $\mathbb{R}^{\mathbb{N}}$ は、[単射](@def-03-03-injective-surjective-bijective) $\{0, 1\}^{\mathbb{N}} \to \mathbb{N}^{\mathbb{N}},\; u \mapsto (n \mapsto u(n) + 1)$ および[終域](@def-03-01-map)を $\mathbb{R}$ へ拡張する[単射](@def-03-03-injective-surjective-bijective) $\mathbb{N}^{\mathbb{N}} \to \mathbb{R}^{\mathbb{N}},\; u \mapsto \iota_{\mathbb{N}, \mathbb{R}} \circ u$（ここで $\iota_{\mathbb{N}, \mathbb{R}}: \mathbb{N} \to \mathbb{R}$ は[包含写像](@def-03-01-basic-maps)。三つ組定義のもとでは[終域](@def-03-01-map)が異なるため $\mathbb{N}^{\mathbb{N}} \subseteq \mathbb{R}^{\mathbb{N}}$ ではなく[合成](@def-03-03-composition)による[単射](@def-03-03-injective-surjective-bijective)で接続する）をもつため、いずれも**[非可算集合](@def-05-01-countable-set)**である。
   * 実数上の実数値関数全体 $\mathbb{R}^{\mathbb{R}}$ については、[写像](@def-03-01-map) $\Gamma: \{0, 1\}^{\mathbb{R}} \to \mathbb{R}^{\mathbb{R}}$ を「$u: \mathbb{R} \to \{0, 1\}$ に対し、[包含写像](@def-03-01-basic-maps) $\iota: \{0, 1\} \to \mathbb{R}$ との[合成](@def-03-03-composition) $\iota \circ u \in \mathbb{R}^{\mathbb{R}}$ を対応させる規則」として定めると、$\Gamma$ は[単射](@def-03-03-injective-surjective-bijective)である（$\iota \circ u_1 = \iota \circ u_2 \Rightarrow \forall x \in \mathbb{R},\; u_1(x) = u_2(x) \Rightarrow u_1 = u_2$）。したがって[べき集合と2値配置集合を結ぶ全単射](@prp-05-02-powerset-and-binary-maps)との[合成](@def-03-03-composition)により[単射](@def-03-03-injective-surjective-bijective) $\mathcal{P}(\mathbb{R}) \to \mathbb{R}^{\mathbb{R}}$ が存在する。もし $\mathbb{R} \approx \mathbb{R}^{\mathbb{R}}$（あるいは[全射](@def-03-03-injective-surjective-bijective) $\mathbb{R} \to \mathbb{R}^{\mathbb{R}}$）が存在すれば、[単射](@def-03-03-injective-surjective-bijective) $\mathcal{P}(\mathbb{R}) \to \mathbb{R}^{\mathbb{R}}$ の[左逆写像](@def-03-03-inverses)（[全射](@def-03-03-injective-surjective-bijective)）$r: \mathbb{R}^{\mathbb{R}} \to \mathcal{P}(\mathbb{R})$（[片側逆写像と単射・全射の関係](@prp-03-03-one-sided-inverses)、$\mathcal{P}(\mathbb{R}) \neq \emptyset$）との[合成](@def-03-03-composition)により[全射](@def-03-03-injective-surjective-bijective) $\mathbb{R} \to \mathcal{P}(\mathbb{R})$ が生じて[カントールの定理](@thm-05-02-cantors-theorem)に[矛盾](@def-01-02-tautology-contradiction)する。よって **$\mathbb{R} \not\approx \mathbb{R}^{\mathbb{R}}$** であり、実数値関数全体の[集合](@def-02-01-set-and-membership)は実数直線 $\mathbb{R}$ よりもさらに真に大きな無限をなす。

4. **反例（注意すべき落とし穴）：素朴な十進対角線論法の破綻:**
   $(0, 1)$ の各元に末尾 $9$ 連続を含まない一意な十進展開 $g(n) = 0.d_{n, 1} d_{n, 2} d_{n, 3} \dots$ を割り当てたうえで、$4$ と $5$ に制限する代わりに「各桁を1つ減らす」素朴な規則
   $$c_n = \begin{cases} d_{n, n} - 1 & (d_{n, n} \neq 0) \\ 9 & (d_{n, n} = 0) \end{cases}$$
   を用いて $c = 0.c_1 c_2 c_3 \dots$ を作ったとしよう。一見するとすべての $n \in \mathbb{N}$ で $c_n \neq d_{n, n}$ ゆえ $c \neq g(n)$ が言えそうに思える。しかし、すべて有限小数（末尾 $9$ 連続を一切含まない一意表現）からなるリスト
   $$\begin{aligned}
   g(1) &= 0.\mathbf{3}0000\dots && (d_{1, 1} = 3 \;\Rightarrow\; c_1 = 2) \\
   g(2) &= 0.1\mathbf{0}000\dots && (d_{2, 2} = 0 \;\Rightarrow\; c_2 = 9) \\
   g(3) &= 0.11\mathbf{0}00\dots && (d_{3, 3} = 0 \;\Rightarrow\; c_3 = 9) \\
   g(n) &= 0.\underbrace{1\dots 1}_{n - 1}\mathbf{0}00\dots && (n \ge 4,\; d_{n, n} = 0 \;\Rightarrow\; c_n = 9)
   \end{aligned}$$
   に対してこの規則を適用すると、
   $$c = 0.29999\dots = \frac{2}{10} + \sum_{k = 2}^{\infty} \frac{9}{10^k} = \frac{2}{10} + \frac{1}{10} = 0.3 = g(1)$$
   となり、**すべての $n \in \mathbb{N}$ で $c_n \neq d_{n, n}$ であるにもかかわらず、実数としては $c = g(1)$ と完全に一致してしまう！** 同様に「各桁を1つ増やす」規則でも、$c$ に $0$ 連続や $9$ 連続が生じ得るため、実数としての一致を排除する追加の議論なしには証明に穴が空く。本節のように $c_k \in \{4, 5\}$ と **$0$ と $9$ を避けた2数字だけを用いる構成** は、末尾の $0$ 連続・$9$ 連続による非一意性の衝突を一挙に排除できる簡潔かつ確実な**[十分条件](@def-01-02-necessary-sufficient)**（回避策）である（なお、$0, 9$ 以外の3数字以上から選ぶ方法や、末尾に $0$ や $9$ が無限連続しないよう別途制御する方法でも同様に非一意性を回避できる）。
:::

---

### 演習問題

1. （[非可算集合](@def-05-01-countable-set)の判定と[可算部分集合](@def-05-01-countable-set)の除去）以下を証明せよ。
   1. 任意の実数 $a < b$ に対し、半開区間 $[a, b)$、閉区間 $[a, b]$、および $\mathbb{R} \setminus \mathbb{Z}$ はすべて[非可算集合](@def-05-01-countable-set)である。
   2. 任意の[非可算集合](@def-05-01-countable-set) $A$ とその任意の[可算部分集合](@def-05-01-countable-set) $C \subseteq A$ に対し、[差集合](@def-02-02-difference) $A \setminus C$ は依然として**[非可算集合](@def-05-01-countable-set)**である。

2. （3進展開による[単射](@def-03-03-injective-surjective-bijective)とカントール集合）各 $u \in \{0, 1\}^{\mathbb{N}}$ に対し、
   $$\Psi(u) = \sum_{k = 1}^{\infty} \frac{2\,u(k)}{3^k}$$
   によって[写像](@def-03-01-map) $\Psi: \{0, 1\}^{\mathbb{N}} \to [0, 1]$ を定める。
   1. $\Psi$ が well-defined であること（すなわち級数が $[0, 1]$ 内の実数に収束すること）および $\Psi$ が**[単射](@def-03-03-injective-surjective-bijective)**であることを、等比級数の和の公式と $(\mathbb{N}, \le)$ の[整列性](@thm-04-04-natural-numbers-well-ordering)を用いて厳密に証明せよ。
   2. [像](@def-03-02-image-and-preimage) $C = \operatorname{Im}(\Psi) \subseteq [0, 1]$（**カントール集合**と呼ばれる）は[非可算集合](@def-05-01-countable-set)であることを示せ。

3. （[カントールの定理](@thm-05-02-cantors-theorem)の $B^A$ への一般化と境界条件の完全分類）任意の[集合](@def-02-01-set-and-membership) $A, B$ に対し、[配置集合](@def-03-01-set-of-maps) $B^A$ を考える。
   1. $B$ が少なくとも2つの相異なる元をもつ（$\exists b_0, b_1 \in B,\; b_0 \neq b_1$）とき、$A$ から $B^A$ への[全射](@def-03-03-injective-surjective-bijective)は存在しないこと（特に $A \not\approx B^A$）を、[対角線論法](@thm-05-02-binary-sequences-uncountable)によって直接証明せよ（$A = \emptyset$ の場合も含めて確認すること）。
   2. 逆に、$B$ が単元集合（$B = \{b_0\}$）または[空集合](@def-02-01-empty-set)（$B = \emptyset$）であるとき、[全射](@def-03-03-injective-surjective-bijective) $A \to B^A$ が存在するための $A, B$ の[必要十分条件](@def-01-02-necessary-sufficient)、および[全単射](@def-03-03-injective-surjective-bijective) $A \to B^A$（すなわち $A \approx B^A$）が存在するための $A, B$ の[必要十分条件](@def-01-02-necessary-sufficient)をそれぞれすべて決定し、証明せよ。

4. （不動点定理としての[カントールの定理](@thm-05-02-cantors-theorem)）[集合](@def-02-01-set-and-membership) $A, B$ に対し、[全射](@def-03-03-injective-surjective-bijective) $f: A \to B^A$ が存在すると仮定する。
   1. 任意の[写像](@def-03-01-map) $t: B \to B$ は**不動点**（すなわち $t(b) = b$ を満たす元 $b \in B$）を必ず少なくとも1つもつことを証明せよ。（ヒント：[写像](@def-03-01-map) $g: A \to B$ を $g(a) = t\bigl((f(a))(a)\bigr)$ で定め、$f$ の[全射性](@def-03-03-injective-surjective-bijective)を用いよ。）
   2. (1) の[対偶](@thm-01-02-contrapositive)と $B = \{0, 1\}$ 上の反転写像 $t(0) = 1,\; t(1) = 0$ を用いて、[カントールの定理](@thm-05-02-cantors-theorem)（[全射](@def-03-03-injective-surjective-bijective) $A \to \{0, 1\}^A$ の非存在、したがって[全射](@def-03-03-injective-surjective-bijective) $A \to \mathcal{P}(A)$ の非存在）を系として導け。

5. （実代数的数の[可算性](@def-05-01-countable-set)と超越数の存在）実数 $\alpha \in \mathbb{R}$ が、ある零でない整数係数多項式 $p(x) \in \mathbb{Z}[x] \setminus \{0\}$ に対して $p(\alpha) = 0$ を満たすとき、$\alpha$ を**実代数的数**（real algebraic number）といい、実代数的数全体の[集合](@def-02-01-set-and-membership)を $\mathbb{A}_{\mathbb{R}} \subseteq \mathbb{R}$ とおく。また、実代数的数でない実数（$\mathbb{R} \setminus \mathbb{A}_{\mathbb{R}}$ の元）を**超越数**（transcendental number）という。高校数学の事実「次数 $d \ge 1$ の実数係数多項式は高々 $d$ 個の実数根しかもたない」を用いて、以下を（選択公理を使わずに）証明せよ。
   1. 実代数的数全体の[集合](@def-02-01-set-and-membership) $\mathbb{A}_{\mathbb{R}}$ は**[可算無限集合](@def-05-01-countable-set)**である。（ヒント：5.1 節の[有限列全体と有限部分集合全体の可算性](@cor-05-01-finite-sequences-and-subsets)および @exm-05-01-cardinality-examples の (3) より $\mathbb{Z}[x] \setminus \{0\}$ は[可算集合](@def-05-01-countable-set)である。各 $p \in \mathbb{Z}[x] \setminus \{0\}$ の実数根集合 $R_p = \{\alpha \in \mathbb{R} \mid p(\alpha) = 0\}$ は[有限集合](@def-05-01-finite-and-infinite)であるから、[計数写像](@def-03-01-map) $f_p(\alpha) = \bigl|\{\beta \in R_p \mid \beta \le \alpha\}\bigr|$ を用いて明示的な[単射族](@def-03-03-injective-surjective-bijective) $(f_p)$ を構成し、[列挙族を伴う可算和の可算性](@thm-05-01-countable-union)を適用せよ。）
   2. 超越数全体の[集合](@def-02-01-set-and-membership) $\mathbb{R} \setminus \mathbb{A}_{\mathbb{R}}$ は**[非可算集合](@def-05-01-countable-set)**である（特に、超越数は少なくとも1つ——実際には[非可算無限個](@def-05-01-countable-set)——存在する）。

6. （[配置集合](@def-03-01-set-of-maps)の指数法則と $\mathcal{P}(\mathbb{N}) \approx \mathcal{P}(\mathbb{N}) \times \mathcal{P}(\mathbb{N})$）以下を証明せよ。
   1. 任意の[集合](@def-02-01-set-and-membership) $A, B, C$ に対し、$A \cap B = \emptyset$ ならば
      $$C^{A \cup B} \approx C^A \times C^B$$
      が成り立つ。（ヒント：[制限写像](@def-03-01-restriction-and-extension)の対 $h \mapsto (h|_A, h|_B)$ を考え、[写像の貼り合わせ](@prp-03-01-gluing-maps)を用いて[逆写像](@def-03-03-inverses)を構成せよ。）
   2. (1) および $\mathbb{N} = 2\mathbb{N} \cup (2\mathbb{N} - 1)$ を用いて、$\{0, 1\}^{\mathbb{N}} \approx \{0, 1\}^{\mathbb{N}} \times \{0, 1\}^{\mathbb{N}}$ および **$\mathcal{P}(\mathbb{N}) \approx \mathcal{P}(\mathbb{N}) \times \mathcal{P}(\mathbb{N})$** が成り立つことを証明せよ。さらに[数学的帰納法](@prp-01-04-mathematical-induction)により、任意の $n \in \mathbb{N}$ に対し $\mathcal{P}(\mathbb{N})^n \approx \mathcal{P}(\mathbb{N})$ を導け。

::: {.callout-tip collapse="true"}
## ヒント・解答方針

**問1**

* **(1)** 開区間 $(a, b)$ は $[a, b)$ および $[a, b]$ の[部分集合](@def-02-01-subset)であるから、もし $[a, b)$ または $[a, b]$ が[可算集合](@def-05-01-countable-set)であると仮定すると、[可算集合の部分集合の可算性](@thm-05-01-countable-characterizations)より $(a, b)$ も[可算集合](@def-05-01-countable-set)となり[実数集合の非可算性](@thm-05-02-reals-uncountable)に[矛盾](@def-01-02-tautology-contradiction)する。よって $[a, b)$ および $[a, b]$ は[非可算集合](@def-05-01-countable-set)である。$\mathbb{R} \setminus \mathbb{Z}$ についても、開区間 $(0, 1) \subseteq \mathbb{R} \setminus \mathbb{Z}$ が含まれる（あるいは (2) を $A = \mathbb{R},\; C = \mathbb{Z}$ に適用する）ことから直ちに[非可算集合](@def-05-01-countable-set)である。
* **(2)** $C \subseteq A$ であるから $A = C \cup (A \setminus C)$ が成り立つ。[背理法](@thm-01-04-inference-laws)のため $A \setminus C$ が[可算集合](@def-05-01-countable-set)であると仮定すると、$C$ も[可算集合](@def-05-01-countable-set)であるから[有限個の可算集合の和集合の可算性](@thm-05-01-finite-ops-and-Q)により $A = C \cup (A \setminus C)$ が[可算集合](@def-05-01-countable-set)となり、$A$ が[非可算集合](@def-05-01-countable-set)である仮定に[矛盾](@def-01-02-tautology-contradiction)する。よって $A \setminus C$ は[非可算集合](@def-05-01-countable-set)である。

**問2**

* **(1)** **well-defined 性:** 任意の $u \in \{0, 1\}^{\mathbb{N}}$ に対し、各項は $0 \le \frac{2 u(k)}{3^k} \le \frac{2}{3^k}$ を満たす非負実数である。部分和 $T_N(u) = \sum_{k=1}^{N} \frac{2 u(k)}{3^k}$ は $N$ に関して単調非減少かつ $0 \le T_N(u) \le \sum_{k=1}^{N} \frac{2}{3^k} = 1 - \frac{1}{3^N} < 1$ と[上に有界](@def-04-04-bounds-and-sup-inf)であるから、極限 $\Psi(u) = \lim_{N \to \infty} T_N(u) \in [0, 1]$ がただ一つ定まる。
  **[単射性](@def-03-03-injective-surjective-bijective):** $u \neq v$ と仮定し、$D = \{k \in \mathbb{N} \mid u(k) \neq v(k)\} \neq \emptyset$ の[最小元](@def-04-04-max-min-maximal-minimal) $m = \min D \in \mathbb{N}$ をとる（[自然数の整列性](@thm-04-04-natural-numbers-well-ordering)）。一般性を失わず $u(m) = 1,\; v(m) = 0$ とすると、$1 \le k < m$ で $u(k) - v(k) = 0$、$k > m$ で $u(k) - v(k) \ge -1$ ゆえ、任意の $N \ge m$ に対し
  $$T_N(u) - T_N(v) = \frac{2}{3^m} + \sum_{k = m + 1}^{N} \frac{2(u(k) - v(k))}{3^k} \ge \frac{2}{3^m} - \sum_{k = m + 1}^{N} \frac{2}{3^k} = \frac{2}{3^m} - \frac{1}{3^m}\left(1 - \frac{1}{3^{N - m}}\right) > \frac{1}{3^m}$$
  を得る。$N \to \infty$ として $\Psi(u) - \Psi(v) \ge \frac{1}{3^m} > 0$、ゆえに $\Psi(u) \neq \Psi(v)$ である。
* **(2)** $\Psi$ の[終域](@def-03-01-map)を[像](@def-03-02-image-and-preimage) $C = \operatorname{Im}(\Psi)$ に絞った[写像](@def-03-01-map) $\Psi_0: \{0, 1\}^{\mathbb{N}} \to C$ は[単射](@def-03-03-injective-surjective-bijective)かつ[全射](@def-03-03-injective-surjective-bijective)（[全単射](@def-03-03-injective-surjective-bijective)）であるから $\{0, 1\}^{\mathbb{N}} \approx C$ である。[2値無限列全体と自然数のべき集合の非可算性](@thm-05-02-binary-sequences-uncountable)より $\{0, 1\}^{\mathbb{N}}$ は[非可算集合](@def-05-01-countable-set)であるから、$C$ も[非可算集合](@def-05-01-countable-set)である（幾何学的には $[0, 1]$ から中央の開区間 $(\frac{1}{3}, \frac{2}{3})$ を取り除き、残った各閉区間の中央の開区間を取り除く操作を無限回繰り返して残る[集合](@def-02-01-set-and-membership)に対応する。取り除かれる[互いに素](@def-02-02-union-intersection)な開区間の長さの総和は $\sum_{k=1}^{\infty} \frac{2^{k-1}}{3^k} = 1$ に達する一方で、残される[集合](@def-02-01-set-and-membership) $C$ は依然として[非可算集合](@def-05-01-countable-set)である）。

**問3**

* **(1)** 相異なる2元 $b_0, b_1 \in B$（$b_0 \neq b_1$）を1組固定する。任意の[写像](@def-03-01-map) $f: A \to B^A$ に対し、[写像](@def-03-01-map) $g: A \to B$ を
  $$g(a) = \begin{cases} b_1 & \bigl((f(a))(a) = b_0\bigr) \\ b_0 & \bigl((f(a))(a) \neq b_0\bigr) \end{cases}$$
  と定める（$A = \emptyset$ のときは[空写像](@prp-03-01-boundary-maps) $g = (\emptyset, B, \emptyset) \in B^\emptyset$ である）。すると任意の $a \in A$ に対し、$(f(a))(a) = b_0$ なら $g(a) = b_1 \neq b_0 = (f(a))(a)$、$(f(a))(a) \neq b_0$ なら $g(a) = b_0 \neq (f(a))(a)$ であるから、常に $g(a) \neq (f(a))(a)$ が成り立つ。よって[写像の相等条件](@prp-03-01-map-equality)よりすべての $a \in A$ に対し $g \neq f(a)$、すなわち $g \notin \operatorname{Im}(f)$ である（$A = \emptyset$ のときも $g \in B^\emptyset$ かつ $\operatorname{Im}(f) = \emptyset$ ゆえ $g \notin \operatorname{Im}(f)$）。したがって $f$ は[全射](@def-03-03-injective-surjective-bijective)ではなく、特に $A \not\approx B^A$ である。
* **(2)** $B$ が単元集合または[空集合](@def-02-01-empty-set)の場合をすべて調べる。
  * **$B = \emptyset$ のとき:**
    * $A = \emptyset$ なら $\emptyset^\emptyset = \{(\emptyset, \emptyset, \emptyset)\}$ は単元集合（[空写像の存在と一意性](@prp-03-01-boundary-maps)）ゆえ、唯一の[写像](@def-03-01-map) $\emptyset \to \emptyset^\emptyset$（[空写像](@prp-03-01-boundary-maps)）は[値域](@def-03-01-map)が空であり[全射](@def-03-03-injective-surjective-bijective)でない。
    * $A \neq \emptyset$ なら $\emptyset^A = \emptyset$（[非空集合から空集合への写像の非存在](@prp-03-01-boundary-maps)）であり、$A \neq \emptyset$ から $\emptyset$ への[写像](@def-03-01-map)自体が存在しない（$\emptyset^A = \emptyset$）ため[全射](@def-03-03-injective-surjective-bijective)は存在しない。
  * **$B = \{b_0\}$（単元集合）のとき:** 任意の[集合](@def-02-01-set-and-membership) $A$ に対し $B^A = \{c_{b_0}\}$ は[定値写像](@def-03-01-basic-maps)ただ1元からなる単元集合である（[単元集合への写像の一意性](@prp-03-01-boundary-maps)）。
    * $A = \emptyset$ なら[空写像](@prp-03-01-boundary-maps) $\emptyset \to \{c_{b_0}\}$ は[値域](@def-03-01-map)が空ゆえ[全射](@def-03-03-injective-surjective-bijective)でない。
    * $A \neq \emptyset$ なら唯一の[写像](@def-03-01-map) $A \to \{c_{b_0}\},\; a \mapsto c_{b_0}$ が存在してこれは**[全射](@def-03-03-injective-surjective-bijective)**である。さらにこれが[単射](@def-03-03-injective-surjective-bijective)（したがって[全単射](@def-03-03-injective-surjective-bijective)）となるための[必要十分条件](@def-01-02-necessary-sufficient)は、$A$ の元がただ1つ（単元集合、すなわち $|A| = 1$）であることである。
  * **結論:** (1) とあわせて、[全射](@def-03-03-injective-surjective-bijective) $A \to B^A$ が存在するための[必要十分条件](@def-01-02-necessary-sufficient)は「**$B$ が単元集合かつ $A \neq \emptyset$**」、また $A \approx B^A$ が成り立つための[必要十分条件](@def-01-02-necessary-sufficient)は「**$A, B$ がともに単元集合（$|A| = |B| = 1$）**」である。

**問4**

* **(1)** $t: B \to B$ を任意の[写像](@def-03-01-map)とし、[写像](@def-03-01-map) $g: A \to B$ を
  $$g(a) = t\bigl((f(a))(a)\bigr) \qquad (a \in A)$$
  と定める（各 $a \in A$ で $f(a) \in B^A$ ゆえ $(f(a))(a) \in B$、よって $g(a) \in B$ であり well-defined）。$g \in B^A$ であり $f: A \to B^A$ は[全射](@def-03-03-injective-surjective-bijective)であるから、ある $a_0 \in A$ が存在して $f(a_0) = g$ である。ここで $b_0 = (f(a_0))(a_0) \in B$ とおくと、$f(a_0) = g$ より
  $$b_0 = \bigl(f(a_0)\bigr)(a_0) = g(a_0) = t\bigl((f(a_0))(a_0)\bigr) = t(b_0)$$
  を得る。よって $b_0 \in B$ は $t$ の不動点である。（この結果は圏論における「ローヴェアの不動点定理」の[集合](@def-02-01-set-and-membership)版であり、[対角線論法](@thm-05-02-binary-sequences-uncountable)の本質を「不動点をもたない[自己写像](@def-03-01-map) $t$ の存在」として統一的に捉えている。）
* **(2)** $B = \{0, 1\}$ 上の[写像](@def-03-01-map) $t: \{0, 1\} \to \{0, 1\},\; t(0) = 1,\; t(1) = 0$ は $t(0) \neq 0$ かつ $t(1) \neq 1$ より不動点をもたない。したがって (1) の[対偶](@thm-01-02-contrapositive)より、任意の[集合](@def-02-01-set-and-membership) $A$ に対し[全射](@def-03-03-injective-surjective-bijective) $A \to \{0, 1\}^A$ は存在しない。さらに[特性関数による全単射](@prp-05-02-powerset-and-binary-maps) $\Xi: \mathcal{P}(A) \to \{0, 1\}^A$ との[合成](@def-03-03-composition)を考えれば、[全射](@def-03-03-injective-surjective-bijective) $A \to \mathcal{P}(A)$ も存在し得ない（もし存在すれば $\Xi \circ f: A \to \{0, 1\}^A$ が[全射](@def-03-03-injective-surjective-bijective)となり[矛盾](@def-01-02-tautology-contradiction)する）。

**問5**

* **(1)** まず[添字集合](@def-02-04-set-family) $\Lambda = \mathbb{Z}[x] \setminus \{0\}$ は、5.1 節（@exm-05-01-cardinality-examples の (3) および[有限列全体と有限部分集合全体の可算性](@cor-05-01-finite-sequences-and-subsets)）により[可算集合](@def-05-01-countable-set) $\mathbb{Z}[x]$ の[部分集合](@def-02-01-subset)であるから[可算集合](@def-05-01-countable-set)である（[可算集合の部分集合の可算性](@thm-05-01-countable-characterizations)）。
  各 $p \in \Lambda$ に対し実数根の[集合](@def-02-01-set-and-membership) $R_p = \{\alpha \in \mathbb{R} \mid p(\alpha) = 0\}$ を考える。$p$ が $0$ 次の非零定数多項式なら $R_p = \emptyset$（[有限集合](@def-05-01-finite-and-infinite)）、次数 $d = \deg(p) \ge 1$ なら前提の事実より $R_p$ は高々 $d$ 個の元からなる[有限集合](@def-05-01-finite-and-infinite)である。よって任意の $p \in \Lambda$ と任意の $\alpha \in R_p$ に対し、[部分集合](@def-02-01-subset) $R_{p, \le \alpha} = \{\beta \in R_p \mid \beta \le \alpha\} \subseteq R_p$ は $\alpha$ 自身を含む空でない[有限集合](@def-05-01-finite-and-infinite)（[部分集合の有限性と元の個数の比較](@thm-05-01-finite-set-properties)）であり、$|R_{p, \le \alpha}| \in \mathbb{N}$ がただ一つ定まる。そこで各 $p \in \Lambda$ に対し[写像](@def-03-01-map)
  $$f_p: R_p \to \mathbb{N}, \qquad f_p(\alpha) = |R_{p, \le \alpha}| = \bigl|\{\beta \in R_p \mid \beta \le \alpha\}\bigr|$$
  を定める（$R_p = \emptyset$ のときは[空写像](@prp-03-01-boundary-maps)）。任意の $\alpha_1, \alpha_2 \in R_p$ に対し $\alpha_1 < \alpha_2$ ならば $R_{p, \le \alpha_1} \subsetneq R_{p, \le \alpha_2}$（$\alpha_2$ が右辺のみに属する）であるから、[部分集合の有限性と元の個数の比較](@thm-05-01-finite-set-properties)（[真部分集合と元の個数の関係式](@eq-05-01-proper-subset-size)）より $f_p(\alpha_1) < f_p(\alpha_2)$ である。よって $(\mathbb{R}, \le)$ の[全順序性](@def-04-04-total-order-and-chain)より各 $f_p: R_p \to \mathbb{N}$ は[単射](@def-03-03-injective-surjective-bijective)である。
  こうして（選択公理を一切使わずに）明示的な[単射族](@def-03-03-injective-surjective-bijective) $(f_p)_{p \in \Lambda}$ が得られたため、[列挙族を伴う可算和の可算性](@thm-05-01-countable-union)により $\mathbb{A}_{\mathbb{R}} = \bigcup_{p \in \Lambda} R_p$ は[可算集合](@def-05-01-countable-set)である。さらに任意の $n \in \mathbb{N}$ は $p(x) = x - n \in \Lambda$ の根ゆえ $\mathbb{N} \subseteq \mathbb{A}_{\mathbb{R}}$ であるから、[可算無限集合の判定](@thm-05-01-countable-characterizations)により $\mathbb{A}_{\mathbb{R}}$ は[可算無限集合](@def-05-01-countable-set)である。
* **(2)** $\mathbb{R}$ は[非可算集合](@def-05-01-countable-set)（[実数集合の非可算性](@thm-05-02-reals-uncountable)）であり、$\mathbb{A}_{\mathbb{R}} \subseteq \mathbb{R}$ は (1) より[可算集合](@def-05-01-countable-set)であるから、問1 の (2) により[差集合](@def-02-02-difference) $\mathbb{R} \setminus \mathbb{A}_{\mathbb{R}}$ は[非可算集合](@def-05-01-countable-set)である。[非可算集合](@def-05-01-countable-set)は[空集合](@def-02-01-empty-set)（[有限集合](@def-05-01-finite-and-infinite)）ではないから、特に超越数が存在することが（具体的な超越数 $e$ や $\pi$ を1つも構成することなく！）直ちに証明された。

**問6**

* **(1)** [写像](@def-03-01-map) $\Phi: C^{A \cup B} \to C^A \times C^B$ を[制限写像](@def-03-01-restriction-and-extension)によって $\Phi(h) = (h|_A, h|_B)$ と定める（well-defined）。一方、任意の $(u, v) \in C^A \times C^B$ に対し、仮定 $A \cap B = \emptyset$ より[共通部分](@def-02-02-union-intersection)上での一致条件は[空虚な真](@prp-02-01-vacuous-quantifiers)として満たされるから、[写像の貼り合わせ](@prp-03-01-gluing-maps)により $h|_A = u$ かつ $h|_B = v$ を満たす[写像](@def-03-01-map) $h \in C^{A \cup B}$ が**ただ一つ**存在する。この唯一の $h$ を $\Psi(u, v)$ と定める。すると定義より任意の $(u, v) \in C^A \times C^B$ に対し $(\Phi \circ \Psi)(u, v) = (\Psi(u, v)|_A, \Psi(u, v)|_B) = (u, v)$ である。また任意の $h \in C^{A \cup B}$ に対し、$h$ 自身が $(h|_A, h|_B)$ の共通拡張であるから一意性により $\Psi(\Phi(h)) = \Psi(h|_A, h|_B) = h$ である。よって[逆写像の存在と一意性](@thm-03-03-inverse-existence-uniqueness)により $\Phi$ は[全単射](@def-03-03-injective-surjective-bijective)であり、$C^{A \cup B} \approx C^A \times C^B$ を得る。
* **(2)** 正の偶数全体 $E = 2\mathbb{N} = \{2k \mid k \in \mathbb{N}\}$ と正の奇数全体 $O = 2\mathbb{N} - 1 = \{2k - 1 \mid k \in \mathbb{N}\}$ は $E \cap O = \emptyset$ かつ $E \cup O = \mathbb{N}$ を満たし、[全単射](@def-03-03-injective-surjective-bijective) $k \mapsto 2k$ および $k \mapsto 2k - 1$ により $E \approx \mathbb{N}$ かつ $O \approx \mathbb{N}$ である。よって (1) および[直積・配置集合と対等の整合性](@prp-05-01-equinumerosity-properties)と[対等の推移律](@prp-05-01-equinumerosity-properties)から、
  $$\{0, 1\}^{\mathbb{N}} = \{0, 1\}^{E \cup O} \approx \{0, 1\}^E \times \{0, 1\}^O \approx \{0, 1\}^{\mathbb{N}} \times \{0, 1\}^{\mathbb{N}}$$
  を得る。さらに[べき集合と2値配置集合の対等性](@prp-05-02-powerset-and-binary-maps)より $\mathcal{P}(\mathbb{N}) \approx \{0, 1\}^{\mathbb{N}}$ であるから、[直積と対等の整合性](@prp-05-01-equinumerosity-properties)と[対等の推移律](@prp-05-01-equinumerosity-properties)より
  $$\mathcal{P}(\mathbb{N}) \approx \{0, 1\}^{\mathbb{N}} \approx \{0, 1\}^{\mathbb{N}} \times \{0, 1\}^{\mathbb{N}} \approx \mathcal{P}(\mathbb{N}) \times \mathcal{P}(\mathbb{N})$$
  が成り立つ。最後の $\mathcal{P}(\mathbb{N})^n \approx \mathcal{P}(\mathbb{N})$ は $n \in \mathbb{N}$ に関する[数学的帰納法](@prp-01-04-mathematical-induction)で直ちに従う（$n = 1$ は[反射律](@def-04-01-fundamental-properties)；[帰納段階](@prp-01-04-mathematical-induction)は $\mathcal{P}(\mathbb{N})^{k+1} = \mathcal{P}(\mathbb{N})^k \times \mathcal{P}(\mathbb{N}) \approx \mathcal{P}(\mathbb{N}) \times \mathcal{P}(\mathbb{N}) \approx \mathcal{P}(\mathbb{N})$）。
:::
