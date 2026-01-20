#python保留字
# ['False', 'None', 'True', 'and', 'as', 'assert', 'break', 'class', 'continue', 'def', 'del', 'elif', 'else', 'except', 'finally', 'for', 'from',
#  'global', 'if', 'import', 'in', 'is', 'lambda', 'nonlocal', 'not', 'or', 'pass', 'raise', 'return', 'try', 'while', 'with', 'yield']
#index 方法用于从列表中找出某个元素第一次匹配的位置的索引位置
content = ['where','who','lisi','cntent','who']
print("-------输出结果--------")
print(content.index('lisi'))
#insert 方法用于像列表中插入对象
num = [1,2,5,6,7]
num.insert(2,3)
print("-------输出结果--------")
print(num)
#pop 方法会移除列表中的一个元素（默认是最后一个），并且返回该元素的值
x = [1,2,3]
x.pop()
print("-------输出结果--------")
print(x)
#remove 方法用于移除列表中第一个匹配的元素
# 移除了第一个匹配的元素
content.remove('who')
print("-------输出结果--------")
print(content)
#reverse 方法是将列表中的元素进行反转操作
x.reverse()
print("-------输出结果--------")
print(x)
#sort 方法用于在原位置排序，‘原位置排序’意味着改变原来的列表而让列表中的元素有顺序排列
s = [2,3,5,6,1,4,7]
s.sort()
print("-------输出结果--------")
print(s)
#clear 方法用于清空列表
list1=['baidu', 'google', 12, 23]
#　清空列表内容
list1.clear()
print("-------输出结果--------")
print(list1)
#copy 方法是复制列表
list1 = ['baidu', 'google', 12, 23];
list2 = list1.copy()
print("-------输出结果--------")
print(list2)
#改变列表：元素赋值
x=[1,2,3,4,5]
x[3]=5
print("-------输出结果--------")
print(x)
#删除列表元素
names=['zhangsan','lisi','wangwu','zhaoliu']
# 删除第三个元素
del names[2]
print("-------输出结果--------")
print(names)
#分片赋值
name = list('Pyther')
name[4:]='on'
print("-------输出结果--------")
print(name)
#新元素插入
num = [1,4,5]
num[1:1]=[2,3]
print("-------输出结果--------")
print(num)
#元素删除
num[1:3] = [] #赋值一个空序列，即删除元素
print("-------输出结果--------")
print(num)
#元组,元组中只包含一个元素时，需要在元素后面添加逗号，否则括号会被当作运算符使用
tup1 = ('baidu', 'google', 12, 34); 
tup2 = (1, 2, 3, 4, 5 );
tup3 = "a", "b", "c", "d";
# 创建空元组
tup4 = ()
print("-------输出结果--------")
print(type(tup3))
#元组不支持通过索引列来修改，只能对元组进行复制和连接操作
print("-------输出结果--------")
print(tup1 + tup2)
print("-------输出结果--------")
print((tup1,) * 3)
#Python 创建任何一个类的时候，都会包含一些内置的方法，主要包括如下：
'''
__init__ 构造函数，在生成对象时调用
__del__  析构函数，释放对象时使用
__repr__ 打印，转换
__setitem__ 按照索引赋值
__getitem__ 按照索引获取值
__len__  获得长度
__cmp__  比较运算
__call__ 函数调用
__add__  加运算
__sub__  减运算
__mul__  乘运算
__div__  除运算
__mod__  求余运算
__pow__  乘方
'''
#字典
MyDog = {'size':'big','color':'white','character':'gentle'}

# 字典值通过[‘键’]来访问
print("-------输出结果--------")
print(MyDog['size'])
print("-------输出结果--------")
print('My Dog has '+MyDog['color']+' fur.' + ' and it has a ' + MyDog['character']+' character')
#添加和更新字典数据
dict = {'Name': 'Fiona', 'Age': 10, 'Class': 'Three'}
# 更新
dict['Age'] = 8 
# 添加
dict['School'] = "Middle School" 
# 查看字典数据 
print("-------输出结果--------")
print(dict)
#删除字典元素
dict = {'Name': 'Fiona', 'Age': 10, 'Class': 'Three'}

# 删除键是'Name'的条目 
del dict['Name']  
# 清空字典所有条目
dict.clear()  
# 删除整个字典元素
del dict

dict1 = {'user': 'runoob', 'num': [1, 2, 3]}

# 浅拷贝: 引用对象  赋值
dict2 = dict1  
# 拷贝
dict3 = dict1.copy()  

# 修改 data 数据
dict1['user'] = 'root'
dict1['num'].remove(1)

print("-------输出结果--------")
print(dict1)
print(dict2)
#子对象是浅拷贝所以随 dict1 的修改而修改
print(dict3)

#dict.fromkeys()创建一个新字典，以序列seq中元素做字典的键，val为字典所有键对应的初始值，该方法返回一个新的字典
# dict.fromkeys(seq[, value])
seq = ('name', 'age', 'class')
print("-------输出结果--------")
# 不指定值
dict = dict.fromkeys(seq)
print("新的字典为 : %s" % str(dict))

# 赋值 10
dict = dict.fromkeys(seq, 10)
print("新的字典为 : %s" % str(dict))

#　赋值一个元组
dict = dict.fromkeys(seq,('zs',8,'Two'))
print("新的字典为 : %s" % str(dict))

#dict.get() 返回指定键的值，如果值不在字典中返回default值
# get ()方法的应用举例:dict.get(key, default=None)
dict = {'Name': 'Mary', 'Age': 20}
print("-------输出结果--------")
print ("Age 值为 : %s" %  dict.get('Age'))
print ("Name 值为 : %s" %  dict.get('Name'))
print ("Sex 值为 : %s" %  dict.get('Sex', "NA"))
#dict.items(),以列表返回可遍历的(键, 值) 元组数组
dict1 = {'老大':'25岁',
        '老二':'20岁',
        '老三':'12岁',
        }
print("-------输出结果--------")
print(dict1.items())
for key,values in dict1.items():
    print(key + '已经' + values + '了')

#dict.keys() 返回一个迭代器，可以使用 list() 来转换为列表
#dict.values() 方法返回一个迭代器，可以使用 list() 来转换为列表，列表为字典中的所有值。
dict = {'Name': 'Mary', 'Age': 17}
print("-------输出结果--------")
print(dict.keys())

list1 = list(dict.keys())
list2 = list(dict.values())
print ("转换后的结果为 : %s" % list1)
print ("转换后的结果为 : %s" % list2)
#dict.setdefault(key, default=None)如果 key 在 字典中，返回对应的值。如果不在字典中，则插入 key 及设置的默认值 default
#dict.update(dict2)添加到指定字典dict里的字典。
#pop() 方法删除字典给定键 key 所对应的值，返回值为被删除的值。key值必须给出。否则，返回default值。
dict = {'Name': 'Mary', 'Age': 17}
result = dict.pop('Age') # 删除
print("-------输出结果--------")
print(result)
print(dict)
#可以使用大括号 { } 或者 set() 函数创建集合，
#parame = {value01,value02,...}
#set(value)
#创建一个空集合必须用 set() 而不是 { }，因为 { } 是用来创建一个空字典。==
# 创建空集合
empty_set = set()
type(empty_set)
#<class 'set'>

# 创建空字典
empty_dict = {}
type(empty_dict)
#<class 'dict'>
#添加元素s.add(x)
s = set(('hello','world'))
print("-------输出结果--------")
print(s)
# 向集合 s 中添加元素
s.add('!')
print('添加元素后的集合是：%s' % s)
#s.update(x):除了 add() 方法可以添加元素外，还有一个方法，也可以添加元素，并且参数可以是列表，元组，字典等
#　1）添加列表
s.update([1,3],[2,4])
print('添加元素后的集合是：%s' % s)
# 2）添加元组
s.update(('h', 'j'))
print('添加元素后的集合是：%s' % s)
#s.remove(x):移除元素,元素不存在会发生错误KeyError
# 将元素 2 从集合中移除
s.remove(2)
print('移除元素 2 后的集合是：%s' % s)
#s.discard(x):移除元素,元素不存在不会发生错误
#s.pop():随机删除集合中的一个元素
#计算集合元素个数
print('集合 s 的长度是：%s' % len(s))
#判断元素是否存在
print('hello' in s)
#清空集合
s.clear()
print('集合清空后的结果是：%s' % s)
#集合运算
a = set('afqwbracadaagfgbrafg')
b = set('rfgfgfalacazamddg')
#集合a中包含而集合b中不包含的元素
print("-------输出结果--------")
print(a - b)
#集合a或b中包含的所有元素：并集
print(a | b)
#集合a和b中都包含了的元素：交集
print(a & b)
#不同时包含于a和b的元素
print(a ^ b)
#集合推导式
a = {x for x in 'abracadabra' if x not in 'abc'}
print(a)
#z = x.difference(y):两个集合的差集返回一个集合，元素包含在集合 x ，但不在集合 y 
x = {"apple", "banana", "cherry"}
y = {"google", "microsoft", "apple"}
z = x.difference(y)
print("-------输出结果--------")
print('两个集合的差集是：%s' % z)
#difference_update() 方法用于移除两个集合中都存在的元素,没有返回值。
x.difference_update(y)
print(x)
#set.intersection(set1, set2 ... etc):返回两个或者多个集合的交集
#　返回三个集合的交集
x = {"a", "b", "c"}
y = {"c", "d", "e"}
z = {"f", "g", "c"}

result = x.intersection(y, z)
print('三个集合的差集是：%s' % result)
# intersection() 方法是返回一个新的集合,intersection_update() 方法是在原始的集合上移除不重叠的元素
x.intersection_update(y, z)
print(x)
#set.union(set1, set2...):合并集合，重复元素只会出现一次
result = x.union(y, z)
print(result)
print("-------输出结果--------")
#set.isdisjoint(set):判断两个集合是否包含相同的元素
x = {"apple", "banana", "cherry"}
y = {"google", "runoob", "apple"}
#　判断集合 y 中是否包含集合 x 中的元素，如果没有返回 True, 有则返回 False
z = x.isdisjoint(y)
# 结果返回 False,说明集合 y 中有和 x 中相同的元素
print(z)
#set.issubset(set):判断集合的所有元素是否都包含在指定集合中
# 判断集合 x 的所有元素是否都包含在集合 y 中：
x = {"a", "b", "c"}
y = {"f", "e", "d", "c", "b", "a"}
z = x.issubset(y)  
print(z)
#set.issuperset(set):判断集合 y 的所有元素是否都包含在集合 x 中：
x = {"f", "e", "d", "c", "b", "a"}
y = {"a", "b", "c"} 
z = x.issuperset(y) 
print(z)
#set.symmetric_difference(set):返回两个集合组成的新集合，但会移除两个集合的重复元素：
x = {"apple", "banana", "cherry"}
y = {"google", "runoob", "apple"}
z = x.symmetric_difference(y)
print(z)
#set.symmetric_difference_update(set)：在原始集合 x 中移除与 y 集合中的重复元素，并将不重复的元素插入到集合 x 中
x = {"apple", "banana", "cherry"}
y = {"google", "runoob", "apple"}
x.symmetric_difference_update(y)
print(x)
#可变参数
def variable_fun(kind, *arguments, **keywords):
    print("friend : ", kind, ";")
    print("-" * 40)
    for arg in arguments:
        print(arg)
    print("-" * 40)
    for kw in keywords:
        print(kw, ":", keywords[kw])
print("-------输出结果--------")        
# 函数调用
variable_fun("xiaoming",
             "hello xiaoming", "nice to meet you!",
            mother="xiaoma",
            father="xiaoba",
            son="see you")
#方法2
list01 = ["hello xiaoming", "nice to meet you!"]
dict01 = {'mother': 'xiaoma', 'father': 'xiaoba', 'son': 'see you'}
print("-------输出结果--------")
variable_fun("xiaoming", *list01, **dict01)

#关键字参数
# 借用官网例子
def key_fun(voltage, state='a stiff', action='voom', type='Norwegian Blue'):
    print("-- This key_fun wouldn't", action, end=' ')
    print("if you put", voltage, "volts through it.")
    print("-- Lovely plumage, the", type)
    print("-- It's", state, "!")
print("-------输出结果--------")
# 函数调用，注意不可以重复传值，例如：key_fun(100, voltage=1000)会报错误
key_fun(1000)                                          # 1 positional argument
key_fun(voltage=1000)                                  # 1 keyword argument
key_fun(voltage=1000000, action='VOOOOOM')             # 2 keyword arguments
key_fun(action='VOOOOOM', voltage=1000000)             # 2 keyword arguments
key_fun('a million', 'bereft of life', 'jump')         # 3 positional arguments
key_fun('a thousand', state='pushing up the daisies')  # 1 positional, 1 keyword

#高阶函数
from math import factorial

def high_func(f, arr):
    return [f(x) for x in arr]

def square(n):
    return n ** 2
print("-------输出结果--------")
# 使用python自带数学函数：阶乘
print(high_func(factorial, list(range(10))))

# 使用自定义函数
print(high_func(square, list(range(10))))
print("-" * 40)
#常用高阶函数
#map:根据提供的函数对指定序列做映射, 并返回映射后的序列,定义：map(func, *iterables) --> map object
facMap = map(factorial, list(range(10)))
print(list(facMap))
squareMap = map(square, list(range(10)))
print(list(squareMap))
#reduce:reduce 函数需要传入一个有两个参数的函数，然后用这个函数从左至右顺序遍历序列并生成结果:reduce(function, sequence[, initial]) -> value
# 注意，现在 reduce() 函数已经放入到functools包中。
from functools import reduce
result = reduce(lambda x, y: x + y, [1, 2, 3, 4, 5])
print("-------输出结果--------")
print(result)
# 设定初始参数：
s = reduce(lambda x, y: x + y, ['1', '2', '3', '4', '5'], "数字 = ")
print(s)
#filter() 函数用来过滤序列中不符合条件的值，返回一个迭代器，该迭代器生成那些函数(项)为true的iterable项。如果函数为None，则返回为true的项:filter(function or None, iterable) --> filter object
def boy(n):
    if n % 2 == 0:
        return True
    return False

# 自定义函数
filterList = filter(boy, list(range(20)))
#手动引发一个异常
def diyException(a):
    if a > 10:
        raise Exception("数字大于10", 10)
try:
   diyException(12)  #执行异常方法
except Exception as err: #捕获异常
    print("Exception:",err) #打印异常参数
 
print("-------输出结果--------")
print(list(filterList))
# 自定义函数
filterList2 = filter(lambda n: n % 2 == 0, list(range(20)))
print(list(filterList2))
#format格式化输出
table = {'Sjoerd': 123, 'Jack': 456, 'Dcab': 789}
for name, phone in table.items():
    print('{0:10} ==> {1:10d}'.format(name, phone))

a="hello python"
print("输入的内容:{0}".format(a))

f=open("C://Users//waju1001//Desktop//py//data//EXP_MULTI_641774_2529728261223113644650_20231226113645//download.cmd",'r')
str=f.readlines()
print(str)
f.close()

mystr = ' '.join(str)
print(mystr)

import re
# 使用正则表达式提取AccountName和AccountKey的值
container_name = re.search(r'SET ContainerName="(.*?)"', mystr).group(1)
account_name = re.search(r'SET AccountName="(.*?)"', mystr).group(1)
account_key = re.search(r'SET AccountKey="(.*?)"', mystr).group(1)
# 使用正则表达式提取sig的值
sig = re.search(r'sig=([^&"]+)', mystr).group(1)

# 打印提取出的值
print("ContainerName:", container_name)
print("AccountName:", account_name)
print("AccountKey:", account_key)
print("sig:", sig)

import datetime
t=datetime.datetime.now()
formatted_time = t.strftime("%Y%m%d%H")
print(formatted_time)
print("━━━.◆.━━━\r═▂▄▄▓▄▄▂\r◢◤ █▬████▄▄▄▄◢◤\r█▄▂█ █▄███----╬\r◥█████◤\r══╩══╩═\r╬═╬\r╬═╬\r╬═╬\r╬═╬ ●/\r╬═╬/▌\r╬═╬/")