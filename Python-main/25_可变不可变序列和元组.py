#!/usr/bin/env python
# coding: utf-8

# # 1. 可变序列、不可变序列

# In[1]:


# 可变序列：列表，字典
lst = [10, 20, 45]
print(id(lst))
lst.append(300)
print(id(lst))  # 内存地址未更改

# 不可变序列：字符串，元组
s = 'hello'
print(id(s))
s = s + 'world'
print(s)
print(id(s))  # 内存地址更改


# # 2. 元组创建方式

# In[2]:


# 第一种，使用()
t = ('Python', 'world', 98)
print(t)
print(type(t))
t2 = 'Python', 'world', 98  # ()可以省略
print(t2)
print(type(t2))
t3 = ('Python',)  # 只包含一个元组的元素需要使用逗号和小括号，不然会以为是string类型
print(t3)
print(type(t3))

# 第二种，使用内置函数tuple()
t1 = tuple(('Python', 'world', 98))
print(t1)
print(type(t1))

# 空元组的创建方式
t4 = ()
t5 = tuple()
print('空元组：', t4, t5)
# 空列表的创建方式
lst = []
lst1 = list()
print('空列表：', lst, lst1)
# 空字典的创建方式
d = {}
d1 = dict()
print('空字典：', d, d1)


# # 3. 元组不可变序列

# In[3]:


"""
为什么要将元组设计成不可变序列：
在多任务环境下，同时操作对象时不需要加锁，因此在程序中尽量使用不可变序列
"""
"""
注意：元组中存储的是对象的引用
1.如果元组中的对象本身不可变对象，则不能再引用其他对象
2.如果元组中的对象是可变对象，则可变对象的引用不允许改变，但数据可以改变
"""
t = (10, [20, 30], 9)
print(t)
print(type(t))
print(t[0], type(t[0]), id(t[0]))
print(t[1], type(t[1]), id(t[1]))
print(t[2], type(t[2]), id(t[2]))
# 尝试将t[1]修改为100
print(id(100))
# t[1] = 100  # TypeError: 'tuple' object does not support item assignment
# 由于[20,30]是列表，列表是可变序列，所以可以将列表中添加元素，而列表的内存地址不变
t[1].append(100)
print(t, id(t[1]))


# # 4. 元组遍历

# In[4]:


t = ('Python', 'world', 98)
# 第一种获取元组元素的方式，索引
# 需要已知元素有多少
print(t[0])
print(t[1])
print(t[2])
# print(t[3])  # IndexError: tuple index out of range
# 遍历元组
for item in t:
    print(item)

