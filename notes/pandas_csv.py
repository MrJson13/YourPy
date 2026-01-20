import pandas as pd
import numpy as np

print('*'*30)
# 读取这份文件
# (1)从csv文件中读取数据生成DataFrame对象.按','分割,编码为utf-8,0号行作为列名
df = pd.read_csv("TaoBaoInfo.csv", delimiter=',', encoding='utf-8', header=0)
# print(type(df))  # <class 'pandas.core.frame.DataFrame'>
#将(刚刚读出的)df对象中的数据写到另一个csv文件中.columns指定要写的是哪些列,禁止写入索引,保存表头信息
df.to_csv("TaoBaoInfo_in.csv", columns=['宝贝', '价格'], index=False, header=True)
#取前3行(得到的还是DataFrame对象)
rows = df[0:3]
print(rows)
print('*'*30)
# 取指定的某些列
cols = df[['宝贝', '成交量', '位置']]
print(cols.head())  # 至多前5行
print('*'*30)
print(cols.tail())  # 至多后5行
print('*'*30)
# 取前4行中的某些列.第一个维度指定行,在第二个维度上选取指定的列
#print(df.ix[0:3, ['成交量', '价格']])  # 注意这里是0:3,另外ix方法已经被弃用
# 或(使用loc按label索引)
print(df.loc[0:3, ['成交量', '价格']])  # 这里0:3可以替换成df.index[0:4]
# 或(使用iloc按index索引)
print(df.iloc[0:4, df.columns.get_indexer(['成交量', '价格'])])  # 这里是0:4
print('*'*30)
# 计算销售额
df['销售额'] = df['价格'] * df['成交量']
print(df.head())  # 至多前5行
print('*'*30)
# 数据透视表:以[宝贝]为索引,查看不同[位置]下的[价格]的[平均值]
# df_ts = pd.pivot_table(df, index=['宝贝'], columns=['位置'], values=['价格'], aggfunc=np.average)
# print(df_ts)
# 根据条件过滤行
result = df[(df['价格'] < 100) & (df['成交量'] > 1000)]
print(result)
print('*'*30)
# 按照某个字段排序
df1 = df.set_index("价格").sort_index()
# 按照多个字段排序
# 默认level是0,这里即先"位置"再"价格"
df2 = df.set_index(['位置', '价格']).sort_index()
# level设置为1时,这里即先"价格"再"位置"
df2 = df2.sort_index(level=1)
# print(df2)
# 数据整理操作
# 先删除label为'宝贝'和'卖家'的列,然后按位置分组,计算组内的均值,再按成交量进行排序(降序)
df_mean = df.drop(['宝贝', '卖家'], axis=1).groupby("位置").mean().sort_values("成交量", ascending=False)
print(df_mean)
# 先删除label为'宝贝'和'卖家'的列,然后按位置分组,计算组内的加和,再按成交量进行排序(降序)
df_sum = df.drop(['宝贝', '卖家'], axis=1).groupby("位置").sum().sort_values("成交量", ascending=False)
print(df_sum)
#查看表的数据信息和描述性统计信息
print(df.info())
print(df.describe())
print('*'*30)
# (1)前面学了ix,loc,iloc,这里是直接用[]运算做分割
df1 = df[30:40][['位置', '卖家']]
print(df1)  # 从30号行到39号行
print('*'*30)
df2 = df[35:45][['卖家', '销售额']]
# (2)内联接操作(相当于JOIN,INNER JOIN)
df3 = pd.merge(df1, df2)  # 不指定列名,默认选择列名相同的'卖家'列
print(df3)
print('*'*30)
df4 = pd.merge(df1, df2, on='卖家')  # 指定按照'卖家'相同做联接
print(df4)
print('*'*30)
# (3)全外联接操作(相当于FULL JOIN),没有值的补NaN
df5 = pd.merge(df1, df2, how='outer')
print(df5)
print('*'*30)
# (4)左外联接操作(相当于LEFT JOIN),即左边的都要,'销售额'没有就NaN
df6 = pd.merge(df1, df2, how='left')
print(df6)
print('*'*30)
# (5)右外联接操作(相当于RIGHT JOIN),即右边的都要,'位置'没有就NaN
df7 = pd.merge(df1, df2, how='right')
print(df7)
print('*'*30)
# (6)按索引相同做联接
df_a = df[:10][['位置', '卖家']]
df_b = df[3:13][['价格', '成交量']]
df_c_1 = pd.merge(df_a, df_b, left_index=True, right_index=True)  # 内联接
print(df_c_1)  # 只有从3到9的
print('*'*30)
df_c_2 = df_a.join(df_b)  # 左外联接
print(df_c_2)  # 从0到10
print('*'*30)
df_c_3 = df_b.join(df_a)  # "右"外联接(其实还是左外联接,就是b在左边a在右边)
print(df_c_3)  # 从3到12
print('*'*30)
# (7)轴向堆叠操作(上下堆叠时就相当于UNION ALL,默认不去重)
df8 = df[2:5][['价格']]  # 注意这里只取一个列也要用[[]]
df9 = df[3:8][['销售额', '宝贝']]
df10 = df[6:11][['卖家', '位置']]
# (7.1)默认axis=0即上下堆叠,上下堆叠时,堆叠顺序和传进concat的顺序一致,最终列=所有列数去重,缺失的补NaN
# 关于axis=0需要设置sort属性的问题,还没查到有讲这个的,这个问题先留着...
df11 = pd.concat([df10, df9, df8], sort=False)
print(df11)
print('-'*50)
# (7.2)设置axis=1即左右堆叠,左右堆叠不允许索引重复,相同索引的将被合并到一行
# 左右堆叠中,堆叠顺序仅仅影响列的出现顺序
# 这很好理解,毕竟不是从上到下"摞"在一起的,而是从左到右"卡"在一起的
df12 = pd.concat([df10, df9, df8], axis=1)
df13 = pd.concat([df8, df9, df10], axis=1)
print(df12)
print(df13)
