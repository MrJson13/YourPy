# -*- coding: UTF-8 -*-

# Filename : 笛卡尔积.py
# author by : Jasonwang


# 假设集合A={a, b}，集合B={0, 1, 2}，则两个集合的笛卡尔积为{(a, 0), (a, 1), (a, 2), (b, 0), (b, 1), (b, 2)}。
from itertools import product

for x,y,z in product([1, 2, 3], [4, 5], [6, 7, 8]):
    print(x,y,z)