#!/usr/bin/env python
# coding: utf-8

# # 1. 粗心导致的错误

# In[1]:


age = input('请输入你的年龄：')
print(age, type(age))
if int(age) >= 18:
    print('成年人')

i = 0
while i < 10:
    print(i)
    i += 1

"""
粗心导致的错误：
1.漏了末尾的冒号，如if语句，循环语句，else子句等
2.缩进错误，该缩进的没缩进，不该缩进的瞎缩进
3.把英文符号写成中文符号，比如说：引号，冒号，括号
4.字符串拼接的时候，把字符串和数字拼在一起
5.没有定义变量，比如说while的循环条件的变量
6.==比较运算符和=赋值运算符混用了
"""


# # 2. 知识点不熟导致的错误

# In[2]:


lst = [11, 22, 33, 44]
print(lst[3])  # 4越界，从0开始

lst1 = []
# lst1.append('A', 'B', 'c')
lst1.append('A')
lst1.append('B')
lst1.append('C')  # 一次一个
print(lst1)


# # 3. 思路不清导致的错误

# In[3]:


lst = [{'rating':[9.7,2062397],'id':'1292052','type':['犯罪','剧情'],'title':'肖申克的救赎','actors':['蒂姆·罗宾斯','摩根·弗里曼']},
      {'rating':[9.6,1528760],'id':'1291546','type':['剧情','爱情','同性'],'title':'霸王别姬','actors':['张国荣','张丰毅','巩俐','葛优']},  
      {'rating':[9.5,1559181],'id':'1292720','type':['剧情','剧情'],'title':'阿甘正传','actors':['汤姆·汉克斯','罗宾·怀特']}]                   

name = input('请输入你要查询的演员：')
for item in lst: # 遍历列表 -> {}  item是一个又一个的字典
    act_lst = item['actors']
#     print(act_lst)
    for actor in act_lst:
        if name in actor:
            print(name, '出演了：', item['title'])
    
#     for movie in item: # 遍历字典，得到movie是一个字典中的key
#         print(movie)
#         actors = movies['actors']
        
#         if name in actors:
#             print(name+'出演了：', movie)


# # 4. 异常处理机制

# In[4]:


try:
    a = int(input('请输入第一个整数：'))
    b = int(input('请输入第二个整数：'))
    res = a / b
    print('结果为：', res)
except ZeroDivisionError:
    print('除数不可以为0')
except ValueError:
    print('不能将字符串转换为数字')
except BaseException as e:
    print(e)


# In[5]:


try:
    a = int(input('请输入第一个整数：'))
    b = int(input('请输入第二个整数：'))
    result = a / b
except BaseException as e:
    print('出错了：', e)
else:
    print('计算结果为：', result)
finally:
    print('谢谢您的使用')


# # 5. 常见的异常类型

# In[6]:


# 1.除（或取模）零 所有数据类型
# print(10/0)  # ZeroDivisionError

# 2.序列中没有此索引
lst = [11, 22, 33, 44]
# print(lst[4])  # IndexError

# 3.映射中没有这个键
dic = {'name': '张三', 'age': 20}
# print(dic['gender'])  # KeyError

# 4.未声明/初始化对象（没有属性）
# print(num)  # NameError

# 5.语法错误
# int a=20  # SyntaxError

# 6.传入无效的参数
# a = int('hello')  # ValueError


# # 6. traceback模块的使用

# In[7]:


# print(10/0)
import traceback

try:
    print('-------------')
    print(1 / 0)
except:
    traceback.print_exc()


# # 7. 程序调试

# In[8]:


i = 1
while i <= 10:
    print(i)
    i += 1

