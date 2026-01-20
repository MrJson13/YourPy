#!/usr/bin/env python
# coding: utf-8

# # 1. 如何创建字典

# In[1]:


# 1.使用{}定义字典
scores = {'张三': 100, '李四': 98, '王五': 45}
print(scores)
print(type(scores))
# 2.使用内置函数dict()
students = dict(name='jack', age=20)
print(students)
# 创建空字典
d = {}
print(d)


# # 2. 字典元素获取

# In[2]:


# 获取字典中的元素
scores = {'张三': 100, '李四': 98, '王五': 45}

# 1.使用[]
print(scores['张三'])
# print(scores['陈六'])  # KeyError: '陈六'  报错

# 2.使用get()方法
print(scores.get('张三'))
print(scores.get('陈六'))  # None，不报错
print(scores.get('麻七', 99))  # 99是查找指定的键不存在的时候给的默认值


# # 3. 字典增删改

# In[3]:


# key的判断
scores = {'张三': 100, '李四': 98, '王五': 45}
print('张三' in scores)
print('张三' not in scores)
# 删除指定的key-value对
del scores['张三']
# scores.clear()  # 清空字典的所有元素
print(scores)
# 字典元素的新增
scores['陈六'] = 98
print(scores)
# 字典元素的修改
scores['陈六'] = 100
print(scores)


# # 4. 获取字典视图

# In[4]:


scores = {'张三': 100, '李四': 98, '王五': 45}
# 获取所有的keys
keys = scores.keys()
print(keys)
print(type(keys))
print(list(keys))  # 将所有的key组成的视图转成列表
# 获取所有的values
values = scores.values()
print(values)
print(type(values))
print(list(values))
# 获取所有的键值对items
items = scores.items()  # () 表示元组
print(items)
print(type(items))
print(list(items))  # 转换之后的列表元素是由元组组成（元组将在下个章节讲解）


# # 5. 字典元素遍历

# In[5]:


scores = {'张三': 100, '李四': 98, '王五': 45}
# 字典元素的遍历
for item in scores:
    print(item, scores[item], scores.get(item))  # 输出键keys,values,values


# # 6. 字典的特点

# In[6]:


d = {'name': '张三', 'name': '李四'}  # key不允许重复
print(d)

dd = {'name': '张三', 'nikename': '张三'}  # value可以重复
print(dd)

# 元素是无序的
lst = [10, 20, 30]
lst.insert(1, 100)
print(lst)

# 元素内对象是不可变对象，例如列表不可以
# d = {lst: 100}  # TypeError: unhashable type: 'list'

# 可根据需要动态伸缩
# 会浪费较大内存，使用空间换时间


# # 7. 字典生成式

# In[7]:


items = ['Fruits', 'Books', 'Others']
prices = [96, 78, 85]
d = {items.upper(): prices for items, prices in zip(items, prices)}  # upper变成大写，zip使用短的那个字典进行生成
print(d)

