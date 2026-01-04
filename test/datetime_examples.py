#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
datetime模块用法示例
此文件展示Python中datetime模块的常用功能和方法
"""

import datetime
import time


# ===========================
# 1. 创建日期时间对象
# ===========================
print("===== 创建日期时间对象 =====")

# 获取当前日期时间
now = datetime.datetime.now()
print(f"当前日期时间: {now}")

# 获取当前日期
current_date = datetime.date.today()
print(f"当前日期: {current_date}")

# 创建指定的日期时间
custom_datetime = datetime.datetime(2023, 12, 25, 10, 30, 45)
print(f"指定日期时间: {custom_datetime}")

# 创建指定的日期
custom_date = datetime.date(2023, 12, 25)
print(f"指定日期: {custom_date}")

# 创建时间对象
time_obj = datetime.time(10, 30, 45)
print(f"时间对象: {time_obj}")

print(f"时间——{time_obj}")

# ===========================
# 2. 日期时间属性访问
# ===========================
print("===== 日期时间属性访问 =====")
print(f"年: {now.year}")
print(f"月: {now.month}")
print(f"日: {now.day}")
print(f"时: {now.hour}")
print(f"分: {now.minute}")
print(f"秒: {now.second}")
print(f"微秒: {now.microsecond}")
print(f"星期几(0-6, 0表示周一): {now.weekday()}")
print(f"星期几(1-7, 1表示周一): {now.isoweekday()}")

print()

# ===========================
# 3. 日期时间格式化
# ===========================
print("===== 日期时间格式化 =====")

# strftime: 将datetime对象转换为字符串
formatted = now.strftime("%Y-%m-%d %H:%M:%S")
print(f"格式化日期时间: {formatted}")

# 其他常用格式化
print(f"简短日期: {now.strftime('%Y/%m/%d')}")
print(f"完整日期: {now.strftime('%B %d, %Y')}")  # %B 完整月份名
print(f"时间(12小时制): {now.strftime('%I:%M %p')}")  # %I 12小时制小时, %p AM/PM
print(f"周几: {now.strftime('%A')}")  # %A 完整星期名
print(f"日期序号: {now.strftime('%j')}")  # 一年中的第几天(001-366)

# strptime: 将字符串解析为datetime对象
date_str = "2023-12-25 10:30:45"
date_obj = datetime.datetime.strptime(date_str, "%Y-%m-%d %H:%M:%S")
print(f"解析字符串为datetime: {date_obj}")

print()

# ===========================
# 4. 日期时间计算
# ===========================
print("===== 日期时间计算 =====")

# 计算2天后的日期
day_after_tomorrow = now + datetime.timedelta(days=2)
print(f"2天后: {day_after_tomorrow}")

# 计算3小时前的时间
hours_ago = now - datetime.timedelta(hours=3)
print(f"3小时前: {hours_ago}")

# 计算两个日期之间的差值
date1 = datetime.date(2023, 12, 25)
date2 = datetime.date(2024, 1, 1)
diff = date2 - date1
print(f"两个日期相差: {diff.days} 天")

# timedelta的其他用法
print(f"1天2小时3分钟后的时间: {now + datetime.timedelta(days=1, hours=2, minutes=3)}")
print(f"30秒前的时间: {now - datetime.timedelta(seconds=30)}")

print()

# ===========================
# 5. 时间戳转换
# ===========================
print("===== 时间戳转换 =====")

# 获取当前时间戳(timestamp)
timestamp = now.timestamp()
print(f"当前时间戳: {timestamp}")

# 从时间戳创建datetime对象
from_timestamp = datetime.datetime.fromtimestamp(timestamp)
print(f"从时间戳创建: {from_timestamp}")

# UTC时间戳
utc_from_timestamp = datetime.datetime.utcfromtimestamp(timestamp)
print(f"UTC时间: {utc_from_timestamp}")

print()

# ===========================
# 6. 日期时间替换
# ===========================
print("===== 日期时间替换 =====")

# 替换日期时间的某些部分
replaced = now.replace(year=2024, month=1)
print(f"替换后的时间: {replaced}")

# 将时间部分设为0
without_time = now.replace(hour=0, minute=0, second=0, microsecond=0)
print(f"时间部分为0: {without_time}")

print()

# ===========================
# 7. 实用方法示例
# ===========================
print("===== 实用方法示例 =====")

# 判断是否为闰年
print(f"{current_date.year}年是闰年: {current_date.year % 4 == 0 and (current_date.year % 100 != 0 or current_date.year % 400 == 0)}")

# 获取本月最后一天
last_day = datetime.date(current_date.year, current_date.month + 1, 1) - datetime.timedelta(days=1)
print(f"本月最后一天: {last_day}")

# 计算两个时间之间的秒数差
time_diff = now - hours_ago
print(f"两个时间相差的秒数: {time_diff.total_seconds()}")

# 转换为ISO格式
iso_format = now.isoformat()
print(f"ISO格式: {iso_format}")

print()

# ===========================
# 8. 时区相关(基础)
# ===========================
print("===== 时区相关(基础) =====")

# 注意: 完整的时区支持需要pytz或dateutil库
# 这里仅展示基础的UTC转换

# 获取UTC当前时间
utc_now = datetime.datetime.utcnow()
print(f"UTC当前时间: {utc_now}")

# 将UTC时间转换为本地时间
# 注意: 这个转换不考虑夏令时等复杂情况
local_time = utc_now.replace(tzinfo=datetime.timezone.utc).astimezone(tz=None)
print(f"从UTC转换为本地时间: {local_time}")

print()

# ===========================
# 9. 综合示例: 倒计时
# ===========================
print("===== 综合示例: 5秒倒计时 =====")
for i in range(5, 0, -1):
    print(f"倒计时: {i}秒", end="\r")
    time.sleep(1)
print("倒计时结束!       ")

print()

# ===========================
# 10. 工作日检查
# ===========================
print("===== 工作日检查 =====")

def is_workday(date):
    """判断是否为工作日(周一至周五)"""
    return date.weekday() < 5

print(f"今天是工作日: {is_workday(current_date)}")

# 查找下一个工作日
def next_workday(date):
    """获取下一个工作日"""
    next_day = date + datetime.timedelta(days=1)
    while not is_workday(next_day):
        next_day += datetime.timedelta(days=1)
    return next_day

next_wd = next_workday(current_date)
print(f"下一个工作日: {next_wd}")

print("\n所有示例运行完毕!")