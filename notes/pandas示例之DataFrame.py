import pandas as pd
import numpy as np

#使用列表创建

data = [['Google', 10], ['Runoob', 12], ['Wiki', 13]]

# 创建DataFrame
df = pd.DataFrame(data, columns=['Site', 'Age'])

# 使用astype方法设置每列的数据类型
df['Site'] = df['Site'].astype(str)
df['Age'] = df['Age'].astype(float)

print(df)
print('-'*50)

#使用字典创建
data = {'Site':['Google', 'Runoob', 'Wiki'], 'Age':[10, 12, 13]}

df = pd.DataFrame(data)

df['Site'] = df['Site'].astype(str)
df['Age'] = df['Age'].astype(float)

print (df)
print('-'*50)
#使用 ndarrays 创建
# 创建一个包含网站和年龄的二维ndarray
ndarray_data = np.array([
    ['Google', 10],
    ['Runoob', 12],
    ['Wiki', 13]
])

# 使用DataFrame构造函数创建数据帧
df = pd.DataFrame(ndarray_data, columns=['Site', 'Age'])

# 打印数据帧
print(df)

#使用字典创建

data = [{'a': 1, 'b': 2},{'a': 5, 'b': 10, 'c': 20}]

df = pd.DataFrame(data)

print (df)
print('-'*50)
#Pandas 可以使用 loc 属性返回指定行的数据，如果没有设置索引，第一行索引为 0，第二行索引为 1，以此类推
data = {
  "calories": [420, 380, 390],
  "duration": [50, 40, 45]
}

# 数据载入到 DataFrame 对象
df = pd.DataFrame(data)

# 返回第一行,返回结果其实就是一个 Pandas Series 数据。
print(df.loc[0])
# 返回第二行
print(df.loc[1])

# 返回第一行和第二行，返回结果其实就是一个 Pandas DataFrame 数据。
print(df.loc[[0, 1]])

# 指定索引值
df = pd.DataFrame(data, index = ["day1", "day2", "day3"])

print(df)
# 返回指定索引对应到某一行：
print(df.loc["day2"])
print('-'*50)
# 通过字典创建 DataFrame：字典的键成为列名，值成为列数据。
df = pd.DataFrame({'Column1': [1, 2, 3], 'Column2': [4, 5, 6]})
#从列表的列表创建：外层列表代表行，内层列表代表列。
df = pd.DataFrame([[1, 2, 3], [4, 5, 6], [7, 8, 9]],columns=['Column1', 'Column2', 'Column3'])
#从 NumPy 数组创建：提供一个二维 NumPy 数组。
df = pd.DataFrame(np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]]))
# 从 Series 创建 DataFrame
s1 = pd.Series(['Alice', 'Bob', 'Charlie','Mary','Jack','JohnHan'])
print(s1)
s2 = pd.Series([25, 30, 35, 22, 27, 29])
s3 = pd.Series(['New York', 'Los Angeles', 'Chicago','Paris','London','Moscow'])
df = pd.DataFrame({'Name': s1, 'Age': s2, 'City': s3})
print(df)
# DataFrame 的属性和方法
print('形状',df.shape)     # 形状
print('列名',df.columns)   # 列名
print('索引',df.index)     # 索引
print('前几行数据，默认是前 5 行\n',df.head())    # 前几行数据，默认是前 5 行
print('后几行数据，默认是后 5 行\n',df.tail())    # 后几行数据，默认是后 5 行
print('数据信息',df.info())    # 数据信息
print('描述统计信息',df.describe())# 描述统计信息
print('求平均值',df['Age'].mean())    # 求平均值
print('求和',df['Age'].sum())     # 求和
print('-'*50)
# 访问列 : 使用列名作为属性或通过 .loc[]、.iloc[] 访问，也可以使用标签或位置索引
# 通过列名访问
print(df['Name'])

# 通过属性访问
print(df.Name)     
   
# 通过 .loc[] 访问
print(df.loc[:, 'Name'])

# 通过 .iloc[] 访问
print(df.iloc[:, 0])  # 假设 'Name' 是第一列

# 访问单个元素
print(df['Name'][0])

# 访问行：使用行的标签和 .loc[] 访问。
# 通过行标签访问
print(df.loc[0, 'Name'])
print('-'*50)
#修改 DataFrame
#修改列数据：直接对列进行赋值。
# df['Column1'] = [10, 11, 12]
#添加新列：给新列赋值。
# df['NewColumn'] = [100, 200, 300]

#添加新行：使用 loc、append 或 concat 方法。
# 使用 loc 为特定索引添加新行
# df.loc[3] = [13, 14, 15, 16]
# 使用 append 添加新行到末尾，已弃用
# new_row = {'Column1': 13, 'Column2': 14, 'NewColumn': 16}
# df = df.append(new_row, ignore_index=True)
# concat() 方法用于合并两个或多个 DataFrame，当你想要添加一行到另一个 DataFrame 时，可以将新行作为一个新的 DataFrame，然后使用 concat()：
# 使用concat添加新行

new_row = pd.DataFrame([[4, 7]], columns=['A', 'B'])  # 创建一个只包含新行的DataFrame
df = pd.concat([df, new_row], ignore_index=True)  # 将新行添加到原始DataFrame

print(df)
print('-'*50)
# 删除 DataFrame 元素
# 删除列：使用 drop 方法。

# df_dropped = df.drop('Column1', axis=1)
# 删除行：同样使用 drop 方法。

# df_dropped = df.drop(0)  # 删除索引为 0 的行

# DataFrame 的索引操作
# 重置索引：使用 .reset_index()。

# df_reset = df.reset_index(drop=True)
# 设置索引：使用 .set_index()。

# df_set = df.set_index('Column1')

# DataFrame 的布尔索引
# 使用布尔表达式：根据条件过滤 DataFrame。

# df[df['Column1'] > 2]

# DataFrame 的数据类型
# 查看数据类型：使用 dtypes 属性。
# df.dtypes
# 转换数据类型：使用 astype 方法。
# df['Column1'] = df['Column1'].astype('float64')

# DataFrame 的合并与分割
# 合并：使用 concat 或 merge 方法。
# 纵向合并
# pd.concat([df1, df2], ignore_index=True)

# 横向合并
# pd.merge(df1, df2, on='Column1')

#分割：使用 pivot、melt 或自定义函数。

# 长格式转宽格式
# df_pivot = df.pivot(index='Column1', columns='Column2', values='Column3')

# 宽格式转长格式
# df_melt = df.melt(id_vars='Column1', value_vars=['Column2', 'Column3'])

## 索引和切片
print(df[['Name', 'Age']])  # 提取多列
print('*'*30)
print(df[1:3])               # 切片行
print('*'*30)
print(df.loc[:, 'Name'])     # 提取单列
print('*'*30)
print(df.loc[1:2, ['Name', 'Age']])  # 标签索引提取指定行列
print('*'*30)
print(df.iloc[:, 1:])        # 位置索引提取指定列

print('-'*50)

# 使用key连接
left = pd.DataFrame({'key': ['K0', 'K1', 'K2', 'K3'],'A': ['A0', 'A1', 'A2', 'A3'],'B': ['B0', 'B1', 'B2', 'B3']})
right = pd.DataFrame({'key': ['K0', 'K1', 'K2', 'K3'],'C': ['C0', 'C1', 'C2', 'C3'],'D': ['D0', 'D1', 'D2', 'D3']})
result = pd.merge(left, right, on='key')
print(left)
print(right)
print(result)
print('*'*30)
#使用多个Key 连接
left = pd.DataFrame({'key1': ['K0', 'K0', 'K1', 'K2'],'key2': ['K0', 'K1', 'K0', 'K1'],'A': ['A0', 'A1', 'A2', 'A3'],'B': ['B0', 'B1', 'B2', 'B3']})
right = pd.DataFrame({'key1': ['K0', 'K1', 'K1', 'K2'],'key2': ['K0', 'K0', 'K0', 'K0'],'C': ['C0', 'C1', 'C2', 'C3'],'D': ['D0', 'D1', 'D2', 'D3']})
result = pd.merge(left, right, on=['key1','key2'])
print(left)
print(right)
print(result)
print('*'*30)
# left  LEFT OUTER JOIN
# right RIGHT OUTER JOIN
# outer FULL OUTER JOIN
# inner INNER JOIN
result = pd.merge(left, right, how='left', on=['key1', 'key2'], indicator=True) #指定indicator=True ，可以表示具体行的连接方式：
print(result)

