# AGENTS.md — Codex 実行指示書

本ドキュメントは、Codex が本リポジトリで自律的に作業を行う際の行動規範および実行手順を定義する。
作業開始前に、必ず同階層の `GUIDELINE.md` および `SYLLABUS.md` で指定された `profiles/*.md` を確認すること。
なお、本ファイルは主に Codex（図表生成・検証・ビルド側）向けの手順書である。Antigravity（Gemini）［執筆側］は、二階層上の `../../AGENTS.md`（ワークスペース全体の構成・現在メインで執筆中の教科書・役割分担・作業開始フロー）および同階層の `GUIDELINE.md`・`SYLLABUS.md`・`MASTER_INDEX.md`・`profiles/*.md` に従って作業すること。

---

## 1. 権限と原本保護ルール（厳守）

本プロジェクトでは「執筆（Antigravity（Gemini）・ユーザー）」と「実装・検証・ビルド（Codex）」の責務を厳格に分離する。

### 編集を許可するパス
* `assets/figures/**`（図表アセットの生成・更新）
* `scripts/**`（図表生成スクリプト・検証スクリプトの作成および保守）
* `_book/**`（`quarto render` によるビルド成果物・Git管理外）

### 編集を禁止するパス（読み取り専用）
* `chapters/**/*.md`
* `index.md`, `SYLLABUS.md`, `MASTER_INDEX.md`, `GUIDELINE.md`, `profiles/*.md`, `_quarto.yml`

> **原則:** 本文 `.md` や設定ファイルに誤り（タイポ、リンク切れ、記法エラー、相互参照の不整合等）を発見した場合でも、**直接書き換えてはならない**。該当ファイル・行番号・原因・修正案を最終レポートに記載して報告すること。

### Git 操作ルール
* 作業開始時に `git status` を確認する（ローカルに未コミットの執筆中ファイルがあっても、そのまま作業を進めてよい。リモートからの `git pull` はユーザーから明示的に指示された場合のみ実行する）。
* ユーザーから明示的な指示がない限り、自動的な `git commit` や `git push` は行わない。
* `_book/` やキャッシュファイルは `.gitignore` 対象のため、絶対にステージングしない。

---

## 2. 標準実行パイプライン

ユーザーから「ビルド」「図表生成」「チェック」等の指示を受けた場合、原則として以下の **Step 1 → Step 4** を順番に実行する。

### Step 0: 環境確認
以下のツールが利用可能か確認する。不足している場合は処理を進めず、不足ツール名とインストール方法を報告する。
* `quarto --version`（必須）
* `python3 --version` および `matplotlib` / `numpy`（`type: matplotlib` の図表がある場合）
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
3. **ID の重複チェック**
   * リポジトリ全体で `#def-...`, `#thm-...`, `#fig-...` 等のラベルIDが重複していないこと。
4. **Markdown / 数式 / Quarto Div 構文チェック**
   * ディスプレイ数式 `$$` の開閉ペアが崩れていないこと。
   * Quarto Div（`:::`）の開始と終了の個数が一致していること。
5. **`_quarto.yml` とのファイル整合性**
   * `_quarto.yml` の `book.chapters` に列挙された `.md` ファイルがすべて実在すること。
   * `chapters/**/*.md` に存在するファイルのうち、`_quarto.yml` に未登録のものがあれば警告（Warning）として報告すること。
6. **コードブロック検証（`<!-- CODE_CHECK ... -->` がある場合のみ）**
   * `profiles/it.md` の仕様に従い、直後のコードブロックに対して指定された `mode`（`syntax` / `compile` / `run`）の検証を実行する。必要なコンパイラ・ランタイムが環境にない場合はスキップした旨を警告として報告する。

---

### Step 3: Quarto HTML ビルド
1. リポジトリルートで `quarto render` を実行する。
2. 終了コードが `0` であり、`_book/index.html` が生成されていることを確認する。
3. エラーが発生した場合は、Quarto の標準エラー出力から原因ファイルとエラー内容を特定する。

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

### 3. Quarto ビルド（Step 3）
- Status: SUCCESS / FAILED
- Output: `_book/index.html`
- （失敗時のみエラー要約を記載）
```