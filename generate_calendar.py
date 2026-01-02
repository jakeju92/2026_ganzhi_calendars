#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
生成2026年干支日历ICS文件
每天一个全天事件，标题为：年干支 月干支 日干支
每天早上10点提醒
"""

from datetime import datetime, timedelta, date, time
from ics import Calendar, Event
import ics.alarm
from tyme4py.solar import SolarDay


def get_ganzhi_for_date(d):
    """
    获取指定日期的干支信息
    参数: d - datetime.date对象
    返回: (年干支, 月干支, 日干支)
    """
    # 创建公历日对象
    solar_day = SolarDay(d.year, d.month, d.day)
    
    # 获取六十甲子日对象
    sixty_cycle_day = solar_day.get_sixty_cycle_day()
    
    # 获取三柱（年、月、日）
    three_pillars = sixty_cycle_day.get_three_pillars()
    
    # 获取年、月、日干支名称
    year_ganzhi = three_pillars.get_year().get_name()
    month_ganzhi = three_pillars.get_month().get_name()
    day_ganzhi = three_pillars.get_day().get_name()
    
    return year_ganzhi, month_ganzhi, day_ganzhi


def generate_calendar_2026():
    """
    生成2026年全年的日历ICS文件
    """
    # 创建日历对象
    cal = Calendar()
    
    # 2026年的开始和结束日期
    start_date = date(2026, 1, 1)
    end_date = date(2026, 12, 31)
    
    current_date = start_date
    
    print(f"开始生成2026年日历，共{(end_date - start_date).days + 1}天...")
    
    while current_date <= end_date:
        try:
            # 获取干支信息
            year_gz, month_gz, day_gz = get_ganzhi_for_date(current_date)
            
            # 格式化标题：年干支 月干支 日干支
            title = f"{year_gz}年 {month_gz}月 {day_gz}日"
            
            # 创建全天事件
            event = Event()
            event.name = title
            event.begin = current_date  # 全天事件使用date对象
            event.make_all_day()
            
            # 添加提醒：每天早上10点
            # 对于全天事件，提醒在事件当天10点触发
            reminder_datetime = datetime.combine(current_date, time(10, 0))
            alarm = ics.alarm.DisplayAlarm(trigger=reminder_datetime)
            event.alarms.append(alarm)
            
            cal.events.add(event)
            
            # 每100天打印一次进度
            if (current_date - start_date).days % 100 == 0:
                print(f"已处理 {current_date.strftime('%Y-%m-%d')}...")
                
        except Exception as e:
            print(f"处理日期 {current_date.strftime('%Y-%m-%d')} 时出错: {e}")
        
        # 移动到下一天
        current_date += timedelta(days=1)
    
    print("日历生成完成！")
    return cal


def main():
    """
    主函数
    """
    print("=" * 50)
    print("2026年干支日历生成器")
    print("=" * 50)
    
    # 生成日历
    calendar = generate_calendar_2026()
    
    # 保存为ICS文件
    output_file = "ganzhi_calendar_2026.ics"
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(calendar.serialize())
    
    print(f"\n日历已保存到: {output_file}")
    print(f"共生成 {len(calendar.events)} 个事件")


if __name__ == "__main__":
    main()
