#!/usr/bin/env python
# coding: utf-8

# # 1. 整数类型

# In[1]:


# 整数类型：可以表示正数、负数、0
n1 = 90
n2 = 76
n3 = 0
print(n1, type(n1))
print(n2, type(n2))
print(n3, type(n3))

# 整数可以表示为二进制0b，十进制，八进制0o，十六进制0x
print('十进制', 118)  # 默认为十进制
print('二进制', 0b10101111)  # 0b二进制
print('八进制', 0o176)  # 0o八进制
print('十六进制', 0x1EAF)  # 0x十六进制


# # 2. 浮点类型

# In[2]:


a = 3.14159
print(a, type(a))
n1 = 1.1
n2 = 2.2
print(n1 + n2)  # 可能出现小数位数不确定的情况

# 解决方法：导入模块decimal
from decimal import Decimal
print(Decimal('1.1') + Decimal('2.2'))

n1 = 1.1
n3 = 2.1  # 可能出现小数位数不确定的情况，但是有时浮点数相加也是正常的
print(n1 + n3)  # 结果正常，二进制底层的问题


# # 3. 布尔类型

# In[3]:


f1 = True
f2 = False
print(f1, type(f1))
print(f2, type(f2))

# 布尔值可以转成整数计算
print(f1 + 1)  # 2  True表示1
print(f2 + 1)  # 1  False表示0


# # 4. 字符串类型

# In[4]:


str1 = '人生苦短，我用python' 
str2 = "人生苦短，我用python"
str3 = """人生苦短，
我用python"""  
str4 = '''人生苦短，
我用python'''
print(str1, type(str1)) # string 单引号和双引号定义的必须在一行
print(str2, type(str2)) 
print(str3, type(str3)) # string 三引号(三个单或者三个双均可)定义的可以在连续的多行    
print(str4, type(str4))

