#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
建立 SQLite 資料庫並匯入氣象資料
"""

import sqlite3
from weather_crawler import download_weather_data, parse_weather_data

def create_database():
    """建立資料庫與資料表"""
    conn = sqlite3.connect('data.db')
    cursor = conn.cursor()
    
    # 建立 weather 資料表
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS weather (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            location TEXT,
            min_temp REAL,
            max_temp REAL,
            description TEXT
        )
    ''')
    
    conn.commit()
    print("✅ 資料表 weather 建立成功")
    
    return conn

def insert_weather_data(conn, weather_list):
    """將氣象資料寫入資料庫"""
    cursor = conn.cursor()
    
    # 清空舊資料
    cursor.execute('DELETE FROM weather')
    
    # 插入新資料
    for weather in weather_list:
        cursor.execute('''
            INSERT INTO weather (location, min_temp, max_temp, description)
            VALUES (?, ?, ?, ?)
        ''', (
            weather['location'],
            weather['min_temp'],
            weather['max_temp'],
            weather['description']
        ))
    
    conn.commit()
    print(f"✅ 成功寫入 {len(weather_list)} 筆資料")

def display_sample_data(conn):
    """顯示示範資料"""
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM weather LIMIT 5')
    
    print("\n" + "="*80)
    print("📊 資料庫內容示範（前 5 筆）")
    print("="*80)
    print(f"{'ID':<5} {'地區':<15} {'最低溫':<10} {'最高溫':<10} {'天氣描述':<30}")
    print("-"*80)
    
    for row in cursor.fetchall():
        desc = row[4][:30] + "..." if len(row[4]) > 30 else row[4]
        print(f"{row[0]:<5} {row[1]:<15} {row[2]:<10} {row[3]:<10} {desc:<30}")
    
    # 顯示總筆數
    cursor.execute('SELECT COUNT(*) FROM weather')
    total = cursor.fetchone()[0]
    print("-"*80)
    print(f"✅ 總共 {total} 筆資料")

def main():
    print("🚀 開始建立資料庫...")
    
    # 1. 下載並解析氣象資料
    print("\n📥 步驟 1：下載氣象資料")
    data = download_weather_data()
    
    if not data:
        print("❌ 無法下載資料，程式結束")
        return
    
    print("\n🔍 步驟 2：解析氣象資料")
    weather_list = parse_weather_data(data)
    
    if not weather_list:
        print("❌ 無法解析資料，程式結束")
        return
    
    # 2. 建立資料庫
    print("\n🗄️  步驟 3：建立資料庫")
    conn = create_database()
    
    # 3. 寫入資料
    print("\n💾 步驟 4：寫入資料")
    insert_weather_data(conn, weather_list)
    
    # 4. 顯示示範資料
    display_sample_data(conn)
    
    # 5. 關閉連線
    conn.close()
    print("\n✅ 資料庫建立完成！檔案：data.db")

if __name__ == "__main__":
    main()
