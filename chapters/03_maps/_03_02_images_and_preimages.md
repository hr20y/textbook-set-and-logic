## 像と逆像

### 導入

3.1 節では、[集合](@def-02-01-set-and-membership) $X$ から[集合](@def-02-01-set-and-membership) $Y$ への[写像](@def-03-01-map) $f: X \to Y$ を三つ組 $(X, Y, G_f)$ として厳密に定義し、個々の元 $x \in X$ に対する[値](@def-03-01-map) $f(x) \in Y$ および[値域](@def-03-01-map) $\operatorname{Im}(f) \subseteq Y$ を導入した。

大学数学のさまざまな分野——解析学における連続写像や可測関数、線形代数学における像空間と核、位相空間論における開集合の引き戻しなど——では、個々の元 $x$ だけでなく、**[定義域](@def-03-01-map)の[部分集合](@def-02-01-subset) $A \subseteq X$ をまるごと $Y$ へ送る操作（像）**と、**[終域](@def-03-01-map)の[部分集合](@def-02-01-subset) $B \subseteq Y$ に対応する元の集まりを $X$ へ引き戻す操作（逆像）**が中心的な役割を果たす。

一見すると、像と逆像は互いに向きを逆にしただけの対称的な概念に見えるかもしれない。しかし、第2章で学んだ集合演算（[和集合](@def-02-02-union-intersection)・[共通部分](@def-02-02-union-intersection)・[差集合](@def-02-02-difference)・[補集合](@def-02-02-universal-and-complement)）と組み合わせてみると、両者の振る舞いには驚くほど鮮明な非対称性が現れる。**逆像はすべての集合演算を完全に保つ**のに対し、**像は[和集合](@def-02-02-union-intersection)しか等号で保たず、[共通部分](@def-02-02-union-intersection)・[差集合](@def-02-02-difference)・[補集合](@def-02-02-universal-and-complement)では等号が一般には成り立たない**のである。

本節では、[部分集合](@def-02-01-subset)の像 $f(A)$ と逆像 $f^{-1}(B)$ を厳密に定義したうえで、その基本性質、集合演算との整合性と反例（および量化子構造による理由づけ）、さらに像と逆像を往復させたときの関係を徹底的に調べる。

---

### 部分集合の像と逆像の定義

[写像](@def-03-01-map) $f: X \to Y$ が与えられたとき、[定義域](@def-03-01-map)の[部分集合](@def-02-01-subset) $A \subseteq X$ に対する**像**と、[終域](@def-03-01-map)の[部分集合](@def-02-01-subset) $B \subseteq Y$ に対する**逆像**を、[内包的記法](@eq-02-01-set-builder)によって次のように定義する。

::: {#def-03-02-image-and-preimage}
## 部分集合の像・逆像・ファイバー
[写像](@def-03-01-map) $f: X \to Y$ と[部分集合](@def-02-01-subset) $A \subseteq X$、$B \subseteq Y$ に対し、以下を定義する。

1. **像（image）:** $A$ に属する元 $x$ の[値](@def-03-01-map) $f(x)$ をすべて集めてできる $Y$ の[部分集合](@def-02-01-subset)を、$f$ による $A$ の**像**といい、$f(A)$ と書く。すなわち、
   $$f(A) = \{y \in Y \mid \exists x \in A,\; y = f(x)\}$$ {#eq-03-02-image}
   である（慣用的に $\{f(x) \mid x \in A\}$ と略記する）。
2. **逆像（preimage / inverse image）:** [値](@def-03-01-map) $f(x)$ が $B$ に属するような元 $x \in X$ をすべて集めてできる $X$ の[部分集合](@def-02-01-subset)を、$f$ による $B$ の**逆像**といい、$f^{-1}(B)$ と書く。すなわち、
   $$f^{-1}(B) = \{x \in X \mid f(x) \in B\}$$ {#eq-03-02-preimage}
   である。
3. **1点の逆像（ファイバー fiber）:** 特に1つの元 $y \in Y$ に対する単元集合 $\{y\} \subseteq Y$ の逆像
   $$f^{-1}(\{y\}) = \{x \in X \mid f(x) = y\}$$ {#eq-03-02-fiber}
   を、$y$ 上の**ファイバー**（または $f$ による $y$ の逆像）という。
:::

[像・逆像・ファイバーの定義](@def-03-02-image-and-preimage)から、次の帰属条件の言い換えが直ちに成り立つ。

* 任意の対象 $y$ に対し、
  $$y \in f(A) \;\Leftrightarrow\; \exists x \in A,\; y = f(x)$$ {#eq-03-02-image-membership}
* 定義（@eq-03-02-preimage）より $f^{-1}(B) \subseteq X$ であり、**任意の $x \in X$ に対し**、
  $$x \in f^{-1}(B) \;\Leftrightarrow\; f(x) \in B$$ {#eq-03-02-preimage-membership}

ここで @eq-03-02-image-membership の右辺には $y \in Y$ を明示していないが、$A \subseteq X$ ゆえ $x \in A$ ならば $x \in X$ であり、[写像の定義](@def-03-01-map)より $y = f(x) \in Y$ が自動的に従うため、@eq-03-02-image の定義と完全に[同値](@def-01-01-biconditional)である。また、値 $f(x)$ は[写像の定義](@def-03-01-map)により $x \in X$ に対してのみ定義されるため、@eq-03-02-preimage-membership は $x \in X$ を前提として述べる（$x \notin X$ のときは $f^{-1}(B) \subseteq X$ より $x \notin f^{-1}(B)$ である。なお、$x \in X$ を仮定しない任意の対象 $x$ に対して1本の同値式で述べたい場合は、[グラフ](@def-03-01-correspondence) $G_f$ と[グラフと値の対応](@eq-03-01-graph-value)を用いて $x \in f^{-1}(B) \Leftrightarrow \exists y \in B,\; (x, y) \in G_f$ と表せる）。

::: {.callout-note}
## 記法と概念に関する3つの重要な注意
1. **[逆像](@def-03-02-image-and-preimage) $f^{-1}(B)$ は「逆写像 $f^{-1}$」の存在を前提としない:** 記号 $f^{-1}(B)$ に上付きの $-1$ がついているため誤解されやすいが、**[逆像](@def-03-02-image-and-preimage)は任意の[写像](@def-03-01-map) $f: X \to Y$ と任意の[部分集合](@def-02-01-subset) $B \subseteq Y$ に対して無条件に定義される集合操作**である。次節（3.3 節）で定義する「逆写像 $f^{-1}: Y \to X$」が存在しない[写像](@def-03-01-map)（たとえば、2つ以上の元をもつ[集合](@def-02-01-set-and-membership)を[定義域](@def-03-01-map)とする[定値写像](@def-03-01-basic-maps)や、実数全体から実数全体への[写像](@def-03-01-map) $f: \mathbb{R} \to \mathbb{R},\; x \mapsto x^2$）に対しても、[逆像](@def-03-02-image-and-preimage) $f^{-1}(B)$ はつねに矛盾なく定まる。また、1点の[逆像](@def-03-02-image-and-preimage) $f^{-1}(\{y\})$ は文献によっては $f^{-1}(y)$ と略記されることもあるが、本書では「逆写像の値」との混同を避けるため、原則として**[集合](@def-02-01-set-and-membership)の波括弧を明示した $f^{-1}(\{y\})$** を用いる。
2. **$f(x)$ と $f(A)$ の記法上の衝突（オーバーロード）への注意:** 元 $x \in X$ における[値](@def-03-01-map) $f(x) \in Y$ と、[部分集合](@def-02-01-subset) $A \subseteq X$ の[像](@def-03-02-image-and-preimage) $f(A) \subseteq Y$ は、数学の標準慣習として同じ丸括弧記法を用いる。通常の文脈では対象が元か[部分集合](@def-02-01-subset)かで区別できるが、[集合](@def-02-01-set-and-membership)の[集合](@def-02-01-set-and-membership)を[定義域](@def-03-01-map)とする[写像](@def-03-01-map)（たとえば $X = \{1, \{1\}\}$ のように対象 $A = \{1\}$ が $A \in X$ かつ $A \subseteq X$ の双方を満たす場合）では $f(\{1\})$ が曖昧になる。このような衝突を避けたい文献では、[部分集合](@def-02-01-subset)の[像](@def-03-02-image-and-preimage)を $f[A]$ や $f_*(A)$、[逆像](@def-03-02-image-and-preimage)を $f^{-1}[B]$ や $f^*(B)$ と書き分けることがある。本書では標準的な $f(A), f^{-1}(B)$ を基本とし、曖昧さが生じる場面では文脈を明示する。
3. **[べき集合](@def-02-03-power-set)の間の誘導[写像](@def-03-01-map)としての視点:** 3.1 節で学んだ[写像の定義](@def-03-01-map)に照らすと、[像](@def-03-02-image-and-preimage)をとる操作 $A \mapsto f(A)$ は[べき集合](@def-02-03-power-set)の間の[写像](@def-03-01-map) $f_*: \mathcal{P}(X) \to \mathcal{P}(Y)$ を定め、[逆像](@def-03-02-image-and-preimage)をとる操作 $B \mapsto f^{-1}(B)$ は向きが逆の[写像](@def-03-01-map) $f^*: \mathcal{P}(Y) \to \mathcal{P}(X)$ を定めている（実際、各 $A \in \mathcal{P}(X)$ に対し $f(A) \in \mathcal{P}(Y)$ がただ一つ定まり、各 $B \in \mathcal{P}(Y)$ に対し $f^{-1}(B) \in \mathcal{P}(X)$ がただ一つ定まる）。
:::

いくつかの具体的な[写像](@def-03-01-map)について、[像](@def-03-02-image-and-preimage)・[逆像](@def-03-02-image-and-preimage)・[ファイバー](@def-03-02-image-and-preimage)を計算してみよう。

::: {#exm-03-02-basic-examples}
## 像・逆像・ファイバーの具体例
1. **有限集合上の[写像](@def-03-01-map):** $X = \{1, 2, 3\}$、$Y = \{a, b, c\}$（$a, b, c$ は相異なる対象）とし、3.1 節 @exm-03-01-maps-and-non-maps の (1) の[写像](@def-03-01-map) $f: X \to Y$（$f(1) = a,\; f(2) = a,\; f(3) = c$）を考える。
   * [像](@def-03-02-image-and-preimage)：$f(\{1, 2\}) = \{a\}$、$f(\{1, 3\}) = \{a, c\}$、$f(X) = \{a, c\} = \operatorname{Im}(f)$、$f(\emptyset) = \emptyset$。
   * [逆像](@def-03-02-image-and-preimage)と[ファイバー](@def-03-02-image-and-preimage)：$f^{-1}(\{a\}) = \{1, 2\}$、$f^{-1}(\{b\}) = \emptyset$、$f^{-1}(\{c\}) = \{3\}$、$f^{-1}(\{a, b\}) = \{1, 2\}$、$f^{-1}(\{b, c\}) = \{3\}$。
   このように、$b \notin \operatorname{Im}(f)$ のように[値域](@def-03-01-map)に属さない元のみからなる[部分集合](@def-02-01-subset)の[逆像](@def-03-02-image-and-preimage)は[空集合](@def-02-01-empty-set) $\emptyset$ になる。
2. **実数上の2次関数:** [写像](@def-03-01-map) $f: \mathbb{R} \to \mathbb{R},\; x \mapsto x^2$ を考える（[値域](@def-03-01-map)は $\operatorname{Im}(f) = \mathbb{R}_{\ge 0} = [0, \infty)$）。
   * [像](@def-03-02-image-and-preimage)：$A = [-2, 1]$ のとき、$-2 \le x \le 1$ を動くとき $x^2$ は $0$（$x = 0$ のとき）から $4$（$x = -2$ のとき）までのすべての実数値をとるため、$f([-2, 1]) = [0, 4]$ である（両端の値だけを見て $[1, 4]$ としては誤りである点に注意せよ）。
   * [逆像](@def-03-02-image-and-preimage)：$B_1 = [1, 4]$ に対し、$x^2 \in [1, 4] \Leftrightarrow 1 \le x^2 \le 4 \Leftrightarrow (-2 \le x \le -1 \lor 1 \le x \le 2)$ であるから、$f^{-1}([1, 4]) = [-2, -1] \cup [1, 2]$ である。また $B_2 = [-4, -1]$ に対しては $x^2 \in [-4, -1]$ を満たす実数 $x$ が存在しないため $f^{-1}([-4, -1]) = \emptyset$ である。
   * [ファイバー](@def-03-02-image-and-preimage)：$f^{-1}(\{0\}) = \{0\}$、$f^{-1}(\{4\}) = \{-2, 2\}$、$f^{-1}(\{-1\}) = \emptyset$。
3. **座標平面からの[射影](@def-03-01-basic-maps)と「[ファイバー](@def-03-02-image-and-preimage)」の幾何学的イメージ:** [第1射影](@def-03-01-basic-maps) $\pi_1: \mathbb{R}^2 \to \mathbb{R},\; (x, y) \mapsto x$ を考える。任意の $a \in \mathbb{R}$ に対する1点の[逆像](@def-03-02-image-and-preimage)は
   $$\pi_1^{-1}(\{a\}) = \{(x, y) \in \mathbb{R}^2 \mid x = a\} = \{a\} \times \mathbb{R}$$
   であり、点 $(a, 0)$ を通る縦線（$y$ 軸に平行な直線）になる。平面 $\mathbb{R}^2$ が底空間 $\mathbb{R}$ の各点 $a$ の上に生えた「繊維（fiber）」の束として表されることが、「[ファイバー](@def-03-02-image-and-preimage)」という用語の由来である。また閉区間 $[0, 1] \subseteq \mathbb{R}$ の[逆像](@def-03-02-image-and-preimage)は帯状領域 $\pi_1^{-1}([0, 1]) = [0, 1] \times \mathbb{R}$ である。
4. **[空写像](@prp-03-01-boundary-maps)（境界ケース）:** 任意の[集合](@def-02-01-set-and-membership) $Y$ と[空写像](@prp-03-01-boundary-maps) $f_0 = (\emptyset, Y, \emptyset): \emptyset \to Y$ を考える。[定義域](@def-03-01-map) $\emptyset$ の[部分集合](@def-02-01-subset)は $\emptyset$ のみであり、$f_0(\emptyset) = \emptyset$ である。また任意の[部分集合](@def-02-01-subset) $B \subseteq Y$ に対し、$f_0^{-1}(B) = \{x \in \emptyset \mid f_0(x) \in B\} = \emptyset$ である。
:::

[像](@def-03-02-image-and-preimage) $f(A)$・[逆像](@def-03-02-image-and-preimage) $f^{-1}(B)$・[ファイバー](@def-03-02-image-and-preimage) $f^{-1}(\{y\})$ の概念と、後述する往復関係（$A \subseteq f^{-1}(f(A))$、$f(f^{-1}(B)) \subseteq B$）において等号がずれる仕組みを @fig-03-02-image-and-preimage に示す。

![部分集合の像・逆像・ファイバーおよび往復関係の視覚的イメージ](../../assets/figures/fig-03-02-image-and-preimage.svg){#fig-03-02-image-and-preimage}

<!-- FIGURE_SPEC
id: fig-03-02-image-and-preimage
output: assets/figures/fig-03-02-image-and-preimage.svg
type: svg
size: 960x480
description: |
  左右2パネル構成で、像・逆像・ファイバーの基本構造と往復関係での包含のずれを視覚化する。
  左パネル「(a) 像 f(A) と往復 A ⊆ f^{-1}(f(A))」:
    左に定義域 X（大きな楕円）、右に終域 Y（大きな楕円）を描く。
    X の中に部分集合 A（青色楕円）を描き、さらに A を真に含む破線領域 f^{-1}(f(A))（薄い紫破線）を描く。
    A 内の元 x_1 と、(f^{-1}(f(A)) \ A) 内の元 x_2 の双方から、Y 内の像領域 f(A)（青色楕円）の同じ点 y = f(x_1) = f(x_2) へ矢印が合流する様子を描く。
    A 内の別の元からも f(A) へ矢印を引き、さらに f^{-1}(f(A)) の外にある X の元からは f(A) の外へ矢印を引く。
    下に注記「A 内の元と同じ値に移る元 x_2 ∈ X \ A も引き戻されるため、この例では A ⊊ f^{-1}(f(A))（一般には A ⊆ f^{-1}(f(A))）」。
  右パネル「(b) 逆像 f^{-1}(B)・ファイバーと往復 f(f^{-1}(B)) ⊆ B」:
    左に定義域 X、右に終域 Y（その中に値域 Im(f) を淡い灰緑の領域で描く）を配置する。
    Y の中に Im(f) と重なりつつ外側へはみ出す部分集合 B（緑色楕円）を描く。B のうち Im(f) と重なる部分 B ∩ Im(f) = f(f^{-1}(B)) を濃い緑で強調し、B \ Im(f) 内に到達しない点 y_0 を赤×印で示す（「f^{-1}({y_0}) = ∅」と注記）。
    X 内に逆像領域 f^{-1}(B)（緑色楕円）を描き、その中の2点が B ∩ Im(f) 内の同じ点 y_1 へ移る様子を示しつつ、その2点を囲んで「ファイバー f^{-1}({y_1})」とラベル付けする。
    下に注記「値域外の元 y_0 ∈ B \ Im(f) には f(x) = y_0 となる元 x ∈ X が存在しないため、f(f^{-1}(B)) = B ∩ Im(f) ⊆ B」。
labels:
  - "(a) 像 f(A) と往復 A ⊆ f^{-1}(f(A))"
  - "(b) 逆像 f^{-1}(B)・ファイバーと往復 f(f^{-1}(B)) ⊆ B"
  - "X"
  - "Y"
  - "A"
  - "f(A)"
  - "f^{-1}(f(A))"
  - "B"
  - "Im(f)"
  - "f(f^{-1}(B)) = B ∩ Im(f)"
  - "f^{-1}(B)"
  - "ファイバー f^{-1}({y_1})"
  - "f^{-1}({y_0}) = ∅"
style_notes: "白背景、クリーンな学術図表スタイル。像関連は青・紫系、逆像関連は緑系、値域外の到達不能点は赤系で視認しやすく色分けする。矢印とラベルが重ならないよう十分な余白を確保する。"
-->

---

### 像と逆像の基本性質

定義から直ちに導かれる境界値・単調性・[空集合](@def-02-01-empty-set)判定の基本性質を[命題](@def-01-01-proposition)として確立しておこう。ここで 3.1 節の補足で予告した等式 $\operatorname{Im}(f) = f(X)$ も正式に回収する。

::: {#prp-03-02-basic-properties}
## 像と逆像の基本性質
任意の[写像](@def-03-01-map) $f: X \to Y$ に対し、以下が成り立つ。

1. **境界値と[値域](@def-03-01-map)の回収:**
   $$f(\emptyset) = \emptyset, \qquad f(X) = \operatorname{Im}(f), \qquad f^{-1}(\emptyset) = \emptyset, \qquad f^{-1}(Y) = f^{-1}\bigl(\operatorname{Im}(f)\bigr) = X$$
2. **単元集合の[像](@def-03-02-image-and-preimage):** 任意の $a \in X$ に対し、$f(\{a\}) = \{f(a)\}$ が成り立つ。
3. **単調性（[包含関係](@def-02-01-subset)の保存）:**
   * 任意の[部分集合](@def-02-01-subset) $A_1, A_2 \subseteq X$ に対し、$A_1 \subseteq A_2 \;\Rightarrow\; f(A_1) \subseteq f(A_2)$。
   * 任意の[部分集合](@def-02-01-subset) $B_1, B_2 \subseteq Y$ に対し、$B_1 \subseteq B_2 \;\Rightarrow\; f^{-1}(B_1) \subseteq f^{-1}(B_2)$。
4. **[空集合](@def-02-01-empty-set)の判定:**
   * 任意の[部分集合](@def-02-01-subset) $A \subseteq X$ に対し、$f(A) = \emptyset \;\Leftrightarrow\; A = \emptyset$。
   * 任意の[部分集合](@def-02-01-subset) $B \subseteq Y$ に対し、$f^{-1}(B) = \emptyset \;\Leftrightarrow\; B \cap \operatorname{Im}(f) = \emptyset$。
:::

::: {.proof}
**(1)** それぞれ[外延性の原理](@def-02-01-set-equality)および[空集合の一意性](@prp-02-01-empty-set-properties)によって示す。

* **$f(\emptyset) = \emptyset$:** 任意の対象 $y$ に対し、@eq-03-02-image-membership より $y \in f(\emptyset) \Leftrightarrow \exists x \in \emptyset,\; y = f(x)$ である。右辺は[空集合](@def-02-01-empty-set)上の[存在命題](@def-01-03-quantifiers)であるから[空集合上の存在命題の偽](@prp-02-01-vacuous-quantifiers)によりつねに偽である。よって $\forall y,\; y \notin f(\emptyset)$ となり、$f(\emptyset) = \emptyset$ を得る。
* **$f(X) = \operatorname{Im}(f)$:** @eq-03-02-image に $A = X$ を代入すると $f(X) = \{y \in Y \mid \exists x \in X,\; y = f(x)\}$ となり、[値域の定義](@eq-03-01-image)と完全に一致する。
* **$f^{-1}(\emptyset) = \emptyset$:** [背理法](@eq-01-04-reductio)により示す。$f^{-1}(\emptyset) \neq \emptyset$ と仮定すると、[空集合の定義](@def-02-01-empty-set)よりある元 $x \in f^{-1}(\emptyset)$ が存在する。[逆像の定義](@def-03-02-image-and-preimage)より $x \in X$ であり、@eq-03-02-preimage-membership より $f(x) \in \emptyset$ となるが、これは[空集合の定義](@def-02-01-empty-set)に[矛盾](@def-01-02-tautology-contradiction)する。したがって $f^{-1}(\emptyset) = \emptyset$ を得る。
* **$f^{-1}(Y) = f^{-1}(\operatorname{Im}(f)) = X$:** [双方向包含](@prp-02-01-inclusion-properties)によって示す。まず定義（@eq-03-02-preimage）より $f^{-1}(Y) \subseteq X$ および $f^{-1}(\operatorname{Im}(f)) \subseteq X$ である。逆に任意の $x \in X$ をとると、[写像の定義](@def-03-01-map)より $f(x) \in Y$ かつ $f(x) \in \operatorname{Im}(f)$ が成り立つ（実際 $y = f(x)$ に対し $x \in X$ が存在して $y = f(x)$）。よって @eq-03-02-preimage-membership により $x \in f^{-1}(Y)$ かつ $x \in f^{-1}(\operatorname{Im}(f))$ を得るため、$X \subseteq f^{-1}(Y)$ かつ $X \subseteq f^{-1}(\operatorname{Im}(f))$ である。したがって[包含関係の反対称律](@prp-02-01-inclusion-properties)により $f^{-1}(Y) = f^{-1}(\operatorname{Im}(f)) = X$ である。

**(2)** $a \in X$ とする。任意の対象 $y$ に対し、@eq-03-02-image-membership および単元集合の定義より
$$y \in f(\{a\}) \;\Leftrightarrow\; \exists x \in \{a\},\; y = f(x) \;\Leftrightarrow\; y = f(a) \;\Leftrightarrow\; y \in \{f(a)\}$$
である（第2[同値](@def-01-01-biconditional)について：$\exists x \in \{a\},\; y = f(x)$ ならばその $x$ は $x = a$ を満たすので $y = f(a)$ であり、逆に $y = f(a)$ ならば $x = a \in \{a\}$ を選べばよい）。よって[外延性の原理](@def-02-01-set-equality)より $f(\{a\}) = \{f(a)\}$ である。

**(3)**
* **[像](@def-03-02-image-and-preimage)の単調性:** $A_1 \subseteq A_2 \subseteq X$ と仮定する。任意の $y \in f(A_1)$ をとると、@eq-03-02-image-membership よりある $x \in A_1$ が存在して $y = f(x)$ である。仮定 $A_1 \subseteq A_2$ と[肯定前件](@thm-01-04-inference-laws)より $x \in A_2$ であるから、再び @eq-03-02-image-membership より $y \in f(A_2)$ を得る。よって $f(A_1) \subseteq f(A_2)$ である。
* **[逆像](@def-03-02-image-and-preimage)の単調性:** $B_1 \subseteq B_2 \subseteq Y$ と仮定する。任意の $x \in f^{-1}(B_1)$ をとると、[逆像の定義](@def-03-02-image-and-preimage)より $x \in X$ であり、@eq-03-02-preimage-membership より $f(x) \in B_1$ である。仮定 $B_1 \subseteq B_2$ と[肯定前件](@thm-01-04-inference-laws)より $f(x) \in B_2$ であるから、再び @eq-03-02-preimage-membership より $x \in f^{-1}(B_2)$ を得る。よって $f^{-1}(B_1) \subseteq f^{-1}(B_2)$ である。

**(4)**
* **$f(A) = \emptyset \Leftrightarrow A = \emptyset$:** [同値と双方向の含意の一致](@prp-01-01-biconditional-decomposition)により両方向を示す。（$\Leftarrow$）$A = \emptyset$ ならば (1) より $f(A) = f(\emptyset) = \emptyset$ である。（$\Rightarrow$）[対偶](@thm-01-02-contrapositive) $A \neq \emptyset \Rightarrow f(A) \neq \emptyset$ を示す。$A \neq \emptyset$ と仮定すると、[空集合の定義](@def-02-01-empty-set)よりある元 $a \in A$ が存在する。すると $y = f(a)$ は @eq-03-02-image-membership を満たすため $f(a) \in f(A)$ であり、したがって $f(A) \neq \emptyset$ である。
* **$f^{-1}(B) = \emptyset \Leftrightarrow B \cap \operatorname{Im}(f) = \emptyset$:** 両辺の[否定](@def-01-01-negation)をとった[同値](@def-01-01-biconditional) $f^{-1}(B) \neq \emptyset \Leftrightarrow B \cap \operatorname{Im}(f) \neq \emptyset$ を示せば十分である（[対偶](@thm-01-02-contrapositive)の双方向適用）。
  * （$\Rightarrow$）$f^{-1}(B) \neq \emptyset$ と仮定すると、ある元 $x \in f^{-1}(B)$ が存在する。[逆像の定義](@def-03-02-image-and-preimage)と @eq-03-02-preimage-membership より $x \in X$ かつ $f(x) \in B$ である。$y = f(x)$ とおくと、$y \in B$ かつ $y \in \operatorname{Im}(f)$（[値域の定義](@eq-03-01-image)）であるから $y \in B \cap \operatorname{Im}(f)$ となり、$B \cap \operatorname{Im}(f) \neq \emptyset$ を得る。
  * （$\Leftarrow$）$B \cap \operatorname{Im}(f) \neq \emptyset$ と仮定すると、ある元 $y \in B \cap \operatorname{Im}(f)$ が存在する。[共通部分の定義](@def-02-02-union-intersection)より $y \in B$ かつ $y \in \operatorname{Im}(f)$ である。$y \in \operatorname{Im}(f)$ と[値域の定義](@eq-03-01-image)より、ある $x \in X$ が存在して $y = f(x)$ を満たす。このとき $f(x) = y \in B$ であるから @eq-03-02-preimage-membership より $x \in f^{-1}(B)$ となり、$f^{-1}(B) \neq \emptyset$ を得る。
:::

[空集合の判定条件](@prp-03-02-basic-properties)に注目しよう。[像](@def-03-02-image-and-preimage)では「$f(A) = \emptyset \Leftrightarrow A = \emptyset$」であるのに対し、[逆像](@def-03-02-image-and-preimage)では「$f^{-1}(B) = \emptyset \Leftrightarrow B \cap \operatorname{Im}(f) = \emptyset$」であり、$B \neq \emptyset$ であっても $B$ が[値域](@def-03-01-map) $\operatorname{Im}(f)$ と交わらなければ $f^{-1}(B) = \emptyset$ になる（@exm-03-02-basic-examples の (1)・(2) を参照）。

---

### 逆像と集合演算の整合性

ここから本節の核心である「集合演算と[像](@def-03-02-image-and-preimage)・[逆像](@def-03-02-image-and-preimage)の整合性」を調べる。まず**[逆像](@def-03-02-image-and-preimage)**については、一般の[添字付き集合族](@def-02-04-set-family)の[和集合](@def-02-04-general-union-intersection)・[共通部分](@def-02-04-general-union-intersection)、[差集合](@def-02-02-difference)、[補集合](@def-02-02-universal-and-complement)の**すべてに対して例外なく等号が成り立つ**。

::: {#thm-03-02-preimage-operations}
## 逆像と集合演算の整合性
[写像](@def-03-01-map) $f: X \to Y$ に対し、以下がすべて成り立つ（ただし (4) の[補集合](@def-02-02-universal-and-complement)は $Y, X$ をそれぞれの[全体集合](@def-02-02-universal-and-complement)としてとり、(2) で $\Lambda = \emptyset$ の場合は[全体集合](@def-02-02-universal-and-complement) $Y, X$ を固定した[一般の和集合・共通部分の定義](@eq-02-04-general-ops-in-u)を用いる）。

1. **[一般の和集合](@def-02-04-general-union-intersection):** $Y$ の[部分集合](@def-02-01-subset)からなる任意の[添字付き集合族](@def-02-04-set-family) $(B_\lambda)_{\lambda \in \Lambda}$（各 $\lambda \in \Lambda$ で $B_\lambda \subseteq Y$）に対し、
   $$f^{-1}\!\left(\bigcup_{\lambda \in \Lambda} B_\lambda\right) = \bigcup_{\lambda \in \Lambda} f^{-1}(B_\lambda)$$ {#eq-03-02-preimage-union}
2. **[一般の共通部分](@def-02-04-general-union-intersection):** $Y$ の[部分集合](@def-02-01-subset)からなる任意の[添字付き集合族](@def-02-04-set-family) $(B_\lambda)_{\lambda \in \Lambda}$（各 $\lambda \in \Lambda$ で $B_\lambda \subseteq Y$）に対し、
   $$f^{-1}\!\left(\bigcap_{\lambda \in \Lambda} B_\lambda\right) = \bigcap_{\lambda \in \Lambda} f^{-1}(B_\lambda)$$ {#eq-03-02-preimage-intersection}
3. **[差集合](@def-02-02-difference):** 任意の[部分集合](@def-02-01-subset) $B_1, B_2 \subseteq Y$ に対し、
   $$f^{-1}(B_1 \setminus B_2) = f^{-1}(B_1) \setminus f^{-1}(B_2)$$ {#eq-03-02-preimage-difference}
4. **[補集合](@def-02-02-universal-and-complement):** 任意の[部分集合](@def-02-01-subset) $B \subseteq Y$ に対し、
   $$f^{-1}(B^c) = \bigl(f^{-1}(B)\bigr)^c$$ {#eq-03-02-preimage-complement}

特に (1)・(2) で $\Lambda = \{1, 2\}$ とおけば、任意の[部分集合](@def-02-01-subset) $B_1, B_2 \subseteq Y$ に対し、
$$f^{-1}(B_1 \cup B_2) = f^{-1}(B_1) \cup f^{-1}(B_2), \qquad f^{-1}(B_1 \cap B_2) = f^{-1}(B_1) \cap f^{-1}(B_2)$$
が成り立つ。
:::

::: {.proof}
各等式を、[双方向包含](@prp-02-01-inclusion-properties)または[外延性の原理](@def-02-01-set-equality)によって示す。

**(1)** まず各 $\lambda \in \Lambda$ で $B_\lambda \subseteq Y$ であるから[一般の和集合の最小性](@prp-02-04-basic-properties)より $\bigcup_{\lambda \in \Lambda} B_\lambda \subseteq Y$ であり、左辺は定義されている。

* **（$\subseteq$）:** 任意の $x \in f^{-1}\!\left(\bigcup_{\lambda \in \Lambda} B_\lambda\right)$ をとる。[逆像の定義](@def-03-02-image-and-preimage)と @eq-03-02-preimage-membership より $x \in X$ かつ $f(x) \in \bigcup_{\lambda \in \Lambda} B_\lambda$ である。[一般の和集合の定義](@eq-02-04-general-union)より、ある $\lambda_0 \in \Lambda$ が存在して $f(x) \in B_{\lambda_0}$ を満たす。すると $x \in X$ かつ $f(x) \in B_{\lambda_0}$ であるから、@eq-03-02-preimage-membership より $x \in f^{-1}(B_{\lambda_0})$ であり、[一般の和集合の定義](@eq-02-04-general-union)より $x \in \bigcup_{\lambda \in \Lambda} f^{-1}(B_\lambda)$ を得る。
* **（$\supseteq$）:** 任意の $x \in \bigcup_{\lambda \in \Lambda} f^{-1}(B_\lambda)$ をとる。[一般の和集合の定義](@eq-02-04-general-union)より、ある $\lambda_0 \in \Lambda$ が存在して $x \in f^{-1}(B_{\lambda_0})$ を満たす。[逆像の定義](@def-03-02-image-and-preimage)と @eq-03-02-preimage-membership より $x \in X$ かつ $f(x) \in B_{\lambda_0}$ である。[一般の和集合の包含](@prp-02-04-basic-properties)より $B_{\lambda_0} \subseteq \bigcup_{\lambda \in \Lambda} B_\lambda$ であるから $f(x) \in \bigcup_{\lambda \in \Lambda} B_\lambda$ であり、再び @eq-03-02-preimage-membership より $x \in f^{-1}\!\left(\bigcup_{\lambda \in \Lambda} B_\lambda\right)$ を得る。

なお $\Lambda = \emptyset$ のときも、上の両方向の包含は[空集合](@def-02-01-empty-set)上の[全称命題](@def-01-03-quantifiers)として空虚に成立する（実際[空な添字集合に対する和集合](@prp-02-04-empty-index)と[像と逆像の基本性質](@prp-03-02-basic-properties)より左辺 $= f^{-1}(\emptyset) = \emptyset =$ 右辺である）。以上より @eq-03-02-preimage-union が成り立つ。

**(2)** [全体集合](@def-02-02-universal-and-complement) $Y$ 上の[一般の共通部分の定義](@eq-02-04-general-ops-in-u)により $\bigcap_{\lambda \in \Lambda} B_\lambda \subseteq Y$ であり、各 $\lambda \in \Lambda$ に対し $f^{-1}(B_\lambda) \subseteq X$ である。[全体集合](@def-02-02-universal-and-complement) $X$ 上の[一般の共通部分の定義](@eq-02-04-general-ops-in-u)および @eq-03-02-preimage-membership を用いて双方向包含を示す。

* **（$\subseteq$）:** 任意の $x \in f^{-1}\!\left(\bigcap_{\lambda \in \Lambda} B_\lambda\right)$ をとる。[逆像の定義](@def-03-02-image-and-preimage)と @eq-03-02-preimage-membership より $x \in X$ かつ $f(x) \in \bigcap_{\lambda \in \Lambda} B_\lambda$ である。[全体集合固定時の一般の共通部分](@eq-02-04-general-ops-in-u)より、すべての $\lambda \in \Lambda$ に対して $f(x) \in B_\lambda$ が成り立つ（$\Lambda = \emptyset$ のときは[空虚な真](@prp-02-01-vacuous-quantifiers)）。したがって任意の $\lambda \in \Lambda$ に対し $x \in X$ かつ $f(x) \in B_\lambda$ すなわち $x \in f^{-1}(B_\lambda)$ が成り立つから、再び[全体集合固定時の一般の共通部分](@eq-02-04-general-ops-in-u)より $x \in \bigcap_{\lambda \in \Lambda} f^{-1}(B_\lambda)$ を得る。
* **（$\supseteq$）:** 任意の $x \in \bigcap_{\lambda \in \Lambda} f^{-1}(B_\lambda)$ をとる。[全体集合固定時の一般の共通部分](@eq-02-04-general-ops-in-u)より $x \in X$ かつ、すべての $\lambda \in \Lambda$ に対して $x \in f^{-1}(B_\lambda)$ が成り立つ。すると各 $\lambda \in \Lambda$ に対し @eq-03-02-preimage-membership より $f(x) \in B_\lambda$ である。さらに $x \in X$ ゆえ $f(x) \in Y$ であるから、[全体集合](@def-02-02-universal-and-complement) $Y$ 上の[一般の共通部分の定義](@eq-02-04-general-ops-in-u)により $f(x) \in \bigcap_{\lambda \in \Lambda} B_\lambda$ を得る（$\Lambda = \emptyset$ のときも[空な添字集合に対する共通部分](@prp-02-04-empty-index)より左辺 $= f^{-1}(Y) = X =$ 右辺で一致する）。よって @eq-03-02-preimage-membership より $x \in f^{-1}\!\left(\bigcap_{\lambda \in \Lambda} B_\lambda\right)$ である。

以上より @eq-03-02-preimage-intersection が成り立つ。

**(3)** [差集合の包含関係](@prp-02-02-inclusion-and-operations)より $B_1 \setminus B_2 \subseteq B_1 \subseteq Y$ ゆえ左辺は定義されている。双方向包含で示す。

* **（$\subseteq$）:** 任意の $x \in f^{-1}(B_1 \setminus B_2)$ をとる。[逆像の定義](@def-03-02-image-and-preimage)、@eq-03-02-preimage-membership、および[差集合の定義](@def-02-02-difference)より、$x \in X$ かつ $f(x) \in B_1$ かつ $f(x) \notin B_2$ である。$x \in X$ のもとで $f(x) \in B_1$ より $x \in f^{-1}(B_1)$ であり、$f(x) \notin B_2$ と @eq-03-02-preimage-membership より $x \notin f^{-1}(B_2)$ である。よって[差集合の定義](@def-02-02-difference)より $x \in f^{-1}(B_1) \setminus f^{-1}(B_2)$ を得る。
* **（$\supseteq$）:** 任意の $x \in f^{-1}(B_1) \setminus f^{-1}(B_2)$ をとる。[差集合の定義](@def-02-02-difference)より $x \in f^{-1}(B_1)$ かつ $x \notin f^{-1}(B_2)$ である。$x \in f^{-1}(B_1)$ より $x \in X$ かつ $f(x) \in B_1$ を得る。さらに $x \in X$ かつ $x \notin f^{-1}(B_2)$ であるから、@eq-03-02-preimage-membership の[対偶](@thm-01-02-contrapositive)（あるいは[背理法](@thm-01-04-inference-laws)）により $f(x) \notin B_2$ である。よって $f(x) \in B_1 \setminus B_2$ であり、$x \in X$ とあわせて @eq-03-02-preimage-membership より $x \in f^{-1}(B_1 \setminus B_2)$ を得る。

以上より @eq-03-02-preimage-difference が成り立つ。

**(4)** [全体集合](@def-02-02-universal-and-complement) $Y$ における[補集合の定義](@def-02-02-universal-and-complement)より $B^c = Y \setminus B$ である。これに (3) と[逆像の境界値](@prp-03-02-basic-properties)（$f^{-1}(Y) = X$）を適用すれば、[全体集合](@def-02-02-universal-and-complement) $X$ における[補集合の定義](@def-02-02-universal-and-complement)により
$$f^{-1}(B^c) = f^{-1}(Y \setminus B) = f^{-1}(Y) \setminus f^{-1}(B) = X \setminus f^{-1}(B) = \bigl(f^{-1}(B)\bigr)^c$$
を得る。
:::

---

### 像と集合演算の整合性と限界

次に、**[像](@def-03-02-image-and-preimage)**に対して同様の集合演算を調べてみよう。[一般の和集合](@def-02-04-general-union-intersection)では[逆像](@def-03-02-image-and-preimage)と同じく等号が成り立つが、[共通部分](@def-02-04-general-union-intersection)と[差集合](@def-02-02-difference)では**一方向の[包含関係](@def-02-01-subset)しか一般には保証されない**。

::: {#thm-03-02-image-operations}
## 像と集合演算の関係
[写像](@def-03-01-map) $f: X \to Y$ に対し、以下が成り立つ。

1. **[一般の和集合](@def-02-04-general-union-intersection)（等号成立）:** $X$ の[部分集合](@def-02-01-subset)からなる任意の[添字付き集合族](@def-02-04-set-family) $(A_\lambda)_{\lambda \in \Lambda}$（各 $\lambda \in \Lambda$ で $A_\lambda \subseteq X$）に対し、
   $$f\!\left(\bigcup_{\lambda \in \Lambda} A_\lambda\right) = \bigcup_{\lambda \in \Lambda} f(A_\lambda)$$ {#eq-03-02-image-union}
2. **[一般の共通部分](@def-02-04-general-union-intersection)（一方向の包含）:** 空でない添字集合 $\Lambda \neq \emptyset$ 上の $X$ の[部分集合](@def-02-01-subset)からなる任意の[添字付き集合族](@def-02-04-set-family) $(A_\lambda)_{\lambda \in \Lambda}$（各 $\lambda \in \Lambda$ で $A_\lambda \subseteq X$）に対し、
   $$f\!\left(\bigcap_{\lambda \in \Lambda} A_\lambda\right) \subseteq \bigcap_{\lambda \in \Lambda} f(A_\lambda)$$ {#eq-03-02-image-intersection}
   （なお[全体集合](@def-02-02-universal-and-complement) $X, Y$ を固定した[一般の共通部分の定義](@eq-02-04-general-ops-in-u)のもとでは、$\Lambda = \emptyset$ の場合も左辺 $f(X) = \operatorname{Im}(f)$・右辺 $Y$ となり同じ向きの包含が成り立つ。）
3. **[差集合](@def-02-02-difference)（一方向の包含）:** 任意の[部分集合](@def-02-01-subset) $A_1, A_2 \subseteq X$ に対し、
   $$f(A_1) \setminus f(A_2) \subseteq f(A_1 \setminus A_2)$$ {#eq-03-02-image-difference}

特に (1)・(2) で $\Lambda = \{1, 2\}$ とおけば、任意の[部分集合](@def-02-01-subset) $A_1, A_2 \subseteq X$ に対し、
$$f(A_1 \cup A_2) = f(A_1) \cup f(A_2), \qquad f(A_1 \cap A_2) \subseteq f(A_1) \cap f(A_2)$$
が成り立つ。
:::

::: {.proof}
**(1)** 各 $\lambda \in \Lambda$ で $A_\lambda \subseteq X$ より $\bigcup_{\lambda \in \Lambda} A_\lambda \subseteq X$ である。[双方向包含](@prp-02-01-inclusion-properties)によって示す。

* **（$\subseteq$）:** 任意の $y \in f\!\left(\bigcup_{\lambda \in \Lambda} A_\lambda\right)$ をとる。@eq-03-02-image-membership より、ある $x \in \bigcup_{\lambda \in \Lambda} A_\lambda$ が存在して $y = f(x)$ を満たす。[一般の和集合の定義](@eq-02-04-general-union)より、ある $\lambda_0 \in \Lambda$ が存在して $x \in A_{\lambda_0}$ である。すると $x \in A_{\lambda_0}$ かつ $y = f(x)$ であるから @eq-03-02-image-membership より $y \in f(A_{\lambda_0})$ であり、[一般の和集合の定義](@eq-02-04-general-union)より $y \in \bigcup_{\lambda \in \Lambda} f(A_\lambda)$ を得る。
* **（$\supseteq$）:** 任意の $y \in \bigcup_{\lambda \in \Lambda} f(A_\lambda)$ をとる。[一般の和集合の定義](@eq-02-04-general-union)より、ある $\lambda_0 \in \Lambda$ が存在して $y \in f(A_{\lambda_0})$ である。@eq-03-02-image-membership より、ある $x \in A_{\lambda_0}$ が存在して $y = f(x)$ を満たす。[一般の和集合の包含](@prp-02-04-basic-properties)より $A_{\lambda_0} \subseteq \bigcup_{\lambda \in \Lambda} A_\lambda$ であるから $x \in \bigcup_{\lambda \in \Lambda} A_\lambda$ であり、再び @eq-03-02-image-membership より $y \in f\!\left(\bigcup_{\lambda \in \Lambda} A_\lambda\right)$ を得る。

なお $\Lambda = \emptyset$ のときも両辺ともに $\emptyset$ となり一致する（[空な添字集合に対する和集合](@prp-02-04-empty-index)および[像の基本性質](@prp-03-02-basic-properties)）。以上より @eq-03-02-image-union が成り立つ。

**(2)** $\Lambda \neq \emptyset$ とする。任意の $\mu \in \Lambda$ に対し、[一般の共通部分の包含](@prp-02-04-basic-properties)より $\bigcap_{\lambda \in \Lambda} A_\lambda \subseteq A_\mu$ である（特に $\bigcap_{\lambda \in \Lambda} A_\lambda \subseteq X$ ゆえ左辺は定義される）。[像の単調性](@prp-03-02-basic-properties)を適用すると、
$$\forall \mu \in \Lambda,\; f\!\left(\bigcap_{\lambda \in \Lambda} A_\lambda\right) \subseteq f(A_\mu)$$
を得る。したがって[一般の共通部分の最大性](@prp-02-04-basic-properties)（[包含条件](@eq-02-04-intersection-bound)）により、$f\!\left(\bigcap_{\lambda \in \Lambda} A_\lambda\right) \subseteq \bigcap_{\lambda \in \Lambda} f(A_\lambda)$ が成り立つ。また[全体集合](@def-02-02-universal-and-complement) $X, Y$ を固定し $\Lambda = \emptyset$ の場合も、[空な添字集合に対する共通部分](@prp-02-04-empty-index)と[像の境界値](@prp-03-02-basic-properties)より左辺は $f(X) = \operatorname{Im}(f)$、右辺は $Y$ であり、$\operatorname{Im}(f) \subseteq Y$ ゆえ同じ向きの包含が成り立つ。

**(3)** 任意の $y \in f(A_1) \setminus f(A_2)$ をとる。[差集合の定義](@def-02-02-difference)より $y \in f(A_1)$ かつ $y \notin f(A_2)$ である。$y \in f(A_1)$ と @eq-03-02-image-membership より、ある $x \in A_1$ が存在して $y = f(x)$ を満たす。ここで[背理法](@thm-01-04-inference-laws)のため $x \in A_2$ と仮定すると、@eq-03-02-image-membership より $y = f(x) \in f(A_2)$ となり $y \notin f(A_2)$ に[矛盾](@def-01-02-tautology-contradiction)する。したがって[背理法](@eq-01-04-reductio)により $x \notin A_2$ である。以上より $x \in A_1 \land x \notin A_2$ すなわち $x \in A_1 \setminus A_2$（[差集合の定義](@def-02-02-difference)）かつ $y = f(x)$ であるから、@eq-03-02-image-membership より $y \in f(A_1 \setminus A_2)$ を得る。よって $f(A_1) \setminus f(A_2) \subseteq f(A_1 \setminus A_2)$ である。
:::

[像と集合演算の関係](@thm-03-02-image-operations)の (2)・(3) において**逆向きの包含（したがって等号）が一般には成り立たないこと**、および**[補集合](@def-02-02-universal-and-complement)については $f(A^c) \subseteq f(A)^c$ と $f(A)^c \subseteq f(A^c)$ のいずれの包含も一般には成り立たないこと**を、具体的な反例で確認しよう。

::: {#exm-03-02-image-counterexamples}
## 像の集合演算で等号・包含が成り立たない反例
[写像](@def-03-01-map) $f: \mathbb{R} \to \mathbb{R},\; x \mapsto x^2$ を考える（[補集合](@def-02-02-universal-and-complement)は[全体集合](@def-02-02-universal-and-complement) $\mathbb{R}$ 上でとる）。

1. **[共通部分](@def-02-02-union-intersection)で $f(A_1 \cap A_2) \subsetneq f(A_1) \cap f(A_2)$ となる反例:**
   $A_1 = \{-1\}$、$A_2 = \{1\}$ とおくと、$A_1 \cap A_2 = \emptyset$ であるから左辺は $f(A_1 \cap A_2) = f(\emptyset) = \emptyset$ である。一方、$f(A_1) = \{1\}$、$f(A_2) = \{1\}$ であるから右辺は $f(A_1) \cap f(A_2) = \{1\}$ となる。したがって
   $$f(A_1 \cap A_2) = \emptyset \;\subsetneq\; \{1\} = f(A_1) \cap f(A_2)$$
   であり、逆向きの包含は成り立たない。
2. **[差集合](@def-02-02-difference)で $f(A_1) \setminus f(A_2) \subsetneq f(A_1 \setminus A_2)$ となる反例:**
   $A_1 = \{-1, 1\}$、$A_2 = \{1\}$ とおくと、$f(A_1) = \{1\}$、$f(A_2) = \{1\}$ であるから左辺は $f(A_1) \setminus f(A_2) = \{1\} \setminus \{1\} = \emptyset$ である。一方、$A_1 \setminus A_2 = \{-1\}$ であるから右辺は $f(A_1 \setminus A_2) = f(\{-1\}) = \{1\}$ となる。したがって
   $$f(A_1) \setminus f(A_2) = \emptyset \;\subsetneq\; \{1\} = f(A_1 \setminus A_2)$$
   であり、逆向きの包含は成り立たない（直感的には、$A_2$ を取り除いて元 $1$ を消しても、$A_1 \setminus A_2$ に残った別の元 $-1$ が同じ[像](@def-03-02-image-and-preimage) $1$ を生み出してしまう）。
3. **[補集合](@def-02-02-universal-and-complement)で $f(A^c)$ と $f(A)^c$ の間にいずれの包含も成り立たない反例:**
   $A = \{1\} \subseteq \mathbb{R}$ とおく。このとき $f(A) = \{1\}$ であるから $f(A)^c = \mathbb{R} \setminus \{1\}$ である。一方 $A^c = \mathbb{R} \setminus \{1\}$ であるが、$-1 \in A^c$ に対し $f(-1) = 1$ であり、任意の $y \ge 0$ に対し $-\sqrt{y} \in A^c$ が $f(-\sqrt{y}) = y$ を満たすため、$f(A^c) = \mathbb{R}_{\ge 0} = [0, \infty)$ である。ここで2つの元を比べると、
   * $1 \in f(A^c)$ だが $1 \notin f(A)^c$ であるため、**$f(A^c) \nsubseteq f(A)^c$**。
   * $-1 \in f(A)^c$ だが $-1 \notin \mathbb{R}_{\ge 0} = f(A^c)$ であるため、**$f(A)^c \nsubseteq f(A^c)$**。

   このように、[補集合](@def-02-02-universal-and-complement)と[像](@def-03-02-image-and-preimage)については、一般にはどちら向きの[包含関係](@def-02-01-subset)も成り立たない（なお[差集合の像の包含](@thm-03-02-image-operations)で $A_1 = X, A_2 = A$ とおけば $\operatorname{Im}(f) \setminus f(A) \subseteq f(A^c)$ が得られるが、$\operatorname{Im}(f)$ と[終域](@def-03-01-map) $Y$ のずれがあるために $f(A)^c = Y \setminus f(A)$ とは一般には比較できない）。
:::

[共通部分](@def-02-02-union-intersection)や[差集合](@def-02-02-difference)で[像](@def-03-02-image-and-preimage)の等号が崩れる幾何学的な原因——「[定義域](@def-03-01-map)内の異なる2元が同じ[像](@def-03-02-image-and-preimage)へ合流（衝突）する現象」——と、[逆像](@def-03-02-image-and-preimage)との対比を @fig-03-02-image-vs-preimage-ops および @tbl-03-02-ops-comparison にまとめる。

![像の共通部分・差集合で等号が破れる仕組み（元の合流による衝突）](../../assets/figures/fig-03-02-image-vs-preimage-ops.svg){#fig-03-02-image-vs-preimage-ops}

<!-- FIGURE_SPEC
id: fig-03-02-image-vs-preimage-ops
output: assets/figures/fig-03-02-image-vs-preimage-ops.svg
type: svg
size: 960x440
description: |
  左右2パネル構成で、写像 f により異なる2元が同じ値に合流するとき、像の共通部分と差集合の等号がなぜ破れるかを視覚化する。
  左パネル「(a) 共通部分: f(A_1 ∩ A_2) ⊊ f(A_1) ∩ f(A_2)」:
    左に定義域 X の中に互いに素な2つの集合 A_1 = {-1}（青円）と A_2 = {1}（橙円）を描く（A_1 ∩ A_2 = ∅ を強調）。
    右に終域 Y を描き、-1 ∈ A_1 と 1 ∈ A_2 の双方から Y 内の同じ点 y = 1 へ矢印が合流する様子を描く。
    その結果、f(A_1) ∩ f(A_2) = {1} には点 1 が残るが、f(A_1 ∩ A_2) = f(∅) = ∅ となることを対比表示する。
  右パネル「(b) 差集合: f(A_1) \ f(A_2) ⊊ f(A_1 \ A_2)」:
    左に定義域 X の中に A_1 = {-1, 1}（青枠）とその部分集合 A_2 = {1}（橙塗りつぶし）を描き、差集合 A_1 \ A_2 = {-1} を青塗りつぶしで強調する。
    -1 と 1 の双方から Y 内の同じ点 1 へ矢印が合流する様子を描く。
    右側に「f(A_1) = {1}, f(A_2) = {1} ⇒ f(A_1) \ f(A_2) = ∅」と「A_1 \ A_2 = {-1} ⇒ f(A_1 \ A_2) = {1}」を並べて比較し、「1 を除いても -1 が同じ像 1 を生む」と注記する。
  下部に1行の要約帯: 「異なる2元 x_1 ≠ x_2 が同じ値に移る写像では、部分集合の選び方により像の ∩・\ で等号が崩れることがある（逆像では各元 x の値 f(x) が一意ゆえ常に等号成立）」
labels:
  - "(a) 共通部分: f(A_1 ∩ A_2) ⊊ f(A_1) ∩ f(A_2)"
  - "(b) 差集合: f(A_1) \\ f(A_2) ⊊ f(A_1 \\ A_2)"
  - "A_1 = {-1}, A_2 = {1}"
  - "A_1 ∩ A_2 = ∅ ⇒ f(A_1 ∩ A_2) = ∅"
  - "f(A_1) ∩ f(A_2) = {1}"
  - "A_1 = {-1, 1}, A_2 = {1}"
  - "f(A_1) \\ f(A_2) = ∅"
  - "f(A_1 \\ A_2) = {1}"
style_notes: "白背景、クリーンな学術図表スタイル。A_1 は青系、A_2 は橙系、合流先 y = 1 を赤紫でハイライトし、なぜ集合の差・交と像が可換でないかを直感的に一目で理解できるようにする。"
-->

| 集合演算 | [逆像](@def-03-02-image-and-preimage) $f^{-1}(\cdot)$（[逆像と集合演算の整合性](@thm-03-02-preimage-operations)） | [像](@def-03-02-image-and-preimage) $f(\cdot)$（[像と集合演算の関係](@thm-03-02-image-operations)） |
|:---|:---|:---|
| [和集合](@def-02-04-general-union-intersection)（一般の族） | $f^{-1}\!\left(\bigcup_{\lambda} B_\lambda\right) = \bigcup_{\lambda} f^{-1}(B_\lambda)$（**等号**） | $f\!\left(\bigcup_{\lambda} A_\lambda\right) = \bigcup_{\lambda} f(A_\lambda)$（**等号**） |
| [共通部分](@def-02-04-general-union-intersection)（一般の族） | $f^{-1}\!\left(\bigcap_{\lambda} B_\lambda\right) = \bigcap_{\lambda} f^{-1}(B_\lambda)$（**等号**） | $f\!\left(\bigcap_{\lambda} A_\lambda\right) \subseteq \bigcap_{\lambda} f(A_\lambda)$（一方向のみ） |
| [差集合](@def-02-02-difference) | $f^{-1}(B_1 \setminus B_2) = f^{-1}(B_1) \setminus f^{-1}(B_2)$（**等号**） | $f(A_1) \setminus f(A_2) \subseteq f(A_1 \setminus A_2)$（一方向のみ） |
| [補集合](@def-02-02-universal-and-complement) | $f^{-1}(B^c) = \bigl(f^{-1}(B)\bigr)^c$（**等号**） | 一般にどちら向きの包含も不成立 |

: 写像 $f: X \to Y$ の逆像と像における集合演算との整合性の比較 {#tbl-03-02-ops-comparison}

::: {.callout-note}
## なぜ逆像はすべての演算を保ち、像は和集合しか保たないのか（論理構造と次節への予告）
@tbl-03-02-ops-comparison に見られる鮮やかな非対称性は、第1章で学んだ論理構造の違いから完全に説明できる。

* **[逆像](@def-03-02-image-and-preimage)には新たな量化子が現れない:** 各 $x \in X$ に対し $x \in f^{-1}(B) \Leftrightarrow f(x) \in B$ である。$f(x)$ は[写像](@def-03-01-map)の一価性により $x$ ごとにただ一つに定まるため、$f(x)$ を $B_1 \cup B_2$・$B_1 \cap B_2$・$B_1 \setminus B_2$・$B^c$ に代入するだけで、論理結合子 $\lor, \land, \neg$ や添字の量化子 $\exists \lambda, \forall \lambda$ が一切の障害なくそのまま通過する。これが、位相空間論で連続写像を「開集合の像」ではなく「開集合の**[逆像](@def-03-02-image-and-preimage)**」で定義したり、測度論で可測関数を[逆像](@def-03-02-image-and-preimage)で定義したりする根本的な理由である。
* **[像](@def-03-02-image-and-preimage)には[存在量化子](@def-01-03-quantifiers) $\exists x$ が介在する:** 一方、$y \in f(A) \Leftrightarrow \exists x \in X,\; (x \in A \land y = f(x))$ には[存在量化子](@def-01-03-quantifiers) $\exists x$ が入る。1.3 節の[量化子の分配関係](@thm-01-03-quantifier-distribution)で証明した通り、**[存在量化子](@def-01-03-quantifiers) $\exists$ は[選言](@def-01-01-disjunction) $\lor$（[和集合](@def-02-02-union-intersection)）とは自由に分配して[同値](@def-01-01-biconditional)になる**（[存在量化子と選言の分配](@eq-01-03-exists-or)）が、**[連言](@def-01-01-conjunction) $\land$（[共通部分](@def-02-02-union-intersection)）とは一方向の[含意](@def-01-01-implication)にしかならず**、[否定](@def-01-01-negation) $\neg$（[差集合](@def-02-02-difference)・[補集合](@def-02-02-universal-and-complement)）とも交換すると[全称量化子](@def-01-03-quantifiers) $\forall$ に変わってしまう（[量化子の否定](@thm-01-03-quantifier-negation)）。たとえば $y \in f(A_1) \cap f(A_2)$ は「$f(x_1) = y$ なる $x_1 \in A_1$」と「$f(x_2) = y$ なる $x_2 \in A_2$」が**別々に**存在することしか言わず、$x_1 = x_2$（共通の元）である保証がないのである。
* **次節（3.3 節）への予告:** もし[写像](@def-03-01-map) $f$ が「異なる元は必ず異なる値に送る（$f(x_1) = f(x_2) \Rightarrow x_1 = x_2$）」という性質——次節で定義する**単射性**——をもてば、上の $x_1$ と $x_2$ は一致せざるを得ず、**空でない添字集合に関する[共通部分](@def-02-04-general-union-intersection)**（特に2集合の[共通部分](@def-02-02-union-intersection)）および[差集合](@def-02-02-difference)の[像](@def-03-02-image-and-preimage)でも等号が成り立つようになる（なお、[全体集合](@def-02-02-universal-and-complement)を固定した $\Lambda = \emptyset$ の[共通部分](@def-02-04-general-union-intersection)では $f(X) = \operatorname{Im}(f)$ と $Y$ の比較になるため、単射性だけでは等号は保証されない。単射性に関する特徴づけの萌芽は本節の演習問題 3・4 で確かめる）。同様に、「[終域](@def-03-01-map)のすべての元が[値域](@def-03-01-map)に入る（$\operatorname{Im}(f) = Y$）」という性質——**全射性**——は、次に調べる往復関係において**任意の[部分集合](@def-02-01-subset) $B \subseteq Y$ に対して** $f(f^{-1}(B)) = B$ が成り立つことと[同値](@def-01-01-biconditional)になる（固定された個別の $B \subseteq Y$ については、直後の項で示す通り $B \subseteq \operatorname{Im}(f)$ であれば等号が成り立つ）。
:::

---

### 像と逆像の往復関係

[定義域](@def-03-01-map)の[部分集合](@def-02-01-subset) $A \subseteq X$ を[像](@def-03-02-image-and-preimage)で送ってから[逆像](@def-03-02-image-and-preimage)で引き戻した $f^{-1}(f(A))$ や、逆に[終域](@def-03-01-map)の[部分集合](@def-02-01-subset) $B \subseteq Y$ を[逆像](@def-03-02-image-and-preimage)で引き戻してから[像](@def-03-02-image-and-preimage)で送った $f(f^{-1}(B))$ は、元の[集合](@def-02-01-set-and-membership) $A, B$ とどのような関係にあるだろうか。次の[命題](@def-01-01-proposition)は、往復における[包含関係](@def-02-01-subset)と、[像](@def-03-02-image-and-preimage)・[逆像](@def-03-02-image-and-preimage)を結びつける最も基本的な[同値](@def-01-01-biconditional)関係を与える。

::: {#prp-03-02-round-trip}
## 像と逆像の往復関係と随伴的特徴づけ
任意の[写像](@def-03-01-map) $f: X \to Y$ と任意の[部分集合](@def-02-01-subset) $A \subseteq X$、$B \subseteq Y$ に対し、以下が成り立つ。

1. $A \subseteq f^{-1}\bigl(f(A)\bigr)$
2. $f\bigl(f^{-1}(B)\bigr) = B \cap \operatorname{Im}(f) \subseteq B$
3. 次の[同値](@def-01-01-biconditional)が成り立つ。
   $$f(A) \subseteq B \;\Leftrightarrow\; A \subseteq f^{-1}(B)$$ {#eq-03-02-galois-adjunction}
:::

::: {.proof}
**(1)** 任意の $x \in A$ をとる。$A \subseteq X$ より $x \in X$ である。また $y = f(x)$ とおくと、$x \in A$ かつ $y = f(x)$ であるから @eq-03-02-image-membership より $f(x) \in f(A)$ である。よって $x \in X$ かつ $f(x) \in f(A)$ となり、@eq-03-02-preimage-membership より $x \in f^{-1}(f(A))$ を得る。したがって $A \subseteq f^{-1}(f(A))$ である。

**(2)** まず等式 $f(f^{-1}(B)) = B \cap \operatorname{Im}(f)$ を[双方向包含](@prp-02-01-inclusion-properties)によって示す。

* **（$\subseteq$）:** 任意の $y \in f(f^{-1}(B))$ をとる。@eq-03-02-image-membership より、ある $x \in f^{-1}(B)$ が存在して $y = f(x)$ を満たす。[逆像の定義](@def-03-02-image-and-preimage)と @eq-03-02-preimage-membership より $x \in X$ かつ $f(x) \in B$ である。したがって $y = f(x) \in B$ であり、かつ $x \in X$ が存在して $y = f(x)$ を満たすから[値域の定義](@eq-03-01-image)より $y \in \operatorname{Im}(f)$ である。よって[共通部分の定義](@def-02-02-union-intersection)より $y \in B \cap \operatorname{Im}(f)$ を得る。
* **（$\supseteq$）:** 任意の $y \in B \cap \operatorname{Im}(f)$ をとる。[共通部分の定義](@def-02-02-union-intersection)より $y \in B$ かつ $y \in \operatorname{Im}(f)$ である。$y \in \operatorname{Im}(f)$ と[値域の定義](@eq-03-01-image)より、ある $x \in X$ が存在して $y = f(x)$ を満たす。このとき $f(x) = y \in B$ かつ $x \in X$ であるから、@eq-03-02-preimage-membership より $x \in f^{-1}(B)$ である。よって @eq-03-02-image-membership より $y = f(x) \in f(f^{-1}(B))$ を得る。

以上より $f(f^{-1}(B)) = B \cap \operatorname{Im}(f)$ である。さらに[共通部分の包含関係](@prp-02-02-inclusion-and-operations)より $B \cap \operatorname{Im}(f) \subseteq B$ であるから、$f(f^{-1}(B)) \subseteq B$ を得る。

**(3)** [同値と双方向の含意の一致](@prp-01-01-biconditional-decomposition)に従い両方向を示す。

* **（$\Rightarrow$）:** $f(A) \subseteq B$ と仮定する。[逆像の単調性](@prp-03-02-basic-properties)より $f^{-1}(f(A)) \subseteq f^{-1}(B)$ である。これと (1) の $A \subseteq f^{-1}(f(A))$ に[包含関係の推移律](@prp-02-01-inclusion-properties)を適用して、$A \subseteq f^{-1}(B)$ を得る。
* **（$\Leftarrow$）:** $A \subseteq f^{-1}(B)$ と仮定する。[像の単調性](@prp-03-02-basic-properties)より $f(A) \subseteq f(f^{-1}(B))$ である。これと (2) の $f(f^{-1}(B)) \subseteq B$ に[包含関係の推移律](@prp-02-01-inclusion-properties)を適用して、$f(A) \subseteq B$ を得る。
:::

[像と逆像の往復関係](@prp-03-02-round-trip)と[単調性](@prp-03-02-basic-properties)を組み合わせると、[像](@def-03-02-image-and-preimage)と[逆像](@def-03-02-image-and-preimage)を交互に3回適用したとき3回目の結果が1回目の結果と一致すること、および[像](@def-03-02-image-and-preimage)の[共通部分](@def-02-02-union-intersection)に関して「一方の[集合](@def-02-01-set-and-membership)が[逆像](@def-03-02-image-and-preimage)の形をしている場合には例外的に等号が成り立つ」という極めて実用的な公式（**射影公式**）が直ちに系として従う。

::: {#cor-03-02-iterated-and-projection}
## 像と逆像の交互適用および射影公式
任意の[写像](@def-03-01-map) $f: X \to Y$ と任意の[部分集合](@def-02-01-subset) $A \subseteq X$、$B \subseteq Y$ に対し、以下が成り立つ。

1. $f\Bigl(f^{-1}\bigl(f(A)\bigr)\Bigr) = f(A)$
2. $f^{-1}\Bigl(f\bigl(f^{-1}(B)\bigr)\Bigr) = f^{-1}(B)$
3. **集合の射影公式:** $f\bigl(A \cap f^{-1}(B)\bigr) = f(A) \cap B$
:::

::: {.proof}
**(1)** まず[像と逆像の往復関係](@prp-03-02-round-trip)の (1) より $A \subseteq f^{-1}(f(A))$ であるから、[像の単調性](@prp-03-02-basic-properties)により $f(A) \subseteq f(f^{-1}(f(A)))$ を得る。一方、[像と逆像の往復関係](@prp-03-02-round-trip)の (2) を[部分集合](@def-02-01-subset) $f(A) \subseteq Y$ に適用すると $f(f^{-1}(f(A))) \subseteq f(A)$ を得る。したがって[包含関係の反対称律](@prp-02-01-inclusion-properties)により $f(f^{-1}(f(A))) = f(A)$ である。

**(2)** まず[像と逆像の往復関係](@prp-03-02-round-trip)の (1) を[部分集合](@def-02-01-subset) $f^{-1}(B) \subseteq X$ に適用すると $f^{-1}(B) \subseteq f^{-1}(f(f^{-1}(B)))$ を得る。一方、[像と逆像の往復関係](@prp-03-02-round-trip)の (2) より $f(f^{-1}(B)) \subseteq B$ であるから、[逆像の単調性](@prp-03-02-basic-properties)により $f^{-1}(f(f^{-1}(B))) \subseteq f^{-1}(B)$ を得る。したがって[包含関係の反対称律](@prp-02-01-inclusion-properties)により $f^{-1}(f(f^{-1}(B))) = f^{-1}(B)$ である。

**(3)** [双方向包含](@prp-02-01-inclusion-properties)によって示す。

* **（$\subseteq$）:** [共通部分の像の包含](@thm-03-02-image-operations)（2集合版）より $f(A \cap f^{-1}(B)) \subseteq f(A) \cap f(f^{-1}(B))$ である。さらに[像と逆像の往復関係](@prp-03-02-round-trip)より $f(f^{-1}(B)) \subseteq B$ であるから、[共通部分の単調性](@prp-02-02-inclusion-and-operations)および[包含関係の推移律](@prp-02-01-inclusion-properties)により、
  $$f\bigl(A \cap f^{-1}(B)\bigr) \subseteq f(A) \cap f\bigl(f^{-1}(B)\bigr) \subseteq f(A) \cap B$$
  を得る。
* **（$\supseteq$）:** 任意の $y \in f(A) \cap B$ をとる。[共通部分の定義](@def-02-02-union-intersection)より $y \in f(A)$ かつ $y \in B$ である。$y \in f(A)$ と @eq-03-02-image-membership より、ある $x \in A$ が存在して $y = f(x)$ を満たす。ここで $A \subseteq X$ より $x \in X$ であり、かつ $f(x) = y \in B$ であるから、@eq-03-02-preimage-membership より $x \in f^{-1}(B)$ である。したがって $x \in A \cap f^{-1}(B)$ かつ $y = f(x)$ となり、@eq-03-02-image-membership より $y \in f(A \cap f^{-1}(B))$ を得る。

以上より $f(A \cap f^{-1}(B)) = f(A) \cap B$ が成り立つ。
:::

[像と逆像の往復関係](@prp-03-02-round-trip)の (1)・(2) で等号が一般には成り立たないこと、および[像と逆像の交互適用](@cor-03-02-iterated-and-projection)の通り[像](@def-03-02-image-and-preimage)と[逆像](@def-03-02-image-and-preimage)を交互に3回適用すると3回目の結果が1回目の結果と一致することを具体例で確認しておこう。

::: {#exm-03-02-round-trip-counterexamples}
## 往復関係で等号が成り立たない反例と交互3回適用の一致
[写像](@def-03-01-map) $f: \mathbb{R} \to \mathbb{R},\; x \mapsto x^2$（$\operatorname{Im}(f) = [0, \infty)$）を考える。

1. **$A \subsetneq f^{-1}(f(A))$ の例:** $A = [0, 2] \subseteq \mathbb{R}$ とおくと、$f(A) = [0, 4]$ であり、その[逆像](@def-03-02-image-and-preimage)は
   $$f^{-1}\bigl(f(A)\bigr) = f^{-1}([0, 4]) = [-2, 2] \;\supsetneq\; [0, 2] = A$$
   となる（負の区間 $[-2, 0)$ の元も $2$ 乗すると $[0, 4]$ に移るため、[逆像](@def-03-02-image-and-preimage)で引き戻したときに加わる）。さらに[像](@def-03-02-image-and-preimage)をとると $f(f^{-1}(f(A))) = f([-2, 2]) = [0, 4] = f(A)$ となり、[像と逆像の交互適用](@cor-03-02-iterated-and-projection)の通り3回目の結果が1回目の結果 $f(A)$ と一致する（元の[集合](@def-02-01-set-and-membership) $A$ ではなく1回目の結果 $f(A)$ に一致する点に注意せよ）。
2. **$f(f^{-1}(B)) \subsetneq B$ の例:** $B = [-1, 4] \subseteq \mathbb{R}$ とおくと、$f^{-1}(B) = \{x \in \mathbb{R} \mid -1 \le x^2 \le 4\} = [-2, 2]$ であり、その[像](@def-03-02-image-and-preimage)は
   $$f\bigl(f^{-1}(B)\bigr) = f([-2, 2]) = [0, 4] = B \cap [0, \infty) \;\subsetneq\; [-1, 4] = B$$
   となる（$B$ のうち[値域](@def-03-01-map)に入らない $[-1, 0)$ が削られる）。さらに[逆像](@def-03-02-image-and-preimage)をとると $f^{-1}(f(f^{-1}(B))) = f^{-1}([0, 4]) = [-2, 2] = f^{-1}(B)$ となり、[像と逆像の交互適用](@cor-03-02-iterated-and-projection)の通り3回目の結果が1回目の結果 $f^{-1}(B)$ と一致する。
:::

::: {.callout-note}
## 補足：@eq-03-02-galois-adjunction と包含関係による特徴づけ
[像と逆像の随伴的特徴づけ](@prp-03-02-round-trip)（@eq-03-02-galois-adjunction）の[同値](@def-01-01-biconditional)関係
$$f(A) \subseteq B \;\Leftrightarrow\; A \subseteq f^{-1}(B)$$
は、[べき集合](@def-02-03-power-set) $\mathcal{P}(X)$ と $\mathcal{P}(Y)$ の間の[包含関係](@def-02-01-subset) $\subseteq$ に関して、[像](@def-03-02-image-and-preimage) $f(\cdot)$ と[逆像](@def-03-02-image-and-preimage) $f^{-1}(\cdot)$ が互いに「随伴（ガロア接続）」と呼ばれる双対的な関係にあることを示している。この1本の同値式だけでも、[像](@def-03-02-image-and-preimage)と[逆像](@def-03-02-image-and-preimage)の多くの性質を簡潔に導くことができる。たとえば、$A \subseteq f^{-1}(f(A))$ は $B = f(A)$ として $f(A) \subseteq f(A)$ から直ちに従い、$f(f^{-1}(B)) \subseteq B$ は $A = f^{-1}(B)$ として $f^{-1}(B) \subseteq f^{-1}(B)$ から直ちに従う。さらに[一般の和集合](@def-02-04-general-union-intersection)の等式 $f(\bigcup_\lambda A_\lambda) = \bigcup_\lambda f(A_\lambda)$ さえ、任意の $B \subseteq Y$ に対して
$$f\!\left(\bigcup_{\lambda \in \Lambda} A_\lambda\right) \subseteq B \;\Leftrightarrow\; \bigcup_{\lambda \in \Lambda} A_\lambda \subseteq f^{-1}(B) \;\Leftrightarrow\; \forall \lambda \in \Lambda,\; A_\lambda \subseteq f^{-1}(B) \;\Leftrightarrow\; \forall \lambda \in \Lambda,\; f(A_\lambda) \subseteq B \;\Leftrightarrow\; \bigcup_{\lambda \in \Lambda} f(A_\lambda) \subseteq B$$
（[一般の和集合の最小性](@prp-02-04-basic-properties)を2回使用）と変形するだけで、両辺を互いに $B$ に代入することで一挙に証明できる。
:::

---

### 演習問題

1. 次の各[写像](@def-03-01-map)について、指定された[像](@def-03-02-image-and-preimage)・[逆像](@def-03-02-image-and-preimage)・[ファイバー](@def-03-02-image-and-preimage)および往復集合を求めよ。
   1. $X = \{1, 2, 3, 4\}$、$Y = \{a, b, c, d\}$（$a, b, c, d$ は相異なる対象）に対し、[写像](@def-03-01-map) $f: X \to Y$ を $f(1) = a,\; f(2) = b,\; f(3) = a,\; f(4) = d$ で定める。$A = \{1, 2\}$、$B = \{b, c\}$ に対し、$f(A)$、$f^{-1}(B)$、$f^{-1}(f(A))$、$f(f^{-1}(B))$、および各 $y \in Y$ の[ファイバー](@def-03-02-image-and-preimage) $f^{-1}(\{y\})$ を求めよ。
   2. [写像](@def-03-01-map) $g: \mathbb{R} \to \mathbb{R},\; x \mapsto x^2 - 2x$ に対し、$g([0, 3])$、$g^{-1}([0, 3])$、$g^{-1}(\{-1\})$、$g^{-1}(\{-2\})$、および $g^{-1}(g([0, 1]))$ を求めよ。

2. （[ファイバー](@def-03-02-image-and-preimage)による[定義域](@def-03-01-map)の分解）任意の[写像](@def-03-01-map) $f: X \to Y$ に対し、[終域](@def-03-01-map) $Y$ を添字集合とする[ファイバー](@def-03-02-image-and-preimage)の[添字付き集合族](@def-02-04-set-family) $\bigl(f^{-1}(\{y\})\bigr)_{y \in Y}$ を考える。次を証明せよ。
   1. $\bigl(f^{-1}(\{y\})\bigr)_{y \in Y}$ は**[対ごとに互いに素](@def-02-04-pairwise-disjoint)**である。すなわち、任意の $y_1, y_2 \in Y$ に対し $y_1 \neq y_2 \Rightarrow f^{-1}(\{y_1\}) \cap f^{-1}(\{y_2\}) = \emptyset$。
   2. $\displaystyle \bigcup_{y \in Y} f^{-1}(\{y\}) = X$ が成り立つ。

3. （[像](@def-03-02-image-and-preimage)の等号成立条件の先取り考察）任意の[写像](@def-03-01-map) $f: X \to Y$ に対し、次の2組の[同値](@def-01-01-biconditional)性を証明せよ。
   1. 以下の3条件は互いに[同値](@def-01-01-biconditional)である。
      * **(i)** $\forall x_1, x_2 \in X,\; \bigl(f(x_1) = f(x_2) \Rightarrow x_1 = x_2\bigr)$
      * **(ii)** 任意の[部分集合](@def-02-01-subset) $A \subseteq X$ に対し、$f^{-1}(f(A)) = A$
      * **(iii)** 任意の[部分集合](@def-02-01-subset) $A_1, A_2 \subseteq X$ に対し、$f(A_1 \cap A_2) = f(A_1) \cap f(A_2)$
   2. 以下の2条件は互いに[同値](@def-01-01-biconditional)である。
      * **(i)** $\operatorname{Im}(f) = Y$
      * **(ii)** 任意の[部分集合](@def-02-01-subset) $B \subseteq Y$ に対し、$f(f^{-1}(B)) = B$

4. （[補集合](@def-02-02-universal-and-complement)と[像](@def-03-02-image-and-preimage)の包含条件）任意の[写像](@def-03-01-map) $f: X \to Y$ に対し、[全体集合](@def-02-02-universal-and-complement)をそれぞれ $X, Y$ として[補集合](@def-02-02-universal-and-complement)をとるとき、以下の2つの[同値](@def-01-01-biconditional)性を証明せよ。
   1. $\bigl(\forall A \subseteq X,\; f(A^c) \subseteq f(A)^c\bigr) \;\Leftrightarrow\; \bigl(\forall x_1, x_2 \in X,\; (f(x_1) = f(x_2) \Rightarrow x_1 = x_2)\bigr)$
   2. $\bigl(\forall A \subseteq X,\; f(A)^c \subseteq f(A^c)\bigr) \;\Leftrightarrow\; \operatorname{Im}(f) = Y$

5. （対称差の[逆像](@def-03-02-image-and-preimage)と[像](@def-03-02-image-and-preimage)）2つの[集合](@def-02-01-set-and-membership) $P, Q$ の対称差を $P \triangle Q = (P \setminus Q) \cup (Q \setminus P)$ と定める（2.2 節演習問題 6）。任意の[写像](@def-03-01-map) $f: X \to Y$ に対し、以下を証明または反証せよ。
   1. 任意の[部分集合](@def-02-01-subset) $B_1, B_2 \subseteq Y$ に対し、$f^{-1}(B_1 \triangle B_2) = f^{-1}(B_1) \triangle f^{-1}(B_2)$ が成り立つことを証明せよ。
   2. 任意の[部分集合](@def-02-01-subset) $A_1, A_2 \subseteq X$ に対し、$f(A_1) \triangle f(A_2) \subseteq f(A_1 \triangle A_2)$ が成り立つことを証明し、逆向きの包含（等号）が一般には成り立たないことを具体的な反例で示せ。

6. （[包含写像](@def-03-01-basic-maps)・[制限](@def-03-01-restriction-and-extension)[写像](@def-03-01-map)・[射影](@def-03-01-basic-maps)における[像](@def-03-02-image-and-preimage)と[逆像](@def-03-02-image-and-preimage)）3.1 節で導入した[代表的な写像](@def-03-01-basic-maps)および[写像の制限](@def-03-01-restriction-and-extension)について、以下を証明せよ。
   1. [集合](@def-02-01-set-and-membership) $X$ の[部分集合](@def-02-01-subset) $A \subseteq X$ からの[包含写像](@def-03-01-basic-maps) $\iota: A \to X$ と任意の[部分集合](@def-02-01-subset) $C \subseteq X$ に対し、$\iota^{-1}(C) = A \cap C$。
   2. [写像](@def-03-01-map) $f: X \to Y$ と[部分集合](@def-02-01-subset) $A \subseteq X$ への[制限](@def-03-01-restriction-and-extension) $f|_A: A \to Y$ に対し、任意の $C \subseteq A$ について $(f|_A)(C) = f(C)$、および任意の $B \subseteq Y$ について $(f|_A)^{-1}(B) = A \cap f^{-1}(B)$。
   3. [直積集合](@def-02-03-cartesian-product)からの[第1射影](@def-03-01-basic-maps) $\pi_1: X \times Y \to X$ と任意の[部分集合](@def-02-01-subset) $C \subseteq X$ に対し、$\pi_1^{-1}(C) = C \times Y$。また、$Y \neq \emptyset$ のとき任意の[部分集合](@def-02-01-subset) $C \subseteq X$ に対し $\pi_1(C \times Y) = C$ であるが、$Y = \emptyset$ かつ $C \neq \emptyset$ のときは等号が成り立たないことを確かめよ。

::: {.callout-tip collapse="true"}
## ヒント・解答方針

**問1**

* (1)
  * $f(A) = f(\{1, 2\}) = \{a, b\}$
  * $f^{-1}(B) = f^{-1}(\{b, c\}) = \{2\}$
  * $f^{-1}(f(A)) = f^{-1}(\{a, b\}) = \{1, 2, 3\}$（$3 \notin A$ が加わっている）
  * $f(f^{-1}(B)) = f(\{2\}) = \{b\}$（$c \notin \operatorname{Im}(f)$ が削られている）
  * [ファイバー](@def-03-02-image-and-preimage)：$f^{-1}(\{a\}) = \{1, 3\}$、$f^{-1}(\{b\}) = \{2\}$、$f^{-1}(\{c\}) = \emptyset$、$f^{-1}(\{d\}) = \{4\}$
* (2) $g(x) = x^2 - 2x = (x - 1)^2 - 1$ と平方完成して考える。
  * $g([0, 3]) = [-1, 3]$（$x = 1$ で最小値 $-1$、$x = 3$ で最大値 $3$）。
  * $g^{-1}([0, 3])$：$0 \le (x - 1)^2 - 1 \le 3 \Leftrightarrow 1 \le (x - 1)^2 \le 4 \Leftrightarrow (-2 \le x - 1 \le -1 \lor 1 \le x - 1 \le 2) \Leftrightarrow (-1 \le x \le 0 \lor 2 \le x \le 3)$ より $[-1, 0] \cup [2, 3]$。
  * $g^{-1}(\{-1\}) = \{1\}$（$(x - 1)^2 = 0$ の解）、$g^{-1}(\{-2\}) = \emptyset$（$(x - 1)^2 = -1$ の実数解なし）。
  * $g([0, 1]) = [-1, 0]$ であるから、$g^{-1}(g([0, 1])) = g^{-1}([-1, 0]) = \{x \in \mathbb{R} \mid (x - 1)^2 \le 1\} = [0, 2]$。

**問2**

* (1) 任意の $y_1, y_2 \in Y$ に対し $y_1 \neq y_2$ と仮定する。このとき $\{y_1\} \cap \{y_2\} = \emptyset$ であるから、[逆像の共通部分の等式](@thm-03-02-preimage-operations)と[逆像の境界値](@prp-03-02-basic-properties)により
  $$f^{-1}(\{y_1\}) \cap f^{-1}(\{y_2\}) = f^{-1}(\{y_1\} \cap \{y_2\}) = f^{-1}(\emptyset) = \emptyset$$
  を得る（直接[背理法](@thm-01-04-inference-laws)で $x \in f^{-1}(\{y_1\}) \cap f^{-1}(\{y_2\})$ から $y_1 = f(x) = y_2$ を導いてもよい）。
* (2) 各 $y \in Y$ で $f^{-1}(\{y\}) \subseteq X$ ゆえ[一般の和集合の最小性](@prp-02-04-basic-properties)より $\bigcup_{y \in Y} f^{-1}(\{y\}) \subseteq X$。逆に任意の $x \in X$ をとると、$y_0 = f(x) \in Y$ に対し $x \in f^{-1}(\{y_0\})$ であるから $x \in \bigcup_{y \in Y} f^{-1}(\{y\})$。よって[包含関係の反対称律](@prp-02-01-inclusion-properties)より等号成立（あるいは $\bigcup_{y \in Y} \{y\} = Y$ と[逆像の和集合の等式](@thm-03-02-preimage-operations)・[逆像の境界値](@prp-03-02-basic-properties)を用いて $\bigcup_{y \in Y} f^{-1}(\{y\}) = f^{-1}(\bigcup_{y \in Y} \{y\}) = f^{-1}(Y) = X$ としても一挙に示せる）。

**問3**

* (1) **(i) $\Rightarrow$ (ii) $\Rightarrow$ (iii) $\Rightarrow$ (i)** の循環で示すのが簡潔である。
  * **(i) $\Rightarrow$ (ii):** 任意の $A \subseteq X$ に対し、[像と逆像の往復関係](@prp-03-02-round-trip)より $A \subseteq f^{-1}(f(A))$ はつねに成り立つ。逆に任意の $x \in f^{-1}(f(A))$ をとると $x \in X$ かつ $f(x) \in f(A)$ ゆえ、ある $a \in A$ が存在して $f(x) = f(a)$ である。(i) より $x = a \in A$ を得るため $f^{-1}(f(A)) \subseteq A$。よって $f^{-1}(f(A)) = A$。
  * **(ii) $\Rightarrow$ (iii):** 任意の $A_1, A_2 \subseteq X$ に対し、[共通部分の像の包含](@thm-03-02-image-operations)より $f(A_1 \cap A_2) \subseteq f(A_1) \cap f(A_2)$ はつねに成り立つ。逆に任意の $y \in f(A_1) \cap f(A_2)$ をとると、ある $x_1 \in A_1$ で $f(x_1) = y$ かつ $y \in f(A_2)$ である。すると $f(x_1) = y \in f(A_2)$ ゆえ $x_1 \in f^{-1}(f(A_2))$ であるが、(ii) より $f^{-1}(f(A_2)) = A_2$ であるから $x_1 \in A_2$ を得る。よって $x_1 \in A_1 \cap A_2$ かつ $y = f(x_1) \in f(A_1 \cap A_2)$ となり、逆包含も成り立つ。
  * **(iii) $\Rightarrow$ (i):** 任意の $x_1, x_2 \in X$ に対し $f(x_1) = f(x_2)$ と仮定する。$A_1 = \{x_1\}, A_2 = \{x_2\}$ に (iii) と[単元集合の像](@prp-03-02-basic-properties)を適用すると、$f(\{x_1\} \cap \{x_2\}) = f(\{x_1\}) \cap f(\{x_2\}) = \{f(x_1)\} \cap \{f(x_2)\} = \{f(x_1)\} \neq \emptyset$ を得る。よって[像の空集合判定](@prp-03-02-basic-properties)より $\{x_1\} \cap \{x_2\} \neq \emptyset$ であり、共通の元が存在することから $x_1 = x_2$ を得る。
* (2)
  * **(i) $\Rightarrow$ (ii):** $\operatorname{Im}(f) = Y$ と仮定すると、任意の $B \subseteq Y$ に対し[像と逆像の往復関係](@prp-03-02-round-trip)と[集合演算の同一律](@thm-02-02-basic-laws)（$B \cap Y = B$）より $f(f^{-1}(B)) = B \cap \operatorname{Im}(f) = B \cap Y = B$。
  * **(ii) $\Rightarrow$ (i):** (ii) を $B = Y$ に適用し、[像と逆像の境界値](@prp-03-02-basic-properties)（$f^{-1}(Y) = X$、$f(X) = \operatorname{Im}(f)$）を用いると、$\operatorname{Im}(f) = f(X) = f(f^{-1}(Y)) = Y$ を得る。

**問4**

* (1)
  * **（$\Rightarrow$）:** 任意の $x_1, x_2 \in X$ に対し $f(x_1) = f(x_2)$ と仮定し、[背理法](@thm-01-04-inference-laws)で $x_1 = x_2$ を示す。もし $x_1 \neq x_2$ ならば、$A = \{x_1\}$ とおいたとき $x_2 \in A^c$ であるから $f(x_2) \in f(A^c)$。一方仮定より $f(A^c) \subseteq f(A)^c = \{f(x_1)\}^c = Y \setminus \{f(x_1)\}$ であるから $f(x_2) \neq f(x_1)$ となり[矛盾](@def-01-02-tautology-contradiction)する。よって $x_1 = x_2$。
  * **（$\Leftarrow$）:** $\forall x_1, x_2 \in X,\; (f(x_1) = f(x_2) \Rightarrow x_1 = x_2)$ を仮定し、任意の $A \subseteq X$ と任意の $y \in f(A^c)$ をとる。するとある $x \in A^c$（すなわち $x \in X \land x \notin A$）が存在して $y = f(x) \in Y$。もし $y \in f(A)$ と仮定すると、ある $a \in A$ が存在して $f(a) = y = f(x)$ となり、仮定より $a = x$、したがって $x \in A$ となって $x \notin A$ に[矛盾](@def-01-02-tautology-contradiction)する。よって $y \notin f(A)$、すなわち $y \in f(A)^c$ である。
* (2)
  * **（$\Rightarrow$）:** 仮定を $A = \emptyset$ に適用すると、[像の境界値](@prp-03-02-basic-properties)と[補元律](@thm-02-02-basic-laws)（[全体集合](@def-02-02-universal-and-complement) $X$ における $\emptyset^c = X$、[全体集合](@def-02-02-universal-and-complement) $Y$ における $\emptyset^c = Y$）より $Y = \emptyset^c = f(\emptyset)^c \subseteq f(\emptyset^c) = f(X) = \operatorname{Im}(f)$。一方 $\operatorname{Im}(f) \subseteq Y$ はつねに成り立つから $\operatorname{Im}(f) = Y$。
  * **（$\Leftarrow$）:** $\operatorname{Im}(f) = Y$ と仮定し、任意の $A \subseteq X$ をとる。[差集合の像の包含](@thm-03-02-image-operations)を $A_1 = X, A_2 = A$ に適用すると、$f(A)^c = Y \setminus f(A) = \operatorname{Im}(f) \setminus f(A) = f(X) \setminus f(A) \subseteq f(X \setminus A) = f(A^c)$ を得る。

**問5**

* (1) 対称差の定義と[逆像の和集合・差集合の等式](@thm-03-02-preimage-operations)を適用すれば一挙に
  $$\begin{aligned}
  f^{-1}(B_1 \triangle B_2)
  &= f^{-1}\bigl((B_1 \setminus B_2) \cup (B_2 \setminus B_1)\bigr) \\
  &= f^{-1}(B_1 \setminus B_2) \cup f^{-1}(B_2 \setminus B_1) \\
  &= \bigl(f^{-1}(B_1) \setminus f^{-1}(B_2)\bigr) \cup \bigl(f^{-1}(B_2) \setminus f^{-1}(B_1)\bigr) \\
  &= f^{-1}(B_1) \triangle f^{-1}(B_2)
  \end{aligned}$$
  を得る。
* (2) [差集合の像の包含](@thm-03-02-image-operations)より $f(A_1) \setminus f(A_2) \subseteq f(A_1 \setminus A_2)$ かつ $f(A_2) \setminus f(A_1) \subseteq f(A_2 \setminus A_1)$ である。[和集合の単調性](@prp-02-02-inclusion-and-operations)と[包含関係の推移律](@prp-02-01-inclusion-properties)、および[和集合の像の等式](@thm-03-02-image-operations)より
  $$\begin{aligned}
  f(A_1) \triangle f(A_2)
  &= \bigl(f(A_1) \setminus f(A_2)\bigr) \cup \bigl(f(A_2) \setminus f(A_1)\bigr) \\
  &\subseteq f(A_1 \setminus A_2) \cup f(A_2 \setminus A_1) \\
  &= f\bigl((A_1 \setminus A_2) \cup (A_2 \setminus A_1)\bigr) = f(A_1 \triangle A_2)
  \end{aligned}$$
  を得る。
  **反例:** $f: \mathbb{R} \to \mathbb{R},\; x \mapsto x^2$、$A_1 = \{-1\}$、$A_2 = \{1\}$ とおくと、$f(A_1) = f(A_2) = \{1\}$ より $f(A_1) \triangle f(A_2) = \emptyset$ であるが、$A_1 \triangle A_2 = \{-1, 1\}$ より $f(A_1 \triangle A_2) = \{1\}$ となり $f(A_1) \triangle f(A_2) \subsetneq f(A_1 \triangle A_2)$ である。

**問6**

* (1) まず定義より $\iota^{-1}(C) \subseteq A$ かつ $A \cap C \subseteq A$ であるから、$x \notin A$ のときは両辺のいずれにも属さない。そこで任意の $x \in A$ をとると、@eq-03-02-preimage-membership および[包含写像の定義](@def-03-01-basic-maps)（$\operatorname{dom}(\iota) = A$ かつ $\iota(x) = x$）より
  $$x \in \iota^{-1}(C) \;\Leftrightarrow\; \iota(x) \in C \;\Leftrightarrow\; x \in C \;\Leftrightarrow\; x \in A \cap C$$
  が成り立つ。よって[外延性の原理](@def-02-01-set-equality)より $\iota^{-1}(C) = A \cap C$ である。
* (2)
  * 任意の $C \subseteq A$ に対し、[制限の基本性質](@prp-03-01-restriction-properties)よりすべての $x \in C \subseteq A$ で $(f|_A)(x) = f(x)$ である。したがって任意の対象 $y$ に対し $y \in (f|_A)(C) \Leftrightarrow \exists x \in C,\; y = (f|_A)(x) \Leftrightarrow \exists x \in C,\; y = f(x) \Leftrightarrow y \in f(C)$ となり $(f|_A)(C) = f(C)$。
  * 任意の $B \subseteq Y$ に対し、定義より $(f|_A)^{-1}(B) \subseteq A$ かつ $A \cap f^{-1}(B) \subseteq A$ であるから、$x \notin A$ のときは両辺のいずれにも属さない。そこで任意の $x \in A$ をとると、$A \subseteq X$ より $x \in X$ でもあり、[制限の基本性質](@prp-03-01-restriction-properties)より $(f|_A)(x) = f(x)$ であるから、@eq-03-02-preimage-membership を $f|_A$ と $f$ に適用して
    $$x \in (f|_A)^{-1}(B) \;\Leftrightarrow\; (f|_A)(x) \in B \;\Leftrightarrow\; f(x) \in B \;\Leftrightarrow\; x \in f^{-1}(B) \;\Leftrightarrow\; x \in A \cap f^{-1}(B)$$
    を得る。よって[外延性の原理](@def-02-01-set-equality)より $(f|_A)^{-1}(B) = A \cap f^{-1}(B)$ である。
* (3) まず定義より $\pi_1^{-1}(C) \subseteq X \times Y$ であり、$C \subseteq X$ と[直積集合の包含の単調性](@prp-02-03-cartesian-product-empty-and-subset)より $C \times Y \subseteq X \times Y$ であるから、$p \notin X \times Y$ のときは両辺のいずれにも属さない。そこで任意の $p \in X \times Y$ をとると、[直積集合の定義](@eq-02-03-cartesian-product)よりある $x \in X,\; y \in Y$ を用いて $p = (x, y)$ と表せ、[第1射影の定義](@def-03-01-basic-maps)より $\pi_1(p) = x$ である。よって @eq-03-02-preimage-membership、[直積集合の帰属条件](@eq-02-03-pair-membership)、および $y \in Y$ であることから、
  $$p \in \pi_1^{-1}(C) \;\Leftrightarrow\; \pi_1(p) \in C \;\Leftrightarrow\; x \in C \;\Leftrightarrow\; (x, y) \in C \times Y \;\Leftrightarrow\; p \in C \times Y$$
  を得る。したがって[外延性の原理](@def-02-01-set-equality)より $\pi_1^{-1}(C) = C \times Y$ である。次に $Y \neq \emptyset$ のとき、ある $y_0 \in Y$ が存在する。任意の $x \in \pi_1(C \times Y)$ に対してはある $(c, y) \in C \times Y$ で $x = \pi_1(c, y) = c \in C$ ゆえ $\pi_1(C \times Y) \subseteq C$。逆に任意の $c \in C$ に対し $(c, y_0) \in C \times Y$ ゆえ $c = \pi_1(c, y_0) \in \pi_1(C \times Y)$ となり $C \subseteq \pi_1(C \times Y)$。よって $\pi_1(C \times Y) = C$ である（なお[像と逆像の往復関係](@prp-03-02-round-trip)と $\pi_1^{-1}(C) = C \times Y$ から $\pi_1(C \times Y) = C \cap \operatorname{Im}(\pi_1)$ であり、$Y \neq \emptyset$ のとき $\operatorname{Im}(\pi_1) = X$ となることからも直ちに導ける）。一方 $Y = \emptyset$ かつ $C \neq \emptyset$ のときは、[直積集合の空集合条件](@prp-02-03-cartesian-product-empty-and-subset)より $C \times \emptyset = \emptyset$ であり、[像の境界値](@prp-03-02-basic-properties)より $\pi_1(C \times \emptyset) = \pi_1(\emptyset) = \emptyset \neq C$ となって等号は成り立たない。
:::
