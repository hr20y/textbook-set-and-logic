# AGENTS.md — Codex 実行指示書

本ドキュメントは、Codex が本リポジトリで自律的に作業を行う際の行動規範および実行手順を定義する。
作業開始前に、必ず同階層の `GUIDELINE.md` および `SYLLABUS.md` で指定された `profiles/*.md` を確認すること。
なお、本ファイルは主に Codex（図表生成・検証・ビルド側）向けの手順書である。Antigravity（Gemini）［執筆側］は、二階層上の `../../AGENTS.md`（ワークスペース全体の構成・現在メインで執筆中の教科書・役割分担・作業開始フロー）および同階層の `GUIDELINE.md`・`SYLLABUS.md`・`MASTER_INDEX.md`・`profiles/*.md` に従って作業すること。

---

## 1. 権限と原本保護ルール（厳守）

本プロジェクトでは「執筆（Antigravity（Gemini）・ユーザー）」と「実装・検証・ビルド（Codex）」の責務を厳格に分離する。

### 編集を許可するパス
* `assets/figures/**`（図表アセットの生成・更新）
* `scripts/**`（図表生成スクリプト、および `scripts/preview.cmd`, `scripts/standalone.cmd`, `scripts/standalone.py`, `scripts/standalone_reader.html`, `scripts/validate.py` の実装・保守）
* `_book/**`（`quarto render` による通常のビルド成果物・Git管理外）
* `scripts/standalone_files/**`（配布用の自己完結型HTML出力先・Git管理外）
* `scripts/standalone_cache/**`（MathJax 等の依存ファイル、直前配布版、他書参照用索引 `book-index.json`・Git管理外）

### 編集を禁止するパス（読み取り専用）
* `chapters/**/*.md`
* `index.md`, `SYLLABUS.md`, `MASTER_INDEX.md`, `GUIDELINE.md`, `profiles/*.md`, `_quarto.yml`, `styles.css`

> **原則:** 本文 `.md` や設定ファイルに誤り（タイポ、リンク切れ、記法エラー、相互参照の不整合等）を発見した場合でも、**直接書き換えてはならない**。該当ファイル・行番号・原因・修正案を最終レポートに記載して報告すること。また、`scripts/` 配下の共通ツールは、テンプレートリポジトリと既存の教科書リポジトリで共通利用できる構成を維持すること。

### Git 操作ルール
* 作業開始時に `git status` を確認する（ローカルに未コミットの執筆中ファイルがあっても、そのまま作業を進めてよい。リモートからの `git pull` はユーザーから明示的に指示された場合のみ実行する）。
* ユーザーから明示的な指示がない限り、自動的な `git commit` や `git push` は行わない。
* **コミット／プッシュのみの依頼時の動作:** ユーザーから `git commit` / `git push` のみを依頼された場合（特に章の途中で節本文のみを保存する場面）は、指定された Git 操作のみを実行し、図表生成・機械的整合性チェック・Quarto ビルド（Step 1〜Step 3）を勝手にあわせて実行してはならない。
* `_book/`、配布用 HTML（`scripts/standalone_files/**`）、およびキャッシュ（`scripts/standalone_cache/**`）は Git 管理対象外のため、絶対にステージングしない。`.gitignore` の `_book/`・`*_files/`・`*_cache/` の除外設定を維持する。

---

## 2. 標準実行パイプライン

本パイプライン（Step 1〜Step 4）の標準的な実行タイミングは、**1章分の全節の本文執筆および章単位の論理レビューが完了した後（章単位まとめ実行）** である。ユーザーから「ビルド」「図表生成」「チェック」等の明示的な指示を受けた場合にのみ、原則として以下の **Step 1 → Step 4** を順番に実行する（`git commit` / `git push` のみの依頼など、ビルド・図表生成の指示がない依頼では実行しない）。

### Step 0: 環境確認
以下のツールが利用可能か確認する。不足している場合は処理を進めず、不足ツール名とインストール方法を報告する。
* `quarto --version`（必須）
* Python 3.10 以上（`python --version` または `python3 --version`。整合性チェック・自己完結型HTML生成に必須）および `matplotlib` / `numpy`（`type: matplotlib` の図表がある場合）
* `mmdc --version`（`type: mermaid` を静的SVG化する場合）
* `dot -V`（`type: graphviz` の図表がある場合）

---

### Step 1: `FIGURE_SPEC` の解析と図表生成
1. `chapters/**/*.md` を走査し、`<!-- FIGURE_SPEC ... -->` ブロックをすべて抽出する。
2. 各ブロックの `output` パスを確認し、以下のいずれかに該当する図表を生成（または再生成）する。
   * 指定パスにファイルが存在しない。
   * ユーザーから特定の図表IDまたは全図表の再生成が指示されている。
   * 生成スクリプト（`scripts/figures/<id>.py` 等）と比較して `FIGURE_SPEC` の仕様が変更されている。
3. 図表の実装ルール:
   * **再現性の確保:** `matplotlib` 等で生成したコードは `scripts/figures/<id>.py` に保存し、後から微調整できるようにする。
   * **SVG優先:** `output` の拡張子に従う（原則 `.svg`）。`size`（例: `800x500`）はアスペクト比・解像度の基準として反映する。
   * **記号・数式の一致:** `labels` や `math_formula` に記載された記号は本文と完全に一致させ、LaTeX 数式（`$...$`）を適切にレンダリングする。
   * **日本語フォント対応:** 図中に日本語ラベルが含まれる場合、豆腐（文字化け）を防ぐためシステムに存在する日本語フォント（Noto Sans CJK JP / IPAexGothic / Hiragino Sans 等）を明示的に指定する。
   * **視認性:** 軸ラベル・凡例・注釈が重ならないよう `tight_layout` / `bbox_inches="tight"` 等で余白を調整する。

---

### Step 2: 機械的整合性チェック
以下の項目をリポジトリ全体に対して検証する（検証ロジックは再利用可能なスクリプトとして `scripts/validate.py` 等にまとめて実行してよい）。

1. **図表アセットの存在確認**
   * `chapters/**/*.md` 内のすべての Markdown 画像リンク（`![...](path)`）のリンク先ファイルが存在し、サイズが 0 バイトでないこと。
   * すべての `FIGURE_SPEC` の `output` パスにファイルが存在し、直前の画像リンク先と一致していること。
2. **相互参照の解決チェック**
   * 本文中の `@def-...`, `@thm-...`, `@prp-...`, `@lem-...`, `@cor-...`, `@exm-...`, `@fig-...`, `@tbl-...`, `@eq-...` が、いずれかのファイルに定義された対応ID（`#def-...` 等）に解決できること。
   * 本文および `MASTER_INDEX.md` の他書参照 `[xref:書籍ID:項目ID]` は、`scripts/validate.py` で書式、登録済みの別書籍であること、索引の鮮度、項目の実在を検証する。索引だけに記載した出典は HTML のリンク件数に含めない。
3. **ID の重複チェック**
   * リポジトリ全体で `#def-...`, `#thm-...`, `#fig-...` 等のラベルIDが重複していないこと。
4. **Markdown / 数式 / Quarto Div 構文チェック**
   * ディスプレイ数式 `$$` の開閉ペアが崩れていないこと。
   * Quarto Div（`:::`）の開始と終了の個数が一致していること。
5. **`_quarto.yml` および `{{< include >}}` とのファイル整合性**
   * `_quarto.yml` の `book.chapters` に列挙された `.md` ファイル（`index.md` および各章の親ファイル `chapters/NN_slug/NN_slug.md`）がすべて実在すること。
   * 各章の親ファイル内に記述された `{{< include ... >}}` の対象ファイル（`_NN_MM_slug.md`）がすべて実在すること。
   * `chapters/**/*.md` に存在するファイルのうち、`_quarto.yml` に直接登録されておらず、かついずれの章親ファイルからも `{{< include ... >}}` されていない孤立ファイルがあれば警告（Warning）として報告すること。
6. **コードブロック検証（`<!-- CODE_CHECK ... -->` がある場合のみ）**
   * `profiles/it.md` の仕様に従い、直後のコードブロックに対して指定された `mode`（`syntax` / `compile` / `run`）の検証を実行する。必要なコンパイラ・ランタイムが環境にない場合はスキップした旨を警告として報告する。

---

### Step 3: Quarto HTML ビルド（および配布用自己完結型 HTML 生成）
1. 通常版だけを生成する場合は、リポジトリルートで `scripts/xref.lua` を適用する。PowerShell では `quarto render --lua-filter="$((Resolve-Path -LiteralPath 'scripts/xref.lua').Path)"` を実行する。他書参照があり `python` で Python 3.10 以上を起動できない場合は、事前に `$env:BOOK_PYTHON` に使用する Python の実行ファイルの絶対パスを設定する。フィルターを省くと他書参照の変換とポップアップの組み込みが行われない。
2. 終了コードが `0` であり、`_book/index.html` が生成されていることを確認する。
3. エラーが発生した場合は、Quarto の標準エラー出力から原因ファイルとエラー内容を特定する。
4. 配布版または他書参照用索引の生成時は、セクション3に従い `.\scripts\standalone.cmd`（フォルダを開かない場合は `--no-open`）を実行する。手順1の通常ビルドも内部で行うため別途実行する必要はない。既存の配布版に対する他書参照の更新確認は `GUIDELINE.md` §7.2 の順序に従う。

---

### Step 4: 結果レポートの出力
作業完了後、以下のフォーマットで結果を簡潔に報告する。

```markdown
## Execution Report

### 1. 図表生成（Step 1）
- 生成・更新: `assets/figures/fig-01-01-example.svg` (script: `scripts/figures/fig-01-01-example.py`)
- スキップ（生成済み）: X 件

### 2. 機械的整合性チェック（Step 2）
- Status: PASS / FAIL
- Errors (要修正):
  - `[ファイルパス:行番号]` （例: 未解決の相互参照 `@thm-01-03-foo`）
- Warnings (確認推奨):
  - `[ファイルパス]` （例: `_quarto.yml` に未登録のファイル）

### 3. Quarto ビルド / 配布用 HTML 生成（Step 3）
- Quarto Build: SUCCESS / FAILED（Output: `_book/index.html`）
- Standalone HTML（実行時のみ）: SUCCESS / FAILED（Output: `scripts/standalone_files/配布用/`、生成章数: X 章）
- （失敗時のみエラー要約を記載）
```

---

## 3. 執筆中プレビューおよび自己完結型 HTML 配布の運用仕様

### 執筆中のプレビュー
* `scripts/preview.cmd` をダブルクリックすると `scripts/xref.lua` を適用した Quarto Preview が起動する。

### 配布用 HTML の一括生成
* `scripts/standalone.cmd` をダブルクリックすることで、以下の処理を一括実行できる。
  1. 実行環境の確認（Python 3.10 以上・Quarto CLI）
  2. 機械的整合性チェック（`scripts/validate.py`）
  3. `scripts/xref.lua` を適用した `quarto render`（`_book/` 出力）
  4. `_quarto.yml` に登録済みの全章の自己完結型 HTML 生成（`scripts/standalone.py` / `scripts/standalone_reader.html`）
  5. 生成結果の検証と配布版の更新。書籍ID登録済みの場合は他書参照用索引も更新
  6. エクスプローラーで配布先（`scripts/standalone_files/配布用/`）を開く

### 生成対象・ファイル名・章の追加
* `_quarto.yml` の `book.chapters` に登録された章親ファイルを配布版の生成対象とし、`index.md` は配布対象から除外する。
* 章親ファイルの H1 見出しと Quarto の章番号を利用するため、現在の「章親ファイル＋`include` 構成」と自動採番設定を維持する。章を追加した際に `scripts/standalone.py` 等を編集する必要はない。
* 出力ファイル名は原則として **`書籍名_第N章_章タイトル.html`** の形式とする。

### 配布用ファイルとキャッシュの管理
* `_book/` は通常の Quarto ビルド成果物とする。
* `scripts/standalone_files/配布用/` を正式な配布先とし、**自動生成した HTML 以外のファイルを置かない**。
* `scripts/book-id.txt` は書籍ごとに `.\scripts\lookup.cmd --register <書籍ID>` で初回登録し、Git 管理対象とする。テンプレートには書籍IDを登録しない。
* `scripts/standalone_cache/` は依存ファイル（MathJax 等）、直前の配布版、他書参照用索引（`book-index.json`）を保存するキャッシュとする。
* 配布版の入れ替えは、全章の生成および検証がすべて成功した後にのみ行う。
* 数式を含む章の初回生成時には MathJax 3.2.2 を取得し、以降は `scripts/standalone_cache/` のキャッシュを再利用する。閲覧者には Python や Quarto のインストールは不要である。

### 自己完結型 HTML の制約
* 自己完結型 HTML は **1章1ファイル** とし、検索対象は章内に限定する。
* 他章・他書の定義、定理、命題、補題、系、例、式、図、表は、直接参照した項目の抜粋を埋め込んでポップアップ表示する。章をまたぐ見出し等へのリンクは章名や見出しを表示する。前後の本文全体を読むには参照先の HTML が必要になる。
* 外部サービスに依存するコンテンツや特殊なウィジェットを追加する場合は、単体配布への対応可否を事前に確認する。
