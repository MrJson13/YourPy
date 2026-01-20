# -*- coding: UTF-8 -*-

# Filename : 打印菱形.py
# author by : Jasonwang

def print_lx(n):
    # 计算上半部分
    for i in range(n):
        for j in range(n - i - 1):
            print(" ", end="")
        for j in range(2 * i + 1):
            if j == 0 or j == 2 * i:
                print("*", end="")
            else:
                print("*", end="")
        fn1(n,i,1)
        print()
    
    # 计算下半部分
    for i in range(n - 1):
        for j in range(i + 1):
            print(" ", end="")
        for j in range(2 * (n - i - 1) - 1):
            if j == 0 or j == 2 * (n - i - 2):
                print("*", end="")
            else:
                print("*", end="")
        fn2(n,i,1)            
        print()
def fn1(n,i,num):
    for m in range(num):
        for j in range(n - i - 1):
            print(" ", end="")
        for j in range(n - i - 1):
            print(" ", end="")    
        for j in range(2 * i + 1):
            if j == 0 or j == 2 * i:
                print("*", end="")
            else:
                print("*", end="")
def fn2(n,i,num):
    for m in range(num):
        for j in range(i + 1):
            print(" ", end="")
        for j in range(i + 1):
            print(" ", end="")
        for j in range(2 * (n - i - 1) - 1):
            if j == 0 or j == 2 * (n - i - 2):
                print("*", end="")
            else:
                print("*", end="")
# 调用函数打印一个菱形
print_lx(9)