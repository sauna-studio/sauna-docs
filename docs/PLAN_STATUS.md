# 予約サービスの開発状況

2026-12-19 15:03（日本時間）の GitHub Issue を集計。全87件のうち26件が完了し、61件が未完了です。親Epic 7件と追加の作業Issueは集計から除いています。

完了は GitHub で完了として閉じた計画の件数です。リリースの可否は[検証記録と残作業](LOCAL_PROGRESS.md)も確認して判断します。

| 区分 | 完了 | 未完了 | 計 |
| --- | ---: | ---: | ---: |
| MVP | 17 | 33 | 50 |
| 基盤 | 7 | 1 | 8 |
| Workspace | 2 | 12 | 14 |
| Chat・MCP | 0 | 15 | 15 |

## 前提のIssueがすべて完了している未完了項目

- [G05](https://github.com/sauna-studio/.github/issues/6)　依存関係・コード・Secret のセキュリティ検査を整備する
- [W02](https://github.com/sauna-studio/sauna-automation/issues/3)　Directory による社員所属確認を実装する
- [A01](https://github.com/sauna-studio/sauna-api/issues/10)　Passkey challenge のライフサイクルを実装する
- [P01](https://github.com/sauna-studio/sauna-api/issues/24)　Stripe Checkout と決済開始を実装する

外部サービスの利用可否や運用判断は別途確認が必要です。

## 依存関係の照合

計画表の直接依存178件をすべて確認しました。循環はなく、リリース判定 Q05 から全計画を辿れます。

GitHub にだけ登録された直接依存も判定に含めています。

- [R05](https://github.com/sauna-studio/sauna-api/issues/20) の追加前提は [sauna-api#53](https://github.com/sauna-studio/sauna-api/issues/53)（完了）
- [C01](https://github.com/sauna-studio/sauna-web/issues/3) の追加前提は [sauna-api#53](https://github.com/sauna-studio/sauna-api/issues/53)（完了）

## 全計画と未完了の前提

右端には直接の前提を表示します。完了済みでも、その先に未完了の依存がある場合は表示します。「見送り」は完了に含めません。

### MVP

| 計画 | Issue | 状態 | 未完了の前提 |
| --- | --- | --- | --- |
| [A01](https://github.com/sauna-studio/sauna-api/issues/10) | Passkey challenge のライフサイクルを実装する | 未完了 | なし |
| [A02](https://github.com/sauna-studio/sauna-api/issues/11) | Passkey 登録を実装する | 未完了 | [A01](https://github.com/sauna-studio/sauna-api/issues/10) |
| [A03](https://github.com/sauna-studio/sauna-api/issues/12) | Passkey ログインを実装する | 未完了 | [A02](https://github.com/sauna-studio/sauna-api/issues/11) |
| [A04](https://github.com/sauna-studio/sauna-api/issues/13) | セッション・ログアウト・Passkey 管理を実装する | 未完了 | [A03](https://github.com/sauna-studio/sauna-api/issues/12) |
| [A05](https://github.com/sauna-studio/sauna-api/issues/14) | Workspace 必須の社員プロビジョニングを実装する | 未完了 | [W03](https://github.com/sauna-studio/sauna-api/issues/4) |
| [A06](https://github.com/sauna-studio/sauna-api/issues/15) | スタッフの施設別ロール・認可を実装する | 未完了 | [A05](https://github.com/sauna-studio/sauna-api/issues/14) |
| [B01](https://github.com/sauna-studio/sauna-api/issues/5) | OpenAPI の health・version 契約を定義する | 完了 | なし |
| [B02](https://github.com/sauna-studio/sauna-api/issues/6) | Hummingbird の実行可能な API 雛形を構築する | 完了 | なし |
| [B03](https://github.com/sauna-studio/sauna-api/issues/7) | PostgreSQL 18 と PostgresNIO の基盤を構築する | 完了 | なし |
| [B04](https://github.com/sauna-studio/sauna-api/issues/8) | Atlas によるマイグレーションを導入する | 完了 | なし |
| [B05](https://github.com/sauna-studio/sauna-api/issues/9) | 施設境界と tenant context を強制する | 完了 | なし |
| [B06](https://github.com/sauna-studio/sauna-web/issues/2) | SvelteKit 利用者 Web の基盤を作成する | 完了 | なし |
| [B07](https://github.com/sauna-studio/sauna-app/issues/1) | SwiftUI iOS・iPadOS 利用者アプリ基盤を作成する | 完了 | なし |
| [B08](https://github.com/sauna-studio/sauna-api/issues/34) | API コンテナと PostgreSQL 18 開発環境を作成する | 未完了 | [Q01](https://github.com/sauna-studio/sauna-infrastructure/issues/2) |
| [C01](https://github.com/sauna-studio/sauna-web/issues/3) | Web の Passkey 認証 UI を実装する | 完了 | なし |
| [C02](https://github.com/sauna-studio/sauna-web/issues/4) | 商品・空き状況検索画面を実装する | 完了 | なし |
| [C03](https://github.com/sauna-studio/sauna-web/issues/5) | 複数商品予約と Stripe 遷移 UI を実装する | 未完了 | [P02](https://github.com/sauna-studio/sauna-api/issues/25) |
| [C04](https://github.com/sauna-studio/sauna-web/issues/6) | 予約管理とチャット画面を実装する | 未完了 | [O01](https://github.com/sauna-studio/sauna-api/issues/29)、[C03](https://github.com/sauna-studio/sauna-web/issues/5) |
| [C05](https://github.com/sauna-studio/sauna-admin-web/issues/1) | 管理者 SvelteKit Web と予約・設備管理を実装する | 未完了 | [O02](https://github.com/sauna-studio/sauna-api/issues/30)、[O03](https://github.com/sauna-studio/sauna-api/issues/31) |
| [C06](https://github.com/sauna-studio/sauna-app/issues/2) | Apple アプリの Passkey 認証を実装する | 未完了 | [A04](https://github.com/sauna-studio/sauna-api/issues/13) |
| [C07](https://github.com/sauna-studio/sauna-app/issues/3) | 利用者アプリの予約・決済・チャットを実装する | 未完了 | [O01](https://github.com/sauna-studio/sauna-api/issues/29)、[C06](https://github.com/sauna-studio/sauna-app/issues/2)、[C03](https://github.com/sauna-studio/sauna-web/issues/5) |
| [C08](https://github.com/sauna-studio/sauna-admin-app/issues/1) | SwiftUI 管理者アプリを実装する | 未完了 | [O06](https://github.com/sauna-studio/sauna-admin-web/issues/2)、[C06](https://github.com/sauna-studio/sauna-app/issues/2) |
| [C09](https://github.com/sauna-studio/sauna-web/issues/7) | アクセシビリティと最新安定ブラウザ互換性を検証する | 未完了 | [C08](https://github.com/sauna-studio/sauna-admin-app/issues/1)、[O06](https://github.com/sauna-studio/sauna-admin-web/issues/2)、[C07](https://github.com/sauna-studio/sauna-app/issues/3)、[C04](https://github.com/sauna-studio/sauna-web/issues/6) |
| [C10](https://github.com/sauna-studio/sauna-docs/issues/2) | 個人情報の保持・削除・利用規約を設計する | 未完了 | [O01](https://github.com/sauna-studio/sauna-api/issues/29) |
| [O01](https://github.com/sauna-studio/sauna-api/issues/29) | 利用者・スタッフ間チャット API を実装する | 未完了 | [A06](https://github.com/sauna-studio/sauna-api/issues/15)、[P05](https://github.com/sauna-studio/sauna-api/issues/28) |
| [O02](https://github.com/sauna-studio/sauna-api/issues/30) | 管理者の商品・価格・営業設定 API を実装する | 未完了 | [A06](https://github.com/sauna-studio/sauna-api/issues/15) |
| [O03](https://github.com/sauna-studio/sauna-api/issues/31) | 設備状態・メンテナンス枠を管理する | 未完了 | [A06](https://github.com/sauna-studio/sauna-api/issues/15) |
| [O04](https://github.com/sauna-studio/sauna-api/issues/32) | スタッフシフト API を実装する | 未完了 | [A06](https://github.com/sauna-studio/sauna-api/issues/15) |
| [O05](https://github.com/sauna-studio/sauna-api/issues/33) | 業務イベント outbox と通知を実装する | 未完了 | [P05](https://github.com/sauna-studio/sauna-api/issues/28)、[O04](https://github.com/sauna-studio/sauna-api/issues/32) |
| [O06](https://github.com/sauna-studio/sauna-admin-web/issues/2) | シフト・社員・チャット管理画面を実装する | 未完了 | [C05](https://github.com/sauna-studio/sauna-admin-web/issues/1)、[O01](https://github.com/sauna-studio/sauna-api/issues/29)、[O04](https://github.com/sauna-studio/sauna-api/issues/32) |
| [P01](https://github.com/sauna-studio/sauna-api/issues/24) | Stripe Checkout と決済開始を実装する | 未完了 | なし |
| [P02](https://github.com/sauna-studio/sauna-api/issues/25) | Stripe webhook の検証と冪等処理を実装する | 未完了 | [P01](https://github.com/sauna-studio/sauna-api/issues/24) |
| [P03](https://github.com/sauna-studio/sauna-api/issues/26) | 決済照合と例外回復を実装する | 未完了 | [P02](https://github.com/sauna-studio/sauna-api/issues/25) |
| [P04](https://github.com/sauna-studio/sauna-api/issues/27) | 予約取消・キャンセル料・返金を実装する | 未完了 | [P03](https://github.com/sauna-studio/sauna-api/issues/26) |
| [P05](https://github.com/sauna-studio/sauna-api/issues/28) | 利用者の予約一覧・詳細 API を実装する | 未完了 | [P04](https://github.com/sauna-studio/sauna-api/issues/27) |
| [P06](https://github.com/sauna-studio/sauna-api/issues/35) | 予約・決済・認証の統合・競合テストを整備する | 未完了 | [A04](https://github.com/sauna-studio/sauna-api/issues/13)、[P04](https://github.com/sauna-studio/sauna-api/issues/27)、[B08](https://github.com/sauna-studio/sauna-api/issues/34) |
| [P07](https://github.com/sauna-studio/sauna-api/issues/36) | 業務監査ログを実装する | 未完了 | [P04](https://github.com/sauna-studio/sauna-api/issues/27)、[O04](https://github.com/sauna-studio/sauna-api/issues/32)、[C10](https://github.com/sauna-studio/sauna-docs/issues/2) |
| [Q01](https://github.com/sauna-studio/sauna-infrastructure/issues/2) | OpenTelemetry の trace・metric・log を整備する | 未完了 | [O05](https://github.com/sauna-studio/sauna-api/issues/33) |
| [Q02](https://github.com/sauna-studio/sauna-infrastructure/issues/3) | Cloud Run・Cloud SQL の Terraform を設計・検証する | 未完了 | [B08](https://github.com/sauna-studio/sauna-api/issues/34) |
| [Q03](https://github.com/sauna-studio/sauna-infrastructure/issues/4) | staging 用 CI/CD と Environment を定義する | 未完了 | [Q02](https://github.com/sauna-studio/sauna-infrastructure/issues/3) |
| [Q04](https://github.com/sauna-studio/sauna-docs/issues/3) | 障害対応・backup・復旧手順を整備する | 未完了 | [P07](https://github.com/sauna-studio/sauna-api/issues/36)、[Q03](https://github.com/sauna-studio/sauna-infrastructure/issues/4) |
| [Q05](https://github.com/sauna-studio/sauna-docs/issues/4) | MVP の受け入れ・リリース判定を実施する | 未完了 | [G05](https://github.com/sauna-studio/.github/issues/6)、[P06](https://github.com/sauna-studio/sauna-api/issues/35)、[T15](https://github.com/sauna-studio/sauna-automation/issues/20)、[W13](https://github.com/sauna-studio/sauna-automation/issues/28)、[T01](https://github.com/sauna-studio/sauna-automation/issues/4)、[W04](https://github.com/sauna-studio/sauna-automation/issues/5)、[W05](https://github.com/sauna-studio/sauna-automation/issues/6)、[T02](https://github.com/sauna-studio/sauna-automation/issues/7)、[Q04](https://github.com/sauna-studio/sauna-docs/issues/3)、[C09](https://github.com/sauna-studio/sauna-web/issues/7) |
| [R01](https://github.com/sauna-studio/sauna-api/issues/16) | サウナ・テントの商品カタログ API を実装する | 完了 | なし |
| [R02](https://github.com/sauna-studio/sauna-api/issues/17) | リソース・在庫台帳を実装する | 完了 | なし |
| [R03](https://github.com/sauna-studio/sauna-api/issues/18) | 価格・営業日・時間帯ルールを実装する | 完了 | なし |
| [R04](https://github.com/sauna-studio/sauna-api/issues/19) | 空き状況検索 API を実装する | 完了 | なし |
| [R05](https://github.com/sauna-studio/sauna-api/issues/20) | 複数商品カートと見積もりを実装する | 完了 | なし |
| [R06](https://github.com/sauna-studio/sauna-api/issues/21) | 期限付き在庫 hold と競合制御を実装する | 完了 | なし |
| [R07](https://github.com/sauna-studio/sauna-api/issues/22) | 複数商品予約の支払待ち集約を原子的に作成する | 完了 | なし |
| [R08](https://github.com/sauna-studio/sauna-api/issues/23) | hold 失効・在庫解放ジョブを実装する | 完了 | なし |

### 基盤

| 計画 | Issue | 状態 | 未完了の前提 |
| --- | --- | --- | --- |
| [G01](https://github.com/sauna-studio/.github/issues/2) | Organization 共通開発基盤を整備する | 完了 | なし |
| [G02](https://github.com/sauna-studio/.github/issues/3) | 8 リポジトリを安全に初期化する | 完了 | なし |
| [G03](https://github.com/sauna-studio/.github/issues/4) | Organization Project と Issue グラフを構築する | 完了 | なし |
| [G04](https://github.com/sauna-studio/.github/issues/5) | Rulesets と Required Checks を設定する | 完了 | なし |
| [G05](https://github.com/sauna-studio/.github/issues/6) | 依存関係・コード・Secret のセキュリティ検査を整備する | 未完了 | なし |
| [G06](https://github.com/sauna-studio/sauna-docs/issues/1) | ADR と GitHub Wiki の運用を開始する | 完了 | なし |
| [G07](https://github.com/sauna-studio/.github/issues/7) | MCP・Skills とローカルツールの実行可能性を監査する | 完了 | なし |
| [G08](https://github.com/sauna-studio/.github/issues/8) | 言語別 CI とリリース・Environment 規約を整備する | 完了 | なし |

### Workspace

| 計画 | Issue | 状態 | 未完了の前提 |
| --- | --- | --- | --- |
| [W01](https://github.com/sauna-studio/sauna-automation/issues/2) | Google Workspace 認可と API 対応表を設計する | 完了 | なし |
| [W02](https://github.com/sauna-studio/sauna-automation/issues/3) | Directory による社員所属確認を実装する | 未完了 | なし |
| [W03](https://github.com/sauna-studio/sauna-api/issues/4) | Passkey 利用者と Workspace 社員 ID を紐付ける | 未完了 | [A04](https://github.com/sauna-studio/sauna-api/issues/13)、[W02](https://github.com/sauna-studio/sauna-automation/issues/3) |
| [W04](https://github.com/sauna-studio/sauna-automation/issues/5) | Calendar に予約・シフトの派生ビューを同期する | 未完了 | [O04](https://github.com/sauna-studio/sauna-api/issues/32)、[O05](https://github.com/sauna-studio/sauna-api/issues/33)、[W03](https://github.com/sauna-studio/sauna-api/issues/4) |
| [W05](https://github.com/sauna-studio/sauna-automation/issues/6) | Groups・Drive の必要範囲を連携する | 未完了 | [A06](https://github.com/sauna-studio/sauna-api/issues/15)、[W03](https://github.com/sauna-studio/sauna-api/issues/4) |
| [W06](https://github.com/sauna-studio/sauna-automation/issues/21) | Workspace の stable ID・active・Group 所属を検証する | 未完了 | [W02](https://github.com/sauna-studio/sauna-automation/issues/3)、[W05](https://github.com/sauna-studio/sauna-automation/issues/6) |
| [W07](https://github.com/sauna-studio/sauna-automation/issues/22) | 所属再検証・退職時の権限とセッション失効を実装する | 未完了 | [A06](https://github.com/sauna-studio/sauna-api/issues/15)、[W03](https://github.com/sauna-studio/sauna-api/issues/4)、[W06](https://github.com/sauna-studio/sauna-automation/issues/21) |
| [W08](https://github.com/sauna-studio/sauna-automation/issues/23) | Workspace OAuth token の安全な保管・更新・失効を実装する | 未完了 | [W03](https://github.com/sauna-studio/sauna-api/issues/4) |
| [W09](https://github.com/sauna-studio/sauna-automation/issues/24) | Calendar の予約・シフト・設備・閉鎖マッピングを実装する | 未完了 | [O03](https://github.com/sauna-studio/sauna-api/issues/31)、[W04](https://github.com/sauna-studio/sauna-automation/issues/5) |
| [W10](https://github.com/sauna-studio/sauna-automation/issues/25) | Calendar 同期の再試行・drift・再構築を検証する | 未完了 | [W09](https://github.com/sauna-studio/sauna-automation/issues/24) |
| [W11](https://github.com/sauna-studio/sauna-automation/issues/26) | Drive・Docs の運用資料参照を最小権限で連携する | 未完了 | [W08](https://github.com/sauna-studio/sauna-automation/issues/23)、[W05](https://github.com/sauna-studio/sauna-automation/issues/6) |
| [W12](https://github.com/sauna-studio/sauna-automation/issues/27) | Gmail による組織向け業務通知の境界を定義する | 未完了 | [O05](https://github.com/sauna-studio/sauna-api/issues/33)、[W08](https://github.com/sauna-studio/sauna-automation/issues/23) |
| [W13](https://github.com/sauna-studio/sauna-automation/issues/28) | Workspace adapter の契約・障害・所属検証テストを整備する | 未完了 | [W07](https://github.com/sauna-studio/sauna-automation/issues/22)、[W10](https://github.com/sauna-studio/sauna-automation/issues/25)、[W11](https://github.com/sauna-studio/sauna-automation/issues/26)、[W12](https://github.com/sauna-studio/sauna-automation/issues/27) |
| [W14](https://github.com/sauna-studio/sauna-automation/issues/29) | Google Cloud Swift SDK と Workspace REST adapter を区分する | 完了 | なし |

### Chat・MCP

| 計画 | Issue | 状態 | 未完了の前提 |
| --- | --- | --- | --- |
| [T01](https://github.com/sauna-studio/sauna-automation/issues/4) | Google Chat Sauna Bot を実装する | 未完了 | [P05](https://github.com/sauna-studio/sauna-api/issues/28)、[O05](https://github.com/sauna-studio/sauna-api/issues/33)、[W03](https://github.com/sauna-studio/sauna-api/issues/4) |
| [T02](https://github.com/sauna-studio/sauna-automation/issues/7) | sauna-mcp の認可付き業務ツールを実装する | 未完了 | [P05](https://github.com/sauna-studio/sauna-api/issues/28)、[P07](https://github.com/sauna-studio/sauna-api/issues/36)、[W03](https://github.com/sauna-studio/sauna-api/issues/4) |
| [T03](https://github.com/sauna-studio/sauna-automation/issues/8) | Google Chat Bot・Workspace Sync・MCP を別プロセスとして分離する | 未完了 | [T01](https://github.com/sauna-studio/sauna-automation/issues/4)、[T02](https://github.com/sauna-studio/sauna-automation/issues/7) |
| [T04](https://github.com/sauna-studio/sauna-automation/issues/9) | Google Chat イベントの送信元検証と重複排除を実装する | 未完了 | [T01](https://github.com/sauna-studio/sauna-automation/issues/4) |
| [T05](https://github.com/sauna-studio/sauna-automation/issues/10) | Bot の施設・空き状況・予約 read-only 照会を実装する | 未完了 | [P05](https://github.com/sauna-studio/sauna-api/issues/28)、[T01](https://github.com/sauna-studio/sauna-automation/issues/4) |
| [T06](https://github.com/sauna-studio/sauna-automation/issues/11) | 予約・決済の業務通知を Google Chat に配信する | 未完了 | [O05](https://github.com/sauna-studio/sauna-api/issues/33)、[T01](https://github.com/sauna-studio/sauna-automation/issues/4) |
| [T07](https://github.com/sauna-studio/sauna-automation/issues/12) | シフト変更と業務予定を Google Chat へ通知する | 未完了 | [O04](https://github.com/sauna-studio/sauna-api/issues/32)、[O05](https://github.com/sauna-studio/sauna-api/issues/33)、[T01](https://github.com/sauna-studio/sauna-automation/issues/4) |
| [T08](https://github.com/sauna-studio/sauna-automation/issues/13) | サポート件数照会と将来の Chat bridge 境界を定義する | 未完了 | [O01](https://github.com/sauna-studio/sauna-api/issues/29)、[T01](https://github.com/sauna-studio/sauna-automation/issues/4) |
| [T09](https://github.com/sauna-studio/sauna-automation/issues/14) | 洪水・天候閉鎖と業務障害を Google Chat へ通知する | 未完了 | [O03](https://github.com/sauna-studio/sauna-api/issues/31)、[O05](https://github.com/sauna-studio/sauna-api/issues/33)、[T01](https://github.com/sauna-studio/sauna-automation/issues/4) |
| [T10](https://github.com/sauna-studio/sauna-automation/issues/15) | 敏感操作の action request と fresh Passkey 承認を実装する | 未完了 | [A04](https://github.com/sauna-studio/sauna-api/issues/13)、[A06](https://github.com/sauna-studio/sauna-api/issues/15)、[P07](https://github.com/sauna-studio/sauna-api/issues/36)、[T01](https://github.com/sauna-studio/sauna-automation/issues/4) |
| [T11](https://github.com/sauna-studio/sauna-automation/issues/16) | sauna-mcp の OAuth 2.1互換認可を検証する | 未完了 | [T02](https://github.com/sauna-studio/sauna-automation/issues/7) |
| [T12](https://github.com/sauna-studio/sauna-automation/issues/17) | read-only MCP tools の schema と結果範囲を整備する | 未完了 | [O01](https://github.com/sauna-studio/sauna-api/issues/29)、[O04](https://github.com/sauna-studio/sauna-api/issues/32)、[T02](https://github.com/sauna-studio/sauna-automation/issues/7) |
| [T13](https://github.com/sauna-studio/sauna-automation/issues/18) | Bot・MCP の独立 Tool/Security Review を実施する | 未完了 | [T05](https://github.com/sauna-studio/sauna-automation/issues/10)、[T06](https://github.com/sauna-studio/sauna-automation/issues/11)、[T07](https://github.com/sauna-studio/sauna-automation/issues/12)、[T08](https://github.com/sauna-studio/sauna-automation/issues/13)、[T09](https://github.com/sauna-studio/sauna-automation/issues/14)、[T10](https://github.com/sauna-studio/sauna-automation/issues/15)、[T11](https://github.com/sauna-studio/sauna-automation/issues/16)、[T12](https://github.com/sauna-studio/sauna-automation/issues/17)、[T02](https://github.com/sauna-studio/sauna-automation/issues/7)、[T04](https://github.com/sauna-studio/sauna-automation/issues/9) |
| [T14](https://github.com/sauna-studio/sauna-automation/issues/19) | 自動化処理の rate limit・retry・可観測性を整備する | 未完了 | [T01](https://github.com/sauna-studio/sauna-automation/issues/4)、[T02](https://github.com/sauna-studio/sauna-automation/issues/7)、[Q01](https://github.com/sauna-studio/sauna-infrastructure/issues/2) |
| [T15](https://github.com/sauna-studio/sauna-automation/issues/20) | Bot・MCP の CI・非本番検証・運用手順を整備する | 未完了 | [T13](https://github.com/sauna-studio/sauna-automation/issues/18)、[T14](https://github.com/sauna-studio/sauna-automation/issues/19)、[T03](https://github.com/sauna-studio/sauna-automation/issues/8) |
