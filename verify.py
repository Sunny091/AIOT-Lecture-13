#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
作業驗證腳本 - 檢查所有檔案是否完整
"""

import os
import sys

def check_file(filename, description):
    """檢查檔案是否存在"""
    if os.path.exists(filename):
        size = os.path.getsize(filename)
        print(f"✅ {filename:25s} ({size:>8,} bytes) - {description}")
        return True
    else:
        print(f"❌ {filename:25s} - {description} [缺少]")
        return False

def main():
    print("="*80)
    print("🔍 Lecture 13 作業檔案驗證")
    print("="*80)
    
    files_to_check = [
        # Part 1: 氣象資料
        ("weather_crawler.py", "氣象 API 爬蟲"),
        ("database_init.py", "資料庫初始化程式"),
        ("app.py", "Streamlit 網頁應用"),
        ("data.db", "SQLite 資料庫"),
        ("data.sql", "資料庫 SQL 備份"),
        
        # Part 2: 電影爬蟲
        ("movie_crawler.py", "電影網站爬蟲"),
        ("movie.csv", "電影資料 CSV"),
        
        # 文件
        ("README.md", "完整作業報告"),
        ("QUICKSTART.md", "快速開始指南"),
        ("requirements.txt", "套件需求清單"),
    ]
    
    print("\n📋 檔案清單：\n")
    all_exist = True
    
    for filename, description in files_to_check:
        if not check_file(filename, description):
            all_exist = False
    
    print("\n" + "="*80)
    
    if all_exist:
        print("🎉 所有檔案完整！")
        print("\n📊 統計資訊：")
        
        # 計算總行數
        total_lines = 0
        for filename, _ in files_to_check:
            if filename.endswith(('.py', '.csv', '.md', '.sql', '.txt')):
                try:
                    with open(filename, 'r', encoding='utf-8') as f:
                        lines = len(f.readlines())
                        total_lines += lines
                except:
                    pass
        
        print(f"   - Python 檔案: 4 個")
        print(f"   - 資料檔案: 2 個 (CSV + DB)")
        print(f"   - 文件檔案: 4 個")
        print(f"   - 總程式碼行數: {total_lines:,} 行")
        
        print("\n🚀 執行指令：")
        print("   python database_init.py    # 建立資料庫")
        print("   streamlit run app.py       # 啟動網頁")
        print("   python movie_crawler.py    # 爬取電影")
        
        return 0
    else:
        print("❌ 部分檔案缺少，請檢查！")
        return 1

if __name__ == "__main__":
    sys.exit(main())
