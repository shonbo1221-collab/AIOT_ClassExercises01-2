"""
電影爬蟲設定檔
包含所有爬蟲相關的設定參數
"""

# 基礎 URL 設定
BASE_URL = "https://ssr1.scrape.center"
PAGE_URL_TEMPLATE = f"{BASE_URL}/page/{{}}"  # 分頁 URL 模板

# 爬取設定
START_PAGE = 1  # 起始頁碼
END_PAGE = 10   # 結束頁碼（可根據需求調整）

# HTTP 請求設定
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
    'Accept-Language': 'zh-TW,zh;q=0.9,en-US;q=0.8,en;q=0.7',
    'Accept-Encoding': 'gzip, deflate, br',
    'Connection': 'keep-alive',
}

# 請求延遲設定（秒）
REQUEST_DELAY_MIN = 1  # 最小延遲
REQUEST_DELAY_MAX = 2  # 最大延遲

# 重試設定
MAX_RETRIES = 3  # 最大重試次數
RETRY_DELAY = 2  # 重試延遲（秒）

# 超時設定
REQUEST_TIMEOUT = 10  # 請求超時時間（秒）

# 輸出設定
OUTPUT_DIR = "output"  # 輸出目錄
OUTPUT_FILENAME = "movies.csv"  # 輸出檔案名稱
OUTPUT_ENCODING = "utf-8-sig"  # 編碼格式（utf-8-sig 支援 Excel 開啟中文）

# CSS 選擇器設定
SELECTORS = {
    'movie_cards': 'div.el-card',  # 電影卡片容器
    'movie_link': 'a[href^="/detail/"]',  # 電影連結
    'movie_name': 'a.name h2',  # 電影名稱
    'movie_image': 'a[href^="/detail/"] img',  # 電影圖片
    'movie_rating': 'p.score',  # 電影評分
    'movie_categories': 'button.category span',  # 電影類型
}
