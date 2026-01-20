# -*- coding: UTF-8 -*-

# Filename : 判断闰年.py
# author by : Jasonwang 


while True:
    #输入q来结束输入数字
    year = input("输入一个年份: ")
    if year!='q':
        try:
            year = int(year)            
            if (year % 4) == 0:
               if (year % 100) == 0:
                   if (year % 400) == 0:
                       print("{0} 是闰年".format(year))   # 整百年能被400整除的是闰年
                   else:
                       print("{0} 不是闰年".format(year))
               else:
                   print("{0} 是闰年".format(year))       # 非整百年能被4整除的为闰年
            else:
               print("{0} 不是闰年".format(year))
        except ValueError:
            print('请输入正确年份')
    else:
        break
