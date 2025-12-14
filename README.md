# 電影爬蟲專案

這是一個針對 `https://ssr1.scrape.center/` 網站的電影資訊爬蟲專案，可以提取電影名稱、圖片 URL、評分和類型，並輸出為 CSV 格式。

## 專案結構

```
Hw1203_2/
├── config.py              # 設定檔（URL、headers、輸出路徑等）
├── scraper.py             # 爬蟲核心邏輯（發送請求）
├── parser.py              # HTML 解析邏輯（提取資料）
├── data_processor.py      # 資料處理與 CSV 輸出
├── main.py                # 主程式入口
├── requirements.txt       # Python 套件依賴
├── README.md              # 本說明文件
└── output/                # CSV 輸出目錄
    └── movies.csv         # 輸出的電影資料
```

## 功能特色

- ✅ 自動爬取多個頁面的電影資訊
- ✅ 提取電影名稱（中文 + 英文）
- ✅ 提取電影海報圖片 URL
- ✅ 提取電影評分
- ✅ 提取電影類型（多個類型以逗號分隔）
- ✅ 自動去除重複資料
- ✅ 支援中文編碼，可在 Excel 中正常開啟
- ✅ 包含錯誤處理和重試機制
- ✅ 請求延遲避免被封鎖

## 環境需求

- Python 3.8+
- Conda 環境 "Company"

## 安裝步驟

### 1. 啟用 Conda 環境

```bash
conda activate Company
```

### 2. 安裝依賴套件

```bash
cd c:/Users/User/Documents/Data/MasterDegree/First/AIOT/Hw1203_2
pip install -r requirements.txt
```

## 使用方法

### 執行爬蟲

```bash
python main.py
```

### 自訂設定

如需修改爬取範圍或其他參數，請編輯 `config.py`：

```python
# 爬取設定
START_PAGE = 1   # 起始頁碼
END_PAGE = 10    # 結束頁碼（可根據需求調整）

# 請求延遲設定（秒）
REQUEST_DELAY_MIN = 1  # 最小延遲
REQUEST_DELAY_MAX = 2  # 最大延遲
```

## 輸出說明

執行完成後，會在 `output/` 目錄下生成 `movies.csv` 檔案。

### CSV 格式範例

```csv
電影名稱,圖片URL,評分,類型
霸王别姬 - Farewell My Concubine,https://p0.meituan.net/movie/...,9.5,剧情, 爱情
这个杀手不太冷 - Léon,https://p1.meituan.net/movie/...,9.5,剧情, 动作
肖申克的救赎 - The Shawshank Redemption,https://p0.meituan.net/movie/...,9.5,剧情, 犯罪
```

### 欄位說明

- **電影名稱**: 包含中文名稱和英文名稱
- **圖片URL**: 電影海報的完整 URL
- **評分**: 電影評分（0-10 分）
- **類型**: 電影類型，多個類型以逗號和空格分隔

## 程式執行流程

1. **初始化**: 載入設定並建立輸出目錄
2. **爬取頁面**: 依序爬取指定範圍的頁面
3. **解析資料**: 使用 BeautifulSoup 解析 HTML 並提取電影資訊
4. **資料處理**: 去除重複資料並進行清理
5. **輸出 CSV**: 將資料儲存為 CSV 檔案
6. **顯示摘要**: 在終端顯示爬取結果統計

## 注意事項

⚠️ **使用爬蟲時請注意**：

1. **遵守網站規範**: 請遵守目標網站的 robots.txt 規範
2. **請求頻率**: 程式已設定請求延遲，避免對網站造成過大負擔
3. **合法使用**: 爬取的資料僅供學習研究使用，請勿用於商業用途
4. **網站變更**: 如果網站結構改變，可能需要更新 CSS 選擇器

## 常見問題

### Q1: 如何修改爬取的頁數？

編輯 `config.py` 中的 `START_PAGE` 和 `END_PAGE` 參數。

### Q2: CSV 檔案在 Excel 中顯示亂碼？

程式已使用 `utf-8-sig` 編碼，應該可以正常在 Excel 中開啟。如果仍有問題，請使用文字編輯器（如 VS Code）開啟。

### Q3: 爬蟲執行失敗怎麼辦？

- 檢查網路連線是否正常
- 確認目標網站是否可以訪問
- 查看終端錯誤訊息，程式會顯示詳細的錯誤資訊

### Q4: 如何只爬取第一頁？

設定 `config.py` 中的 `START_PAGE = 1` 和 `END_PAGE = 1`。

## 技術細節

### 使用的套件

- **requests**: HTTP 請求庫
- **BeautifulSoup4**: HTML 解析庫
- **lxml**: 高效的 XML/HTML 解析器
- **pandas**: 資料處理和 CSV 輸出

### CSS 選擇器

程式使用以下 CSS 選擇器提取資料：

- 電影卡片: `div.el-card`
- 電影名稱: `a.name h2`
- 電影圖片: `a[href^="/detail/"] img`
- 電影評分: `p.score`
- 電影類型: `button.category span`

## 授權

本專案僅供學習研究使用。

## 作者

AIOT 課程作業 - Hw1203_2
