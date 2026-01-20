#!/usr/bin/env python
# coding: utf-8

# # 1. 集合概述与创建

# In[1]:


# 集合是没有value的字典，是可变类型（列表、字典）
# 集合中的元素是无序的，不允许重复元素
# 集合的创建方式
# 第一种：使用{}
s = {2, 3, 4, 5, 5, 6, 7, 8}  # 集合中的元素不允许重复
print(s)
# 第二种：使用内置函数set()
s1 = set(range(6))
print(s1, type(s1))
s2 = set([1, 2, 4, 5, 5, 6, 6])  # 去掉了重复元素
print(s2, type(s2))
s3 = set((1, 2, 3, 4, 4, 5, 65))  # 元组类型的元素通过set转为集合元素
print(s3, type(s3))
s4 = set('Python')  # 字符串类型的元素通过set转为集合元素
print(s4, type(s4))  # 无序，且变为一个一个的字母
s5 = set({1, 2, 4, 4, 6})
print(s5, type(s5))
# 空集合的定义
s6 = {}  # dict字典类型
print(type(s6))
s7 = set()
print(s7, type(s7))


# # 2. 集合相关操作

# In[2]:


s = {10, 20, 405, 60}
# 判断操作
print(10 in s)
print(100 in s)
print(10 not in s)
print(100 not in s)
# 新增操作
s.add(80)  # 一次一个
print(s)
s.update({200, 300, 400})  # 一次多个元素，至少一个，集合
print(s)
s.update([45, 46, 47])  # 列表
s.update((78, 90, 100))  # 元组
print(s)
# 删除操作
s.remove(100)
print(s)
# s.remove(500)  # KeyError: 500   不存在抛出异常
s.discard(500)  # 不存在不抛出异常
s.pop()  # 一次删除一个任意元素，不可以指定参数
print(s)
s.clear()  # 清空元素
print(s)


# # 3. 集合关系

# In[3]:


# 两个集合是否相等（元素相同就相等）
s = {10, 20, 30, 40}
s1 = {30, 40, 20, 10}
print(s == s1)
print(s != s1)  # 集合中的元素是无序的

# 一个集合是否是另一个集合的子集
s2 = {10, 20, 30, 40, 50, 60}
s3 = {10, 20, 30, 40}
s4 = {10, 20, 90}
print(s3.issubset(s2))
print(s4.issubset(s2))

# 一个集合是否是另一个集合的超集
print(s2.issuperset(s3))
print(s2.issuperset(s4))

# 两个集合是否没有交集
print(s3.isdisjoint(s4))  # 有交集为false
s5 = {100, 200, 300}
print(s3.isdisjoint(s5))  # 没有交集为true


# # 4. 集合数据操作

# In[4]:


# 集合的数学操作
# 1.交集
s1 = {10, 20, 30, 40}
s2 = {20, 30, 40, 50, 60}
print(s1.intersection(s2))
print(s1 & s2)  # intersection与&等价，交集操作，s1与s2未发生变化

# 2.并集
print(s1.union(s2))  # 去除重复元素
print(s1 | s2)  # union与|等价，并集操作，s1与s2未发生变化

# 3.差集
print(s1.difference(s2))
print(s1 - s2)  # difference与-等价，差集操作，s1与s2未发生变化

# 4.对称差集
print(s1.symmetric_difference(s2))
print(s1 ^ s2)


# # 5. 集合生成式

# In[5]:


# 列表生成式
lst = [i*i for i in range(6)]
print(lst)

# 集合生成式
s = {i*i for i in range(10)}  # 无序
print(s)

