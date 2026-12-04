# ADR-0026: sqlcとPostgresNIOによる型付きクエリ生成

Status: Accepted / 2026-12-04

## Context

Sauna APIは認証用の5クエリでswift-sqlのマクロとswift-postgresqlの描画を使っていた。2026-12-04、これらと多数の推移依存が取得不能となり、新規環境のSwift CIも失敗した。[API Issue97](https://github.com/sauna-studio/sauna-api/issues/97)で調査・移行を追跡する。ユーザーは同日、sqlc方式の採用を指示した。

`db/schema.sql`はAtlas migrationの生成元である。接続・トランザクション・期限・キャンセル・エラー秘匿は既存のPostgresNIO実装が担当する。SQL生成の変更で、この実行境界やPasskeyの認可条件を変える必要はない。

## Decision

認証5クエリのSQLを`db/queries/auth.sql`へ置く。固定したsqlc1.31.1の組込みJSON出力でschemaとクエリを解析し、リポジトリ内のPython生成器がSwiftの引数・bind・結果行デコーダーを生成する。外部のSwift生成プラグインやGoツールチェーンは導入しない。

生成コードをコミットし、通常のSwift buildにsqlcの実行やネットワーク取得を要求しない。CIでは公式配布物のSHA256を検証したsqlcで再生成し、コミット済みコードとの一致を確認する。中間JSON・実行ファイルは一時directoryだけに置く。生成時にDBへ接続せず、資格情報を渡さない。

生成器はPostgreSQL型とNULL可否からSwift型を決める。未知の型、配列、曖昧な生成名、未対応のsqlc commandは生成失敗にし、String等へ推測変換しない。呼出値はSQLに補間せず、sqlcが指定したパラメータ順でPostgresBindingsに渡す。取得列の順序と型は、生成した結果行デコーダーが所有する。生成した行のdescriptionとdebugDescriptionは値を秘匿する。

クエリは既存のauthQueryとlease内で実行する。account lock、FOR UPDATE、失効・origin・DB時刻の条件、同statementのcredential再照合、rollback、timeout、固定エラー応答を保持する。VerifiedSubjectの生成経路は追加しない。

## Alternatives and consequences

- SQLKitとPostgresKitは既存PostgresNIOと組み合わせられるが、schemaから引数・結果型を生成する保証は別途必要になる。
- 手書きPostgresQueryだけにすると依存は少ないが、SQLとSwiftの型・デコード順の同期を手作業で維持する。
- 取得不能な依存を保全・forkすると、多数のライブラリを継続保守する必要がある。
- GarudaとVegaPostgresはDB接続層やruntimeまで評価範囲が広がる。今回の5クエリ移行では採用しない。

公式Swift generatorがないため、Swift/PostgresNIO向けの小さな生成器はSaunaが保守する。sqlcと配布物のchecksumを固定し、更新時に生成器の否定テストと実PG18回帰を行う。

sqlcの組込み解析はPostgreSQLの完全な意味検証ではない。評価では存在しないSELECT列を拒否した一方、COUNT内の存在しない列を検出しなかった。生成一致検査を実DBテストの代替としない。施設境界や認証条件の正しさもsqlcが証明するわけではない。

## References

- [API PR99](https://github.com/sauna-studio/sauna-api/pull/99)
- [sqlc language support](https://docs.sqlc.dev/en/v1.31.1/reference/language-support.html)
- [sqlc1.31.1 built-in JSON configuration](https://github.com/sqlc-dev/sqlc/blob/v1.31.1/internal/config/config.go)
- [Swiftでsqlcを使う記事](https://zenn.dev/iceman/articles/d5231b8b4658ad)
