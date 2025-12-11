# 🚀 快速開始指南

## 📦 安裝套件

```bash
pip install -r requirements.txt
```

或手動安裝：
```bash
pip install requests beautifulsoup4 pandas streamlit
```

---

## ⚡ 快速執行

### Part 1: 氣象資料 + Streamlit

```bash
# 1. 建立資料庫（只需執行一次）
python database_init.py

# 2. 啟動網頁應用
streamlit run app.py
```

瀏覽器會自動開啟 `http://localhost:8501`

---

### Part 2: 電影爬蟲

```bash
python movie_crawler.py
```

執行完成後會生成 `movie.csv`

---

## 📂 檔案說明

| 檔案 | 用途 |
|-----|------|
| `weather_crawler.py` | 下載中央氣象局資料 |
| `database_init.py` | 建立 SQLite 資料庫 |
| `app.py` | Streamlit 網頁應用 |
| `movie_crawler.py` | 電影網站爬蟲 |
| `data.db` | SQLite 資料庫檔案 |
| `movie.csv` | 電影資料 CSV |
| `data.sql` | 資料庫備份 SQL |

---

## 🎯 主要功能

### Streamlit App
- ✅ 顯示氣象資料表格
- ✅ 地區搜尋功能
- ✅ 統計資訊儀表板
- ✅ 溫度圖表視覺化
- ✅ CSV 匯出功能

### 電影爬蟲
- ✅ 爬取 10 頁資料（100 部電影）
- ✅ 提取電影名稱、圖片、評分、類型
- ✅ 儲存為 CSV 格式

---

## ❓ 常見問題

**Q: 資料庫檔案在哪？**  
A: `data.db` 會在執行 `database_init.py` 後自動建立

**Q: 如何更新氣象資料？**  
A: 重新執行 `python database_init.py`

**Q: Streamlit 沒有資料？**  
A: 請先執行 `python database_init.py` 建立資料庫

**Q: 爬蟲失敗？**  
A: 檢查網路連線，或目標網站可能暫時無法存取

---

## 📧 作業提交內容

✅ 所有 Python 原始碼  
✅ data.db（或 data.sql）  
✅ movie.csv  
✅ README.md（完整報告）  
✅ requirements.txt  

---

**✨ 全部程式可直接執行，無需修改！**
