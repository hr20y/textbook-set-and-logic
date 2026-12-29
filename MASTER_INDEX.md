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
| $x \in A$, $x \notin A$ | 対象 $x$ が集合 $A$ に属すること（帰属）／属さないこと（$\neg(x \in A)$） | `_02_01_sets_and_subsets.md` (`#def-02-01-set-and-membership`) |
| $\{a_1, \dots, a_n\}$, $\{a\}$ | 外延的記法による集合、特に元が1つの単元集合 $\{a\}$ | `_02_01_sets_and_subsets.md` |
| $\{x \in U \mid P(x)\}$ | 内包的記法による集合（既知の集合 $U$ から述語 $P(x)$ を満たす元を切り出した集合） | `_02_01_sets_and_subsets.md` (`#eq-02-01-set-builder`) |
| $A = B$, $A \neq B$ | 集合の相等（外延性の原理）／相違 | `_02_01_sets_and_subsets.md` (`#def-02-01-set-equality`) |
| $A \subseteq B$, $A \nsubseteq B$ | 部分集合（$A$ は $B$ に含まれる）／非包含 | `_02_01_sets_and_subsets.md` (`#def-02-01-subset`) |
| $A \subsetneq B$ | 真部分集合（$A \subseteq B$ かつ $A \neq B$） | `_02_01_sets_and_subsets.md` (`#def-02-01-subset`) |
| $\emptyset$ | 空集合（元を1つももたない唯一の集合、$\{\}$ とも表記） | `_02_01_sets_and_subsets.md` (`#def-02-01-empty-set`) |
| $A \cup B$ | 和集合（$x \in A \lor x \in B$ を満たす元全体） | `_02_02_set_operations.md` (`#def-02-02-union-intersection`) |
| $A \cap B$ | 共通部分（$x \in A \land x \in B$ を満たす元全体）。$A \cap B = \emptyset$ のとき互いに素 | `_02_02_set_operations.md` (`#def-02-02-union-intersection`) |
| $A \setminus B$ | 差集合（$A$ に属し $B$ に属さない元全体、$\{x \in A \mid x \notin B\}$） | `_02_02_set_operations.md` (`#def-02-02-difference`) |
| $U$, $A^c$ | 全体集合 $U$ および $U$ に関する $A \subseteq U$ の補集合（$A^c = U \setminus A$） | `_02_02_set_operations.md` (`#def-02-02-universal-and-complement`) |
| $\mathcal{P}(A)$ | 集合 $A$ のべき集合（$X \in \mathcal{P}(A) \Leftrightarrow X \subseteq A$） | `_02_03_power_sets_and_cartesian_products.md` (`#def-02-03-power-set`) |
| $(a, b)$ | 対象 $a, b$ の順序対（クラトフスキーの定義 $\{\{a\}, \{a, b\}\}$） | `_02_03_power_sets_and_cartesian_products.md` (`#def-02-03-ordered-pair`) |
| $A \times B$ | 集合 $A, B$ の直積集合（$\{(a, b) \mid a \in A \land b \in B\}$） | `_02_03_power_sets_and_cartesian_products.md` (`#def-02-03-cartesian-product`) |
| $(a_1, \dots, a_n)$ | 対象 $a_1, \dots, a_n$ の順序 $n$ 組（$n \in \mathbb{N}$ に関する帰納的定義） | `_02_03_power_sets_and_cartesian_products.md` (`#def-02-03-finite-cartesian-product`) |
| $A_1 \times \dots \times A_n$, $\prod_{i=1}^{n} A_i$, $A^n$ | 有限個の集合の直積集合および $A$ の $n$ 重直積 | `_02_03_power_sets_and_cartesian_products.md` (`#def-02-03-finite-cartesian-product`) |
| $\mathcal{F}$ | 集合族（元がすべて集合であるような集合） | `_02_04_indexed_families.md` (`#def-02-04-set-family`) |
| $(A_\lambda)_{\lambda \in \Lambda}$, $(A_i)_{i=1}^{n}$, $(A_n)_{n=1}^{\infty}$ | 添字集合 $\Lambda$ 上の添字付き集合族（有限族・集合列） | `_02_04_indexed_families.md` (`#def-02-04-set-family`) |
| $\bigcup_{\lambda \in \Lambda} A_\lambda$, $\bigcup \mathcal{F}$, $\bigcup_{n=1}^{\infty} A_n$ | 添字付き集合族・集合族の一般の和集合（$\exists \lambda \in \Lambda,\; x \in A_\lambda$） | `_02_04_indexed_families.md` (`#def-02-04-general-union-intersection`) |
| $\bigcap_{\lambda \in \Lambda} A_\lambda$, $\bigcap \mathcal{F}$, $\bigcap_{n=1}^{\infty} A_n$ | 添字付き集合族・集合族の一般の共通部分（$\forall \lambda \in \Lambda,\; x \in A_\lambda$；$\Lambda \neq \emptyset$ または全体集合 $U$ 固定） | `_02_04_indexed_families.md` (`#def-02-04-general-union-intersection`) |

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
| `#def-02-01-set-and-membership` | 集合・元・帰属関係 | `chapters/02_sets/_02_01_sets_and_subsets.md` |
| `#def-02-01-set-equality` | 集合の相等（外延性の原理） | `chapters/02_sets/_02_01_sets_and_subsets.md` |
| `#def-02-01-subset` | 部分集合と真部分集合 | `chapters/02_sets/_02_01_sets_and_subsets.md` |
| `#def-02-01-empty-set` | 空集合 | `chapters/02_sets/_02_01_sets_and_subsets.md` |
| `#def-02-02-union-intersection` | 和集合・共通部分・互いに素 | `chapters/02_sets/_02_02_set_operations.md` |
| `#def-02-02-difference` | 差集合 | `chapters/02_sets/_02_02_set_operations.md` |
| `#def-02-02-universal-and-complement` | 全体集合と補集合 | `chapters/02_sets/_02_02_set_operations.md` |
| `#def-02-03-power-set` | べき集合 | `chapters/02_sets/_02_03_power_sets_and_cartesian_products.md` |
| `#def-02-03-ordered-pair` | 順序対（クラトフスキーの定義） | `chapters/02_sets/_02_03_power_sets_and_cartesian_products.md` |
| `#def-02-03-cartesian-product` | 直積集合 | `chapters/02_sets/_02_03_power_sets_and_cartesian_products.md` |
| `#def-02-03-finite-cartesian-product` | 順序 $n$ 組と有限個の直積集合 | `chapters/02_sets/_02_03_power_sets_and_cartesian_products.md` |
| `#def-02-04-set-family` | 集合族と添字付き集合族 | `chapters/02_sets/_02_04_indexed_families.md` |
| `#def-02-04-general-union-intersection` | 一般の和集合と共通部分 | `chapters/02_sets/_02_04_indexed_families.md` |
| `#def-02-04-pairwise-disjoint` | 対ごとに互いに素な集合族 | `chapters/02_sets/_02_04_indexed_families.md` |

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
| `#prp-02-01-inclusion-properties` | 包含関係の基本性質（反射律・反対称律・推移律） | `#def-01-01-implication`, `#prp-01-01-biconditional-decomposition`, `#thm-01-03-quantifier-distribution`, `#thm-01-04-inference-laws`, `#def-02-01-set-equality`, `#def-02-01-subset` | `chapters/02_sets/_02_01_sets_and_subsets.md` |
| `#prp-02-01-predicate-and-subset` | 述語と部分集合の対応 | `#prp-01-01-biconditional-decomposition`, `#thm-01-03-quantifier-distribution`, `#thm-01-04-inference-laws`, `#def-02-01-subset`, `#prp-02-01-inclusion-properties` | `chapters/02_sets/_02_01_sets_and_subsets.md` |
| `#prp-02-01-empty-set-properties` | 空集合の基本性質（$\emptyset \subseteq A$）と存在・一意性 | `#def-01-01-implication`, `#def-02-01-subset`, `#prp-02-01-inclusion-properties`, `#def-02-01-empty-set` | `chapters/02_sets/_02_01_sets_and_subsets.md` |
| `#prp-02-01-vacuous-quantifiers` | 空集合上の量化子（空虚な真・偽） | `#def-01-01-conjunction`, `#def-01-01-implication`, `#def-02-01-empty-set` | `chapters/02_sets/_02_01_sets_and_subsets.md` |
| `#thm-02-02-basic-laws` | 集合演算の基本法則（べき等・交換・結合・分配・吸収・同一・支配・補元・二重補集合） | `#def-01-01-disjunction`, `#prp-01-02-equivalence-properties`, `#thm-01-02-basic-laws`, `#thm-01-04-inference-laws`, `#def-02-01-set-equality`, `#def-02-01-subset`, `#prp-02-01-inclusion-properties`, `#def-02-01-empty-set`, `#prp-02-01-empty-set-properties`, `#def-02-02-union-intersection`, `#def-02-02-universal-and-complement` | `chapters/02_sets/_02_02_set_operations.md` |
| `#prp-02-02-inclusion-and-operations` | 集合演算と包含関係・差集合の基本性質（単調性・$A \setminus B = A \cap B^c$ 等） | `#def-01-01-conjunction`, `#def-01-01-disjunction`, `#thm-01-02-basic-laws`, `#thm-01-02-contrapositive`, `#thm-01-04-inference-laws`, `#def-02-01-set-equality`, `#def-02-01-subset`, `#def-02-02-union-intersection`, `#def-02-02-difference`, `#def-02-02-universal-and-complement`, `#thm-02-02-basic-laws` | `chapters/02_sets/_02_02_set_operations.md` |
| `#prp-02-02-subset-equivalences` | 包含関係の同値な特徴づけ（$A \subseteq B \Leftrightarrow A \cap B = A \Leftrightarrow A \cup B = B \Leftrightarrow A \setminus B = \emptyset \Leftrightarrow B^c \subseteq A^c$） | `#prp-01-02-equivalence-properties`, `#thm-01-02-basic-laws`, `#thm-01-02-implication-laws`, `#thm-01-02-contrapositive`, `#thm-01-04-inference-laws`, `#def-02-01-subset`, `#prp-02-01-inclusion-properties`, `#def-02-01-empty-set`, `#prp-02-01-empty-set-properties`, `#def-02-02-difference`, `#def-02-02-universal-and-complement`, `#thm-02-02-basic-laws`, `#prp-02-02-inclusion-and-operations` | `chapters/02_sets/_02_02_set_operations.md` |
| `#thm-02-02-demorgan` | 集合におけるド・モルガンの法則（差集合形・補集合形） | `#thm-01-02-basic-laws`, `#thm-01-04-inference-laws`, `#def-02-01-set-equality`, `#def-02-01-subset`, `#prp-02-01-inclusion-properties`, `#def-02-02-union-intersection`, `#def-02-02-difference`, `#def-02-02-universal-and-complement`, `#prp-02-02-inclusion-and-operations` | `chapters/02_sets/_02_02_set_operations.md` |
| `#prp-02-03-power-set-basic` | べき集合の基本性質（$\emptyset, A \in \mathcal{P}(A)$・単調性・相等） | `#prp-01-01-biconditional-decomposition`, `#thm-01-04-inference-laws`, `#def-02-01-set-equality`, `#def-02-01-subset`, `#prp-02-01-inclusion-properties`, `#def-02-01-empty-set`, `#prp-02-01-empty-set-properties`, `#def-02-03-power-set` | `chapters/02_sets/_02_03_power_sets_and_cartesian_products.md` |
| `#prp-02-03-power-set-operations` | べき集合と集合演算の関係（$\mathcal{P}(A \cap B) = \mathcal{P}(A) \cap \mathcal{P}(B)$ 等） | `#thm-01-04-inference-laws`, `#prp-02-01-inclusion-properties`, `#def-02-02-union-intersection`, `#prp-02-02-inclusion-and-operations`, `#def-02-03-power-set`, `#prp-02-03-power-set-basic` | `chapters/02_sets/_02_03_power_sets_and_cartesian_products.md` |
| `#thm-02-03-ordered-pair-equality` | 順序対の相等条件（$(a, b) = (c, d) \Leftrightarrow a = c \land b = d$） | `#prp-01-01-biconditional-decomposition`, `#thm-01-02-basic-laws`, `#thm-01-04-inference-laws`, `#def-02-01-set-equality`, `#def-02-03-ordered-pair` | `chapters/02_sets/_02_03_power_sets_and_cartesian_products.md` |
| `#lem-02-03-ordered-pair-in-double-power-set` | 順序対の所在（$a \in A, b \in B \Rightarrow (a, b) \in \mathcal{P}(\mathcal{P}(A \cup B))$） | `#prp-02-02-inclusion-and-operations`, `#def-02-03-power-set`, `#def-02-03-ordered-pair` | `chapters/02_sets/_02_03_power_sets_and_cartesian_products.md` |
| `#prp-02-03-cartesian-product-empty-and-subset` | 直積集合と空集合・包含関係（空集合条件・非空仮定下の包含/相等） | `#thm-01-02-basic-laws`, `#thm-01-02-contrapositive`, `#thm-01-04-inference-laws`, `#prp-02-01-inclusion-properties`, `#def-02-01-empty-set`, `#thm-02-03-ordered-pair-equality`, `#lem-02-03-ordered-pair-in-double-power-set`, `#def-02-03-cartesian-product` | `chapters/02_sets/_02_03_power_sets_and_cartesian_products.md` |
| `#thm-02-03-cartesian-product-operations` | 直積集合と集合演算の分配法則（$\cup, \cap, \setminus$ および $(A \times B) \cap (C \times D)$） | `#def-01-01-disjunction`, `#thm-01-02-basic-laws`, `#thm-01-04-inference-laws`, `#def-02-01-set-equality`, `#prp-02-01-inclusion-properties`, `#def-02-02-union-intersection`, `#def-02-02-difference`, `#thm-02-02-basic-laws`, `#thm-02-03-ordered-pair-equality`, `#def-02-03-cartesian-product` | `chapters/02_sets/_02_03_power_sets_and_cartesian_products.md` |
| `#prp-02-03-n-tuple-equality` | 順序 $n$ 組の相等条件 | `#prp-01-04-mathematical-induction`, `#thm-02-03-ordered-pair-equality`, `#def-02-03-finite-cartesian-product` | `chapters/02_sets/_02_03_power_sets_and_cartesian_products.md` |
| `#cor-02-03-finite-product-empty` | 有限個の直積の空集合条件（$A_1 \times \dots \times A_n = \emptyset \Leftrightarrow \exists i,\; A_i = \emptyset$） | `#thm-01-02-contrapositive`, `#thm-01-03-quantifier-negation`, `#prp-01-04-mathematical-induction`, `#prp-02-03-cartesian-product-empty-and-subset`, `#def-02-03-finite-cartesian-product` | `chapters/02_sets/_02_03_power_sets_and_cartesian_products.md` |
| `#prp-02-04-empty-index` | 空な添字集合に対する和集合と共通部分（$\bigcup_{\lambda \in \emptyset} A_\lambda = \emptyset$、$U$ 固定時の $\bigcap_{\lambda \in \emptyset} A_\lambda = U$） | `#thm-01-02-basic-laws`, `#def-02-01-set-equality`, `#def-02-01-empty-set`, `#prp-02-01-empty-set-properties`, `#prp-02-01-vacuous-quantifiers`, `#def-02-04-general-union-intersection` | `chapters/02_sets/_02_04_indexed_families.md` |
| `#prp-02-04-pairwise-disjoint-and-intersection` | 対ごとに互いに素であることと全体の共通部分（2添字以上で含意成立、ちょうど2添字では同値） | `#thm-01-04-inference-laws`, `#def-02-01-empty-set`, `#prp-02-01-empty-set-properties`, `#thm-02-02-basic-laws`, `#def-02-04-general-union-intersection`, `#def-02-04-pairwise-disjoint` | `chapters/02_sets/_02_04_indexed_families.md` |
| `#prp-02-04-basic-properties` | 一般の和集合・共通部分の基本性質（包含・和集合の最小性・共通部分の最大性・単調性） | `#prp-01-01-biconditional-decomposition`, `#thm-01-04-inference-laws`, `#prp-02-01-inclusion-properties`, `#prp-02-01-vacuous-quantifiers`, `#def-02-04-general-union-intersection`, `#prp-02-04-empty-index` | `chapters/02_sets/_02_04_indexed_families.md` |
| `#thm-02-04-general-distributive` | 一般の分配法則（$B \cap \bigcup A_\lambda$、$B \cup \bigcap A_\lambda$） | `#def-01-01-disjunction`, `#thm-01-02-basic-laws`, `#thm-01-04-inference-laws`, `#prp-02-01-inclusion-properties`, `#def-02-02-union-intersection`, `#thm-02-02-basic-laws`, `#def-02-04-general-union-intersection`, `#prp-02-04-empty-index` | `chapters/02_sets/_02_04_indexed_families.md` |
| `#cor-02-04-double-distributive` | 2つの添字集合にわたる分配法則（$\Lambda \times M$ 上の展開） | `#def-02-01-set-equality`, `#thm-02-02-basic-laws`, `#thm-02-03-ordered-pair-equality`, `#def-02-03-cartesian-product`, `#prp-02-03-cartesian-product-empty-and-subset`, `#def-02-04-general-union-intersection`, `#thm-02-04-general-distributive` | `chapters/02_sets/_02_04_indexed_families.md` |
| `#thm-02-04-general-demorgan` | 一般のド・モルガンの法則（差集合形・補集合形） | `#thm-01-03-quantifier-negation`, `#prp-02-01-inclusion-properties`, `#def-02-02-difference`, `#def-02-02-universal-and-complement`, `#thm-02-02-basic-laws`, `#def-02-04-general-union-intersection`, `#prp-02-04-empty-index`, `#prp-02-04-basic-properties` | `chapters/02_sets/_02_04_indexed_families.md` |
| `#prp-02-04-same-index-operations` | 同一添字集合上の2つの集合族の演算（和と和・交と交の等式、混在時の一方向包含） | `#thm-01-03-quantifier-distribution`, `#thm-01-04-inference-laws`, `#def-02-01-set-equality`, `#prp-02-01-vacuous-quantifiers`, `#def-02-02-union-intersection`, `#thm-02-02-basic-laws`, `#def-02-04-general-union-intersection`, `#prp-02-04-empty-index` | `chapters/02_sets/_02_04_indexed_families.md` |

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
| 内包的記法の表記 | 既知の集合 $U$ から述語で切り出す $\{x \in U \mid P(x)\}$ を基本とし、区切り記号は縦棒 $\mid$ で統一する | `chapters/02_sets/_02_01_sets_and_subsets.md` |
| 空集合と空虚な真 | 空集合は $\emptyset$ で統一し、任意の集合 $X$（$\emptyset$ を含む）上で $\forall x \in X,\; P(x)$ を $\forall x,\; (x \in X \Rightarrow P(x))$、$\exists x \in X,\; P(x)$ を $\exists x,\; (x \in X \land P(x))$ として扱う（1.3 節の先取りを回収） | `chapters/02_sets/_02_01_sets_and_subsets.md` |
| 差集合の表記 | 差集合は $A \setminus B$ で統一する（$B \subseteq A$ は仮定しない） | `chapters/02_sets/_02_02_set_operations.md` |
| 補集合の表記と全体集合 | 全体集合 $U$ を固定したうえで $A \subseteq U$ の補集合を $A^c$（全体集合を明示するときは $U \setminus A$）で統一する | `chapters/02_sets/_02_02_set_operations.md` |
| 互いに素 | 2つの集合 $A, B$ が $A \cap B = \emptyset$ を満たすことを「互いに素（disjoint）」で統一する | `chapters/02_sets/_02_02_set_operations.md` |
| べき集合の表記 | べき集合は $\mathcal{P}(A)$ で統一する（$\mathfrak{P}(A)$ や $2^A$ は補足紹介にとどめる） | `chapters/02_sets/_02_03_power_sets_and_cartesian_products.md` |
| 順序対の定義と運用 | クラトフスキーの定義 $(a, b) = \{\{a\}, \{a, b\}\}$ で導入し、相等条件証明後は抽象的性質 $(a, b) = (c, d) \Leftrightarrow a = c \land b = d$ を基本として用いる | `chapters/02_sets/_02_03_power_sets_and_cartesian_products.md` |
| 有限個の直積と非結合性 | 帰納的定義 $A_1 \times \dots \times A_n = (A_1 \times \dots \times A_{n-1}) \times A_n$（$\prod_{i=1}^n A_i$、$n$ 重直積は $A^n$）を採用し、集合の相等としての結合法則 $(A \times B) \times C = A \times (B \times C)$ は一般には成り立たないことを明記する | `chapters/02_sets/_02_03_power_sets_and_cartesian_products.md` |
| 添字付き集合族の表記 | 単なる集合 $\{A_\lambda \mid \lambda \in \Lambda\}$ との混同を避けるため $(A_\lambda)_{\lambda \in \Lambda}$ で統一する（写像としての厳密位置づけは 3.1 節で回収） | `chapters/02_sets/_02_04_indexed_families.md` |
| 空な添字集合の共通部分 | 全体集合を固定しない場合は $\Lambda \neq \emptyset$ を課し、全体集合 $U$ を固定した場合は $\bigcap_{\lambda \in \emptyset} A_\lambda = U$ とする | `chapters/02_sets/_02_04_indexed_families.md` |
| 対ごとに互いに素 | 相異なる任意の添字 $\lambda \neq \mu$ で $A_\lambda \cap A_\mu = \emptyset$ となることを「対ごとに互いに素（pairwise disjoint）」で統一し、$\bigcap_{\lambda \in \Lambda} A_\lambda = \emptyset$ と区別する（0・1添字では前者は空虚な真、ちょうど2添字では同値、3添字以上では前者が真に強い） | `chapters/02_sets/_02_04_indexed_families.md` |
| 開区間と順序対の記法 | 実数の開区間 $(a, b)$ と順序対 $(a, b)$ は同一の丸括弧記法を用いるため文脈で区別する | `chapters/02_sets/_02_04_indexed_families.md` |
| 継承的集合 | $1 \in H$ かつ $\forall x \in \mathbb{R},\; (x \in H \Rightarrow x + 1 \in H)$ を満たす部分集合 $H \subseteq \mathbb{R}$ を「継承的集合（帰納的集合）」と呼ぶ（2.4 節コラム。最小の継承的集合は $\mathbb{N}_0$ との混同を避け $H_0$ と表記） | `chapters/02_sets/_02_04_indexed_families.md` |

---

## 5. 図表一覧

| ID | キャプション | 出力パス | 掲載ファイル |
|---|---|---|---|
| `#fig-01-02-converse-inverse-contrapositive` | 元の命題と逆・裏・対偶の関係図 | `assets/figures/fig-01-02-converse-inverse-contrapositive.svg` | `chapters/01_logic/_01_02_logical_equivalence.md` |
| `#fig-01-03-quantifier-order` | 多重量化子の順序による違い（∀x∃y と ∃y∀x の比較） | `assets/figures/fig-01-03-quantifier-order.svg` | `chapters/01_logic/_01_03_predicates_and_quantifiers.md` |
| `#fig-01-04-proof-strategies` | 含意 P ⇒ Q に対する3つの証明構造（直接証明・対偶証明法・背理法）の比較 | `assets/figures/fig-01-04-proof-strategies.svg` | `chapters/01_logic/_01_04_proof_techniques.md` |
| `#fig-01-04-induction-comparison` | 通常の数学的帰納法と累積帰納法における依存構造の比較 | `assets/figures/fig-01-04-induction-comparison.svg` | `chapters/01_logic/_01_04_proof_techniques.md` |
| `#fig-02-01-subset-and-membership` | 包含関係（⊆・⊊）と帰属関係（∈）の違いおよび集合の階層構造 | `assets/figures/fig-02-01-subset-and-membership.svg` | `chapters/02_sets/_02_01_sets_and_subsets.md` |
| `#fig-02-02-basic-operations` | 4つの基本集合演算のベン図と対応する論理条件 | `assets/figures/fig-02-02-basic-operations.svg` | `chapters/02_sets/_02_02_set_operations.md` |
| `#fig-02-02-demorgan-venn` | 集合におけるド・モルガンの法則のベン図による視覚的確認 | `assets/figures/fig-02-02-demorgan-venn.svg` | `chapters/02_sets/_02_02_set_operations.md` |
| `#fig-02-03-power-set-lattice` | べき集合 P({1, 2, 3}) の包含関係による階層構造 | `assets/figures/fig-02-03-power-set-lattice.svg` | `chapters/02_sets/_02_03_power_sets_and_cartesian_products.md` |
| `#fig-02-03-cartesian-product-geometry` | 直積集合の格子点表示（非可換性）と和集合に関する包含関係の幾何学的イメージ | `assets/figures/fig-02-03-cartesian-product-geometry.svg` | `chapters/02_sets/_02_03_power_sets_and_cartesian_products.md` |
| `#fig-02-04-indexed-family-overview` | 添字付き集合族の構造と一般の和集合・共通部分・補集合の対応 | `assets/figures/fig-02-04-indexed-family-overview.svg` | `chapters/02_sets/_02_04_indexed_families.md` |
| `#fig-02-04-infinite-intervals` | 無限個の実数区間列における和集合・共通部分の挙動 | `assets/figures/fig-02-04-infinite-intervals.svg` | `chapters/02_sets/_02_04_indexed_families.md` |
