"""
HTML 解析模組
負責解析網頁內容並提取電影資訊
"""

from bs4 import BeautifulSoup
from typing import List, Dict, Optional
import config


class MovieParser:
    """電影資訊解析器"""
    
    @staticmethod
    def parse_movie_list(html: str) -> List[Dict[str, str]]:
        """
        解析電影列表頁面
        
        Args:
            html: HTML 內容字串
            
        Returns:
            電影資訊字典列表
        """
        if not html:
            return []
        
        soup = BeautifulSoup(html, 'lxml')
        movies = []
        
        # 找到所有電影卡片
        movie_cards = soup.select(config.SELECTORS['movie_cards'])
        
        print(f"找到 {len(movie_cards)} 個電影卡片")
        
        for card in movie_cards:
            movie_info = MovieParser.extract_movie_info(card)
            if movie_info:
                movies.append(movie_info)
        
        return movies
    
    @staticmethod
    def extract_movie_info(card_element) -> Optional[Dict[str, str]]:
        """
        從電影卡片元素提取資訊
        
        Args:
            card_element: BeautifulSoup 元素物件
            
        Returns:
            電影資訊字典，包含名稱、圖片、評分、類型
        """
        try:
            # 提取電影名稱
            name_element = card_element.select_one(config.SELECTORS['movie_name'])
            movie_name = name_element.get_text(strip=True) if name_element else ""
            
            # 提取圖片 URL
            img_element = card_element.select_one(config.SELECTORS['movie_image'])
            image_url = img_element.get('src', '') if img_element else ""
            
            # 如果圖片 URL 是相對路徑，轉換為絕對路徑
            if image_url and not image_url.startswith('http'):
                image_url = config.BASE_URL + image_url
            
            # 提取評分
            rating_element = card_element.select_one(config.SELECTORS['movie_rating'])
            rating = rating_element.get_text(strip=True) if rating_element else ""
            
            # 提取類型
            category_elements = card_element.select(config.SELECTORS['movie_categories'])
            categories = [cat.get_text(strip=True) for cat in category_elements]
            categories_str = ', '.join(categories) if categories else ""
            
            # 只有當電影名稱存在時才返回資料
            if movie_name:
                return {
                    '電影名稱': movie_name,
                    '圖片URL': image_url,
                    '評分': rating,
                    '類型': categories_str
                }
            
        except Exception as e:
            print(f"✗ 解析電影資訊時發生錯誤: {e}")
        
        return None
    
    @staticmethod
    def get_total_pages(html: str) -> int:
        """
        獲取總頁數（可選功能）
        
        Args:
            html: HTML 內容字串
            
        Returns:
            總頁數
        """
        if not html:
            return 0
        
        try:
            soup = BeautifulSoup(html, 'lxml')
            # 找到分頁連結
            page_links = soup.select('a[href*="/page/"]')
            
            if page_links:
                # 提取所有頁碼
                page_numbers = []
                for link in page_links:
                    href = link.get('href', '')
                    if '/page/' in href:
                        try:
                            page_num = int(href.split('/page/')[-1])
                            page_numbers.append(page_num)
                        except ValueError:
                            continue
                
                if page_numbers:
                    return max(page_numbers)
        
        except Exception as e:
            print(f"✗ 獲取總頁數時發生錯誤: {e}")
        
        return 0
