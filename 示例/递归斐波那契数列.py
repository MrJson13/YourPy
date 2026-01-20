# -*- coding: UTF-8 -*-

# Filename : 递归斐波那契数列.py
# author by : Jasonwang

def fn(n):
   """递归函数
   输出斐波那契数列"""
   if n <= 1:
       return n
   else:
       return(fn(n-1) + fn(n-2))

if __name__ == '__main__':
    for i in range(10):
        print(fn(i))