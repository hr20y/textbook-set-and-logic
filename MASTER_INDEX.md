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

---

## 3. 定理・命題・補題・系一覧

| ID | 名称（概要） | 依存する主な定義・定理ID | 掲載ファイル |
|---|---|---|---|
| `#prp-01-01-biconditional-decomposition` | 同値と双方向の含意の一致 | `#def-01-01-conjunction`, `#def-01-01-implication`, `#def-01-01-biconditional` | `chapters/01_logic/01_01_propositions_and_connectives.md` |

---

## 4. 専門用語・表記統一一覧

| 用語（統一表記） | 簡潔な定義・表記ルール | 初出ファイル |
|---|---|---|
| 部分集合 / 真部分集合 | 部分集合は $\subseteq$、真部分集合は $\subsetneq$ で統一する | `SYLLABUS.md` |
| 自然数 | $\mathbb{N} = \{1, 2, 3, \dots\}$ とし、$0$ を含める場合は $\mathbb{N}_0$ または $\mathbb{Z}_{\ge 0}$ を用いる | `SYLLABUS.md` |
| 真理値 | 真を $T$、偽を $F$ で統一する | `chapters/01_logic/01_01_propositions_and_connectives.md` |
| 論理結合子の優先順位 | $\neg$ ＞ $\land, \lor$ ＞ $\Rightarrow$ ＞ $\Leftrightarrow$（混在や連続時は括弧を明示） | `chapters/01_logic/01_01_propositions_and_connectives.md` |

---

## 5. 図表一覧

| ID | キャプション | 出力パス | 掲載ファイル |
|---|---|---|---|
