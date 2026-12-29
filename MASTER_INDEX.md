# Master Index（記号・定義・定理・用語・図表一覧）

本ファイルは教科書全体の論理的整合性と表記統一を維持するためのマスター一覧である。
新しい記号・定義・定理・重要用語・図表を導入した際は、必ず該当テーブルに追記する。

---

## 1. 記号一覧（主に数学・理論系）

| 記号 | 意味 | 初出ファイル・ID |
|---|---|---|
| $\mathbb{N}$ | 自然数全体の集合 $\{1, 2, 3, \dots\}$（既知の数体系として使用） | `SYLLABUS.md` |
| $\mathbb{N}_0$, $\mathbb{Z}_{\ge 0}$ | $0$ を含む非負整数全体の集合 $\{0, 1, 2, \dots\}$ | `SYLLABUS.md` |
| $\mathbb{Z}, \mathbb{Q}, \mathbb{R}$ | それぞれ整数・有理数・実数全体の集合（既知の数体系として使用） | `SYLLABUS.md` |
| $T, F$ | 真理値（真・偽） | `_01_01_propositions_and_connectives.md` (`#def-01-01-proposition`) |
| $\neg P$ | 命題 $P$ の否定（「$P$ でない」） | `_01_01_propositions_and_connectives.md` (`#def-01-01-negation`) |
| $P \land Q$ | 命題 $P, Q$ の連言（「$P$ かつ $Q$」） | `_01_01_propositions_and_connectives.md` (`#def-01-01-conjunction`) |
| $P \lor Q$ | 命題 $P, Q$ の選言（「$P$ または $Q$」、包括的） | `_01_01_propositions_and_connectives.md` (`#def-01-01-disjunction`) |
| $P \Rightarrow Q$ | 命題 $P$ から $Q$ への含意（「$P$ ならば $Q$」） | `_01_01_propositions_and_connectives.md` (`#def-01-01-implication`) |
| $P \Leftrightarrow Q$ | 命題 $P$ と $Q$ の同値 | `_01_01_propositions_and_connectives.md` (`#def-01-01-biconditional`) |
| $\top$ | 代表的な恒真命題（つねに真理値が $T$ となる複合命題） | `_01_02_logical_equivalence.md` (`#def-01-02-tautology-contradiction`) |
| $\bot$ | 代表的な矛盾（つねに真理値が $F$ となる複合命題） | `_01_02_logical_equivalence.md` (`#def-01-02-tautology-contradiction`) |
| $A \equiv B$ | 複合命題 $A$ と $B$ が論理的に同値であること（否定は $A \not\equiv B$。1.3 節以降は量化子を含む命題にも拡張） | `_01_02_logical_equivalence.md` (`#def-01-02-logical-equivalence`) |
| $P(x), P(x_1, \dots, x_n)$ | 変域上の1変数述語・$n$ 変数述語 | `_01_03_predicates_and_quantifiers.md` (`#def-01-03-predicate`) |
| $\forall x \in X,\; P(x)$ | 全称命題（$\forall$ は全称量化子、「すべての $x \in X$ に対し $P(x)$」） | `_01_03_predicates_and_quantifiers.md` (`#def-01-03-quantifiers`) |
| $\exists x \in X,\; P(x)$ | 存在命題（$\exists$ は存在量化子、「ある $x \in X$ が存在して $P(x)$」） | `_01_03_predicates_and_quantifiers.md` (`#def-01-03-quantifiers`) |
| $\exists! x \in X,\; P(x)$ | 一意存在命題（$\exists!$ は一意存在量化子、「$P(x)$ を満たす $x \in X$ がただ一つ存在する」） | `_01_03_predicates_and_quantifiers.md` (`#def-01-03-unique-existence`) |

---

## 2. 定義一覧

| ID | 名称 | 掲載ファイル |
|---|---|---|
| `#def-01-01-proposition` | 命題と真理値 | `chapters/01_logic/_01_01_propositions_and_connectives.md` |
| `#def-01-01-negation` | 否定 | `chapters/01_logic/_01_01_propositions_and_connectives.md` |
| `#def-01-01-conjunction` | 連言 | `chapters/01_logic/_01_01_propositions_and_connectives.md` |
| `#def-01-01-disjunction` | 選言 | `chapters/01_logic/_01_01_propositions_and_connectives.md` |
| `#def-01-01-implication` | 含意 | `chapters/01_logic/_01_01_propositions_and_connectives.md` |
| `#def-01-01-biconditional` | 同値 | `chapters/01_logic/_01_01_propositions_and_connectives.md` |
| `#def-01-02-tautology-contradiction` | 恒真命題と矛盾 | `chapters/01_logic/_01_02_logical_equivalence.md` |
| `#def-01-02-logical-equivalence` | 論理的同値 | `chapters/01_logic/_01_02_logical_equivalence.md` |
| `#def-01-02-converse-inverse-contrapositive` | 逆・裏・対偶 | `chapters/01_logic/_01_02_logical_equivalence.md` |
| `#def-01-02-necessary-sufficient` | 必要条件・十分条件・必要十分条件 | `chapters/01_logic/_01_02_logical_equivalence.md` |
| `#def-01-03-predicate` | 述語と変域 | `chapters/01_logic/_01_03_predicates_and_quantifiers.md` |
| `#def-01-03-quantifiers` | 全称量化子と存在量化子 | `chapters/01_logic/_01_03_predicates_and_quantifiers.md` |
| `#def-01-03-free-bound-variables` | 自由変数と束縛変数 | `chapters/01_logic/_01_03_predicates_and_quantifiers.md` |
| `#def-01-03-unique-existence` | 一意存在量化子 | `chapters/01_logic/_01_03_predicates_and_quantifiers.md` |

---

## 3. 定理・命題・補題・系一覧

| ID | 名称（概要） | 依存する主な定義・定理ID | 掲載ファイル |
|---|---|---|---|
| `#prp-01-01-biconditional-decomposition` | 同値と双方向の含意の一致 | `#def-01-01-conjunction`, `#def-01-01-implication`, `#def-01-01-biconditional` | `chapters/01_logic/_01_01_propositions_and_connectives.md` |
| `#prp-01-02-equivalence-and-tautology` | 論理的同値と恒真命題の関係 | `#def-01-01-biconditional`, `#def-01-02-tautology-contradiction`, `#def-01-02-logical-equivalence` | `chapters/01_logic/_01_02_logical_equivalence.md` |
| `#prp-01-02-equivalence-properties` | 論理的同値の基本性質 | `#def-01-01-negation`〜`#def-01-01-biconditional`, `#def-01-02-logical-equivalence` | `chapters/01_logic/_01_02_logical_equivalence.md` |
| `#thm-01-02-basic-laws` | 命題論理の基本法則（ド・モルガンの法則等） | `#def-01-01-negation`, `#def-01-01-conjunction`, `#def-01-01-disjunction`, `#def-01-02-tautology-contradiction`, `#def-01-02-logical-equivalence`, `#prp-01-02-equivalence-properties` | `chapters/01_logic/_01_02_logical_equivalence.md` |
| `#thm-01-02-implication-laws` | 含意の書き換えと否定 | `#def-01-01-implication`, `#def-01-02-logical-equivalence`, `#prp-01-02-equivalence-properties`, `#thm-01-02-basic-laws` | `chapters/01_logic/_01_02_logical_equivalence.md` |
| `#thm-01-02-contrapositive` | 対偶の同値性 | `#def-01-02-converse-inverse-contrapositive`, `#prp-01-02-equivalence-properties`, `#thm-01-02-basic-laws`, `#thm-01-02-implication-laws` | `chapters/01_logic/_01_02_logical_equivalence.md` |
| `#thm-01-03-quantifier-negation` | 量化子の否定法則（述語論理におけるド・モルガンの法則） | `#def-01-01-negation`, `#def-01-03-quantifiers` | `chapters/01_logic/_01_03_predicates_and_quantifiers.md` |
| `#cor-01-03-universal-implication-negation` | 含意を含む全称命題の否定 | `#def-01-03-quantifiers`, `#thm-01-02-implication-laws`, `#thm-01-03-quantifier-negation` | `chapters/01_logic/_01_03_predicates_and_quantifiers.md` |
| `#thm-01-03-quantifier-order` | 量化子の交換と順序関係 | `#def-01-01-implication`, `#def-01-03-quantifiers` | `chapters/01_logic/_01_03_predicates_and_quantifiers.md` |
| `#thm-01-03-quantifier-distribution` | 量化子と連言・選言の分配関係 | `#def-01-01-conjunction`, `#def-01-01-disjunction`, `#def-01-03-quantifiers` | `chapters/01_logic/_01_03_predicates_and_quantifiers.md` |
| `#thm-01-04-inference-laws` | 推論の基本法則（肯定前件・推移律・場合分けの原理・背理法の原理） | `#def-01-01-negation`, `#def-01-01-conjunction`, `#def-01-01-implication`, `#def-01-02-tautology-contradiction`, `#prp-01-02-equivalence-properties`, `#thm-01-02-basic-laws`, `#thm-01-02-implication-laws` | `chapters/01_logic/_01_04_proof_techniques.md` |
| `#prp-01-04-mathematical-induction` | 数学的帰納法の原理 | `#def-01-01-implication`, `#def-01-03-quantifiers`（$\mathbb{N}$ の基本原理） | `chapters/01_logic/_01_04_proof_techniques.md` |
| `#thm-01-04-strong-induction` | 累積帰納法（完全帰納法） | `#def-01-03-quantifiers`, `#thm-01-04-inference-laws`, `#prp-01-04-mathematical-induction` | `chapters/01_logic/_01_04_proof_techniques.md` |

---

## 4. 専門用語・表記統一一覧

| 用語（統一表記） | 簡潔な定義・表記ルール | 初出ファイル |
|---|---|---|
| 部分集合 / 真部分集合 | 部分集合は $\subseteq$、真部分集合は $\subsetneq$ で統一する | `SYLLABUS.md` |
| 自然数 | $\mathbb{N} = \{1, 2, 3, \dots\}$ とし、$0$ を含める場合は $\mathbb{N}_0$ または $\mathbb{Z}_{\ge 0}$ を用いる | `SYLLABUS.md` |
| 真理値 | 真を $T$、偽を $F$ で統一する | `chapters/01_logic/_01_01_propositions_and_connectives.md` |
| 論理結合子の優先順位 | $\neg$ ＞ $\land, \lor$ ＞ $\Rightarrow$ ＞ $\Leftrightarrow$（混在や連続時は括弧を明示） | `chapters/01_logic/_01_01_propositions_and_connectives.md` |
| 恒真命題 / 矛盾 | 代表的な恒真命題を $\top$、代表的な矛盾を $\bot$ で表記する | `chapters/01_logic/_01_02_logical_equivalence.md` |
| 論理的同値と結合子 $\Leftrightarrow$ | $\Leftrightarrow$ は複合命題を作る結合子、$\equiv$ は真理値表の全行一致を表す関係記号として区別する | `chapters/01_logic/_01_02_logical_equivalence.md` |
| 変域と帰属記号 $x \in X$（第1章での扱い） | 第1章では変域を空でない対象の集まり $X$ とし、帰属記号 $x \in X$ を直感的に先取りする（厳密な集合・$\in$・空集合 $\emptyset$ の定義は 2.1 節） | `chapters/01_logic/_01_03_predicates_and_quantifiers.md` |
| 量化子の表記 | $\forall x \in X,\; P(x)$、$\exists x \in X,\; P(x)$、$\exists! x \in X,\; P(x)$ のようにカンマで区切り、作用域が曖昧な場合は括弧を明示する | `chapters/01_logic/_01_03_predicates_and_quantifiers.md` |
| 基本証明技法の呼称 | 直接証明、対偶証明法、背理法、場合分け、数学的帰納法、累積帰納法（完全帰納法）で統一する | `chapters/01_logic/_01_04_proof_techniques.md` |

---

## 5. 図表一覧

| ID | キャプション | 出力パス | 掲載ファイル |
|---|---|---|---|
| `#fig-01-02-converse-inverse-contrapositive` | 元の命題と逆・裏・対偶の関係図 | `assets/figures/fig-01-02-converse-inverse-contrapositive.svg` | `chapters/01_logic/_01_02_logical_equivalence.md` |
| `#fig-01-03-quantifier-order` | 多重量化子の順序による違い（∀x∃y と ∃y∀x の比較） | `assets/figures/fig-01-03-quantifier-order.svg` | `chapters/01_logic/_01_03_predicates_and_quantifiers.md` |
| `#fig-01-04-proof-strategies` | 含意 P ⇒ Q に対する3つの証明構造（直接証明・対偶証明法・背理法）の比較 | `assets/figures/fig-01-04-proof-strategies.svg` | `chapters/01_logic/_01_04_proof_techniques.md` |
| `#fig-01-04-induction-comparison` | 通常の数学的帰納法と累積帰納法における依存構造の比較 | `assets/figures/fig-01-04-induction-comparison.svg` | `chapters/01_logic/_01_04_proof_techniques.md` |
