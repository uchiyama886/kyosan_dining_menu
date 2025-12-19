# !/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
.env から情報を読み取り、LINE APIと通信してトークンを取得するプログラム。
"""

__author__ = "Uchiyama Shotaro"
__version__ = "1.0.0"
__date__ = "2025-12-19"

import jwt
from jwt.algorithms import RSAAlgorithm
import time
import json
import os
import requests
from dotenv import load_dotenv

# .env ファイルから環境変数を読み込み
load_dotenv()

def get_channel_access_token():
    """
    ご提示いただいた手順に基づき、JWTを生成して
    ステートレスアクセストークン(v2.1)を発行する関数
    """
    
    # 1. 秘密鍵(private_key.json)の読み込み
    try:
        with open("private_key.json", "r") as f:
            private_key_dict = json.load(f)
    except FileNotFoundError:
        print("❌ Error: private_key.json が見つかりません。")
        return None

    # 2. ヘッダーの作成 (kid を指定)
    headers = {
        "alg": "RS256",
        "typ": "JWT",
        "kid": os.getenv("LINE_KID")
    }

    # 3. ペイロードの作成
    channel_id = os.getenv("LINE_CHANNEL_ID")
    now = int(time.time())
    
    payload = {
        "iss": channel_id,                # チャネルID
        "sub": channel_id,                # チャネルID
        "aud": "https://api.line.me/",    # 固定
        "exp": now + (60 * 30),           # JWTの有効期限 (30分)
        "token_exp": 60 * 60 * 24 * 30    # 発行トークンの有効期限 (30日)
    }

    # 4. JWK形式の秘密鍵を署名用の形式に変換 (ご提示のリファレンス通り)
    key = RSAAlgorithm.from_jwk(private_key_dict)

    # 5. JWTを生成（署名）
    jwt_assertion = jwt.encode(
        payload, 
        key, 
        algorithm="RS256", 
        headers=headers, 
        json_encoder=None
    )

    # 6. 生成したJWTを使用して LINE API にトークン発行を依頼
    url = "https://api.line.me/oauth2/v2.1/token"
    data = {
        "grant_type": "client_credentials",
        "client_assertion_type": "urn:ietf:params:oauth:client-assertion-type:jwt-bearer",
        "client_assertion": jwt_assertion
    }
    
    response = requests.post(url, data=data)

    if response.status_code == 200:
        return response.json().get("access_token")
    else:
        print(f"❌ Error: {response.status_code}")
        print(response.json())
        return None

# --- 動作確認用 ---
if __name__ == "__main__":
    token = get_channel_access_token()
    if token:
        print("✅ JWT生成およびトークンの取得に成功しました！")
        print(f"Access Token: {token[:30]}...") 
    else:
        print("❌ トークン取得に失敗しました。")