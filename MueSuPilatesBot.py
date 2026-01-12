#!/usr/bin/env python3
"""
霂序皮拉提斯課程查詢機器人
功能：
1. 爬取 Gina、Rita、Lia 三位老師的課程
2. 篩選「即日起到下個月最後一天」的可預約課程
3. 按照指定格式輸出
"""

import requests
import json
from datetime import datetime, timedelta
from collections import defaultdict
from typing import List, Dict


class MueSuPilatesBot:
    """霂序皮拉提斯課程查詢機器人"""
    
    def __init__(self):
        self.api_url = "https://ec.bookfastpos.com/api/search/searchEventList"
        self.brand_id = "kBpErDy5Zx"
        
        # 老師 ID 對應表
        self.teachers = {
            "Gina": "ywn4bqwRDq",
            "Rita": "rmRD1Jv5y6",
            "Lia": "kB5dGLXRj3"
        }
        
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
            "Content-Type": "application/json",
            "Accept": "application/json",
        }
    
    def search_courses(self, teacher_ids: List[str] = None) -> Dict:
        """
        搜尋課程
        
        Args:
            teacher_ids: 老師 ID 列表，預設為所有三位老師
            
        Returns:
            API 回應的 JSON 資料
        """
        if teacher_ids is None:
            teacher_ids = list(self.teachers.values())
        
        payload = {
            "pageNumber": "1",
            "pageSize": 100,  # 增加每頁數量以獲取更多課程
            "orderType": "startTime",
            "orderDirection": "ASC",
            "startTime": "00:00",
            "endTime": "23:59",
            "storeIds": [],
            "courseType": [],
            "queryWeeks": [],
            "queryDates": [],
            "teacherIds": teacher_ids,
            "courseIds": [],
            "minPrice": "0",
            "maxPrice": "10000"
        }
        
        url = f"{self.api_url}?brandId={self.brand_id}"
        
        try:
            response = requests.post(url, json=payload, headers=self.headers, timeout=10)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"請求失敗: {e}")
            return None
    
    def parse_course_status(self, course: Dict) -> str:
        """
        解析課程狀態
        
        Args:
            course: 課程資料字典
            
        Returns:
            狀態字串: "停課", "額滿", "可預約"
        """
        schedule_status = course.get('scheduleStatus', 'unknown')
        max_students = course.get('maxStudentAmt', 0)
        current_students = course.get('currentStudentAmt', 0)
        
        # 判斷停課
        if schedule_status == 'suspend':
            return "停課"
        
        # 判斷額滿
        if max_students > 0 and current_students >= max_students:
            return "額滿"
        
        # 可預約
        if schedule_status == 'normal':
            return "可預約"
        
        return "未知"
    
    def get_time_range(self):
        """
        計算時間範圍：即日起到下個月最後一天
        
        Returns:
            (start_date, end_date) 元組
        """
        # 今天
        today = datetime.now()
        
        # 下個月的第一天
        if today.month == 12:
            next_month = datetime(today.year + 1, 1, 1)
        else:
            next_month = datetime(today.year, today.month + 1, 1)
        
        # 下個月的最後一天
        if next_month.month == 12:
            next_next_month = datetime(next_month.year + 1, 1, 1)
        else:
            next_next_month = datetime(next_month.year, next_month.month + 1, 1)
        
        end_date = next_next_month - timedelta(days=1)
        
        return today, end_date
    
    def filter_by_time_range(self, courses: List[Dict]) -> List[Dict]:
        """
        根據時間範圍篩選課程（即日起到下個月最後一天）
        
        Args:
            courses: 課程列表
            
        Returns:
            符合時間範圍的課程列表
        """
        start_date, end_date = self.get_time_range()
        
        filtered_courses = []
        for course in courses:
            start_time_str = course.get('scheduleStartTime', '')
            if not start_time_str:
                continue
            
            try:
                # 解析課程開始時間
                course_time = datetime.strptime(start_time_str, '%Y-%m-%d %H:%M:%S')
                
                # 檢查是否在範圍內
                if start_date <= course_time <= end_date:
                    filtered_courses.append(course)
            except ValueError:
                continue
        
        return filtered_courses
    
    def get_available_courses(self) -> List[Dict]:
        """
        獲取所有可預約的課程（已篩選時間範圍）
        
        Returns:
            可預約課程列表
        """
        # 搜尋所有課程
        data = self.search_courses()
        if not data:
            return []
        
        all_courses = data.get('searchResultList', [])
        
        # 篩選可預約的課程
        available_courses = [
            course for course in all_courses 
            if self.parse_course_status(course) == "可預約"
        ]
        
        # 篩選時間範圍
        filtered_courses = self.filter_by_time_range(available_courses)
        
        return filtered_courses
    
    def group_by_teacher_and_date(self, courses: List[Dict]) -> Dict[str, Dict[str, List[str]]]:
        """
        將課程按老師和日期分組
        
        Args:
            courses: 課程列表
            
        Returns:
            {
                "老師名稱": {
                    "日期": ["時間1", "時間2", ...]
                }
            }
        """
        grouped = defaultdict(lambda: defaultdict(list))
        
        for course in courses:
            teacher_name = course.get('teacherName', '未知')
            start_time_str = course.get('scheduleStartTime', '')
            
            if not start_time_str:
                continue
            
            try:
                # 解析時間
                course_time = datetime.strptime(start_time_str, '%Y-%m-%d %H:%M:%S')
                
                # 格式化日期 (MM/DD(週))
                date_str = course_time.strftime('%m/%d')
                weekday_map = {
                    0: '一', 1: '二', 2: '三', 3: '四',
                    4: '五', 5: '六', 6: '日'
                }
                weekday = weekday_map[course_time.weekday()]
                date_key = f"{date_str}({weekday})"
                
                # 格式化時間 (HH:MM 或 HH)
                time_str = course_time.strftime('%H:%M')
                # 如果分鐘是 00，只顯示小時
                if time_str.endswith(':00'):
                    time_str = str(course_time.hour)
                else:
                    # 移除前導零
                    hour = course_time.hour
                    minute = course_time.minute
                    time_str = f"{hour}:{minute:02d}"
                
                grouped[teacher_name][date_key].append(time_str)
                
            except ValueError:
                continue
        
        return grouped
    
    def format_output(self, grouped_data: Dict[str, Dict[str, List[str]]]) -> str:
        """
        格式化輸出
        
        Args:
            grouped_data: 分組後的課程資料
            
        Returns:
            格式化的字串
        """
        output_lines = []
        
        # 標題
        output_lines.append("【霂序皮拉提斯 - 可預約空堂時段】")
        
        # 查詢時間
        query_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        output_lines.append(f"查詢時間: {query_time}")
        output_lines.append("-" * 30)
        output_lines.append("")
        
        # 按老師名稱排序
        sorted_teachers = sorted(grouped_data.keys())
        
        for teacher_name in sorted_teachers:
            dates_data = grouped_data[teacher_name]
            
            # 老師名稱
            output_lines.append(f"◆ {teacher_name}老師")
            
            # 按日期排序
            sorted_dates = sorted(dates_data.keys(), key=lambda x: self._parse_date_key(x))
            
            for date_key in sorted_dates:
                times = dates_data[date_key]
                
                # 按時間排序
                sorted_times = sorted(times, key=lambda x: self._parse_time_str(x))
                
                # 格式化時間列表
                times_str = "、".join(sorted_times)
                
                output_lines.append(f"{date_key}：{times_str}")
            
            output_lines.append("")
        
        return "\n".join(output_lines)
    
    def _parse_date_key(self, date_key: str) -> tuple:
        """
        解析日期鍵用於排序
        
        Args:
            date_key: 格式如 "01/08(四)"
            
        Returns:
            (月, 日) 元組
        """
        try:
            date_part = date_key.split('(')[0]
            month, day = map(int, date_part.split('/'))
            return (month, day)
        except:
            return (99, 99)
    
    def _parse_time_str(self, time_str: str) -> float:
        """
        解析時間字串用於排序
        
        Args:
            time_str: 格式如 "10" 或 "10:30"
            
        Returns:
            時間的數值表示（小時 + 分鐘/60）
        """
        try:
            if ':' in time_str:
                hour, minute = map(int, time_str.split(':'))
                return hour + minute / 60.0
            else:
                return float(time_str)
        except:
            return 99.0
    
    def run(self):
        """
        執行主程式：爬取課程並輸出格式化結果
        """
        print("正在查詢課程...")
        
        # 獲取可預約課程
        courses = self.get_available_courses()
        
        if not courses:
            print("未找到可預約的課程")
            return
        
        print(f"找到 {len(courses)} 個可預約課程")
        print()
        
        # 分組
        grouped_data = self.group_by_teacher_and_date(courses)
        
        # 格式化輸出
        output = self.format_output(grouped_data)
        
        # 顯示結果
        print(output)
        
        # 同時保存到檔案
        with open('available_courses.txt', 'w', encoding='utf-8') as f:
            f.write(output)
        
        print()
        print("✓ 結果已保存到 available_courses.txt")


def main():
    """主程式入口"""
    bot = MueSuPilatesBot()
    bot.run()


if __name__ == "__main__":
    main()
