#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
中央氣象局 API 資料下載與解析
API: CWA F-A0010-001
"""

import requests
import json

def download_weather_data():
    """下載中央氣象局 JSON 資料"""
    url = "https://opendata.cwa.gov.tw/fileapi/v1/opendataapi/F-A0010-001?Authorization=CWA-1FFDDAEC-161F-46A3-BE71-93C32C52829F&downloadType=WEB&format=JSON"
    
    print("🌦️  正在下載氣象資料...")
    response = requests.get(url)
    
    if response.status_code == 200:
        print("✅ 下載成功！")
        return response.json()
    else:
        print(f"❌ 下載失敗，狀態碼：{response.status_code}")
        return None

def parse_weather_data(data):
    """解析氣象 JSON 資料"""
    weather_list = []
    
    try:
        # 解析 JSON 結構 (F-A0010-001 農業氣象預報)
        forecasts = data['cwaopendata']['resources']['resource']['data']['agrWeatherForecasts']['weatherForecasts']
        locations = forecasts['location']
        
        for location in locations:
            location_name = location['locationName']
            weather_elements = location['weatherElements']
            
            # 取得今日的天氣、最高溫、最低溫（取第一天的資料）
            weather_today = weather_elements['Wx']['daily'][0]['weather']
            max_temp = float(weather_elements['MaxT']['daily'][0]['temperature'])
            min_temp = float(weather_elements['MinT']['daily'][0]['temperature'])
            
            # 取得本週的天氣描述（合併所有天氣）
            weekly_weather = []
            for day in weather_elements['Wx']['daily']:
                weekly_weather.append(day['weather'])
            
            description = f"今日：{weather_today}。本週：" + "、".join(weekly_weather[:3])
            
            weather_list.append({
                'location': location_name,
                'min_temp': min_temp,
                'max_temp': max_temp,
                'description': description
            })
        
        return weather_list
    
    except Exception as e:
        print(f"❌ 解析錯誤：{e}")
        import traceback
        traceback.print_exc()
        return []

def main():
    # 下載資料
    data = download_weather_data()
    
    if data:
        # 解析資料
        weather_list = parse_weather_data(data)
        
        # 印出示範結果
        print("\n" + "="*60)
        print("📊 解析結果示範（前 5 筆）")
        print("="*60)
        
        for i, weather in enumerate(weather_list[:5], 1):
            print(f"\n{i}. 地區：{weather['location']}")
            print(f"   最低溫：{weather['min_temp']}°C")
            print(f"   最高溫：{weather['max_temp']}°C")
            print(f"   天氣：{weather['description'][:50]}...")
        
        print(f"\n✅ 共解析 {len(weather_list)} 筆資料")
        
        return weather_list
    
    return None

if __name__ == "__main__":
    main()
