#! /usr/bin/env python3
# -*- coding: utf-8 -*-
"""
京都産業大学の食堂のメニューをWebスクレイピングして、全食堂の名前、詳細URLをリスト化するプログラム。
"""

__author__ = "Uchiyama Shotaro"
__version__ = "1.0.0"
__date__ = "2025-12-25"

import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

def get_canteen_list():
    base_url = "https://www.kyoto-su.ac.jp/campuslife/welfare/"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    }

    try:
        response = requests.get(base_url, headers=headers)
        response.encoding = response.apparent_encoding # 文字化け防止
        soup = BeautifulSoup(response.text, 'html.parser')

        canteens = []
        
        # 食堂が並んでいるカラムを取得
        columns = soup.select('div.mt-be-column.col')

        for col in columns:
            title_tag = col.select_one('h3.ptitle_t2')
            link_tag = col.select_one('a.plink_ptn1')
            img_tag = col.select_one('img')

            if title_tag and link_tag:
                name = title_tag.get_text(strip=True)
                relative_url = link_tag.get('href')
                # 相対パスを絶対パスに変換
                detail_url = urljoin(base_url, relative_url)
                
                img_url = urljoin(base_url, img_tag.get('src')) if img_tag else None

                canteens.append({
                    "name": name,
                    "url": detail_url,
                    "image": img_url
                })

        return canteens

    except Exception as e:
        print(f"Error during scraping: {e}")
        return []

if __name__ == "__main__":
    results = get_canteen_list()
    for i, shop in enumerate(results):
        print(f"[{i+1}] {shop['name']}")
        print(f"    URL: {shop['url']}")