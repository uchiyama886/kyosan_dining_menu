# 開発手法
## 1. 環境構築
### 1.1 仮想環境（venv）の構築
- プロジェクトごとにライブラリを分離するため、仮想環境を作成して有効化します。
```$ python -m venv venv```
```$ source venv/bin/activate```

### 1.2 必要なライブラリのインストール
```$ pip install line-bot-sdk flask requests beautifulsoup4 python-dotenv```
```$ pip freeze > requirements.txt```


### 1.3 ディレクトリの構築
```text
kyosan_dining_menu/
├── app.py              # メインのサーバープログラム
├── scraper.py          # スクレイピングロジック
├── database.py         # アレルギー設定などのDB操作
├── .env                # LINEトークンなどの秘匿情報（Git管理外）
├── .gitignore          # Git管理除外設定
├── requirements.txt    # ライブラリ一覧
└── static/             # 画像など（Figmaで書き出した素材など）
```

### 1.4 LINE Developerの準備
- LINE Developersにログイン
- プロバイダーを作成し、Messaging APIチャネルを作成。

### 1.5 LINE_CHANNEL_SECRETの発行
- LINE公式アカウントを作成。
- 設定から、Message APIの利用を許可する。
- 発行されたCHANNEL_SECRETをメモする。

### 1.6 LINE_CHANNEL_ACCESS_TOKENの発行
- 次の手順で、チャネルアクセストークンv2.1を発行することで、Message APIで使うアクセストークンを作成する。
1. アサーション署名キーを発行する
2. JWTを生成する
3. チャネルアクセストークンv2.1を発行する

- JWTと鍵生成に必要なライブラリを追加します。
```$ pip install jwcrypto PyJWT cryptography```
```$ pip freeze > requirements.txt```

- keygen.pyを追加し、実行してprivate_key.jsonを生成する。
```$ python keygen.py```

- LINE DeveloperコンソールのMessageing APIチャネルから公開鍵を登録する。
- 発行されたkidを.envに記述する。

- JWT生成のためのauth.pyを作成し、実行する。
```$ python auth.py```

- 生成したJWTで、チャネルアクセストークンv2.1を発行するtoken_manager.pyを作成し、実行する。
```$ python token_manager.py```
- 生成されるtoken_info.jsonのチャネルアクセストークンは30日間有効です。

### 1.7 環境変数の設定
```
LINE_CHANNEL_ID=あなたのチャネルのid
LINE_CHANNEL_ACCESS_TOKEN=あなたのアクセストークン
LINE_CHANNEL_SECRET=あなたのチャネルシークレット
LINE_KID=あなたのkid
```

### 1.8 .envの設定
```
# Python
__pycache__/
*.py[cod]
venv/
.env

# macOS
.DS_Store

# env file
.env
private_key.json
token_info.json
```

## 2. テストプログラムの実装
### 2.1 ローカルサーバーを外部公開する準備
- 一時的に「公開URL」を発行してくれる ngrok（エングロック）を使用する。
- 公式サイトからダウンロードし、次のコマンドを実行
```$ ngrok http 5000```

- 画面に表示される Forwarding の https://xxxx-xxxx.ngrok-free.app というURLをコピーする。
- LINE Developersコンソールの 「Messaging API設定」 タブを開く。
- Webhook URL の項目に、先ほどのngrokのURL ＋ /callback を入力する。
- 「Webhookの利用」をONにし、「検証」ボタンを押し、「成功」と出れば通信OKです！

例: https://xxxx-xxxx.ngrok-free.app/callback


### 2.2 おうむ返しプログラムの実装・テスト
- ユーザーが送ったメッセージをそのまま返す、おうむ返し（parrot.py）を実装する。
- 実行後にLINEアプリからメッセージを送信して、返信があるかテストする。

## 2. Webサイトのスクレイピング
### 2.1 食堂サイトからスクレイピングをする
- 食堂サイト（https://www.kyoto-su.ac.jp/campuslife/welfare/）から全食堂の名前とリンクをリストに変換するscraper.pyを作成する。

- 実行して、エラーが出ないか、出力がきちんとされているか確認する。
```$ python scraper.py```

### 2.2 LINEアプリのトーク画面にリッチメニューを追加する。
- トーク画面にリッチメニューを用意し、scraper.pyと通信できるようにする。

1. リッチメニューの画像を準備する。
2. リッチメニューを作成する。
- LINE Offical Account Managerのトークルーム管理→リッチメニューを選択
- コンテンツ設定でボタンを配置し、以下のように設定します：
    タイプ: メッセージ、テキスト: メニューを確認
3. 保存して、LINEアプリでリッチメニューが表示されることを確認する。