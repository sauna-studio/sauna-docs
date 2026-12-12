# ADR-0034 Google Cloud と Workspace のクライアント選択

Proposed / 2026-12-13

## 背景

[Workspace 連携の認可方針](0025-workspace-authorization.md) と [実装範囲の調査 #29](https://github.com/sauna-studio/sauna-automation/issues/29) に沿い、実装済みの操作と候補を区別する。対象は [sauna-automation の依存定義](https://github.com/sauna-studio/sauna-automation/blob/3dfd99bbf6e710c86ac0c92571a61b890577cc0d/Package.swift) と同じ時点のコードである。

## 決定

現在利用するのは自前の Swift 6 ライブラリ `WorkspaceDirectory` と Foundation の HTTP クライアントである。外部の Google SDK 依存はない。社員所属確認には Admin SDK Directory API v1 の2操作を使う。他の連携は機能ごとに必要な操作、主体、宛先と権限を確認した後に導入する。Google の認可は Sauna の Passkey 認証や施設ロールを代替しない。

以下のスコープ名は `https://www.googleapis.com/auth/` に続く部分を示す。表は実装または設計候補を記録したもので、認可の付与や実環境での動作を示すものではない。

### Google Cloud

[Google Cloud Swift 0.7.0](https://github.com/googleapis/google-cloud-swift/releases/tag/0.7.0) と、同じ版の各配布パッケージを調査した。下表の3製品はすべて未採用で、各リンクは調査時のリビジョンに固定した。導入時はサービスごとの専用実行 ID と [Application Default Credentials](https://docs.cloud.google.com/docs/authentication/application-default-credentials) を使い、長期鍵を配布しない。API が受理する OAuth スコープと IAM 権限は別に確認する。実行環境で発行されるトークンが下表の候補スコープに限定されるとは仮定しない。

| 対象と配布製品 | 調査した操作 | OAuth スコープの候補と IAM の制約 |
| --- | --- | --- |
| Cloud Tasks v2 [GoogleCloudTasksV2](https://github.com/googleapis/swift-google-cloud-tasks-v2/blob/bf89550cd921bdec8aad8f50747e8023c2c2771e/Package.swift) | [createTask](https://github.com/googleapis/swift-google-cloud-tasks-v2/blob/bf89550cd921bdec8aad8f50747e8023c2c2771e/Sources/GoogleCloudTasksV2/CloudTasks.swift#L298) | [REST のタスク作成](https://docs.cloud.google.com/tasks/docs/reference/rest/v2/projects.locations.queues.tasks/create) は `cloud-tasks` を受理する。対象キューに `cloudtasks.tasks.create`。完全なレスポンスや配信先の認可は別途検証する。 |
| Secret Manager v1 [GoogleCloudSecretManagerV1](https://github.com/googleapis/swift-google-cloud-secretmanager-v1/blob/47cb3213cc41d27ef1e576bc92f9ed85f678354e/Package.swift) | [accessSecretVersion](https://github.com/googleapis/swift-google-cloud-secretmanager-v1/blob/47cb3213cc41d27ef1e576bc92f9ed85f678354e/Sources/GoogleCloudSecretManagerV1/SecretManagerService.swift#L160) | [値の取得](https://docs.cloud.google.com/secret-manager/docs/reference/rest/v1/projects.secrets.versions/access) は `cloud-platform`。対象シークレットに `secretmanager.versions.access` を限定する。 |
| Cloud Storage [GoogleCloudStorage](https://github.com/googleapis/swift-google-cloud-storage/blob/2f53cd198fcc11e11e9f4e3c66f15f42d0389901/Package.swift) | [StorageClient](https://github.com/googleapis/swift-google-cloud-storage/blob/2f53cd198fcc11e11e9f4e3c66f15f42d0389901/Sources/GoogleCloudStorage/StorageClient.swift#L27) による読み取り候補 | [読み取りスコープ](https://docs.cloud.google.com/storage/docs/oauth-scopes) は `devstorage.read_only`。[オブジェクトの取得](https://docs.cloud.google.com/storage/docs/json_api/v1/objects/get) は `storage.objects.get`。このスコープはバケット一覧の取得も許し得る。IAM とアプリで対象の読み取りに絞り、列挙、変更、ACL の取得は行わない。 |

### Google Workspace

上記調査版の [生成サービス](https://github.com/googleapis/google-cloud-swift/tree/0fce6af472ba3e560f311a067a7e644717ce8ae7/generated) と [パッケージ一覧](https://github.com/googleapis/google-cloud-swift/tree/0fce6af472ba3e560f311a067a7e644717ce8ae7/pkgs) では、以下の操作を提供する製品は確認できなかった。Apps Script の関連型があっても、個別の業務 API を呼び出せる根拠にはならない。各 API のバージョンを固定し、型付き REST アダプターを操作単位で用意する。

| API と公式仕様 | 主体とスコープ | 実装範囲 |
| --- | --- | --- |
| Directory v1 [users.get](https://developers.google.com/workspace/admin/directory/reference/rest/v1/users/get) | 委任管理者のユーザー OAuth、`admin.directory.user.readonly` | 実装済み。紐付け済み ID で1件ずつ取得する。 |
| Groups の所属確認は Directory v1 [members.hasMember](https://developers.google.com/workspace/admin/directory/reference/rest/v1/members/hasMember) を使用 | 委任管理者のユーザー OAuth、`admin.directory.group.member.readonly` | 実装済み。構成済みのグループと対象ユーザーの組だけ照会する。異なるドメインを経由するネストは対象外。 |
| Chat v1 [リクエスト検証](https://developers.google.com/workspace/chat/verify-requests-from-chat) と [spaces.messages.create](https://developers.google.com/workspace/chat/api/reference/rest/v1/spaces.messages/create) | 同期応答は送信用 OAuth 不要。非同期通知は Chat アプリのサービスアカウント、`chat.bot` | 未実装。受信は構成に応じた署名と audience を検証する。送信はアプリが参加し許可されたスペースだけに限定する。 |
| Calendar v3 [calendars.insert](https://developers.google.com/workspace/calendar/api/v3/reference/calendars/insert) と [events.insert](https://developers.google.com/workspace/calendar/api/v3/reference/events/insert) | 連携専用ユーザーの OAuth、`calendar.app.created` | 未実装。アプリが作った専用カレンダーに投影する。予約の正本は Sauna API と PostgreSQL に置く。 |
| Drive v3 [files.get](https://developers.google.com/workspace/drive/api/reference/rest/v3/files/get) と Docs v1 [documents.get](https://developers.google.com/workspace/docs/api/reference/rest/v1/documents/get) | 対象資料を選択したユーザーの OAuth、`drive.file` | [未実装 #26](https://github.com/sauna-studio/sauna-automation/issues/26)。[このスコープ](https://developers.google.com/workspace/drive/api/guides/api-specific-auth) は編集も許し得る。許可された資料の読み取りにアプリ側で絞る。 |
| Gmail v1 [users.messages.send](https://developers.google.com/workspace/gmail/api/reference/rest/v1/users.messages/send) | 送信主体となるユーザーの OAuth、`gmail.send` | [任意の連携 #27](https://github.com/sauna-studio/sauna-automation/issues/27) は未実装。受信箱の読み取りを求めない。組織外と失効社員への送信はアプリ側で拒否する。 |

## 契約と確認範囲

[既存の Directory アダプター](https://github.com/sauna-studio/sauna-automation/blob/3dfd99bbf6e710c86ac0c92571a61b890577cc0d/Sources/WorkspaceDirectory/GoogleWorkspaceDirectory.swift) は `admin.googleapis.com` の固定パスに GET を送る。ユーザー照会では `admin_view` を指定し、[User](https://developers.google.com/workspace/admin/directory/reference/rest/v1/users) から `id,customerId,suspended,archived,isGuestUser,deletionTime` を取得する。ゲストと削除済みの社員を識別するため、当初の4項目に2項目を加えている。初回の本人紐付けとメール照会はこのアダプターの範囲外である。

[合成試験](https://github.com/sauna-studio/sauna-automation/blob/main/Tests/WorkspaceDirectoryTests/GoogleWorkspaceDirectoryTests.swift) は要求するスコープと操作の対応、リクエストと応答の処理を検証する。トークン発行、実際の付与範囲、テナントの管理権限と ACL は検証しない。[実テナントの照合 #3](https://github.com/sauna-studio/sauna-automation/issues/3) は引き続き必要である。

## 代替案と影響

共通の汎用 HTTP クライアントで任意の URL やスコープを渡す設計は、操作の境界をテストしにくい。全連携への SDK 一括導入も、未利用サービスの依存が増えるため見送る。

各 API の追加時に公式の対応版、必要な認可、拒否時の挙動を再確認し、対象操作に限って実装する。スコープを自動で追加せず、組織全体の委任は無効のまま維持する。実環境でのアクセスには別途承認を要する。
