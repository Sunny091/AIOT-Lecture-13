#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Streamlit App - 顯示氣象資料
執行方式: streamlit run app.py
"""

import streamlit as st
import sqlite3
import pandas as pd

# 設定頁面配置
st.set_page_config(
    page_title="中央氣象局資料查詢",
    page_icon="🌦️",
    layout="wide"
)

def get_weather_data():
    """從資料庫讀取氣象資料"""
    try:
        conn = sqlite3.connect('data.db')
        query = "SELECT * FROM weather"
        df = pd.read_sql_query(query, conn)
        conn.close()
        return df
    except Exception as e:
        st.error(f"❌ 資料庫讀取錯誤：{e}")
        return None

def main():
    # 標題與說明
    st.title("🌦️ 中央氣象局天氣資料查詢系統")
    st.markdown("---")
    
    # 側邊欄
    with st.sidebar:
        st.header("ℹ️ 系統資訊")
        st.info("""
        **資料來源：** 中央氣象局 (CWA)
        
        **API：** F-A0010-001
        
        **資料項目：**
        - 地區名稱
        - 最低溫度
        - 最高溫度
        - 天氣描述
        """)
        
        if st.button("🔄 重新載入資料"):
            st.rerun()
    
    # 主要內容
    df = get_weather_data()
    
    if df is not None and not df.empty:
        # 顯示統計資訊
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("📍 地區數量", len(df))
        
        with col2:
            avg_min = df['min_temp'].mean()
            st.metric("🌡️ 平均最低溫", f"{avg_min:.1f}°C")
        
        with col3:
            avg_max = df['max_temp'].mean()
            st.metric("🌡️ 平均最高溫", f"{avg_max:.1f}°C")
        
        with col4:
            temp_range = df['max_temp'].max() - df['min_temp'].min()
            st.metric("📊 溫度範圍", f"{temp_range:.1f}°C")
        
        st.markdown("---")
        
        # 搜尋功能
        st.subheader("🔍 搜尋地區")
        search_term = st.text_input("輸入地區名稱", placeholder="例如：臺北市、新竹縣")
        
        if search_term:
            filtered_df = df[df['location'].str.contains(search_term, na=False)]
            st.write(f"找到 {len(filtered_df)} 筆符合的資料")
        else:
            filtered_df = df
        
        # 顯示資料表格
        st.subheader("📋 天氣資料總覽")
        
        # 美化表格顯示
        st.dataframe(
            filtered_df,
            use_container_width=True,
            hide_index=True,
            column_config={
                "id": st.column_config.NumberColumn("ID", width="small"),
                "location": st.column_config.TextColumn("地區", width="medium"),
                "min_temp": st.column_config.NumberColumn(
                    "最低溫 (°C)",
                    format="%.1f",
                    width="small"
                ),
                "max_temp": st.column_config.NumberColumn(
                    "最高溫 (°C)",
                    format="%.1f",
                    width="small"
                ),
                "description": st.column_config.TextColumn("天氣描述", width="large")
            },
            height=400
        )
        
        # 溫度圖表
        st.subheader("📈 溫度分布圖表")
        
        chart_data = filtered_df[['location', 'min_temp', 'max_temp']].set_index('location')
        st.bar_chart(chart_data)
        
        # 下載功能
        st.markdown("---")
        csv = filtered_df.to_csv(index=False).encode('utf-8-sig')
        st.download_button(
            label="📥 下載 CSV 檔案",
            data=csv,
            file_name="weather_data.csv",
            mime="text/csv"
        )
        
    else:
        st.warning("⚠️ 資料庫中沒有資料，請先執行 database_init.py 建立資料")
        
        with st.expander("📖 如何建立資料庫？"):
            st.code("""
# 在終端機執行以下指令：
python database_init.py

# 然後重新啟動此 Streamlit App
            """, language="bash")
    
    # 頁尾
    st.markdown("---")
    st.markdown(
        "<div style='text-align: center; color: gray;'>"
        "Made with ❤️ by AIoT Lecture 13 | Data from CWA"
        "</div>",
        unsafe_allow_html=True
    )

if __name__ == "__main__":
    main()
