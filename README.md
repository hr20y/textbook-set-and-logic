# 集合と論理

Antigravity（Gemini）（構成・執筆）、ユーザー（レビュー・Git管理）、Codex（図表生成・整合性チェック・HTMLビルド）の3者で、ローカルリポジトリを共有しながら共同開発している大学数学教科書「集合と論理」のリポジトリです。

## 作業の始め方

1. 親ワークスペース（`C:/other/勉強用/教科書`）を開いた Antigravity で新しいチャットを開始する。
2. 親フォルダの `../../AGENTS.md`（「現在メインで執筆中の教科書」枠および作業開始フロー）がデフォルトで参照されるため、「次の節を進めて」「第1章のレビューをして」等の指示でそのまま作業を開始できる。
3. 図表生成・整合性チェック・HTML ビルドを行う際は、本リポジトリで Codex に `AGENTS.md` に従って実行するよう指示する。

## 基本的な開発サイクル

| ステップ | 担当 | やること |
|---|---|---|
| **1. スコープ・シラバス確定** | Antigravity + ユーザー | Antigravity が `SYLLABUS.md`・`_quarto.yml`・`MASTER_INDEX.md`・`index.md` を作成。ユーザーが確認し `git commit`。 |
| **2. 節の執筆（Phase 3・反復）** | Antigravity + ユーザー | 前提確認のうえ、Antigravity が章親ファイル＋`_NN_MM_*.md`（`{{< include >}}`）構成で本文を作成し `MASTER_INDEX.md`・`SYLLABUS.md`（図表待ち節は `[w]`、新章時は `_quarto.yml`）を更新。ユーザーが本文差分を確認し `git commit`（この段階では図表生成・ビルドは行わない）。 |
| **3. 章単位の論理レビュー** | Antigravity + ユーザー | 1章分の全節の本文執筆が完了したタイミングで章全体を横断レビューし、必要な修正と `SYLLABUS.md` の `章レビュー` 更新を行ったうえで `git commit`。 |
| **4. 図表生成・検証・ビルド（章末まとめ実行）** | Codex | 章レビュー完了後、明示的な指示を受けて `AGENTS.md` に従い章内の図表生成・機械的整合性チェック（`scripts/validate.py`）・`scripts/xref.lua` を適用した通常ビルド・自己完結型配布用 HTML 生成をまとめて実行（※節途中の `commit` / `push` のみの依頼では実行しない）。 |
| **5. 確認・配布・コミット** | ユーザー | `_book/index.html` や `scripts/preview.cmd`・`scripts/standalone.cmd` で仕上がりを確認し、生成された図表・スクリプトを `git commit` / `git push`（あわせて `SYLLABUS.md` の図表待ち節 `[w]` を `[x]` に一括更新）。 |

## プレビューと配布用 HTML の生成・他書参照

* **執筆中のプレビュー:** `scripts/preview.cmd` をダブルクリックすると `scripts/xref.lua` を適用した Quarto Preview を起動できます。
* **配布用 HTML の一括生成:** `scripts/standalone.cmd` をダブルクリックすると、環境確認・整合性チェック・`scripts/xref.lua` を適用した `quarto render`・全章の自己完結型 HTML 生成・検証までを一括実行し、配布先フォルダをエクスプローラーで開きます。`scripts/book-id.txt` が登録されている場合（本書は `set`）、他書参照用の索引（`scripts/standalone_cache/book-index.json`）もあわせて更新されます。
* **他書参照の検索・更新確認:** リポジトリルートで `.\scripts\lookup.cmd` を実行すると、登録済み書籍一覧（`--list`）・キーワード検索・詳細確認（`--detail`）・配布済み HTML に埋め込んだ他書参照の更新確認（`--check`）を行えます（詳細な書式や運用ルールは `GUIDELINE.md` を参照）。
* **他書の原稿更新後**　先に参照先で `.\scripts\standalone.cmd` を実行し、成功後に配布済みの参照元で `.\scripts\lookup.cmd --check` を実行します。更新があれば適用条件を見直し、参照元の配布版を再生成して再確認します（詳細は `GUIDELINE.md` §7.2 を参照）。
* **出力先とファイル名:**
  * 通常の Quarto ビルド成果物: `_book/`
  * 正式な配布先: `scripts/standalone_files/配布用/`（原則 `書籍名_第N章_章タイトル.html` 形式で1章1ファイル出力。自動生成 HTML 以外は置かない）
  * キャッシュ: `scripts/standalone_cache/`（MathJax 3.2.2 等の依存ファイル、直前配布版、他書参照用索引 `book-index.json` を保存）
* **配布版の仕様・制約:**
  * 閲覧者に Python や Quarto のインストールは不要です。
  * `_quarto.yml` の `book.chapters` に登録された章親ファイルが自動対象となり（`index.md` は除外）、章を追加しても `scripts/standalone.py` 等の編集は不要です。
  * 1章1ファイル構成のため検索対象は章内に限定されます。章をまたぐ相互参照（`@def-...`, `[表示語句](@def-...)` 等）および別教科書への相互参照（`[xref:書籍ID:項目ID]`, `[表示語句](xref:書籍ID:項目ID)`）のうち定義・定理・図表・式等は抜粋が埋め込まれ、クリック・タップでポップアップ表示されます（語句リンクはサイドバーから表示モード切替可、前後文脈全体を読むには該当する HTML が必要）。外部サービス依存コンテンツや特殊ウィジェットを追加する際は単体配布への対応可否を事前に確認してください。

## 運用上の注意

* **権限分離:** 本文・設計・運用ルールは Antigravity、図表・`scripts/` ツール群（`preview.cmd`, `standalone.cmd`, `standalone.py`, `standalone_reader.html`, `validate.py`, `lookup.cmd`, `lookup.py`, `book-id.txt`, `xref.lua`, `xref.html` 等）・ビルドは Codex と明確に編集範囲を分け、テンプレートと共通利用できる構成を維持します。
* **こまめなコミット:** AI にローカルファイルを直接編集させるため、1節・1作業ごとに必ず `git commit` してロールバック可能な状態を保ちます。`scripts/book-id.txt` は Git 管理対象とし、`_book/`・`scripts/standalone_files/`・`scripts/standalone_cache/` は Git 管理対象外（`*_files/`, `*_cache/` 除外設定を維持）です。
* **ビルド環境（Codex / 生成側）:** Python 3.10 以上、Quarto CLI、および図表生成用ライブラリ（`matplotlib` / `numpy` 等）が必要です。数式を含む章の初回配布版生成時には MathJax 3.2.2 を取得し、以降はキャッシュを再利用します。詳細は `AGENTS.md`・`GUIDELINE.md` を参照してください。
* **親フォルダの `AGENTS.md`:** ワークスペース全体の構成、現在メインで執筆中の教科書一覧（数学／IT）、Antigravity の作業開始フロー、および共通 Git ルールは、二階層上の `../../AGENTS.md` で一元管理しています。
