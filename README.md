# Python 3.14 + SQLAlchemy + PostgreSQL Demo

Python 3.14とSQLAlchemy、PostgreSQLを使用したデモアプリケーションです。
Docker Composeで簡単に環境を構築できます。

## 構成

- **Python**: 3.14 (RC版)
- **SQLAlchemy**: 2.0.35
- **PostgreSQL**: 16 Alpine
- **psycopg2-binary**: 2.9.10

## ディレクトリ構成

```
python-sql/
├── .gitignore           # Git除外ファイル設定
├── docker-compose.yml   # Docker Compose設定
├── Dockerfile           # Pythonアプリケーション用Dockerfile
├── requirements.txt     # Python依存パッケージ
├── app/
│   ├── main.py         # デモアプリケーション
│   ├── models/         # SQLAlchemyモデル定義
│   │   ├── base.py     # ベースモデル・DB設定
│   │   └── user.py     # Userモデル
│   └── repositories/   # リポジトリパターン実装
│       └── user.py     # UserRepository
└── README.md           # このファイル
```

## 機能

このデモアプリケーションは、SQLAlchemyを使用した基本的なCRUD操作を実装しています：

- **Create**: ユーザーの作成
- **Read**: 全ユーザーの取得、IDによる取得
- **Update**: ユーザー情報の更新
- **Delete**: ユーザーの削除

## 使用方法

### 1. 環境の起動

```bash
docker-compose up --build
```

このコマンドで、PostgreSQLデータベースとPythonアプリケーションが起動します。

### 2. アプリケーションの実行確認

Docker Composeが起動すると、自動的にデモアプリケーションが実行されます。
ログで以下のような出力が確認できます：

```
==================================================
Python 3.14 + SQLAlchemy + PostgreSQL Demo
==================================================

[1] Initializing database...
[2] Creating users...
[3] Reading all users...
...
```

### 3. 環境の停止

```bash
docker-compose down
```

データベースのデータも削除する場合：

```bash
docker-compose down -v
```

## データベース接続情報

- **Host**: localhost
- **Port**: 5432
- **Database**: demo_db
- **User**: demo_user
- **Password**: demo_password

## カスタマイズ

### データベース接続情報の変更

`docker-compose.yml`の環境変数を編集してください：

```yaml
environment:
  POSTGRES_USER: your_user
  POSTGRES_PASSWORD: your_password
  POSTGRES_DB: your_database
```

### アプリケーションの変更

`app/main.py`を編集して、独自のロジックを追加できます。
変更後は以下のコマンドで再起動：

```bash
docker-compose restart app
```

## トラブルシューティング

### ポート5432が既に使用されている

別のPostgreSQLが起動している可能性があります。
`docker-compose.yml`のポートマッピングを変更してください：

```yaml
ports:
  - "5433:5432"  # ホスト側を5433に変更
```

### Python 3.14が見つからない

Python 3.14はRC版のため、イメージが利用できない場合は、
`Dockerfile`で安定版を使用してください：

```dockerfile
FROM python:3.13-slim
```

## ライセンス

MIT
