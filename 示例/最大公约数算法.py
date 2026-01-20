# -*- coding: UTF-8 -*-

# Filename : 最大公约数-最小公倍数算法.py
# author by : Jasonwang

# 定义一个函数
def hcf(x, y):
   """该函数返回两个数的最大公约数"""
 
   # 获取最小值
   if x > y:
       smaller = y
   else:
       smaller = x
 
   for i in range(1,smaller + 1):
       if((x % i == 0) and (y % i == 0)):
           hcf = i
 
   return hcf

# 定义函数
def lcm(x, y):
	"""该函数返回两个数的最小公倍数"""

	#  获取最大的数
	if x > y:
	   greater = x
	else:
	   greater = y

	while(True):
	   if((greater % x == 0) and (greater % y == 0)):
	       lcm = greater
	       break
	   greater += 1

	return lcm

if __name__ == '__main__':
	print("的最大公约数为", hcf(360, 240))
	print("的最小公倍数为", lcm(360, 240))
