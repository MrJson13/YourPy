# -*- coding: UTF-8 -*-

# Filename : 平方根.py
# author by : Jasonwang

print('输入一个数字，并使用指数运算符 ** 来计算该数的平方根:')
num = float(input('请输入一个数字： '))
num_sqrt = num ** 0.5
print(' %0.3f 的平方根为 %0.3f'%(num ,num_sqrt))
print('负数和复数可以使用以下的方式:')

import cmath
 
num = int(input("请输入一个数字: "))
num_sqrt = cmath.sqrt(num)
print('{0} 的平方根为 {1:0.3f}+{2:0.3f}j'.format(num ,num_sqrt.real,num_sqrt.imag))

'''
输入一个数字，并使用指数运算符 ** 来计算该数的平方根:
请输入一个数字： 4
 4.000 的平方根为 2.000
负数和复数可以使用以下的方式:
请输入一个数字: -9
-9 的平方根为 0.000+3.000j
'''