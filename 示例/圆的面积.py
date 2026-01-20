# -*- coding: UTF-8 -*-

# Filename : 圆的面积.py
# author by : Jasonwang

# 圆的面积公式为 ：
# S=Πr²
# 公式中 r 为圆的半径。

# 定义一个方法来计算圆的面积
def findArea(r): 
    PI = 3.14
    return PI * (r*r)
  
# 调用方法
print("圆的面积为 %.6f" % findArea(5))