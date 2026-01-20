#!/usr/bin/env python
# coding: utf-8

# # 1. 编码格式

# In[1]:


# 默认：UTF-8
# 修改：最前面添加encoding=GBK等，不同的编码方式决定了占磁盘字节是多少
print('你好')


# # 2. 读取磁盘文件内容

# In[2]:


"""
文件的读写原理：IO操作
队列先进先出
.py文件到解释器，到os，再到硬盘中操作
步骤：打开或新建文件，读写文件，关闭资源
"""
file = open('a.txt', 'r')  # r表示读取
print(file.readlines())  # 结果是个列表，所有内容行
file.close()


# # 3. 常用文件打开模式

# In[3]:


# r只读模式

# w为只写模式，不存在则创建，存在则覆盖原有内容
file = open('b.txt', 'w')
file.write('Python')  # 用write进行替换原有内容
file.close()

# a追加模式，不存在则创建，指针在文件开头，文件存在，在文件末尾追加内容，指针在文件末尾
file = open('b.txt', 'a')
file.write('Python')
file.close()

# b以二进制方式打开文件，不能单独使用，需要与其他模式一起使用，rb或者rw
src_file = open('xiaowangtongxue_logo.jpg', 'rb')
target_file = open('copy_xiaowangtongxue_logo.jpg', 'wb')
target_file.write(src_file.read())  # 边读边写
src_file.close()

# +以读写模式打开，不能单独使用，需要与其他模式一起使用，a+


# # 4. 文件对象常用方法

# In[4]:


file = open('a.txt', 'r')
print(file.read())  # 读取全部内容
print(file.read(2))  # 读取两个字符

print(file.readline())  # 读取一行
print(file.readlines())  # 每一行作为独立的字符串对象，最后放入列表返回

file.seek(2)  # 改变指针，到两个字节后，也就是一个字
print(file.read())
print(file.tell())  # 返回文件指针的当前位置
file.close()

file1 = open('c.txt', 'a')
lst = ['java', 'go', 'python']
file1.write('中国')  # 将字符串内容写入文件
file1.writelines(lst)  # 将列表内容写入文件
file1.close()

# flush()把缓冲区的内容写入文件，但不关闭文件
# close()把缓冲区的内容写入文件，关闭文件，释放文件对象相关资源
file2 = open('c.txt', 'a')
file2.write('hello')
file2.flush()
file2.write('world')
file2.close()  # flush之后还可以写，close之后不可以写，两者换位置以后，不能写入world


# # 5. with语句

# In[5]:


# with语句可以自动管理上下文资源，不管什么原因跳出with块，都能确保文件正常关闭，以此来达到释放资源的目的
print(type(open('a.txt', 'r')))  # 上下文管理器
with open('a.txt', 'r') as file:
    print(file.read())  # 离开with语句自动释放，不用close()

"""
MyContentMgr实现了特殊方法enter和exit称为该类对象遵守了上下文管理器协议
该诶对象的实例对象称为上下文管理器
MyContentMgr()为实例对象
"""


class MyContentMgr(object):
    def __enter__(self):
        print('enter方法调用执行了')
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        print('exit方法调用执行了')

    def show(self):
        print('show方法调用执行了')
#         print('show方法调用执行了', 1/0)


with MyContentMgr() as file:  # 相当于file=MyContentMgr()
    file.show()  # 产生异常也调用了exit方法


# In[6]:


with open('xiaowangtongxue_logo.jpg', 'rb') as src_file:
    with open('copy2_xiaowangtongxue_logo.jpg', 'wb') as target_file:
        target_file.write(src_file.read())


# # 6. os模块

# In[7]:


# os模块是与操作系统相关的一个模块
import os
os.system('notepad.exe')
os.system('calc.exe')
# 直接调用可执行文件
os.startfile('xiaowangtongxue.jpg')

# 返回当前的工作目录
print(os.getcwd())
# 返回指定路径下的文件和目录信息
lst = os.listdir('related_data')
print(lst)
# 创建目录
os.mkdir('related_data/new_dir')
# 创建多级目录
os.makedirs('related_data/A/B/C')


# In[8]:


# 删除目录
os.rmdir('related_data/new_dir')
os.removedirs('related_data/A/B/C')


# In[9]:


os.mkdir('related_data') # 创建目录
os.mkdir('related_data/new_dir') # 创建目录
# os.chdir('related_data') # 将path设置为当前工作目录
# print(os.getcwd())


# In[10]:


import os.path
# 获取文件或目录的绝对路径
print(os.path.abspath('with语句.py'))  # 文件的绝对路径
# 用于判断文件或目录是否存在，存在返回True，否则False
print(os.path.exists('with语句.py'), os.path.exists('demo.py'))
# 将目录与目录或者文件名拼接起来
print(os.path.join('D:\\Notebook\\python', 'with语句.py'))
# 从一个目录中提取文件名
print(os.path.split('D:\\Notebook\\python\\with语句.py'))
# 分离文件名和扩展名
print(os.path.splitext('with语句.py'))
# 从一个路径中提取文件名
print(os.path.basename('D:\\Notebook\\python\\with语句.py'))
# 从一个路径中提取文件路径，不包括文件名
print(os.path.dirname('D:\\Notebook\\python\\with语句.py'))
# 用于判断是否为路径
print(os.path.isdir('D:\\Notebook\\python\\with语句.py'))  # False，最后的是文件


# In[11]:


# 列出指定目录下的所有文件
import os
path = os.getcwd()
print("path: ", path)
lst = os.listdir(path)
for filename in lst:
    if filename.endswith('.py'):
        print(filename)


# In[12]:


# 递归遍历目录下所有文件
import os
path = os.getcwd()
lst_files = os.walk(path)
for dirpath, dirname, filename in lst_files:
    """print(dirpath)
    print(dirname)
    print(filename)
    print('-----------')"""
    for dir in dirname:
        print(os.path.join(dirpath, dir))
    for file in filename:
        print(os.path.join(dirpath, file))
    print('-------------------')

