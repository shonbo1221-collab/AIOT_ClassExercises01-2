"""
爬蟲模組
負責發送 HTTP 請求並獲取網頁內容
"""

import requests
import time
from typing import Optional
import config


class MovieScraper:
    """電影爬蟲類別"""
    
    def __init__(self):
        """初始化爬蟲"""
        self.session = requests.Session()
        self.session.headers.update(config.HEADERS)
    
    def get_page_content(self, url: str) -> Optional[str]:
        """
        獲取網頁內容
        
        Args:
            url: 目標網頁 URL
            
        Returns:
            HTML 內容字串，失敗則返回 None
        """
        for attempt in range(config.MAX_RETRIES):
            try:
                print(f"正在請求: {url} (嘗試 {attempt + 1}/{config.MAX_RETRIES})")
                
                response = self.session.get(
                    url,
                    timeout=config.REQUEST_TIMEOUT
                )
                
                # 檢查 HTTP 狀態碼
                response.raise_for_status()
                
                # 設定正確的編碼
                response.encoding = 'utf-8'
                
                print(f"✓ 成功獲取頁面: {url}")
                return response.text
                
            except requests.exceptions.Timeout:
                print(f"✗ 請求超時: {url}")
                if attempt < config.MAX_RETRIES - 1:
                    print(f"等待 {config.RETRY_DELAY} 秒後重試...")
                    time.sleep(config.RETRY_DELAY)
                    
            except requests.exceptions.HTTPError as e:
                print(f"✗ HTTP 錯誤: {e}")
                if attempt < config.MAX_RETRIES - 1:
                    time.sleep(config.RETRY_DELAY)
                    
            except requests.exceptions.RequestException as e:
                print(f"✗ 請求錯誤: {e}")
                if attempt < config.MAX_RETRIES - 1:
                    time.sleep(config.RETRY_DELAY)
        
        print(f"✗ 無法獲取頁面（已重試 {config.MAX_RETRIES} 次）: {url}")
        return None
    
    def get_page_with_delay(self, url: str) -> Optional[str]:
        """
        獲取網頁內容並加入隨機延遲
        
        Args:
            url: 目標網頁 URL
            
        Returns:
            HTML 內容字串，失敗則返回 None
        """
        import random
        
        # 加入隨機延遲避免被封鎖
        delay = random.uniform(config.REQUEST_DELAY_MIN, config.REQUEST_DELAY_MAX)
        time.sleep(delay)
        
        return self.get_page_content(url)
    
    def close(self):
        """關閉 session"""
        self.session.close()
