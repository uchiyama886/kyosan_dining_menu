# !/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
公開鍵を生成して、ファイルに保存し、コンソールに表示するスクリプト。
LINE Developers に公開鍵を登録するために使用します。
"""

__author__ = "Uchiyama Shotaro"
__version__ = "1.0.0"
__date__ = "2025-12-19"

from jwcrypto import jwk
import json

# 1. 鍵ペア（秘密鍵・公開鍵）の生成
key = jwk.JWK.generate(kty='RSA', alg='RS256', use='sig', size=2048)

# 2. 秘密鍵を書き出し
private_key = key.export_private()
with open("private_key.json", "w") as f:
    f.write(private_key)

# 3. 公開鍵を表示（LINEコンソール登録用）
public_key = key.export_public()
print("--- [重要] 下の公開鍵をコピーして LINE Developers に登録してください ---")
print(json.dumps(json.loads(public_key), indent=2))
print("------------------------------------------------------------------")
print("✅ private_key.json を作成しました。")