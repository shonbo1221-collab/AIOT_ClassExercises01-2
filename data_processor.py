"""
資料處理模組
負責資料清理、去重和 CSV 輸出
"""

import pandas as pd
import os
from typing import List, Dict
import config


class DataProcessor:
    """資料處理器"""
    
    @staticmethod
    def process_movies(movies_data: List[Dict[str, str]]) -> pd.DataFrame:
        """
        處理電影資料
        
        Args:
            movies_data: 電影資訊字典列表
            
        Returns:
            處理後的 pandas DataFrame
        """
        if not movies_data:
            print("⚠ 沒有資料需要處理")
            return pd.DataFrame()
        
        # 建立 DataFrame
        df = pd.DataFrame(movies_data)
        
        print(f"原始資料筆數: {len(df)}")
        
        # 去除重複的電影（根據電影名稱）
        original_count = len(df)
        df = df.drop_duplicates(subset=['電影名稱'], keep='first')
        removed_count = original_count - len(df)
        
        if removed_count > 0:
            print(f"已移除 {removed_count} 筆重複資料")
        
        # 處理缺失值（將空字串保留，不替換為 NaN）
        # 這樣可以保持 CSV 的可讀性
        
        # 重新排序欄位
        column_order = ['電影名稱', '圖片URL', '評分', '類型']
        df = df[column_order]
        
        print(f"處理後資料筆數: {len(df)}")
        
        return df
    
    @staticmethod
    def save_to_csv(df: pd.DataFrame, output_dir: str = None, filename: str = None) -> bool:
        """
        儲存 DataFrame 為 CSV 檔案
        
        Args:
            df: pandas DataFrame
            output_dir: 輸出目錄（預設使用 config 設定）
            filename: 檔案名稱（預設使用 config 設定）
            
        Returns:
            是否成功儲存
        """
        if df.empty:
            print("⚠ DataFrame 為空，無法儲存")
            return False
        
        # 使用預設值
        if output_dir is None:
            output_dir = config.OUTPUT_DIR
        if filename is None:
            filename = config.OUTPUT_FILENAME
        
        # 建立輸出目錄
        try:
            os.makedirs(output_dir, exist_ok=True)
        except Exception as e:
            print(f"✗ 建立輸出目錄失敗: {e}")
            return False
        
        # 完整的輸出路徑
        output_path = os.path.join(output_dir, filename)
        
        try:
            # 儲存為 CSV（使用 utf-8-sig 編碼，支援 Excel 開啟中文）
            df.to_csv(
                output_path,
                index=False,
                encoding=config.OUTPUT_ENCODING
            )
            
            print(f"✓ 成功儲存 CSV 檔案: {output_path}")
            print(f"  總共 {len(df)} 筆資料")
            
            return True
            
        except Exception as e:
            print(f"✗ 儲存 CSV 檔案失敗: {e}")
            return False
    
    @staticmethod
    def display_summary(df: pd.DataFrame):
        """
        顯示資料摘要
        
        Args:
            df: pandas DataFrame
        """
        if df.empty:
            print("⚠ 沒有資料可顯示")
            return
        
        print("\n" + "="*60)
        print("資料摘要")
        print("="*60)
        print(f"總筆數: {len(df)}")
        print(f"\n各欄位缺失值統計:")
        print(df.isnull().sum())
        print(f"\n前 5 筆資料:")
        print(df.head().to_string())
        print("="*60 + "\n")
