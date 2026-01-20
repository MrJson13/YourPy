# -*- coding: UTF-8 -*-

# Filename : 二次方程.py
# author by : Jasonwang

#使用cmath (complex math) 模块的 sqrt() 方法 来计算平方根

# 二次方程式 ax**2 + bx + c = 0
# a、b、c 用户提供，为实数，a ≠ 0
 
# 导入 cmath(复杂数学运算) 模块
import cmath
 
a = float(input('输入 a: '))
b = float(input('输入 b: '))
c = float(input('输入 c: '))

print(f'方程式为：{a}x²+{b}x+{c}=0')
 
# 计算
d = (b**2) - (4*a*c)
print('b²-4ac=',d)

#当b²-4ac>=0时
# 两种求解方式
print(f'(-{b}-√{d})/(2*{a})')
print(f'(-{b}+√{d})/(2*{a})')
sol1 = (-b-cmath.sqrt(d))/(2*a)
sol2 = (-b+cmath.sqrt(d))/(2*a)

#当b²-4ac < 0时，无实数根
 
print('结果为 {0} 和 {1}'.format(sol1,sol2))

'''
输入 a: 2
输入 b: -5
输入 c: 3
方程式为：2.0x²-5.0x+3.0=0
b²-4ac= 1.0
(-(-5.0)-√1.0)/(2*2.0)
(-(-5.0)+√1.0)/(2*2.0)
结果为 (1+0j) 和 (1.5+0j)
'''