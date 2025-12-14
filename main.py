"""
電影爬蟲主程式
整合所有模組，執行爬蟲任務
"""

import config
from scraper import MovieScraper
from parser import MovieParser
from data_processor import DataProcessor


def main():
    """主程式入口"""
    print("="*60)
    print("電影爬蟲程式啟動")
    print("="*60)
    print(f"目標網站: {config.BASE_URL}")
    print(f"爬取範圍: 第 {config.START_PAGE} 頁到第 {config.END_PAGE} 頁")
    print("="*60 + "\n")
    
    # 初始化爬蟲和解析器
    scraper = MovieScraper()
    parser = MovieParser()
    
    # 儲存所有電影資料
    all_movies = []
    
    try:
        # 迴圈爬取每一頁
        for page_num in range(config.START_PAGE, config.END_PAGE + 1):
            print(f"\n{'='*60}")
            print(f"正在爬取第 {page_num} 頁")
            print(f"{'='*60}")
            
            # 建立頁面 URL
            if page_num == 1:
                url = config.BASE_URL
            else:
                url = config.PAGE_URL_TEMPLATE.format(page_num)
            
            # 獲取網頁內容
            html = scraper.get_page_with_delay(url)
            
            if html:
                # 解析電影資訊
                movies = parser.parse_movie_list(html)
                
                if movies:
                    print(f"✓ 成功提取 {len(movies)} 部電影資訊")
                    all_movies.extend(movies)
                else:
                    print(f"⚠ 第 {page_num} 頁沒有找到電影資料")
            else:
                print(f"✗ 無法獲取第 {page_num} 頁的內容")
        
        print(f"\n{'='*60}")
        print(f"爬取完成！總共收集 {len(all_movies)} 部電影資料")
        print(f"{'='*60}\n")
        
        # 處理資料
        if all_movies:
            processor = DataProcessor()
            
            # 資料清理與去重
            df = processor.process_movies(all_movies)
            
            # 顯示資料摘要
            processor.display_summary(df)
            
            # 儲存為 CSV
            success = processor.save_to_csv(df)
            
            if success:
                print("\n✓ 爬蟲任務完成！")
                print(f"✓ CSV 檔案已儲存至: {config.OUTPUT_DIR}/{config.OUTPUT_FILENAME}")
            else:
                print("\n✗ CSV 儲存失敗")
        else:
            print("\n⚠ 沒有收集到任何電影資料")
    
    except KeyboardInterrupt:
        print("\n\n⚠ 使用者中斷程式")
    
    except Exception as e:
        print(f"\n✗ 程式執行時發生錯誤: {e}")
        import traceback
        traceback.print_exc()
    
    finally:
        # 關閉爬蟲 session
        scraper.close()
        print("\n程式結束")


if __name__ == "__main__":
    main()
