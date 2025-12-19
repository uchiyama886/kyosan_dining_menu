# !/user/local/bin/python3
# -*- coding: utf-8 -*-

"""
LINEプラットフォームから最新のトークンとキーIDを取得し、ローカルファイルに保存するプログラム。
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

TOKEN_FILE = "token_info.json"

def issue_and_save_token():
    """
    JWTアサーションを使用してアクセストークンv2.1を発行し、
    access_tokenとkey_idをファイルに保存する。
    """
    
    # --- 1. JWTの生成 ---
    try:
        with open("private_key.json", "r") as f:
            private_key_dict = json.load(f)
    except FileNotFoundError:
        print("❌ Error: private_key.json が見つかりません。keygen.pyを先に実行してください。")
        return

    headers = {
        "alg": "RS256",
        "typ": "JWT",
        "kid": os.getenv("LINE_KID")
    }

    channel_id = os.getenv("LINE_CHANNEL_ID")
    now = int(time.time())
    
    payload = {
        "iss": channel_id,
        "sub": channel_id,
        "aud": "https://api.line.me/",
        "exp": now + (60 * 30),
        "token_exp": 60 * 60 * 24 * 30  # 最大30日間有効なトークンをリクエスト
    }

    key = RSAAlgorithm.from_jwk(private_key_dict)
    jwt_assertion = jwt.encode(payload, key, algorithm="RS256", headers=headers)

    # --- 2. トークン発行エンドポイントの実行 ---
    url = "https://api.line.me/oauth2/v2.1/token"
    data = {
        "grant_type": "client_credentials",
        "client_assertion_type": "urn:ietf:params:oauth:client-assertion-type:jwt-bearer",
        "client_assertion": jwt_assertion
    }
    
    print("📡 LINEプラットフォームにトークン発行をリクエスト中...")
    response = requests.post(url, data=data)

    if response.status_code == 200:
        res_data = response.json()
        
        # --- 3. チャネルアクセストークンとキーIDのペアを保管 ---
        token_info = {
            "access_token": res_data.get("access_token"),
            "key_id": res_data.get("key_id"),
            "issued_at": now,
            "expires_in": res_data.get("expires_in")
        }
        
        with open(TOKEN_FILE, "w") as f:
            json.dump(token_info, f, indent=4)
            
        print(f"✅ トークンとキーIDの保存に成功しました: {TOKEN_FILE}")
        print(f"🔑 Key ID: {token_info['key_id']}")
        return token_info
    else:
        print(f"❌ Error: {response.status_code}")
        print(response.json())
        return None

def load_stored_token():
    """
    保存されているトークン情報を読み込むユーティリティ関数
    """
    if os.path.exists(TOKEN_FILE):
        with open(TOKEN_FILE, "r") as f:
            return json.load(f)
    return None

if __name__ == "__main__":
    issue_and_save_token()