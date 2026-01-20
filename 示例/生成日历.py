# -*- coding: UTF-8 -*-

# Filename : 生成日历.py
# author by : Jasonwang

# 引入日历模块
import calendar
 
# 显示日历
print(calendar.month(2025,10))
print(calendar.month(2025,11))
print(calendar.month(2025,12))

#计算每月天数
def number_to_chinese(num):
    chinese_dict = {'1': '一', '2': '二', '3': '三', '4': '四', '5': '五', '6': '六', '7': '七', '8': '八', '9': '九', '0': '零'}
    num_str = str(num)
    result = ''
    for digit in num_str:
        result += chinese_dict[digit]
    return result

monthRange = calendar.monthrange(2024,6) #输出的是一个元组，第一个元素是所查月份的第一天对应的是星期几（0-6），第二个元素是这个月的天数。
print(monthRange)
print('本月第一天是星期{0},本月共{1}天'.format(number_to_chinese(monthRange[0]+1),monthRange[1]))


#获取昨天日期
# 引入 datetime 模块
import datetime
def getYesterday(): 
    today=datetime.date.today() 
    oneday=datetime.timedelta(days=1) 
    yesterday=today-oneday  
    return yesterday
 
# 输出
print('昨天的日期是:',getYesterday())