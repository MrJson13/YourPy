#!/usr/bin/env python
# coding: utf-8

# # 1. 变量的定义和使用

# In[1]:


name = '玛利亚'
print(name)

print('标识', id(name)) # 变量有标识id(obj) 
print('类型', type(name)) # 变量有类型type(obj)
print('值', name) # 变量有值value


# # 2. 变量的多次赋值

# In[2]:


name = '玛利亚'
print(name)
name = '出溜冰'  # 变量的多次赋值，name指向新的空间，
print(name)  # 原来的地方没有东西了，被称为内存垃圾，垃圾回收机制进行回收

