#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# # 1. 输出函数print

# In[1]:


# 输出数字
print(520)
print(98.5)

# 输出字符串
print('hello world') # 单引号内内容直接输出
print("hello world") # 双引号内内容直接输出

# 输出计算后内容 
print(3 + 1) # 含有运算符的表达式，会计算

# 输出数据到文件当中
fp = open('test.txt', 'a+') # 输出在文件中，a+表示以读写功能创建，文件不存在就创建，存在的话就在文件内容后继续追加
print('hello world', file=fp)  # # A.所指定的盘符必须存在 B.使用file=fp 把打印内容输出到fp当中，不用file的话文件里没有东西
fp.close() 

# 不进行换行输出（输出内容在一行当中） 用逗号进行分隔
print('hello', 'world', 'Python')

