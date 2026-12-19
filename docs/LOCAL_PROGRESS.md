# 開発と検証の記録

## 2026-12-19 の確認範囲

[計画別の進捗](PLAN_STATUS.md) は全87件中26件、うちMVPは50件中17件が完了。今回の認証、決済、Web、検証環境の変更は追加の作業Issueで追跡しており、親計画の実接続やリリース判定は残っています。

| 対象 | 確認できたこと | 残る確認 |
| --- | --- | --- |
| 期限以降の入金の全額返金 | [API #142](https://github.com/sauna-studio/sauna-api/issues/142) の模擬通信と隔離 DB で、部分返金の確認後に古い応答が来ても再送を止め、保留中に請求が変われば在庫を維持することを確認。[ADR-0040](adr/0040-stripe-refund-verification.md) に記録 | [#24](https://github.com/sauna-studio/sauna-api/issues/24) の実接続、[#26](https://github.com/sauna-studio/sauna-api/issues/26) の保留と失敗の手動復旧 |
| Checkout の作成と再取得 | [API #140](https://github.com/sauna-studio/sauna-api/pull/140) で注文の参照値、同じキーでの再送、失効と入金の競合を模擬通信で検証。失効要求で入金が判明し、再照会が失敗した後も決済 ID と5件の割当を保持 | [#24](https://github.com/sauna-studio/sauna-api/issues/24) の実接続と決済成立時刻の確認 |
| 決済画面の復旧 | [API #141](https://github.com/sauna-studio/sauna-api/issues/141) の模擬一覧で完了を検出後、通信断と古い未払い応答を経ても5件の割当を維持。注文と照合して画面 ID を保存し、署名付きの通知を再送して決済 ID を補完 | [#26](https://github.com/sauna-studio/sauna-api/issues/26) の実運用での照会範囲と手動復旧 |
| Passkey | [API #138](https://github.com/sauna-studio/sauna-api/pull/138) で2種類の合成 HTTPS origin と仮想認証器を使い、DB から別々に発行したチャレンジによる登録と署名の検証、別 RP・別 origin・再利用の拒否を確認。ローカル HTTP の Cookie 名と DB の origin も照合 | [#10](https://github.com/sauna-studio/sauna-api/issues/10) の実ドメインと所有の確認、既存 DB での期限切れ行の削除運用、実機検証 |
| 入金通知 | [API #126](https://github.com/sauna-studio/sauna-api/pull/126) で署名付きの同じ通知を8件並行で渡し、受領を1件だけ保存。後から届く古い未払い情報で在庫を戻さないことを確認 | [#25](https://github.com/sauna-studio/sauna-api/issues/25) の実受信先、鍵管理、予約確定の権限と処理 |
| 失効と返金 | [API #128](https://github.com/sauna-studio/sauna-api/pull/128) で返金の検索中に別の照合が保存した結果を確認し、重複要求を抑止。[API #132](https://github.com/sauna-studio/sauna-api/pull/132) で失効前に入金と期限を再確認 | [#24](https://github.com/sauna-studio/sauna-api/issues/24) の Stripe テスト環境との実接続、決済成立時刻の取得と照合 |
| 通知が届かない決済 | [API #133](https://github.com/sauna-studio/sauna-api/pull/133) のローカル試験で、指定した1施設の未照合分を最大32件ずつ巡回。返金の応答を失った後、保存したキーから保留を確認し、再送せずに成功を確認してから全5割当を解放 | [#26](https://github.com/sauna-studio/sauna-api/issues/26) の運用環境での起動と手動復旧 |
| 返金履歴 | [API #135](https://github.com/sauna-studio/sauna-api/pull/135) の試験で、返金開始の記録に失敗したら要求を送らず、結果の記録に失敗したら在庫を保持して再照会。保留中に返金 ID が変われば古い応答を拒否 | [#36](https://github.com/sauna-studio/sauna-api/issues/36) の操作主体・拒否の記録、改ざん対策、閲覧と保持 |
| Web の依存更新 | 顧客 Web の [Lucide](https://github.com/sauna-studio/sauna-web/pull/68)、[Node 型](https://github.com/sauna-studio/sauna-web/pull/69)、[shadcn-svelte](https://github.com/sauna-studio/sauna-web/pull/70) を合わせた状態で単体245件と Playwright 76件が成功。同時点の管理 Web では単体70件と Playwright 22件が成功 | [TypeScript 7 の再検証](https://github.com/sauna-studio/sauna-web/issues/35#issuecomment-7862533660)。両アプリで7.0.2は型検査、7.1.2は Bun の同期処理・lint・型生成で失敗し、6.0.3を維持 |
| Web の操作 | [人数プレビュー](https://github.com/sauna-studio/sauna-web/pull/72) は Firefox の再読み込みで2人に戻る。[カート](https://github.com/sauna-studio/sauna-web/pull/75) は WebKit で仮押さえの応答が途切れても結果へフォーカスが移り、待機中に選び直した入力欄は維持 | [実機と支援技術](https://github.com/sauna-studio/sauna-web/issues/7) での確認、未実装の業務画面 |
| 検証環境 | [API #129](https://github.com/sauna-studio/sauna-api/pull/129) で使い捨て VM の時刻変更を確認。[API #136](https://github.com/sauna-studio/sauna-api/pull/136) で、ポートの使用中を示す `EADDRINUSE` の場合に限り、最大35秒間再試行。PostgreSQL 18 の通常294件と別 VM の制限ロール1件を続けて2組実行し、両方成功 | [#111](https://github.com/sauna-studio/sauna-api/issues/111) で過去の失敗と上流の修正を追跡。過去の全事例の原因は未確定 |
| コード検査 | [12月14日の週次 CodeQL](https://github.com/sauna-studio/.github/issues/6#issuecomment-7861694022) で設定済みの7リポジトリが解析とアップロードに成功。該当コミットの解析対象内で検出0件 | Swift 本体、Svelte コンポーネント全体、Markdown、未設定の2リポジトリの検査範囲 |

決済試験には模擬ゲートウェイと使い捨ての PostgreSQL 18 を使いました。通常のサーバーでは決済を有効にしていません。[MVP のリリース判定](https://github.com/sauna-studio/sauna-docs/issues/4) は継続中です。

### Web の追加検証

[利用者 Web](https://github.com/sauna-studio/sauna-web/pull/77) と [管理 Web](https://github.com/sauna-studio/sauna-admin-web/pull/57) に、既定の Chromium と分けて WebKit と Firefox を実行する設定を追加しました。以下は配色修正後の成功件数です。macOS 27.3、Bun 1.4.4、Playwright 1.66.0 を使いました。

| 対象 | 単体 | Chromium 160 | WebKit 27.2 | Firefox 162 |
| --- | ---: | ---: | ---: | ---: |
| [利用者 Web](https://github.com/sauna-studio/sauna-web/pull/78) | 245 | 90 | 90 | 45 |
| [管理 Web](https://github.com/sauna-studio/sauna-admin-web/pull/59) | 70 | 26 | 26 | 13 |

公開画面の試験では Chromium と WebKit は PC・モバイル幅の合計、Firefox は PC の件数です。認証操作には合成応答を使いました。別に、PC の3エンジンでホームとログイン画面の文字や入力枠を測定しました。対象の色と状態の延べ78組のうち、通常文字4.5、入力枠3のコントラスト比を下回る組み合わせが39組から0組に減りました。[測定対象と手順](https://github.com/sauna-studio/sauna-web/issues/7#issuecomment-7863188338) の範囲に限ります。

[ローカル API](https://github.com/sauna-studio/sauna-api/pull/136)、使い捨て PostgreSQL 18、Chromium の仮想認証器を使った別の結合試験は利用者3件、管理2件が成功しました。利用者がテントの張数を変更して再見積もりし、別タブで決済前に取り消した後、DB で割当5件の解放と有効分0件を確認しました。対象のテスト施設では、決済試行と返金履歴のレコードがそれぞれ0件でした。管理 Web ではスタッフ本人の Passkey 管理を確認しました。社員の所属と施設ごとの業務権限は未検証です。

## 2026-12-13 の確認範囲

9リポジトリの進捗は[計画別の完了状況と未完了の前提](PLAN_STATUS.md)で確認できます。対象はMVP、開発基盤、Workspace、Chat・MCPです。計画単位で未完了でも、外部サービスを使わず検証できる範囲は個別のIssueで進めています。

| 領域 | 確認できたことと証跡 | 残る確認 |
| --- | --- | --- |
| 顧客の予約 | [Web #59](https://github.com/sauna-studio/sauna-web/pull/59) でテントの張数変更と再見積もりを検証。仮想Passkey・ローカルAPI・使い捨てPostgreSQL 18で宿泊と翌日のサウナを予約し、別タブから決済前に取り消して全割当の解放を確認 | 決済後の予約管理、スタッフとの会話、実機・支援技術 |
| 支払いと返金 | [API #120](https://github.com/sauna-studio/sauna-api/pull/120) で模擬応答の通貨と決済IDを照合。[API #123](https://github.com/sauna-studio/sauna-api/pull/123) のローカル試験で署名、再送期限、逆順応答を確認 | Stripe実接続、イベントの重複排除、確定処理、施設ごとの取消規定 |
| 社員資格 | [Automation #43](https://github.com/sauna-studio/sauna-automation/pull/43) でDirectoryの模擬応答から合成ストアまで検証。不明な応答では失効させず、非所属が確定した場合の監査は1回 | 実テナントの権限・資格情報、施設の認可と永続化 |
| Passkey | [API #114](https://github.com/sauna-studio/sauna-api/pull/114) で期限切れから24時間の保持と競合を使い捨てDBで検証 | 本番のRPとOrigin、既存DBへの適用、全Passkey喪失時の本人確認と回復 |
| 開発基盤 | [共通基盤 #46](https://github.com/sauna-studio/.github/pull/46) でPythonとActionsのCodeQL検査を確認。従来の分類で比較を維持 | Swiftと残りのリポジトリの検査範囲 |

各PRに個別の実行結果とレビュー記録があります。顧客・スタッフ双方の全シナリオ、本番環境の復旧、実際の請求と返金を含む受け入れは終わっていません。[リリース判定 Q05](https://github.com/sauna-studio/sauna-docs/issues/4) は継続中です。

## 進捗表を更新する

Python 3.11以降と、対象リポジトリを読み取れるGitHub CLIを使います。引数には共通基盤の [Issue対応表](https://github.com/sauna-studio/.github/blob/main/docs/provisioning-results.json) のローカルパスを渡します。

```sh
python3 scripts/plan_report.py ../sauna-github/docs/provisioning-results.json
python3 -m unittest discover -s scripts -v
```

最初のコマンドはGitHubからIssueの状態と依存先を読み、照合後に `docs/PLAN_STATUS.md` を更新します。複数回の取得中にIssueの状態が変わり得るため、リリース判定時に再取得します。テストは外部接続不要です。

---

## 2026-11-01 時点の記録

以下は当時のローカル環境と検証の記録です。

### 実装した基盤

- sauna-api: Hummingbird実HTTPサーバ、OpenAPI生成契約、PostgresNIOローカル接続pool/診断、Apple container build/runとPostgreSQL18。
- sauna-web: 指定Bun/Svelte5スタック、Vintage/Pumpkin切替、非PII人数preview、生成OpenAPI型。
- sauna-admin-web: 同スタックのreadonly shell。認証・管理操作は未実装。
- .github / sauna-docs: Apple container・Web stackのADRとエージェント規則。

今回の変更はcodex/*ローカルブランチに保存し、push・新規PR・GitHub Actions・本番deployは実施していない。以前完了したGitHub基盤と今回のローカル検証は区別する。

### アクセス

- API: http://127.0.0.1:8080/health と /version
- 利用者Web: http://127.0.0.1:5173
- 管理者Web: http://127.0.0.1:5174
- DB: 127.0.0.1:55432、sauna_local / sauna_app（ローカル専用）

起動中processを終了した後の再起動手順は各repoのdocs/LOCAL_DEVELOPMENT.mdを参照する。Webのpreviewは予約・決済の完了を意味しない。

### 検証

APIはhost Swift25tests（実DB4件を含む）、Python16testsとOpenAPI4examples、Apple containerのLinux release build/testを実施。Linuxはsecretを渡さずDB4件をskipし21件成功。実HTTP、SIGTERM、DB停止/再起動、timeout/cancelと回復も確認した。

両Webはfrozen install、型検査、lint、unit19件ずつ、production build、Playwright6件ずつ、実API smokeを成功。利用者フォームの競合修正後は追加60ケースも成功した。独立Review Agentが再実行し、Security Review AgentがDBのsecret/権限/所有資源保護を確認した。各repoのdocs/LOCAL_VALIDATION.mdに詳細を記録する。

DB passwordはユーザーが明示許可したローカル専用値のみ生成し、Git除外の私有ファイルに保存。値は記録しない。他のAPIキー・秘密鍵は要求も生成もしていない。

### ライブラリ方針と次の作業

公式のHummingbird/PostgresNIO/Swift OpenAPI、SvelteKitと指定Web libraryを利用。現時点でforkが必要な上流不具合は見つかっていない。必要になったら再現テスト、最小fork差分、固定revision、上流PRの順に追跡する。

業務schemaとAtlas migration、施設境界のDB制約・統合テストを追加した（ADR0008）。次はCI接続と認証済tenant context/API認可へ進む。Passkey、予約競合、Stripe、Workspaceは未実装。外部credentialが必要になった時点で確認する。Safari実機/iOS、リモートCI、本番環境は今回未検証。

### schema/migration追加段階

API Issue8/9のDB部分として6業務table、Atlas CE1.3.0の初回forward-only migration、trusted Git baselineの改変拒否、pglast8.7 ASTのDDL guardを実装。空replay DBへ適用/再適用、実drift列の検出/自動修復なし、実app接続SQL21拒否を成功。開発DBへ適用後のhost Swift25tests、Python26testsとOpenAPI4examplesも成功した。独立Review/Securityの未解決blocking指摘なし。

新しいcredentialは生成せず、承認済みlocal DB passwordをprivate一時configで利用した。app roleはDDL/owner/admin membership権限なし。複合FKによる越境参照拒否と、まだ未実装の施設別閲覧/操作認可を区別する。GitHub CIには未接続であり、Issue8/9全体は完了扱いにしていない。

### 施設アクセス・challenge段階

API Issue9のquery層とIssue10のchallenge基盤を追加。外部から生成/JSON decodeできないVerifiedSubjectと、各SQLで施設/active membership/roleを再検査するFacilityStoreを実装した。認証済subjectのproducerはまだなく、業務HTTPは公開していない。

PostgreSQL challenge tableと原子的consumeを追加し、CSPRNG nonceとSHA-256のbrowser-flow binding、RP/origin/purpose、DB時刻での期限を管理する。16並行consumeの1成功、row lock待ちで期限超過の拒否を実DB回帰で確認。host Swift38tests、SQL拒否29件、Python26testsが成功。詳細と独立review結果はsauna-api/docs/LOCAL_IDENTITY.md / LOCAL_VALIDATION.mdに記録する。

ローカル仮想認証器鍵/専用token生成はユーザー承認済み。Sauna本体での追加生成はメモリ上のnonceとflow bindingで、Passkey credentialやログインsessionはまだ生成していない。署名/UV・session/Workspace・公開認証API・remote CIは未実装/未検証の範囲として残る。

最終sourceのApple container/Linux release build/testも成功（24成功、secretを渡さないDB14件はskip）。API新imageの再起動後health/versionを実HTTPで確認した。上流WebAuthn評価はbeta1で38、修正済main固定SHAで63tests成功し、互換修正が既に本家にあるため重複forkなし。Sauna依存へは未追加。

### blindlog-api参照の固定

user指定blindlog-api@82a13ed73fff44984e8954781d669cf8320883eaのPackage/Sources/lockを基準にした構成・依存/fork評価をsauna-api/docs/BLINDLOG_REFERENCE.mdへ記録。自前production6targetsへ同じ厳格compiler設定を適用し、public/direct importsを修正。host build/実DB38testsとsubject境界scriptが成功、独立Review/Securityのblocking指摘なし。依存は無差別に追加せず、認証/型付きSQL/OTel等の採用評価の起点とする。ADR0010とWiki索引へ反映済み。今回もlocal-only。

ユーザー指示によりDependabotの失敗・通知は対応対象/ブロッカーから除外（ADR0011）。sauna-api#41の復旧待ちは行わず、依存差分/lockfileと通常build/test/reviewを継続する。GitHub上の状態変更は未実施。

blindlog参照の厳格設定はApple container/Linux releaseでもbuild/test成功（24成功、DB14件は秘密情報を渡さずskip、host実DB38件で補完）。
