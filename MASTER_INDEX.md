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
| $f: X \to Y$, $X \xrightarrow{f} Y$ | 集合 $X$ から $Y$ への写像（三つ組 $(X, Y, G_f)$） | `_03_01_definition_of_maps.md` (`#def-03-01-map`) |
| $f(x)$, $x \mapsto f(x)$ | 元 $x \in X$ における写像 $f$ の値および元の対応規則 | `_03_01_definition_of_maps.md` (`#def-03-01-map`) |
| $\operatorname{dom}(f)$, $\operatorname{cod}(f)$, $G_f$, $\operatorname{Im}(f)$ | 写像 $f$ の定義域・終域・グラフ・値域（像） | `_03_01_definition_of_maps.md` (`#def-03-01-map`) |
| $\mathrm{id}_X$ | 集合 $X$ 上の恒等写像（$x \mapsto x$） | `_03_01_definition_of_maps.md` (`#def-03-01-basic-maps`) |
| $\iota: A \to X$, $A \hookrightarrow X$, $\iota_{A, X}$ | 部分集合 $A \subseteq X$ からの包含写像（$a \mapsto a$） | `_03_01_definition_of_maps.md` (`#def-03-01-basic-maps`) |
| $c_b$ | 固定元 $b \in Y$ への定値写像（$x \mapsto b$） | `_03_01_definition_of_maps.md` (`#def-03-01-basic-maps`) |
| $\pi_1$, $\pi_2$ | 直積集合 $X \times Y$ からの第1射影・第2射影 | `_03_01_definition_of_maps.md` (`#def-03-01-basic-maps`) |
| $\chi_A$ | 部分集合 $A \subseteq X$ の特性関数（定義関数）$X \to \{0, 1\}$ | `_03_01_definition_of_maps.md` (`#def-03-01-basic-maps`) |
| $f\vert_A$ | 写像 $f: X \to Y$ の部分集合 $A \subseteq X$ への制限 | `_03_01_definition_of_maps.md` (`#def-03-01-restriction-and-extension`) |
| $Y^X$, $\operatorname{Map}(X, Y)$ | $X$ から $Y$ への写像全体の集合（配置集合） | `_03_01_definition_of_maps.md` (`#def-03-01-set-of-maps`) |
| $f(A)$ | 写像 $f: X \to Y$ による部分集合 $A \subseteq X$ の像（$\{y \in Y \mid \exists x \in A,\; y = f(x)\}$） | `_03_02_images_and_preimages.md` (`#def-03-02-image-and-preimage`) |
| $f^{-1}(B)$ | 写像 $f: X \to Y$ による部分集合 $B \subseteq Y$ の逆像（$\{x \in X \mid f(x) \in B\}$） | `_03_02_images_and_preimages.md` (`#def-03-02-image-and-preimage`) |
| $f^{-1}(\{y\})$ | 1点 $y \in Y$ の逆像（$y$ 上のファイバー、$\{x \in X \mid f(x) = y\}$） | `_03_02_images_and_preimages.md` (`#def-03-02-image-and-preimage`) |
| $g \circ f$ | 写像 $f: X \to Y$ と $g: Y \to Z$ の合成写像（$(g \circ f)(x) = g(f(x))$） | `_03_03_composition_and_bijections.md` (`#def-03-03-composition`) |
| $f^{-1}$ | 全単射 $f: X \to Y$ の唯一の逆写像 $f^{-1}: Y \to X$（$f^{-1} \circ f = \mathrm{id}_X,\; f \circ f^{-1} = \mathrm{id}_Y$） | `_03_03_composition_and_bijections.md` (`#thm-03-03-inverse-existence-uniqueness`) |
| $\prod_{\lambda \in \Lambda} A_\lambda$ | 添字付き集合族 $(A_\lambda)_{\lambda \in \Lambda}$ の一般の直積集合（$\{x \in (\bigcup_{\lambda \in \Lambda} A_\lambda)^\Lambda \mid \forall \lambda \in \Lambda,\; x(\lambda) \in A_\lambda\}$） | `_03_04_general_cartesian_products.md` (`#def-03-04-general-cartesian-product`) |
| $(x_\lambda)_{\lambda \in \Lambda}$ | 一般の直積集合の元 $x \in \prod_{\lambda \in \Lambda} A_\lambda$ の成分記法（$x_\lambda = x(\lambda) \in A_\lambda$） | `_03_04_general_cartesian_products.md` (`#def-03-04-general-cartesian-product`) |
| $\pi_\mu$ | 一般の直積集合 $\prod_{\lambda \in \Lambda} A_\lambda$ からの第 $\mu$ 射影（$x \mapsto x(\mu)$） | `_03_04_general_cartesian_products.md` (`#def-03-04-projection`) |
| $\prod_{\lambda \in \Lambda} g_\lambda$ | 写像の族 $(g_\lambda: A_\lambda \to B_\lambda)_{\lambda \in \Lambda}$ から誘導される直積間の写像（$\bigl((\prod_{\lambda \in \Lambda} g_\lambda)(x)\bigr)(\lambda) = g_\lambda(x(\lambda))$） | `_03_04_general_cartesian_products.md` (`#cor-03-04-product-maps-and-decomposition`) |
| $x \mathrel{R} y$, $x \not R y$ | 集合 $X$ 上の二項関係 $R \subseteq X \times X$ における中置記法（$(x, y) \in R$）／否定（$(x, y) \notin R$） | `_04_01_binary_relations.md` (`#def-04-01-binary-relation`) |
| $\Delta_X$ | 集合 $X$ 上の対角集合（恒等関係・等号関係、$\{(x, x) \mid x \in X\}$） | `_04_01_binary_relations.md` (`#def-04-01-special-relations`) |
| $R^c$ | 二項関係 $R \subseteq X \times X$ の補関係（$(X \times X) \setminus R$） | `_04_01_binary_relations.md` (`#def-04-01-special-relations`) |
| $R^{-1}$ | 二項関係 $R \subseteq X \times X$ の逆関係（$\{(x, y) \in X \times X \mid (y, x) \in R\}$） | `_04_01_binary_relations.md` (`#def-04-01-relation-operations`) |
| $S \circ R$ | 二項関係 $R, S \subseteq X \times X$ の合成（$\{(x, z) \in X \times X \mid \exists y \in X,\; ((x, y) \in R \land (y, z) \in S)\}$） | `_04_01_binary_relations.md` (`#def-04-01-relation-operations`) |
| $R\vert_A$ | 二項関係 $R \subseteq X \times X$ の部分集合 $A \subseteq X$ への制限（$R \cap (A \times A)$） | `_04_01_binary_relations.md` (`#def-04-01-relation-operations`) |
| $a \mid b$, $a \nmid b$ | 整除関係（$a$ が $b$ を割り切る：$\exists k,\; b = ak$）／割り切らない（$\mathbb{N}$ 上・$\mathbb{Z}$ 上で台集合を明示して使用） | `_04_01_binary_relations.md` (`#exm-04-01-basic-relations`) |
| $\equiv_m$, $a \equiv b \pmod{m}$ | 固定した $m \in \mathbb{N}$ に対する $\mathbb{Z}$ 上の法 $m$ の合同関係（$\exists k \in \mathbb{Z},\; a - b = mk$；1.2 節の論理的同値 $\equiv$ とは区別する） | `_04_01_binary_relations.md` (`#exm-04-01-basic-relations`) |
| $f^*(S)$ | 写像 $f: X \to Y$ による二項関係 $S \subseteq Y \times Y$ の引き戻し（$\{(x_1, x_2) \in X \times X \mid f(x_1) \mathrel{S} f(x_2)\}$） | `_04_01_binary_relations.md`（演習問題 6；同値関係での本文定義は `_04_02_equivalence_relations_and_quotients.md` `#prp-04-02-equivalence-basic-constructions`） |
| $R_f$ | 写像 $f: X \to Y$ の定める二項関係・核同値関係（$f^*(\Delta_Y) = \{(x_1, x_2) \in X \times X \mid f(x_1) = f(x_2)\}$） | `_04_01_binary_relations.md`（演習問題 6；本文での正式定義は `_04_02_equivalence_relations_and_quotients.md` `#prp-04-02-equivalence-basic-constructions`） |
| $\sim$, $\not\sim$ | 同値関係の中置記号（同値である）／否定（同値でない） | `_04_02_equivalence_relations_and_quotients.md` (`#def-04-02-equivalence-relation`) |
| $\operatorname{Eq}(X)$ | 集合 $X$ 上の同値関係全体の集合（$\subseteq \mathcal{P}(X \times X)$） | `_04_02_equivalence_relations_and_quotients.md` (`#def-04-02-equivalence-relation`) |
| $\sim_f$ | 写像 $f: X \to Y$ の核同値関係 $R_f$ の中置記号（$x_1 \sim_f x_2 \Leftrightarrow f(x_1) = f(x_2)$） | `_04_02_equivalence_relations_and_quotients.md` (`#prp-04-02-equivalence-basic-constructions`) |
| $\overline{R}$ | 二項関係 $R \subseteq X \times X$ の同値閉包（$R$ を含む最小の同値関係） | `_04_02_equivalence_relations_and_quotients.md` (`#prp-04-02-equivalence-basic-constructions`) |
| $[x]_R$, $[x]_\sim$, $[x]$, $[a]_m$ | 同値関係 $R$（$\sim$, $\equiv_m$）に関する元 $x$ の同値類（$\{y \in X \mid x \mathrel{R} y\}$） | `_04_02_equivalence_relations_and_quotients.md` (`#def-04-02-equivalence-class`) |
| $X / R$, $X / {\sim}$ | 集合 $X$ の同値関係 $R$（$\sim$）による商集合（$\{[x]_R \mid x \in X\} \subseteq \mathcal{P}(X)$） | `_04_02_equivalence_relations_and_quotients.md` (`#def-04-02-quotient-set`) |
| $\mathbb{Z} / m\mathbb{Z}$ | 固定した $m \in \mathbb{N}$ に対する法 $m$ の剰余類集合（商集合 $\mathbb{Z} / {\equiv_m}$） | `_04_02_equivalence_relations_and_quotients.md` (`#exm-04-02-quotient-examples`) |
| $\mathcal{D}$, $\operatorname{Part}(X)$ | 集合 $X$ の分割（$\mathcal{D} \subseteq \mathcal{P}(X)$）および分割全体の集合（$\subseteq \mathcal{P}(\mathcal{P}(X))$） | `_04_02_equivalence_relations_and_quotients.md` (`#def-04-02-partition`) |
| $R_{\mathcal{D}}$ | 分割 $\mathcal{D} \in \operatorname{Part}(X)$ から誘導される同値関係（$\{(x, y) \in X \times X \mid \exists B \in \mathcal{D},\; (x \in B \land y \in B)\}$） | `_04_02_equivalence_relations_and_quotients.md` (`#prp-04-02-relation-from-partition`) |
| $\pi_R$, $\pi_\sim$, $\pi$ | 同値関係 $R$（$\sim$）に関する標準射影（$X \to X / R,\; x \mapsto [x]_R$；直積の射影 $\pi_1, \pi_2, \pi_\mu$ とは添字・文脈で区別） | `_04_03_universal_property_of_quotients.md` (`#def-04-03-canonical-projection`) |
| $\bar{f}$ | 商集合の普遍性により整合的写像 $f: X \to Y$ から誘導される写像（$\bar{f}: X / R \to Y,\; \bar{f} \circ \pi_R = f$、または商集合間では $\bar{f}: X / R \to Y / S,\; \bar{f} \circ \pi_R = \pi_S \circ f$） | `_04_03_universal_property_of_quotients.md` (`#thm-04-03-universal-property-of-quotient`) |
| $\operatorname{Map}_R(X, Y)$ | 同値関係 $R \in \operatorname{Eq}(X)$ と整合的な写像全体の集合（$\{f \in Y^X \mid R \subseteq R_f\}$） | `_04_03_universal_property_of_quotients.md` (`#cor-04-03-quotient-universal-applications`) |
| $\tilde{f}$ | 写像 $f: X \to Y$ の標準分解における全単射 $X / R_f \to \operatorname{Im}(f)$（$\tilde{f}([x]_{R_f}) = f(x)$、終域 $Y$ の $\bar{f}$ と区別） | `_04_03_universal_property_of_quotients.md` (`#thm-04-03-canonical-decomposition`) |
| $\le, \ge, <, >$, $\not\le, \not<$ | 抽象的な半順序の中置記法・逆向き記法・付随する狭義記法（$x < y \Leftrightarrow x \le y \land x \neq y$）および否定（複数順序の区別時は $\le_X, \preceq$ を併用） | `_04_04_order_relations.md` (`#def-04-04-partial-order`) |
| $\operatorname{PO}(X)$, $\operatorname{SPO}(X)$ | 集合 $X$ 上の半順序全体の集合および狭義半順序全体の集合（$\subseteq \mathcal{P}(X \times X)$） | `_04_04_order_relations.md` (`#def-04-04-partial-order`, `#def-04-04-strict-partial-order`) |
| $\le_{\mathrm{prod}}$, $\le_{\mathrm{lex}}$ | 直積集合 $X \times Y$ 上の直積順序（成分ごとの順序）および辞書式順序 | `_04_04_order_relations.md` (`#prp-04-04-induced-dual-product-orders`) |
| $\max A$, $\min A$ | 半順序集合 $(X, \le)$ の部分集合 $A \subseteq X$ の（唯一の）最大元・最小元 | `_04_04_order_relations.md` (`#thm-04-04-max-and-maximal-properties`) |
| $\operatorname{UB}_X(A)$, $\operatorname{LB}_X(A)$ | 半順序集合 $(X, \le)$ における部分集合 $A \subseteq X$ の上界全体の集合・下界全体の集合（文脈明白時は $\operatorname{UB}(A), \operatorname{LB}(A)$） | `_04_04_order_relations.md` (`#def-04-04-bounds-and-sup-inf`) |
| $\sup_X A$, $\inf_X A$ | 半順序集合 $(X, \le)$ における部分集合 $A \subseteq X$ の上限（最小上界）・下限（最大下界）（略記 $\sup A, \inf A$） | `_04_04_order_relations.md` (`#def-04-04-bounds-and-sup-inf`) |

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
| `#def-03-01-correspondence` | 対応とグラフ | `chapters/03_maps/_03_01_definition_of_maps.md` |
| `#def-03-01-map` | 写像・定義域・終域・値・値域 | `chapters/03_maps/_03_01_definition_of_maps.md` |
| `#def-03-01-basic-maps` | 代表的な写像（恒等写像・包含写像・定値写像・射影・特性関数） | `chapters/03_maps/_03_01_definition_of_maps.md` |
| `#def-03-01-restriction-and-extension` | 写像の制限と拡張 | `chapters/03_maps/_03_01_definition_of_maps.md` |
| `#def-03-01-set-of-maps` | 写像全体の集合（配置集合） | `chapters/03_maps/_03_01_definition_of_maps.md` |
| `#def-03-02-image-and-preimage` | 部分集合の像・逆像・ファイバー | `chapters/03_maps/_03_02_images_and_preimages.md` |
| `#def-03-03-composition` | 合成写像 | `chapters/03_maps/_03_03_composition_and_bijections.md` |
| `#def-03-03-injective-surjective-bijective` | 単射・全射・全単射 | `chapters/03_maps/_03_03_composition_and_bijections.md` |
| `#def-03-03-inverses` | 左逆写像・右逆写像・逆写像 | `chapters/03_maps/_03_03_composition_and_bijections.md` |
| `#def-03-04-general-cartesian-product` | 一般の直積集合 | `chapters/03_maps/_03_04_general_cartesian_products.md` |
| `#def-03-04-projection` | 一般の直積集合の射影 | `chapters/03_maps/_03_04_general_cartesian_products.md` |
| `#def-03-04-choice-function` | 選択関数（集合族・添字付き集合族） | `chapters/03_maps/_03_04_general_cartesian_products.md` |
| `#def-04-01-binary-relation` | 二項関係（台集合・中置記法） | `chapters/04_relations/_04_01_binary_relations.md` |
| `#def-04-01-special-relations` | 代表的な二項関係（対角集合・空関係・全関係・補関係） | `chapters/04_relations/_04_01_binary_relations.md` |
| `#def-04-01-relation-operations` | 逆関係・関係の合成・部分集合への制限 | `chapters/04_relations/_04_01_binary_relations.md` |
| `#def-04-01-fundamental-properties` | 反射律・対称律・反対称律・推移律（および非反射律・非対称律） | `chapters/04_relations/_04_01_binary_relations.md` |
| `#def-04-02-equivalence-relation` | 同値関係および同値関係全体の集合 $\operatorname{Eq}(X)$ | `chapters/04_relations/_04_02_equivalence_relations_and_quotients.md` |
| `#def-04-02-equivalence-class` | 同値類と代表元 | `chapters/04_relations/_04_02_equivalence_relations_and_quotients.md` |
| `#def-04-02-quotient-set` | 商集合と完全代表系 | `chapters/04_relations/_04_02_equivalence_relations_and_quotients.md` |
| `#def-04-02-partition` | 集合の分割（ブロック）および分割全体の集合 $\operatorname{Part}(X)$ | `chapters/04_relations/_04_02_equivalence_relations_and_quotients.md` |
| `#def-04-03-canonical-projection` | 標準射影（自然な射影・商写像）$\pi_R: X \to X / R$ | `chapters/04_relations/_04_03_universal_property_of_quotients.md` |
| `#def-04-04-partial-order` | 半順序（順序関係）・半順序集合（順序集合）$(X, \le)$ および $\operatorname{PO}(X)$ | `chapters/04_relations/_04_04_order_relations.md` |
| `#def-04-04-strict-partial-order` | 狭義半順序および $\operatorname{SPO}(X)$ | `chapters/04_relations/_04_04_order_relations.md` |
| `#def-04-04-total-order-and-chain` | 比較可能性・全順序（線形順序）・部分順序集合（誘導順序）・鎖（chain） | `chapters/04_relations/_04_04_order_relations.md` |
| `#def-04-04-max-min-maximal-minimal` | 最大元・最小元・極大元・極小元 | `chapters/04_relations/_04_04_order_relations.md` |
| `#def-04-04-bounds-and-sup-inf` | 上界・下界・有界性および上限（$\sup$）・下限（$\inf$） | `chapters/04_relations/_04_04_order_relations.md` |
| `#def-04-04-well-ordered-set` | 整列順序と整列集合 | `chapters/04_relations/_04_04_order_relations.md` |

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
| `#prp-03-01-map-equality` | 写像の相等条件（定義域・終域・各点での値の一致） | `#prp-01-01-biconditional-decomposition`, `#prp-02-01-inclusion-properties`, `#def-02-03-cartesian-product`, `#prp-02-03-n-tuple-equality`, `#def-03-01-map` | `chapters/03_maps/_03_01_definition_of_maps.md` |
| `#prp-03-01-restriction-properties` | 写像の制限の正当性・一意性と基本性質（$f\vert_X = f$, $(f\vert_A)\vert_B = f\vert_B$） | `#thm-01-04-inference-laws`, `#prp-02-02-inclusion-and-operations`, `#prp-02-02-subset-equivalences`, `#def-02-03-cartesian-product`, `#def-03-01-map`, `#prp-03-01-map-equality`, `#def-03-01-restriction-and-extension` | `chapters/03_maps/_03_01_definition_of_maps.md` |
| `#prp-03-01-gluing-maps` | 写像の貼り合わせ（$X = A \cup B$ 上で共通部分一致時の共通拡張の一意存在） | `#thm-01-04-inference-laws`, `#prp-02-01-inclusion-properties`, `#prp-02-01-vacuous-quantifiers`, `#def-02-02-union-intersection`, `#def-02-03-cartesian-product`, `#prp-02-03-cartesian-product-empty-and-subset`, `#def-03-01-map`, `#prp-03-01-map-equality`, `#def-03-01-restriction-and-extension`, `#prp-03-01-restriction-properties` | `chapters/03_maps/_03_01_definition_of_maps.md` |
| `#lem-03-01-map-in-ambient-set` | 写像の所在（$f \in \{X\} \times \{Y\} \times \mathcal{P}(X \times Y)$） | `#def-02-03-power-set`, `#def-02-03-cartesian-product`, `#def-02-03-finite-cartesian-product`, `#def-03-01-map` | `chapters/03_maps/_03_01_definition_of_maps.md` |
| `#prp-03-01-boundary-maps` | 空集合・単元集合に関する写像全体の集合（空写像の一意存在、$X \neq \emptyset$ のとき $\emptyset^X = \emptyset$、$\{b\}^X = \{c_b\}$） | `#thm-01-04-inference-laws`, `#def-02-01-set-equality`, `#prp-02-01-inclusion-properties`, `#def-02-01-empty-set`, `#prp-02-01-empty-set-properties`, `#prp-02-01-vacuous-quantifiers`, `#prp-02-03-cartesian-product-empty-and-subset`, `#def-03-01-map`, `#prp-03-01-map-equality`, `#def-03-01-basic-maps`, `#def-03-01-set-of-maps` | `chapters/03_maps/_03_01_definition_of_maps.md` |
| `#prp-03-02-basic-properties` | 像と逆像の基本性質（境界値・$\operatorname{Im}(f) = f(X)$・単元集合・単調性・空集合判定） | `#prp-01-01-biconditional-decomposition`, `#thm-01-02-contrapositive`, `#thm-01-04-inference-laws`, `#def-02-01-set-equality`, `#prp-02-01-inclusion-properties`, `#def-02-01-empty-set`, `#prp-02-01-empty-set-properties`, `#prp-02-01-vacuous-quantifiers`, `#def-02-02-union-intersection`, `#def-03-01-map`, `#def-03-02-image-and-preimage` | `chapters/03_maps/_03_02_images_and_preimages.md` |
| `#thm-03-02-preimage-operations` | 逆像と集合演算の整合性（一般の和集合・共通部分・差集合・補集合の等式） | `#thm-01-02-contrapositive`, `#thm-01-04-inference-laws`, `#def-02-01-set-equality`, `#prp-02-01-inclusion-properties`, `#prp-02-01-vacuous-quantifiers`, `#def-02-02-difference`, `#def-02-02-universal-and-complement`, `#prp-02-02-inclusion-and-operations`, `#def-02-04-general-union-intersection`, `#prp-02-04-empty-index`, `#prp-02-04-basic-properties`, `#def-03-02-image-and-preimage`, `#prp-03-02-basic-properties` | `chapters/03_maps/_03_02_images_and_preimages.md` |
| `#thm-03-02-image-operations` | 像と集合演算の関係（一般の和集合の等式、一般の共通部分（$\Lambda \neq \emptyset$ または全体集合固定時）・差集合の一方向包含） | `#thm-01-04-inference-laws`, `#prp-02-01-inclusion-properties`, `#def-02-02-difference`, `#def-02-04-general-union-intersection`, `#prp-02-04-empty-index`, `#prp-02-04-basic-properties`, `#def-03-02-image-and-preimage`, `#prp-03-02-basic-properties` | `chapters/03_maps/_03_02_images_and_preimages.md` |
| `#prp-03-02-round-trip` | 像と逆像の往復関係（$A \subseteq f^{-1}(f(A))$、$f(f^{-1}(B)) = B \cap \operatorname{Im}(f) \subseteq B$）と随伴的特徴づけ（$f(A) \subseteq B \Leftrightarrow A \subseteq f^{-1}(B)$） | `#prp-01-01-biconditional-decomposition`, `#prp-02-01-inclusion-properties`, `#def-02-02-union-intersection`, `#prp-02-02-inclusion-and-operations`, `#def-03-01-map`, `#def-03-02-image-and-preimage`, `#prp-03-02-basic-properties` | `chapters/03_maps/_03_02_images_and_preimages.md` |
| `#cor-03-02-iterated-and-projection` | 像と逆像の交互適用（3回目と1回目の結果の一致）および集合の射影公式（$f(A \cap f^{-1}(B)) = f(A) \cap B$） | `#prp-02-01-inclusion-properties`, `#def-02-02-union-intersection`, `#prp-02-02-inclusion-and-operations`, `#def-03-02-image-and-preimage`, `#prp-03-02-basic-properties`, `#thm-03-02-image-operations`, `#prp-03-02-round-trip` | `chapters/03_maps/_03_02_images_and_preimages.md` |
| `#prp-03-03-composition-basic` | 合成写像の正当性・結合法則・恒等写像との単位律・包含写像による制限の表示（$f\vert_A = f \circ \iota$） | `#prp-02-01-vacuous-quantifiers`, `#def-03-01-correspondence`, `#def-03-01-map`, `#prp-03-01-map-equality`, `#def-03-01-basic-maps`, `#prp-03-01-restriction-properties`, `#def-03-03-composition` | `chapters/03_maps/_03_03_composition_and_bijections.md` |
| `#prp-03-03-composition-image-preimage` | 合成写像による像と逆像（$(g \circ f)(A) = g(f(A))$、$(g \circ f)^{-1}(C) = f^{-1}(g^{-1}(C))$） | `#def-02-01-set-equality`, `#prp-02-01-inclusion-properties`, `#def-03-02-image-and-preimage`, `#prp-03-02-basic-properties`, `#prp-03-03-composition-basic` | `chapters/03_maps/_03_03_composition_and_bijections.md` |
| `#prp-03-03-fiber-characterization` | 値域・ファイバー・一意存在による単射・全射・全単射の特徴づけ | `#prp-01-01-biconditional-decomposition`, `#def-01-03-unique-existence`, `#def-02-01-set-equality`, `#prp-02-01-inclusion-properties`, `#def-02-01-empty-set`, `#def-03-01-map`, `#def-03-02-image-and-preimage`, `#def-03-03-injective-surjective-bijective` | `chapters/03_maps/_03_03_composition_and_bijections.md` |
| `#thm-03-03-composition-inj-surj` | 合成写像と単射・全射・全単射の関係（保存則および $g \circ f$ からの判定） | `#def-03-01-map`, `#prp-03-03-composition-basic`, `#def-03-03-injective-surjective-bijective` | `chapters/03_maps/_03_03_composition_and_bijections.md` |
| `#prp-03-03-image-preimage-characterization` | 像・逆像・補集合による単射・全射・全単射の特徴づけ | `#thm-01-04-inference-laws`, `#prp-02-01-inclusion-properties`, `#def-02-01-empty-set`, `#def-02-02-difference`, `#def-02-02-universal-and-complement`, `#thm-02-02-basic-laws`, `#def-02-04-general-union-intersection`, `#def-03-02-image-and-preimage`, `#prp-03-02-basic-properties`, `#thm-03-02-image-operations`, `#prp-03-02-round-trip`, `#def-03-03-injective-surjective-bijective`, `#prp-03-03-fiber-characterization` | `chapters/03_maps/_03_03_composition_and_bijections.md` |
| `#prp-03-03-one-sided-inverses` | 片側逆写像と単射・全射（左逆存在 $\Rightarrow$ 単射、$X \neq \emptyset$ かつ単射 $\Rightarrow$ 左逆存在、右逆存在 $\Rightarrow$ 全射）、左右逆写像の一致と一意性 | `#def-02-01-empty-set`, `#thm-02-02-basic-laws`, `#def-03-01-map`, `#prp-03-01-map-equality`, `#def-03-01-basic-maps`, `#prp-03-01-restriction-properties`, `#prp-03-01-gluing-maps`, `#prp-03-03-composition-basic`, `#thm-03-03-composition-inj-surj`, `#def-03-03-inverses` | `chapters/03_maps/_03_03_composition_and_bijections.md` |
| `#thm-03-03-inverse-existence-uniqueness` | 逆写像の存在と一意性（可逆 $\Leftrightarrow$ 全単射、グラフ反転、$y = f(x) \Leftrightarrow x = f^{-1}(y)$） | `#def-03-01-map`, `#prp-03-01-map-equality`, `#prp-03-03-composition-basic`, `#prp-03-03-fiber-characterization`, `#def-03-03-inverses`, `#prp-03-03-one-sided-inverses` | `chapters/03_maps/_03_03_composition_and_bijections.md` |
| `#prp-03-03-inverse-properties` | 逆写像の基本性質（$(\mathrm{id}_X)^{-1} = \mathrm{id}_X$, $(f^{-1})^{-1} = f$, $(g \circ f)^{-1} = f^{-1} \circ g^{-1}$）および逆像記法との整合性 | `#def-02-01-set-equality`, `#def-03-02-image-and-preimage`, `#prp-03-02-basic-properties`, `#prp-03-03-composition-basic`, `#def-03-03-inverses`, `#thm-03-03-inverse-existence-uniqueness` | `chapters/03_maps/_03_03_composition_and_bijections.md` |
| `#prp-03-04-basic-properties` | 一般の直積集合の基本性質（相等条件・空積・空因子時の空集合（一方向）・定数族と $Y^\Lambda$（$\Lambda \neq \emptyset$ で一致）・2.3節有限直積との全単射） | `#thm-01-02-contrapositive`, `#thm-01-03-quantifier-negation`, `#thm-01-04-inference-laws`, `#def-02-01-set-equality`, `#def-02-01-empty-set`, `#prp-02-01-vacuous-quantifiers`, `#def-02-03-finite-cartesian-product`, `#prp-02-03-n-tuple-equality`, `#cor-02-03-finite-product-empty`, `#def-02-04-general-union-intersection`, `#prp-02-04-empty-index`, `#prp-02-04-basic-properties`, `#def-03-01-map`, `#prp-03-01-map-equality`, `#prp-03-01-boundary-maps`, `#thm-03-03-inverse-existence-uniqueness`, `#def-03-04-general-cartesian-product` | `chapters/03_maps/_03_04_general_cartesian_products.md` |
| `#prp-03-04-projection-surjectivity` | 射影の全射性と直積の非空性（$P \neq \emptyset \Rightarrow \forall \mu \in \Lambda,\; \pi_\mu$ は全射；$\exists \mu_0 \in \Lambda,\; (A_{\mu_0} \neq \emptyset \land \pi_{\mu_0} \text{ は全射}) \Rightarrow P \neq \emptyset$） | `#thm-01-02-basic-laws`, `#thm-01-04-inference-laws`, `#def-02-01-empty-set`, `#prp-02-01-vacuous-quantifiers`, `#thm-02-02-basic-laws`, `#prp-02-04-basic-properties`, `#def-03-01-basic-maps`, `#def-03-01-restriction-and-extension`, `#prp-03-01-restriction-properties`, `#prp-03-01-gluing-maps`, `#def-03-03-injective-surjective-bijective`, `#def-03-04-general-cartesian-product`, `#def-03-04-projection` | `chapters/03_maps/_03_04_general_cartesian_products.md` |
| `#thm-03-04-universal-property` | 一般の直積集合の普遍性（$\forall \lambda,\; \pi_\lambda \circ f = f_\lambda$ を満たす写像 $f: W \to \prod A_\lambda$ の一意存在） | `#prp-02-01-vacuous-quantifiers`, `#prp-02-04-basic-properties`, `#def-03-01-map`, `#prp-03-01-map-equality`, `#prp-03-03-composition-basic`, `#def-03-04-general-cartesian-product`, `#prp-03-04-basic-properties`, `#def-03-04-projection` | `chapters/03_maps/_03_04_general_cartesian_products.md` |
| `#cor-03-04-product-maps-and-decomposition` | 写像空間の分解（$(\prod A_\lambda)^W \to \prod A_\lambda^W$ の全単射）および写像族の直積 $\prod g_\lambda$（単射・全単射の保存と単調性） | `#def-02-04-general-union-intersection`, `#def-03-01-basic-maps`, `#prp-03-03-composition-basic`, `#def-03-03-injective-surjective-bijective`, `#prp-03-03-fiber-characterization`, `#thm-03-03-inverse-existence-uniqueness`, `#def-03-04-general-cartesian-product`, `#prp-03-04-basic-properties`, `#def-03-04-projection`, `#thm-03-04-universal-property` | `chapters/03_maps/_03_04_general_cartesian_products.md` |
| `#prp-03-04-choice-function-and-sections` | 選択関数・一般の直積・全射の右逆写像の対応（空でない有限個の集合 $A_1, \dots, A_n$（$n \in \mathbb{N}$）の直積の非空性、任意写像 $f$ の右逆写像全体 $= \prod_{y \in Y} f^{-1}(\{y\})$ 等） | `#thm-01-04-inference-laws`, `#def-02-01-set-equality`, `#prp-02-01-inclusion-properties`, `#prp-02-01-empty-set-properties`, `#cor-02-03-finite-product-empty`, `#def-02-04-general-union-intersection`, `#prp-02-04-empty-index`, `#prp-02-04-basic-properties`, `#prp-03-01-map-equality`, `#def-03-01-basic-maps`, `#def-03-02-image-and-preimage`, `#prp-03-03-composition-basic`, `#prp-03-03-fiber-characterization`, `#def-03-03-inverses`, `#def-03-04-general-cartesian-product`, `#prp-03-04-basic-properties`, `#def-03-04-choice-function` | `chapters/03_maps/_03_04_general_cartesian_products.md` |
| `#prp-04-01-relation-operation-properties` | 逆関係・関係の合成・制限の基本性質（対合律・結合法則・単位律・反準同型律・単調性・制限法則・写像グラフとの整合性） | `#thm-01-02-basic-laws`, `#def-02-01-set-equality`, `#prp-02-01-inclusion-properties`, `#def-02-01-empty-set`, `#thm-02-02-basic-laws`, `#prp-02-02-subset-equivalences`, `#prp-02-03-cartesian-product-empty-and-subset`, `#def-03-01-map`, `#def-03-01-basic-maps`, `#def-03-03-composition`, `#prp-03-03-composition-basic`, `#thm-03-03-inverse-existence-uniqueness`, `#def-04-01-special-relations`, `#def-04-01-relation-operations` | `chapters/04_relations/_04_01_binary_relations.md` |
| `#thm-04-01-set-theoretic-characterization` | 二項関係の基本性質の集合論的特徴づけ（$\Delta_X \subseteq R$, $R^{-1} = R$, $R \cap R^{-1} \subseteq \Delta_X$, $R \circ R \subseteq R$, 非反射律・非対称律） | `#thm-01-02-implication-laws`, `#thm-01-03-quantifier-negation`, `#thm-01-04-inference-laws`, `#def-02-01-set-equality`, `#def-02-01-subset`, `#prp-02-01-inclusion-properties`, `#def-02-01-empty-set`, `#prp-02-01-empty-set-properties`, `#def-02-02-union-intersection`, `#thm-02-02-basic-laws`, `#prp-02-02-subset-equivalences`, `#def-04-01-special-relations`, `#def-04-01-relation-operations`, `#prp-04-01-relation-operation-properties`, `#def-04-01-fundamental-properties` | `chapters/04_relations/_04_01_binary_relations.md` |
| `#cor-04-01-symmetric-and-antisymmetric` | 対称律と反対称律が両立する関係（対称かつ反対称 $\Leftrightarrow R \subseteq \Delta_X \Rightarrow$ 推移的；反射かつ対称かつ反対称 $\Leftrightarrow R = \Delta_X$） | `#prp-02-01-inclusion-properties`, `#thm-02-02-basic-laws`, `#prp-02-02-inclusion-and-operations`, `#prp-04-01-relation-operation-properties`, `#thm-04-01-set-theoretic-characterization` | `chapters/04_relations/_04_01_binary_relations.md` |
| `#prp-04-01-preservation-of-properties` | 基本性質の保存則（逆関係 $R^{-1}$・部分集合への制限 $R\vert_A$・空でない族の共通部分 $\bigcap_{\lambda \in \Lambda} R_\lambda$） | `#def-02-01-empty-set`, `#prp-02-02-inclusion-and-operations`, `#def-02-04-general-union-intersection`, `#prp-02-04-basic-properties`, `#def-04-01-relation-operations`, `#prp-04-01-relation-operation-properties`, `#def-04-01-fundamental-properties`, `#thm-04-01-set-theoretic-characterization` | `chapters/04_relations/_04_01_binary_relations.md` |
| `#prp-04-02-equivalence-basic-constructions` | 同値関係の基本構成と保存則（最小・最大、制限、共通部分、写像による引き戻し・核同値関係 $R_f$、同値閉包 $\overline{R}$ の存在と一意性） | `#prp-02-01-inclusion-properties`, `#prp-02-04-basic-properties`, `#def-04-01-binary-relation`, `#def-04-01-special-relations`, `#def-04-01-relation-operations`, `#prp-04-01-relation-operation-properties`, `#thm-04-01-set-theoretic-characterization`, `#prp-04-01-preservation-of-properties`, `#def-04-02-equivalence-relation` | `chapters/04_relations/_04_02_equivalence_relations_and_quotients.md` |
| `#thm-04-02-equivalence-class-properties` | 同値類の基本定理（非空性、相等と関係の同値性、交わりの有無による二者択一、全体の被覆） | `#thm-01-02-contrapositive`, `#prp-02-01-inclusion-properties`, `#def-02-01-empty-set`, `#def-02-02-union-intersection`, `#def-02-04-general-union-intersection`, `#prp-02-04-empty-index`, `#prp-02-04-basic-properties`, `#def-04-02-equivalence-relation`, `#def-04-02-equivalence-class` | `chapters/04_relations/_04_02_equivalence_relations_and_quotients.md` |
| `#cor-04-02-quotient-is-partition` | 商集合の分割性（$X / R \in \operatorname{Part}(X)$）および写像の核同値関係によるファイバー分解（$[x]_{R_f} = f^{-1}(\{f(x)\})$） | `#def-02-01-set-equality`, `#def-03-01-map`, `#def-03-02-image-and-preimage`, `#prp-04-02-equivalence-basic-constructions`, `#def-04-02-equivalence-class`, `#thm-04-02-equivalence-class-properties`, `#def-04-02-quotient-set`, `#def-04-02-partition` | `chapters/04_relations/_04_02_equivalence_relations_and_quotients.md` |
| `#prp-04-02-relation-from-partition` | 分割から誘導される同値関係 $R_{\mathcal{D}}$（同値性・$[x]_{R_{\mathcal{D}}} = B$・$X / R_{\mathcal{D}} = \mathcal{D}$） | `#thm-01-02-basic-laws`, `#def-04-02-equivalence-relation`, `#def-04-02-equivalence-class`, `#def-04-02-quotient-set`, `#def-04-02-partition` | `chapters/04_relations/_04_02_equivalence_relations_and_quotients.md` |
| `#thm-04-02-equivalence-partition-bijection` | 同値関係と分割の基本定理（$\Phi: \operatorname{Eq}(X) \to \operatorname{Part}(X)$ と $\Psi: \operatorname{Part}(X) \to \operatorname{Eq}(X)$ が互いに逆写像をなす全単射であること） | `#prp-03-01-map-equality`, `#thm-03-03-inverse-existence-uniqueness`, `#def-04-02-equivalence-relation`, `#def-04-02-equivalence-class`, `#thm-04-02-equivalence-class-properties`, `#def-04-02-partition`, `#cor-04-02-quotient-is-partition`, `#prp-04-02-relation-from-partition` | `chapters/04_relations/_04_02_equivalence_relations_and_quotients.md` |
| `#prp-04-02-refinement` | 同値関係の包含と分割の細分（$R_1 \subseteq R_2 \Leftrightarrow \forall x,\; [x]_{R_1} \subseteq [x]_{R_2} \Leftrightarrow$ 細分、およびブロックの和集合分解） | `#prp-02-04-basic-properties`, `#def-04-02-equivalence-relation`, `#def-04-02-equivalence-class`, `#thm-04-02-equivalence-class-properties`, `#def-04-02-quotient-set`, `#def-04-02-partition` | `chapters/04_relations/_04_02_equivalence_relations_and_quotients.md` |
| `#prp-04-03-canonical-projection-properties` | 標準射影の基本性質（全射性、$R_{\pi_R} = R$ とファイバー、単射条件 $R = \Delta_X$、右逆写像・選択関数・完全代表系の対応） | `#def-02-01-set-equality`, `#prp-02-01-inclusion-properties`, `#def-03-01-map`, `#prp-03-01-map-equality`, `#def-03-03-injective-surjective-bijective`, `#def-03-03-inverses`, `#def-03-04-choice-function`, `#prp-03-04-choice-function-and-sections`, `#prp-04-02-equivalence-basic-constructions`, `#thm-04-02-equivalence-class-properties`, `#def-04-02-quotient-set`, `#def-04-02-partition`, `#cor-04-02-quotient-is-partition`, `#def-04-03-canonical-projection` | `chapters/04_relations/_04_03_universal_property_of_quotients.md` |
| `#thm-04-03-universal-property-of-quotient` | 商集合の普遍性・商集合からの写像の誘導定理（$R \subseteq R_f \Leftrightarrow \exists! \bar{f},\; \bar{f} \circ \pi_R = f$、および値域・全射・単射・全単射の特徴づけ） | `#def-02-01-set-equality`, `#def-02-01-subset`, `#prp-02-01-inclusion-properties`, `#def-03-01-map`, `#prp-03-01-map-equality`, `#prp-03-03-composition-image-preimage`, `#def-03-03-injective-surjective-bijective`, `#prp-03-03-fiber-characterization`, `#thm-04-02-equivalence-class-properties`, `#def-04-02-quotient-set`, `#def-04-03-canonical-projection`, `#prp-04-03-canonical-projection-properties` | `chapters/04_relations/_04_03_universal_property_of_quotients.md` |
| `#cor-04-03-quotient-universal-applications` | 商集合の普遍性の応用（$Y^{X/R} \to \operatorname{Map}_R(X, Y)$ の全単射、商集合間の誘導写像、細分による標準的全射、普遍性による商集合の全単射を除いた一意性） | `#prp-03-03-composition-basic`, `#prp-03-03-fiber-characterization`, `#thm-03-03-composition-inj-surj`, `#thm-03-03-inverse-existence-uniqueness`, `#prp-04-02-equivalence-basic-constructions`, `#thm-04-02-equivalence-class-properties`, `#prp-04-02-refinement`, `#prp-04-03-canonical-projection-properties`, `#thm-04-03-universal-property-of-quotient` | `chapters/04_relations/_04_03_universal_property_of_quotients.md` |
| `#thm-04-03-canonical-decomposition` | 写像の標準分解定理（任意の写像 $f: X \to Y$ の $f = \iota \circ \tilde{f} \circ \pi_{R_f}$ への一意分解：全射・全単射・単射） | `#def-03-01-map`, `#prp-03-01-map-equality`, `#def-03-01-basic-maps`, `#prp-03-03-composition-basic`, `#prp-04-02-equivalence-basic-constructions`, `#def-04-03-canonical-projection`, `#prp-04-03-canonical-projection-properties`, `#thm-04-03-universal-property-of-quotient` | `chapters/04_relations/_04_03_universal_property_of_quotients.md` |
| `#prp-04-03-uniqueness-of-decomposition` | 全射・単射分解の本質的一意性（$f = j \circ p$ に対し $R_p = R_f, \operatorname{Im}(j) = \operatorname{Im}(f)$、および $\phi \circ \pi_{R_f} = p \land j \circ \phi = \iota \circ \tilde{f}$ を満たす全単射 $\phi: X / R_f \to Z$ と $\psi \circ p = \tilde{f} \circ \pi_{R_f} \land \iota \circ \psi = j$ を満たす全単射 $\psi: Z \to \operatorname{Im}(f)$ の一意存在） | `#def-02-01-set-equality`, `#def-03-01-map`, `#prp-03-01-map-equality`, `#prp-03-02-basic-properties`, `#prp-03-03-composition-image-preimage`, `#prp-03-03-fiber-characterization`, `#thm-03-03-composition-inj-surj`, `#thm-03-03-inverse-existence-uniqueness`, `#thm-04-03-universal-property-of-quotient`, `#thm-04-03-canonical-decomposition` | `chapters/04_relations/_04_03_universal_property_of_quotients.md` |
| `#prp-04-04-weak-strict-correspondence` | 広義半順序と狭義半順序の一対一対応（狭義半順序の非対称性、および $\Phi(R) = R \setminus \Delta_X$ と $\Psi(S) = S \cup \Delta_X$ が互いに逆写像をなす全単射であること） | `#thm-01-04-inference-laws`, `#def-02-01-set-equality`, `#def-02-02-difference`, `#thm-02-02-basic-laws`, `#prp-02-02-inclusion-and-operations`, `#prp-02-02-subset-equivalences`, `#prp-03-01-map-equality`, `#thm-03-03-inverse-existence-uniqueness`, `#def-04-01-special-relations`, `#thm-04-01-set-theoretic-characterization`, `#def-04-04-partial-order`, `#def-04-04-strict-partial-order` | `chapters/04_relations/_04_04_order_relations.md` |
| `#prp-04-04-induced-dual-product-orders` | 順序の基本構成と保存則（部分順序集合・逆順序/双対順序・直積順序 $\le_{\mathrm{prod}}$・辞書式順序 $\le_{\mathrm{lex}}$ の半順序性と全順序性） | `#thm-01-02-basic-laws`, `#thm-02-03-ordered-pair-equality`, `#def-04-01-relation-operations`, `#prp-04-01-preservation-of-properties`, `#def-04-04-partial-order`, `#prp-04-04-weak-strict-correspondence`, `#def-04-04-total-order-and-chain` | `chapters/04_relations/_04_04_order_relations.md` |
| `#thm-04-04-max-and-maximal-properties` | 最大元・最小元・極大元・極小元の基本性質（双対原理、最大・最小の一意性、最大 $\Rightarrow$ 唯一の極大、全順序での一致、空でない有限部分集合での極大・極小元の存在） | `#thm-01-02-basic-laws`, `#thm-01-04-inference-laws`, `#prp-01-04-mathematical-induction`, `#def-04-04-total-order-and-chain`, `#prp-04-04-induced-dual-product-orders`, `#def-04-04-max-min-maximal-minimal` | `chapters/04_relations/_04_04_order_relations.md` |
| `#prp-04-04-sup-inf-properties` | 上限・下限の基本性質とべき集合における特徴づけ（一意性と双対性、最大・最小元との関係、単調性、空集合の境界挙動 $\sup \emptyset = \min X, \inf \emptyset = \max X$、べき集合での $\sup = \bigcup, \inf = \bigcap$） | `#prp-02-01-vacuous-quantifiers`, `#prp-02-04-empty-index`, `#prp-02-04-basic-properties`, `#thm-04-04-max-and-maximal-properties`, `#def-04-04-bounds-and-sup-inf` | `chapters/04_relations/_04_04_order_relations.md` |
| `#prp-04-04-well-ordered-basic` | 整列集合の基本性質（整列 $\Rightarrow$ 全順序、部分集合への遺伝、空集合および有限全順序集合の整列性） | `#prp-02-01-inclusion-properties`, `#prp-04-04-induced-dual-product-orders`, `#thm-04-04-max-and-maximal-properties`, `#def-04-04-well-ordered-set` | `chapters/04_relations/_04_04_order_relations.md` |
| `#thm-04-04-transfinite-induction` | 整列集合上の超限帰納法の原理（任意の $x \in X$ に対し $(\forall y \in X,\; y < x \Rightarrow y \in A) \Rightarrow x \in A$ ならば $A = X$） | `#thm-01-04-inference-laws`, `#prp-02-02-subset-equivalences`, `#def-04-04-well-ordered-set` | `chapters/04_relations/_04_04_order_relations.md` |
| `#thm-04-04-natural-numbers-well-ordering` | 自然数 $\mathbb{N}$ の整列性と数学的帰納法・累積帰納法の同値性（1.4 節・3.4 節の回収） | `#thm-01-02-contrapositive`, `#thm-01-04-inference-laws`, `#prp-01-04-mathematical-induction`, `#thm-01-04-strong-induction`, `#def-04-04-well-ordered-set` | `chapters/04_relations/_04_04_order_relations.md` |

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
| 添字付き集合族の表記 | 単なる集合 $\{A_\lambda \mid \lambda \in \Lambda\}$ との混同を避けるため $(A_\lambda)_{\lambda \in \Lambda}$ で統一する（写像としての厳密位置づけは 3.1 節で回収済み） | `chapters/02_sets/_02_04_indexed_families.md` |
| 空な添字集合の共通部分 | 全体集合を固定しない場合は $\Lambda \neq \emptyset$ を課し、全体集合 $U$ を固定した場合は $\bigcap_{\lambda \in \emptyset} A_\lambda = U$ とする | `chapters/02_sets/_02_04_indexed_families.md` |
| 対ごとに互いに素 | 相異なる任意の添字 $\lambda \neq \mu$ で $A_\lambda \cap A_\mu = \emptyset$ となることを「対ごとに互いに素（pairwise disjoint）」で統一し、$\bigcap_{\lambda \in \Lambda} A_\lambda = \emptyset$ と区別する（0・1添字では前者は空虚な真、ちょうど2添字では同値、3添字以上では前者が真に強い） | `chapters/02_sets/_02_04_indexed_families.md` |
| 開区間と順序対の記法 | 実数の開区間 $(a, b)$ と順序対 $(a, b)$ は同一の丸括弧記法を用いるため文脈で区別する | `chapters/02_sets/_02_04_indexed_families.md` |
| 継承的集合 | $1 \in H$ かつ $\forall x \in \mathbb{R},\; (x \in H \Rightarrow x + 1 \in H)$ を満たす部分集合 $H \subseteq \mathbb{R}$ を「継承的集合（帰納的集合）」と呼ぶ（2.4 節コラム。最小の継承的集合は $\mathbb{N}_0$ との混同を避け $H_0$ と表記） | `chapters/02_sets/_02_04_indexed_families.md` |
| 写像の三つ組定義 | 終域の区別を厳密に保つため、写像は順序 $3$ 組 $f = (X, Y, G_f)$（$G_f \subseteq X \times Y$）として定義する | `chapters/03_maps/_03_01_definition_of_maps.md` |
| 矢印 $\to$ と $\mapsto$ の使い分け | 集合間の写像には $f: X \to Y$、元から値への対応には $x \mapsto f(x)$ を用いる | `chapters/03_maps/_03_01_definition_of_maps.md` |
| 終域と値域の区別 | 終域 $\operatorname{cod}(f) = Y$ と値域 $\operatorname{Im}(f) = \{f(x) \mid x \in X\} \subseteq Y$ を厳密に区別する（一般の部分集合の像 $f(A)$ は 3.2 節で定義し、$f(X) = \operatorname{Im}(f)$ を回収済み） | `chapters/03_maps/_03_01_definition_of_maps.md` |
| well-defined 性 | 規則による定義が全域性（終域への所属）と一価性（表示非依存性）を満たし矛盾なく写像を定めること（商集合上の本格的扱いは 4.3 節で回収済み） | `chapters/03_maps/_03_01_definition_of_maps.md` |
| 写像全体の集合の表記 | 指数記法 $Y^X$ を基本表記とし、定義域・終域の向きを明示したい場面では $\operatorname{Map}(X, Y)$ も併用する | `chapters/03_maps/_03_01_definition_of_maps.md` |
| 空写像 | 空集合 $\emptyset$ から任意の集合 $Y$ への唯一の写像 $(\emptyset, Y, \emptyset) \in Y^\emptyset$ を「空写像（empty map）」と呼ぶ | `chapters/03_maps/_03_01_definition_of_maps.md` |
| 部分集合の像と逆像の表記 | 像は $f(A)$、逆像は $f^{-1}(B)$ で統一する。逆像は逆写像の存在を仮定せず任意の写像に対し定義される（元と部分集合の記法衝突時は文脈を明示する） | `chapters/03_maps/_03_02_images_and_preimages.md` |
| 1点の逆像（ファイバー） | 逆写像の値との混同を避けるため、1点 $y \in Y$ の逆像は原則として波括弧を明示した $f^{-1}(\{y\})$ を用いる | `chapters/03_maps/_03_02_images_and_preimages.md` |
| 合成写像の適用順序と定義条件 | $g \circ f$ は右側の $f$ を先に適用する（$(g \circ f)(x) = g(f(x))$）。三つ組定義に基づき $\operatorname{cod}(f) = \operatorname{dom}(g)$ を合成の原則条件とする | `chapters/03_maps/_03_03_composition_and_bijections.md` |
| 可換図式 | 同じ始点から同じ終点へ至る複数経路の合成写像が一致することを視覚化する補助図式として用いる（圏論の厳密定義には立ち入らない） | `chapters/03_maps/_03_03_composition_and_bijections.md` |
| 単射・全射・全単射の用語統一 | 「一対一」の曖昧さを避けるため、本書では「単射」「全射」「全単射」で統一する | `chapters/03_maps/_03_03_composition_and_bijections.md` |
| 逆写像と逆像の記法整合性 | 全単射 $f$ に対し、逆写像 $f^{-1}: Y \to X$ による像は 3.2 節の逆像 $f^{-1}(B)$ と一致し、$f^{-1}(\{y\}) = \{f^{-1}(y)\}$ が成り立つ（3.2 節の記法との整合性を回収済み） | `chapters/03_maps/_03_03_composition_and_bijections.md` |
| 一般の直積集合と終域の固定 | $\prod_{\lambda \in \Lambda} A_\lambda$ は配置集合 $(\bigcup_{\lambda \in \Lambda} A_\lambda)^\Lambda$ の部分集合として定義し、外的な全体集合に依存させない。三つ組定義のもと、定数族では $\Lambda \neq \emptyset$ で厳密に $Y^\Lambda$ に一致し、2.3 節の有限直積とは自然な全単射で対応する | `chapters/03_maps/_03_04_general_cartesian_products.md` |
| 空積 | $\Lambda = \emptyset$ の一般の直積 $\prod_{\lambda \in \emptyset} A_\lambda = \{(\emptyset, \emptyset, \emptyset)\}$ は空写像ただ1つからなる単元集合となる | `chapters/03_maps/_03_04_general_cartesian_products.md` |
| 一般の射影 | $\prod_{\lambda \in \Lambda} A_\lambda$ から第 $\mu$ 成分を取り出す写像 $\pi_\mu: \prod_{\lambda \in \Lambda} A_\lambda \to A_\mu$（$x \mapsto x(\mu)$）。$\Lambda = \{1, 2\}$ では 3.1 節の $\pi_1, \pi_2$ と全単射を介して可換に一致する | `chapters/03_maps/_03_04_general_cartesian_products.md` |
| 選択関数の2定式化 | 集合族 $\mathcal{F}$（$\emptyset \notin \mathcal{F}$）上の写像 $c: \mathcal{F} \to \bigcup \mathcal{F}$（$\forall A \in \mathcal{F},\; c(A) \in A$）および添字付き集合族 $(A_\lambda)_{\lambda \in \Lambda}$ 上の写像 $x \in \prod_{\lambda \in \Lambda} A_\lambda$ の両者を定義し、前者は $\prod_{A \in \mathcal{F}} A$ と一致することを明記する | `chapters/03_maps/_03_04_general_cartesian_products.md` |
| 二項関係の台集合と中置記法 | 集合 $X$ 上の二項関係を $R \subseteq X \times X$ と定義し、中置記法は $x \mathrel{R} y$（否定は $x \not R y$）で統一する。反射律・補関係は台集合 $X$ に依存するため、台集合を常に明示する（陽に区別するときは $(X, R)$） | `chapters/04_relations/_04_01_binary_relations.md` |
| 関係の合成の向き | 合成写像 $g \circ f$ と整合させ、$S \circ R$ は右側 $R$ を先にたどり左側 $S$ を次にたどる向き（$G_{g \circ f} = G_g \circ G_f$）で統一する | `chapters/04_relations/_04_01_binary_relations.md` |
| 反対称律・非対称律・非反射律の区別 | 反対称律は $x \neq y$ の双方向矢印のみ禁止（自己ループ可）、非対称律は $x = y$ を含むすべての逆向き矢印を禁止（非反射的かつ反対称的と同値）として厳密に区別する | `chapters/04_relations/_04_01_binary_relations.md` |
| 論理的同値 $\equiv$ と整数の合同 $\equiv_m$ の区別 | 1.2 節の論理的同値 $A \equiv B$ と、$\mathbb{Z}$ 上の法 $m$ の合同関係 $a \equiv_m b$（慣用表記 $a \equiv b \pmod{m}$）は同じ $\equiv$ 記号を用いるため、法 $m$ の明示（下付き添字 $\equiv_m$ または $\pmod{m}$）によって明確に区別する | `chapters/04_relations/_04_01_binary_relations.md` |
| 同値類と商集合の記法 | 同値類は $[x]_R$・$[x]_\sim$（文脈明白時は $[x]$、法 $m$ では $[a]_m$）、商集合は $X / R$・$X / {\sim}$（法 $m$ の剰余類集合は $\mathbb{Z} / m\mathbb{Z}$）で統一する | `chapters/04_relations/_04_02_equivalence_relations_and_quotients.md` |
| 分割の記号とブロック | べき集合 $\mathcal{P}(X)$ との衝突を避けるため、集合の分割には $\mathcal{D} \subseteq \mathcal{P}(X)$、分割全体の集合には $\operatorname{Part}(X)$、同値関係全体の集合には $\operatorname{Eq}(X)$ を用いる。分割の各元を「ブロック」と呼ぶ | `chapters/04_relations/_04_02_equivalence_relations_and_quotients.md` |
| 核同値関係とファイバー分解 | 写像 $f: X \to Y$ に対し $x_1 \sim_f x_2 \Leftrightarrow f(x_1) = f(x_2)$ で定まる同値関係 $R_f$ を「核同値関係」と呼び、$[x]_{R_f} = f^{-1}(\{f(x)\})$ により $X / R_f$ が空でないファイバーからなる定義域 $X$ の分割を与える（4.3 節の標準分解へ接続） | `chapters/04_relations/_04_02_equivalence_relations_and_quotients.md` |
| 完全代表系と選択公理 | 各同値類からちょうど1元ずつ含む部分集合 $S \subseteq X$ を「完全代表系」と呼ぶ。一般の商集合に対する存在は第6章の選択公理に譲る | `chapters/04_relations/_04_02_equivalence_relations_and_quotients.md` |
| 分割の細分 | 分割 $X / R_1$ の各ブロックが $X / R_2$ のあるブロックに含まれるとき（$R_1 \subseteq R_2$ と同値）、$X / R_1$ を $X / R_2$ の「細分（refinement）」と呼ぶ | `chapters/04_relations/_04_02_equivalence_relations_and_quotients.md` |
| 標準射影と直積の射影の区別 | 同値関係 $R$（$\sim$）に対する標準射影は $\pi_R$（$\pi_\sim$、文脈明白時は $\pi$）で表記し、直積の射影 $\pi_1, \pi_2, \pi_\mu$ と添字・文脈で区別する | `chapters/04_relations/_04_03_universal_property_of_quotients.md` |
| 整合的（compatible）と well-defined 性 | 写像 $f: X \to Y$ が $x_1 \mathrel{R} x_2 \Rightarrow f(x_1) = f(x_2)$（すなわち $R \subseteq R_f$）を満たすとき「$R$ と整合的」といい、商集合からの誘導写像 $\bar{f}: X / R \to Y$ が well-defined に定まる必要十分条件となる（3.1 節の予告を回収済み） | `chapters/04_relations/_04_03_universal_property_of_quotients.md` |
| 誘導写像 $\bar{f}$ と標準分解の $\tilde{f}$ の区別 | 三つ組定義に基づき、普遍性で終域 $Y$ へ誘導される写像 $\bar{f}: X / R \to Y$ と、標準分解で終域を値域 $\operatorname{Im}(f)$ に絞った全単射 $\tilde{f}: X / R_f \to \operatorname{Im}(f)$ を記号で厳密に区別する（特に $R = R_f$ のとき $\bar{f} = \iota \circ \tilde{f}$ が成り立つ） | `chapters/04_relations/_04_03_universal_property_of_quotients.md` |
| 写像の標準分解 | 任意の写像 $f: X \to Y$ を全射 $\pi_{R_f}: X \to X / R_f$・全単射 $\tilde{f}: X / R_f \to \operatorname{Im}(f)$・単射 $\iota: \operatorname{Im}(f) \to Y$ の合成 $f = \iota \circ \tilde{f} \circ \pi_{R_f}$ として表すこと | `chapters/04_relations/_04_03_universal_property_of_quotients.md` |
| 半順序・全順序・鎖の用語統一 | 反射・反対称・推移の3公理を満たす関係を「半順序（順序集合は半順序集合）」、さらに比較可能性を満たすものを「全順序（線形順序）」と区別して呼ぶ。全順序な部分集合を「鎖（chain）」と呼ぶ（空集合・単元集合も鎖） | `chapters/04_relations/_04_04_order_relations.md` |
| 広義半順序と狭義半順序の対応 | $\le$（反射・反対称・推移）と $<$（非反射・推移、自動的に非対称）は対角集合 $\Delta_X$ の除去・付加によって全単射対応する | `chapters/04_relations/_04_04_order_relations.md` |
| 被覆関係とハッセ図 | $x < y$ かつ $x < z < y$ なる $z$ が存在しないとき「$y$ が $x$ を被覆する」といい、有限半順序集合の反射ループと推移辺を省いて下から上へ結んだ図を「ハッセ図（Hasse diagram）」と呼ぶ | `chapters/04_relations/_04_04_order_relations.md` |
| 双対原理（逆順序） | 逆関係 $\ge\; := (\le)^{-1}$ により最小/最大・極小/極大・下界/上界・下限/上限が互いに入れ替わる性質を「双対原理」として活用する | `chapters/04_relations/_04_04_order_relations.md` |
| 上界・下界の集合記号 | 全体集合 $U$ との記号衝突を避け、部分集合 $A \subseteq X$ の上界全体・下界全体は $\operatorname{UB}_X(A), \operatorname{LB}_X(A)$（略記 $\operatorname{UB}(A), \operatorname{LB}(A)$）で表記する | `chapters/04_relations/_04_04_order_relations.md` |
| 整列集合と超限帰納法 | 任意の空でない部分集合が最小元をもつ半順序集合を「整列集合」と呼ぶ（自動的に全順序）。整列集合上で成り立つ帰納法を「超限帰納法の原理」と呼び、$(\mathbb{N}, \le)$ の整列性は数学的帰納法・累積帰納法と同値（1.4 節・3.4 節の予告を回収済み） | `chapters/04_relations/_04_04_order_relations.md` |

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
| `#fig-03-01-correspondence-and-map` | 対応と写像の違い（矢印図とグラフ表示の対応） | `assets/figures/fig-03-01-correspondence-and-map.svg` | `chapters/03_maps/_03_01_definition_of_maps.md` |
| `#fig-03-01-restriction-and-extension` | 写像の制限、拡張の非一意性、および2つの写像の貼り合わせ | `assets/figures/fig-03-01-restriction-and-extension.svg` | `chapters/03_maps/_03_01_definition_of_maps.md` |
| `#fig-03-02-image-and-preimage` | 部分集合の像・逆像・ファイバーおよび往復関係の視覚的イメージ | `assets/figures/fig-03-02-image-and-preimage.svg` | `chapters/03_maps/_03_02_images_and_preimages.md` |
| `#fig-03-02-image-vs-preimage-ops` | 像の共通部分・差集合で等号が破れる仕組み（元の合流による衝突） | `assets/figures/fig-03-02-image-vs-preimage-ops.svg` | `chapters/03_maps/_03_02_images_and_preimages.md` |
| `#fig-03-03-composition-and-associativity` | 合成写像 g ◦ f の構造と結合法則 h ◦ (g ◦ f) = (h ◦ g) ◦ f の可換図式 | `assets/figures/fig-03-03-composition-and-associativity.svg` | `chapters/03_maps/_03_03_composition_and_bijections.md` |
| `#fig-03-03-injective-surjective-bijective` | 単射・全射・全単射の4分類と各ファイバーの条件 | `assets/figures/fig-03-03-injective-surjective-bijective.svg` | `chapters/03_maps/_03_03_composition_and_bijections.md` |
| `#fig-03-03-inverse-map` | 全単射の逆写像と、非単射・非全射で逆写像が存在しない理由 | `assets/figures/fig-03-03-inverse-map.svg` | `chapters/03_maps/_03_03_composition_and_bijections.md` |
| `#fig-03-04-general-cartesian-product` | 有限直積の順序組から一般の直積の写像表示への発想の転換 | `assets/figures/fig-03-04-general-cartesian-product.svg` | `chapters/03_maps/_03_04_general_cartesian_products.md` |
| `#fig-03-04-projection-and-universal-property` | 一般の直積集合の射影と普遍性の可換図式 | `assets/figures/fig-03-04-projection-and-universal-property.svg` | `chapters/03_maps/_03_04_general_cartesian_products.md` |
| `#fig-03-04-choice-function-and-right-inverse` | 選択関数の働きと、全射のファイバー分解・右逆写像との対応 | `assets/figures/fig-03-04-choice-function-and-right-inverse.svg` | `chapters/03_maps/_03_04_general_cartesian_products.md` |
| `#fig-04-01-relation-representations` | 有限集合上の二項関係の3つの表現と代表的な二項関係 | `assets/figures/fig-04-01-relation-representations.svg` | `chapters/04_relations/_04_01_binary_relations.md` |
| `#fig-04-01-four-properties` | 二項関係の4つの基本性質（反射律・対称律・反対称律・推移律）の視覚的特徴 | `assets/figures/fig-04-01-four-properties.svg` | `chapters/04_relations/_04_01_binary_relations.md` |
| `#fig-04-01-pitfalls-and-map` | 対称律と反対称律の独立性・孤立点による誤証明の反例・次節以降への展開マップ | `assets/figures/fig-04-01-pitfalls-and-map.svg` | `chapters/04_relations/_04_01_binary_relations.md` |
| `#fig-04-02-equivalence-classes-and-quotient` | 同値関係から同値類によるグループ分けを経て商集合を構成する手順と代表元の非一意性 | `assets/figures/fig-04-02-equivalence-classes-and-quotient.svg` | `chapters/04_relations/_04_02_equivalence_relations_and_quotients.md` |
| `#fig-04-02-concrete-quotients` | 代表的な3つの商集合の視覚化（Z/3Z の剰余類・R/Z の完全代表系・整数対の比の同値類） | `assets/figures/fig-04-02-concrete-quotients.svg` | `chapters/04_relations/_04_02_equivalence_relations_and_quotients.md` |
| `#fig-04-02-eq-partition-bijection` | 同値関係と分割の全単射対応および3元集合上の全5通りの細分階層 | `assets/figures/fig-04-02-eq-partition-bijection.svg` | `chapters/04_relations/_04_02_equivalence_relations_and_quotients.md` |
| `#fig-04-03-universal-property-and-welldefined` | 商集合の普遍性の可換図式と、well-defined 性の成立・破綻の視覚的比較 | `assets/figures/fig-04-03-universal-property-and-welldefined.svg` | `chapters/04_relations/_04_03_universal_property_of_quotients.md` |
| `#fig-04-03-canonical-decomposition` | 写像の標準分解の可換図式と、有限集合上の具体例における全射・全単射・単射の3段階分解 | `assets/figures/fig-04-03-canonical-decomposition.svg` | `chapters/04_relations/_04_03_universal_property_of_quotients.md` |
| `#fig-04-03-concrete-quotient-maps` | R/Z から単位円周への標準分解の幾何学的イメージと、剰余類集合間の well-defined 性の比較 | `assets/figures/fig-04-03-concrete-quotient-maps.svg` | `chapters/04_relations/_04_03_universal_property_of_quotients.md` |
| `#fig-04-04-hasse-and-orders` | 代表的な半順序集合のハッセ図と鎖、および直積順序と辞書式順序の比較 | `assets/figures/fig-04-04-hasse-and-orders.svg` | `chapters/04_relations/_04_04_order_relations.md` |
| `#fig-04-04-extremal-and-bounds` | 最大元と極大元の違い（無限反例を含む）および上界・上限・最大元の視覚的比較 | `assets/figures/fig-04-04-extremal-and-bounds.svg` | `chapters/04_relations/_04_04_order_relations.md` |
| `#fig-04-04-well-ordered-and-lex` | 整列集合と非整列集合の対比および直積 N × N の辞書式順序の整列構造 | `assets/figures/fig-04-04-well-ordered-and-lex.svg` | `chapters/04_relations/_04_04_order_relations.md` |
