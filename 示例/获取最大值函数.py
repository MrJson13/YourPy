# -*- coding: UTF-8 -*-

# Filename : 获取最大值函数.py
# author by : Jasonwang 


#我们使用max()方法求最大值：

# 最简单的
print(max(1, 2))
print(max('a', 'b'))
 
# 也可以对列表和元组使用
print(max([1,2]))
print(max((1,2)))
 
# 更多实例
print("80, 100, 1000 最大值为: ", max(80, 100, 1000))
print("-20, 100, 400最大值为: ", max(-20, 100, 400))
print("-80, -20, -10最大值为: ", max(-80, -20, -10))
print("0, 100, -400最大值为:", max(0, 100, -400))


ls = []
num = eval(input('输入要比较大小的字符串的个数：'))

for i in range(num):
    temp = input('输入第%d个字符串:'%(i+1))
    ls.append(int(temp))
    
print(max(ls))