#------------列表（List）---------------------------
#创建列表
my_list = [1, 2, 3, 4, 5]
lst=list(range(5))
#访问列表
print(my_list[0])  # 输出：1
#列表切片
print(my_list[1:3])  # 输出：[2, 3]
#修改列表
my_list.append(6)     # 添加元素
my_list[2] = 'three'  # 替换元素
del my_list[0]        # 删除元素
#列表的方法
my_list.append(6)     # 添加元素
my_list.extend([7, 8])  # 扩展列表
my_list.insert(2, 'new')  # 在指定位置插入元素
print(my_list)
#my_list.remove(3)     # 删除指定元素
popped_element = my_list.pop()  # 删除并返回末尾元素
#列表的嵌套
nested_list = [[1, 2, 3], ['a', 'b', 'c']]
#列表推导式
squared_numbers = [x**2 for x in range(1, 6)]

#------------字典（Dictionary）---------------------------
#创建字典
my_dict = {'name': 'John', 'age': 30, 'city': 'New York'}
#访问字典
print(my_dict['name'])  # 输出：'John'
#字典方法
keys = my_dict.keys()            # 获取所有键
values = my_dict.values()        # 获取所有值
items = my_dict.items()          # 获取所有键值对
my_dict.update({'age': 31})      # 更新字典
my_dict.pop('city')              # 删除指定键值对
#字典嵌套
nested_dict = {'info': {'name': 'John', 'age': 30}, 'scores': {'math': 90, 'english': 85}}
#字典推导式
square_dict = {x: x**2 for x in range(1, 6)}
print(square_dict)
#------------元组（Tuple）---------------------------
#创建元组
my_tuple = (1, 2, 3, 4, 5)
#空集合
s=set()
#一个元素的集合
s=(10,)
#访问集合
print(my_tuple[0])  # 输出：1
#元组解包
my_tuple2 = (3, 4, 5)
a, b, c = my_tuple2  # a=3, b=4, c=5
#元组的不可变性：元组一旦创建，就不能修改。
#元组方法
count = my_tuple.count(2)  # 统计元素出现次数
index = my_tuple.index(3)  # 查找元素的索引
#------------集合（Set）---------------------------
#创建集合
my_set = {1, 2, 3, 4, 5}
#集合操作
set1 = {1, 2, 3}
set2 = {3, 4, 5}
union_set = set1.union(set2)           # 并集
intersection_set = set1.intersection(set2)  # 交集
difference_set = set1.difference(set2)  # 差集
symmetric_difference_set = set1.symmetric_difference(set2)  # 对称差集
#集合方法
my_set.add(6)         # 添加元素
my_set.remove(3)      # 删除指定元素
my_set.discard(4)     # 删除指定元素（如果存在）
popped_element = my_set.pop()  # 删除并返回任意元素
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
squared_set = {x**2 for x in range(1, 6)}
print(squared_set)






