#!/usr/bin/env python
# coding: utf-8

# # 1. 模块是什么

# In[1]:


# 模块中有什么：函数、类（类属性、类方法，静态方法，实例方法）、语句
# 可以有n个模块，模块最终组成python程序
# 每个模块可以给不同的人开发，有利于团队开发，可以实现代码复用，不同模块之间可以避免变量名的冲突
def fun():
    pass


def fun2():
    pass


class Student:
    native_place = '吉林'  # 类属性

    def __init__(self, name, age):
        self.age = age
        self.name = name

    def eat(self, name, age):
        self.age = age
        self.name = name

    @classmethod
    def cm(cls):
        pass

    @staticmethod
    def sm():
        pass


a = 10
b = 20
print(a + b)


# # 2. 模块的导入

# In[2]:


import math
print(id(math))
print(type(math))
print(math)
print(math.pi)

print(dir(math))
print(math.pow(2, 3), type(math.pow(2, 3)))  # 2的3次方
print(math.ceil(9.001))  # 天花板
print(math.floor(9.99))  # 地板


# In[3]:


from math import pi  # 导入指定内容
print(pi)
print(pow(2, 3))
# print(math.pow(2, 3))  # 和上面不同


# # 3. 导入自定义模块

# In[4]:


# 导入自定义模块
# 在该模块中导入calc自定义模块的使用
# 把整个文件夹作为source源
import calc
print(calc.add(10, 20))
print(calc.div(10, 4))

# 或者用：
'''
from calc import add
print(add(10, 20))
'''


# # 4. 以主程序方试运行

# In[5]:


# 导入自定义模块
import calc2
print(calc2.add(100, 200))  # 30也出来了

"""if __name__ == '__main__':
    print(add(10, 20))  # 只有当运行calc2时候才能运行这句话
添加之后没有30了"""


# # 5. python中的包

# In[6]:


"""
python程序-->包-->模块
"""
# 在该模块中导入pageage1
import pageage1.module_A as A  # A是该模块的别名
# print(pageage1.module_A.a)
print(A.a)


# In[7]:


# 导入带有包的模块时的注意事项
# 使用import方式进行导入，只能写包名或者模块名
import pageage1
import calc

# from方式进行导入可以导入函数名，模块名，变量名
from pageage1 import module_A
from pageage1.module_A import a


# # 6. 常用的内容模块

# In[8]:


import sys
import time
import urllib.request
import math

print(sys.getsizeof(24))
print(sys.getsizeof(45))
print(sys.getsizeof(True))
print(sys.getsizeof(False))

print(time.time())  # 秒
print(time.localtime(time.time()))  # 现在的时间

print(urllib.request.urlopen('http://www.baidu.com').read())  # 爬虫

print(math.pi)


# # 7. 第三方模块安装使用

# In[ ]:


# 第三方模块安装
pip install schedule


# In[9]:


# 第三方模块使用
import time
import schedule

def job():
    print('哈哈-------')

schedule.every(3).seconds.do(job)  # 三秒执行一次    

i = 0
while True:
    schedule.run_pending()
    time.sleep(1)  # 休眠一秒
    i = i + 1
    if (i == 10):
        break

