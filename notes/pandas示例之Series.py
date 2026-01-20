import pandas as pd
import numpy as np

# mydataset = {
#   'sites': ["Google", "Runoob", "Wiki"],
#   'number': [1, 2, 3]
# }

# myvar = pd.DataFrame(mydataset)

#print(myvar)

print("*"*50)

a = ["Google", "Runoob", "Wiki"]
b = [1,2,3]

#默认索引为0开始的整数
myvar =pd.Series(b)

print(myvar)
print("索引取值：",myvar[2])

myvar = pd.Series(a, index = ["x", "y", "z"])

print(myvar)
print("索引取值：",myvar["x"])

print("*"*50)
#key/value创建Series key变为索引
sites = {1: "Google", 2: "Runoob", 3: "Wiki"}

myvar = pd.Series(sites)

print(myvar)
print("索引取值：",myvar[1])
#如果我们只需要字典中的一部分数据，只需要指定需要数据的索引即可
myvar = pd.Series(sites,index = [1,2])
print(myvar)
#设置 Series 名称参数
myvar = pd.Series(sites,index = [1,2],name='Jason-Series-TEST')
print(myvar)

#使用列表创建Series
s=pd.Series([1,2,3,4])
#使用numpy数组创建Series
#s=pd.Series(np.array[1,2,3,4])
#使用字典创建Series
s=pd.Series({'a':1,'b':2,'c':3})

#基本操作
#指定索引创建Series
s=pd.Series([1,2,3,4],index=['a','b','c','d'])

#获取值
print(s[2])
print(s['a'])
#获取多个值
print(s[1:3])
#索引和值的对应关系
for index,value in s.items():
  print(f"index:{index},value:{value}")

# 使用切片语法来访问 Series 的一部分
print(s['a':'c'])  # 返回索引标签 'a' 到 'c' 之间的元素
print(s[:3])  # 返回前三个元素

# 为特定的索引标签赋值
s['a'] = 10  # 将索引标签 'a' 对应的元素修改为 10

# 通过赋值给新的索引标签来添加元素
s['e'] = 5  # 在 Series 中添加一个新的元素，索引标签为 'e'

# 使用 del 删除指定索引标签的元素。
del s['a']  # 删除索引标签 'a' 对应的元素

# 使用 drop 方法删除一个或多个索引标签，并返回一个新的 Series。
s_dropped = s.drop(['b'])  # 返回一个删除了索引标签 'b' 的新 Series

print("*"*50)
series=pd.Series([1,2,3,4])
# 算术运算
result = series * 2  # 所有元素乘以2
print(result)
# 过滤
filtered_series = series[series > 2]  # 选择大于2的元素
print(filtered_series)
# 数学函数
result = np.sqrt(series)  # 对每个元素取平方根
print(result)

print("*"*50)
print(s)
print(s.sum())  # 输出 Series 的总和
print(s.mean())  # 输出 Series 的平均值
print(s.max())  # 输出 Series 的最大值
print(s.min())  # 输出 Series 的最小值
print(s.std())  # 输出 Series 的标准差

print("*"*50)
# 获取索引
index = s.index

# 获取值数组
values = s.values

# 获取描述统计信息
stats = s.describe()

# 获取最大值和最小值的索引
max_index = s.idxmax()
min_index = s.idxmin()

# 其他属性和方法
print(index)
print(values)
print(stats)
print(s.dtype)   # 数据类型, 输出 Series 的数据类型
print(s.shape)   # 形状
print(s.size)    # 元素个数
print(s.head())  # 前几个元素，默认是前 5 个
print(s.tail())  # 后几个元素，默认是后 5 个
print(s.sum())   # 求和
print(s.mean())  # 平均值
print(s.std())   # 标准差
print(s.min())   # 最小值
print(s.max())   # 最大值

#使用布尔表达式：根据条件过滤 Series。
print(s > 2)  # 返回一个布尔 Series，其中的元素值大于 2
filtered_series = s[s > 2]  # 选择大于2的元素
print(filtered_series)

#使用 astype 方法将 Series 转换为另一种数据类型
s = s.astype('float64')  # 将 Series 中的所有元素转换为 float64 类型
print(s)

# Series 中的数据是有序的。
# 可以将 Series 视为带有索引的一维数组。
# 索引可以是唯一的，但不是必须的。
# 数据可以是标量、列表、NumPy 数组等。