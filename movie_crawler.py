#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
電影網站爬蟲 - 爬取 10 頁電影資料
網址: https://ssr1.scrape.center/page/1 ~ 10
"""

import requests
from bs4 import BeautifulSoup
import csv
import time

def crawl_movie_page(page_num):
    """爬取單頁電影資料"""
    url = f"https://ssr1.scrape.center/page/{page_num}"
    
    try:
        print(f"📄 正在爬取第 {page_num} 頁：{url}")
        
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        
        response = requests.get(url, headers=headers, timeout=10)
        response.encoding = 'utf-8'
        
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, 'html.parser')
            movies = []
            
            # 找到所有電影項目
            movie_items = soup.find_all('div', class_='el-card')
            
            for item in movie_items:
                try:
                    # 電影名稱
                    name_tag = item.find('a', class_='name')
                    name = name_tag.get_text(strip=True) if name_tag else "N/A"
                    
                    # 電影圖片 URL
                    img_tag = item.find('img', class_='cover')
                    image_url = img_tag['src'] if img_tag and 'src' in img_tag.attrs else "N/A"
                    
                    # 評分
                    score_tag = item.find('p', class_='score')
                    score = score_tag.get_text(strip=True) if score_tag else "N/A"
                    
                    # 類型
                    categories = item.find_all('button', class_='category')
                    genres = ','.join([cat.get_text(strip=True) for cat in categories]) if categories else "N/A"
                    
                    movies.append({
                        'name': name,
                        'image_url': image_url,
                        'genres': genres,
                        'score': score
                    })
                    
                except Exception as e:
                    print(f"   ⚠️ 解析單部電影時發生錯誤：{e}")
                    continue
            
            print(f"   ✅ 成功爬取 {len(movies)} 部電影")
            return movies
        
        else:
            print(f"   ❌ HTTP 錯誤：{response.status_code}")
            return []
    
    except Exception as e:
        print(f"   ❌ 爬取錯誤：{e}")
        return []

def crawl_all_movies(total_pages=10):
    """爬取所有頁面的電影資料"""
    all_movies = []
    
    print("🎬 開始爬取電影資料...")
    print("="*60)
    
    for page in range(1, total_pages + 1):
        movies = crawl_movie_page(page)
        all_movies.extend(movies)
        
        # 避免請求過快，暫停 1 秒
        if page < total_pages:
            time.sleep(1)
    
    print("="*60)
    print(f"✅ 爬取完成！共 {len(all_movies)} 部電影")
    
    return all_movies

def save_to_csv(movies, filename='movie.csv'):
    """將電影資料存成 CSV 檔案"""
    print(f"\n💾 正在儲存至 {filename}...")
    
    with open(filename, 'w', newline='', encoding='utf-8-sig') as f:
        fieldnames = ['name', 'image_url', 'genres', 'score']
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        
        writer.writeheader()
        writer.writerows(movies)
    
    print(f"✅ 已儲存 {len(movies)} 筆資料至 {filename}")

def display_sample_data(movies, count=5):
    """顯示示範資料"""
    print("\n" + "="*80)
    print(f"📊 電影資料示範（前 {count} 筆）")
    print("="*80)
    
    for i, movie in enumerate(movies[:count], 1):
        print(f"\n{i}. 電影名稱：{movie['name']}")
        print(f"   評分：{movie['score']}")
        print(f"   類型：{movie['genres']}")
        print(f"   圖片：{movie['image_url'][:60]}...")

def main():
    # 爬取 10 頁電影資料
    movies = crawl_all_movies(total_pages=10)
    
    if movies:
        # 顯示示範資料
        display_sample_data(movies)
        
        # 儲存成 CSV
        save_to_csv(movies)
        
        print("\n🎉 所有任務完成！")
    else:
        print("\n❌ 沒有爬取到任何資料")

if __name__ == "__main__":
    main()
