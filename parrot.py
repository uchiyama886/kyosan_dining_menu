# !/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
LINE Botがユーザーからのメッセージを受け取り、おうむ返しするプログラム。
"""

__author__ = "Uchiyama Shotaro"
__version__ = "1.0.0"
__date__ = "2025-12-19"

import os
import json
from flask import Flask, request, abort
from linebot import LineBotApi, WebhookHandler
from linebot.exceptions import InvalidSignatureError
from linebot.models import MessageEvent, TextMessage, TextSendMessage
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

# 1. 保存されたトークン情報を読み込む関数
def get_stored_access_token():
    try:
        with open("token_info.json", "r") as f:
            data = json.load(f)
            return data.get("access_token")
    except FileNotFoundError:
        print("❌ Error: token_info.json が見つかりません。token_manager.py を実行してください。")
        return None

# 2. LINEの設定
# チャネルシークレットは署名検証（LINEからの正しい通信か確認）に必要
channel_secret = os.getenv("LINE_CHANNEL_SECRET")
access_token = get_stored_access_token()

if not access_token:
    exit(1)

line_bot_api = LineBotApi(access_token)
handler = WebhookHandler(channel_secret)

# 3. Webhookの受け口（コールバック）
@app.route("/callback", methods=['POST'])
def callback():
    # LINEからの署名検証
    signature = request.headers['X-Line-Signature']
    body = request.get_data(as_text=True)

    try:
        handler.handle(body, signature)
    except InvalidSignatureError:
        abort(400)

    return 'OK'

# 4. メッセージを受け取った時の処理（おうむ返し）
@handler.add(MessageEvent, message=TextMessage)
def handle_message(event):
    # ユーザーが送ったテキストを取得
    user_message = event.message.text
    
    # 同じテキストを返信（返信には reply_token を使用）
    line_bot_api.reply_message(
        event.reply_token,
        TextSendMessage(text=f"「{user_message}」ですね！メニュー機能は準備中です。")
    )

if __name__ == "__main__":
    # ローカル開発用に 5000ポートで起動
    app.run(port=5000)