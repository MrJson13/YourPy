#!/usr/bin/env python
# coding: utf-8

# # 1. 字符串的创建与驻留机制

# In[1]:


# 字符串的驻留机制
a = 'Python'
b = "Python"
c = '''Python'''
print(a, id(a))
print(b, id(b))
print(c, id(c))  # 相同，三个对象在内存中只有一份

"""
字符串的驻留机制的几种情况（交互模式）
1.字符串的长度为0或1
2.符合标识符的字符串
3.字符串只在编译时进行驻留，而非运行时
4.[-5,256]之间的整数数字
"""

# Pycharm对字符串进行了优化处理，需要用python对话框才能看出来
s1 = 'abc%'
s2 = 'abc%'
print(s1 is s2)

"""
字符串驻留机制的优缺点：
当需要相同的字符串时可以直接从字符串池中拿来使用，避免频繁的创建和销毁
在需要进行字符串拼接时建议使用str类型的join方法，而非+，因为join()方法是先计算出所有字符中的长度，然后再拷贝，只new一次对象，效率要比+效率高
"""


# # 2. 字符串的查询操作

# In[2]:


# 字符串的查询操作
s = 'hello,hello'
print(s.index('lo'))
print(s.find('lo'))
print(s.rindex('lo'))
print(s.rfind('lo'))

# print(s.index('k'))  # ValueError: substring not found
print(s.find('k'))  # -1  不抛出异常
# print(s.rindex('k'))  # ValueError: substring not found
print(s.rfind('k'))  # -1  不抛出异常


# # 3. 字符串大小写转换

# In[3]:


# 字符串的大小写转换的方法
s = 'hello,python'
a = s.upper()
b = s.lower()
print(a, id(a))  # 内存地址改变，转成大写后会产生一个新的字符串对象
print(s, id(s))
print(b, id(b))  # 同为小写，转换后也会产生新的字符串对象
print(b == s)
print(b is s)  # False

s2 = 'hello,Python'
print(s2.swapcase())

print(s2.title())


# # 4. 字符串内容对齐操作

# In[4]:


s = 'hello,Python'

print(s.center(20, '*'))  # 居中对齐，第一个参数是宽度，第二个参数是填充符，默认为空格

print(s.ljust(10, '*'))  # 左对齐
print(s.ljust(10))  # 宽度小于字符串，返回原字符串
print(s.ljust(20))  # 填充符默认为空格

print(s.rjust(20, '*'))  # 右对齐
print(s.rjust(20))  # 填充符默认为空格
print(s.rjust(10))  # 宽度小于字符串，返回原字符串

# 右对齐，左边用0填充，只有一个参数
print(s.zfill(20))
print(s.zfill(10))  # 宽度小于字符串，返回原字符串
print('-8910'.zfill(8))  # 0填在负号之后


# # 5. 字符串劈分操作

# In[5]:


# 字符串的劈分操作，分割操作
s = 'hello world Python'
lst = s.split()  # 默认分隔符是空格，返回为列表类型
print(lst)

# 通过参数sep指定分隔符
s1 = 'hello|world|Python'
print(s1.split(sep='|'))

# 通过参数maxsplit指定分隔符的最大分割次数，经过最大分割次数后，其余的子串单独作为一部分
print(s1.split(sep='|', maxsplit=1))

# 从右侧开始劈分rsplit
print(s.rsplit())
print(s1.rsplit(sep='|'))
print(s1.rsplit(sep='|', maxsplit=1))  # 指定了最大分割次数后，左右分割就不一样了


# # 6. 字符串的判断

# In[6]:


s = 'hello,Python'

# 判断字符串是否合法
print('1.', s.isidentifier())  # 合法：字母数字下划线
print('2.', 'hello'.isidentifier())
print('3.', '张三_'.isidentifier())
print('4.', '张三_123'.isidentifier())

# 判断字符串是否全部由空白字符组成（回车、换行、水平制表符）
print('5.', '\t'.isspace())

# 判断字符串是否全部由字母组成
print('6.', 'abc'.isalpha())
print('7.', '张三'.isalpha())
print('8.', '张三1'.isalpha())

# 判断字符串是否全部由十进制的数字组成
print('9.', '123'.isdecimal())
print('10.', '123四'.isdecimal())
print('11.', 'ⅡⅢⅣ'.isdecimal())

# 判断字符串是否全部由数字组成
print('12.', '123'.isnumeric())
print('13.', '123四'.isnumeric())  # T
print('14.', 'ⅡⅢⅣ'.isnumeric())  # T

# 判断字符串是否全部由字母和数字组成
print('15.', 'abc1'.isalnum())
print('16.', '张三123'.isalnum())  # T
print('17.', 'abc!'.isalnum())  # F


# # 7. 字符串的替换与合并

# In[7]:


# 字符串的替换replace，第一个参数指定被替换的子串，第二个参数指定替换子串的字符串，该方法返回替换后得到的字符串，替换前字符串不发生变化，第三个参数指定最大替换次数
s = 'hello,Python'
print(s.replace('Python', 'Java'))
s1 = 'hello,Python,Python,Python'
print(s1.replace('Python', 'Java', 2))

# 字符串的合并，将列表或元组中的字符串合并成一个字符串
lst = ['hello', 'Java', 'Python']
print('|'.join(lst))
print(''.join(lst))

t = ('hello', 'Java', 'Python')
print(''.join(t))

print('*'.join('Python'))  # P*y*t*h*o*n 将Python作为字符串序列去进行连接


# # 8. 字符串的比较操作

# In[8]:


# 从前往后比较
print('apple' > 'app')

print(ord('a'), ord('b'))
print('apple' > 'banana')  # 相当于97>98，False
print(ord('刘'))

# ord相反操作chr，获取字符
print(chr(97), chr(98))
print(chr(21016))

"""
== 与 is 的区别
== 比较的是值
is 比较的是id是否相等
"""
a = b = 'Python'
c = 'Python'
print(a == b)
print(b == c)
print(a is b)
print(b is c)
print(id(a))
print(id(b))
print(id(c))  # 指向同一个内存空间，字符串的驻留机制


# # 9. 字符串的切片操作

# In[9]:


s = 'hello,Python'
s1 = s[:5]  # 由于没有指定起始位置，从0开始切
print(s1)
s2 = s[6:]  # 指定起始位置未指定结束位置，切到结束
print(s2)
s3 = '!'
new_str = s1 + s3 + s2
print(new_str)

# id都不同
print(id(s))
print(id(s1))
print(id(s2))
print(id(s3))
print(id(new_str))

# 完整写法：[start:end:step]
print(s[1:5:1])  # 从1开始切到5，不包括5，步长为1
print(s[::2])  # 0246，步长为间隔，默认从开始到结束，步长为2
print(s[::-1])  # 倒置，默认从字符串的最后一个到第一个，因为步长为负数
print(s[-6::1])


# # 10. 格式化字符串

# In[10]:


# %占位符
name = '张三'
age = 20
print('我叫%s，今年%d岁' % (name, age))

# {}占位符
print('我叫{0}，今年{1}岁'.format(name, age))

# f-string
print(f'我叫{name}，今年{age}岁')

print('%d' % 99)
print('%10d' % 99)  # 10为宽度
print('hellohello')
print('%f' % 3.1415926)
print('%.3f' % 3.1415926)
print('%10.3f' % 3.1415926)  # 同时表示宽度和精度，总宽度为10，小数点后3位
print('hellohello')

print('{}'.format(3.1415926))
print('{0}'.format(3.1415926))  # 最好写上数字
print('{0:.3}'.format(3.1415926))  # .3表示一共三位数字
print('{0:.3f}'.format(3.1415926))  # .3f表示三位小数
print('{:.3f}'.format(3.1415926))
print('{:10.3f}'.format(3.1415926))  # 10表示宽度，.3f表示三位小数，同时表示宽度和精度


# # 11. 字符串的编码与解码

# In[11]:


"""
为什么需要字符串的编码转换：str在内存中以unicode表示，从A计算机到B计算机，需要用byte字节传输
编码：将字符串转换为二进制数据（bytes）
解码：将bytes类型的数据转换为字符串类型
"""
s = '天涯共此时'
# 编码
print(s.encode(encoding='GBK'))  # 在GBK这种编码格式中，一个中文占两个字节
print(s.encode(encoding='UTF-8'))  # 在UTF-8这种编码格式中，一个中文占三个字节

# 解码
# byte代表的是一个二进制数据（字节类型的数据）
byte = s.encode(encoding='GBK')
print(byte.decode(encoding='GBK'))  # 编码解码格式必须相同
byte1 = s.encode(encoding='UTF-8')
print(byte1.decode(encoding='UTF-8'))

# 主要在爬虫中应用

