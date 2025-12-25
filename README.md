# 1. 起動方法
- 仮想環境（venv）を有効化する
```bash
source venv/bin/activate
```

```bash
pip install line-bot-sdk flask python-dotenv requests PyJWT cryptography jwcrypto
```


- ngrokを動かして、ローカルサーバーを外部へ公開する。
```bash
ngrok http 5000
```

- 画面に表示される Forwarding の https://xxxx-xxxx.ngrok-free.app というURLをコピーする。
- LINE Developersコンソールの 「Messaging API設定」 タブを開きます。
- Webhook URL の項目に、先ほどのngrokのURL ＋ /callback を入力します。（例: https://xxxx-xxxx.ngrok-free.app/callback）