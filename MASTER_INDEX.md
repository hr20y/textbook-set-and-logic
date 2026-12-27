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
| $T, F$ | 真理値（真・偽） | `01_01_propositions_and_connectives.md` (`#def-01-01-proposition`) |
| $\neg P$ | 命題 $P$ の否定（「$P$ でない」） | `01_01_propositions_and_connectives.md` (`#def-01-01-negation`) |
| $P \land Q$ | 命題 $P, Q$ の連言（「$P$ かつ $Q$」） | `01_01_propositions_and_connectives.md` (`#def-01-01-conjunction`) |
| $P \lor Q$ | 命題 $P, Q$ の選言（「$P$ または $Q$」、包括的） | `01_01_propositions_and_connectives.md` (`#def-01-01-disjunction`) |
| $P \Rightarrow Q$ | 命題 $P$ から $Q$ への含意（「$P$ ならば $Q$」） | `01_01_propositions_and_connectives.md` (`#def-01-01-implication`) |
| $P \Leftrightarrow Q$ | 命題 $P$ と $Q$ の同値 | `01_01_propositions_and_connectives.md` (`#def-01-01-biconditional`) |
| $\top$ | 代表的な恒真命題（つねに真理値が $T$ となる複合命題） | `01_02_logical_equivalence.md` (`#def-01-02-tautology-contradiction`) |
| $\bot$ | 代表的な矛盾（つねに真理値が $F$ となる複合命題） | `01_02_logical_equivalence.md` (`#def-01-02-tautology-contradiction`) |
| $A \equiv B$ | 複合命題 $A$ と $B$ が論理的に同値であること（否定は $A \not\equiv B$） | `01_02_logical_equivalence.md` (`#def-01-02-logical-equivalence`) |

---

## 2. 定義一覧

| ID | 名称 | 掲載ファイル |
|---|---|---|
| `#def-01-01-proposition` | 命題と真理値 | `chapters/01_logic/01_01_propositions_and_connectives.md` |
| `#def-01-01-negation` | 否定 | `chapters/01_logic/01_01_propositions_and_connectives.md` |
| `#def-01-01-conjunction` | 連言 | `chapters/01_logic/01_01_propositions_and_connectives.md` |
| `#def-01-01-disjunction` | 選言 | `chapters/01_logic/01_01_propositions_and_connectives.md` |
| `#def-01-01-implication` | 含意 | `chapters/01_logic/01_01_propositions_and_connectives.md` |
| `#def-01-01-biconditional` | 同値 | `chapters/01_logic/01_01_propositions_and_connectives.md` |
| `#def-01-02-tautology-contradiction` | 恒真命題と矛盾 | `chapters/01_logic/01_02_logical_equivalence.md` |
| `#def-01-02-logical-equivalence` | 論理的同値 | `chapters/01_logic/01_02_logical_equivalence.md` |
| `#def-01-02-converse-inverse-contrapositive` | 逆・裏・対偶 | `chapters/01_logic/01_02_logical_equivalence.md` |
| `#def-01-02-necessary-sufficient` | 必要条件・十分条件・必要十分条件 | `chapters/01_logic/01_02_logical_equivalence.md` |

---

## 3. 定理・命題・補題・系一覧

| ID | 名称（概要） | 依存する主な定義・定理ID | 掲載ファイル |
|---|---|---|---|
| `#prp-01-01-biconditional-decomposition` | 同値と双方向の含意の一致 | `#def-01-01-conjunction`, `#def-01-01-implication`, `#def-01-01-biconditional` | `chapters/01_logic/01_01_propositions_and_connectives.md` |
| `#prp-01-02-equivalence-and-tautology` | 論理的同値と恒真命題の関係 | `#def-01-01-biconditional`, `#def-01-02-tautology-contradiction`, `#def-01-02-logical-equivalence` | `chapters/01_logic/01_02_logical_equivalence.md` |
| `#prp-01-02-equivalence-properties` | 論理的同値の基本性質 | `#def-01-01-negation`〜`#def-01-01-biconditional`, `#def-01-02-logical-equivalence` | `chapters/01_logic/01_02_logical_equivalence.md` |
| `#thm-01-02-basic-laws` | 命題論理の基本法則（ド・モルガンの法則等） | `#def-01-01-negation`, `#def-01-01-conjunction`, `#def-01-01-disjunction`, `#def-01-02-tautology-contradiction`, `#def-01-02-logical-equivalence`, `#prp-01-02-equivalence-properties` | `chapters/01_logic/01_02_logical_equivalence.md` |
| `#thm-01-02-implication-laws` | 含意の書き換えと否定 | `#def-01-01-implication`, `#def-01-02-logical-equivalence`, `#prp-01-02-equivalence-properties`, `#thm-01-02-basic-laws` | `chapters/01_logic/01_02_logical_equivalence.md` |
| `#thm-01-02-contrapositive` | 対偶の同値性 | `#def-01-02-converse-inverse-contrapositive`, `#prp-01-02-equivalence-properties`, `#thm-01-02-basic-laws`, `#thm-01-02-implication-laws` | `chapters/01_logic/01_02_logical_equivalence.md` |

---

## 4. 専門用語・表記統一一覧

| 用語（統一表記） | 簡潔な定義・表記ルール | 初出ファイル |
|---|---|---|
| 部分集合 / 真部分集合 | 部分集合は $\subseteq$、真部分集合は $\subsetneq$ で統一する | `SYLLABUS.md` |
| 自然数 | $\mathbb{N} = \{1, 2, 3, \dots\}$ とし、$0$ を含める場合は $\mathbb{N}_0$ または $\mathbb{Z}_{\ge 0}$ を用いる | `SYLLABUS.md` |
| 真理値 | 真を $T$、偽を $F$ で統一する | `chapters/01_logic/01_01_propositions_and_connectives.md` |
| 論理結合子の優先順位 | $\neg$ ＞ $\land, \lor$ ＞ $\Rightarrow$ ＞ $\Leftrightarrow$（混在や連続時は括弧を明示） | `chapters/01_logic/01_01_propositions_and_connectives.md` |
| 恒真命題 / 矛盾 | 代表的な恒真命題を $\top$、代表的な矛盾を $\bot$ で表記する | `chapters/01_logic/01_02_logical_equivalence.md` |
| 論理的同値と結合子 $\Leftrightarrow$ | $\Leftrightarrow$ は複合命題を作る結合子、$\equiv$ は真理値表の全行一致を表す関係記号として区別する | `chapters/01_logic/01_02_logical_equivalence.md` |

---

## 5. 図表一覧

| ID | キャプション | 出力パス | 掲載ファイル |
|---|---|---|---|
| `#fig-01-02-converse-inverse-contrapositive` | 元の命題と逆・裏・対偶の関係図 | `assets/figures/fig-01-02-converse-inverse-contrapositive.svg` | `chapters/01_logic/01_02_logical_equivalence.md` |
