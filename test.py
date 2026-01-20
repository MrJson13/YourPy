#!/usr/bin/env python3
import os
import sys

print(sys.version_info)
print(os.path.dirname(sys.executable)) 

n = 100
 
sum = 0
counter = 1
while counter <= n:
    sum = sum + counter
    counter += 1
 
print("1 到 %d 之和为: %d" % (n,sum))
print('-'*50)

sites = ["Baidu", "Wiki", "Google","Runoob","Taobao"]
for index,site in enumerate(sites,1):
    #print(index,site)
    # if len(site)!=4:
    #     continue
    # print(f"hello,{site}")
    if site=='Runoob':
        break
    print(f"hello,{site}")    
print('Done!') 
print('-'*50)

# Fibonacci series: 斐波纳契数列
# 两个元素的总和确定了下一个数
a, b = 0, 1
while b < 1000:
    print(b, end=',')
    a, b = b, a+b
print('\n'+'-'*50)
#列表推导式
names = ['Bob','Tom','alice','Jerry','Wendy','Smith']
new_names = [name.upper()for name in names if len(name)>3]
print(new_names)
#['ALICE', 'JERRY', 'WENDY', 'SMITH']
multiples = [i for i in range(30) if i % 3 == 0]
print(multiples)
#[0, 3, 6, 9, 12, 15, 18, 21, 24, 27]
#字典推导式
listdemo = ['Google','Runoob', 'Taobao']
# 将列表中各字符串值为键，各字符串的长度为值，组成键值对
newdict = {key:len(key) for key in listdemo}
print(newdict)
#{'Google': 6, 'Runoob': 6, 'Taobao': 6}
dic = {x: x**2 for x in (2, 4, 6)}
print(dic)
#{2: 4, 4: 16, 6: 36}
#集合推导式
setnew = {i**2 for i in (1,2,3)}
print(setnew)
#{1, 4, 9}
a = {x for x in 'zabracadabra' if x not in 'abc'}
print(a)
#{'d', 'r', 'z'}

#空集合：emptySet=set() , a={}代表一个空字典，b=(1,)表示一个元组 b=(1)表示一个整数int 同理 b=('hello')表示一个字符串str
a={}
print(type(a))
#元组推导式
a = (x for x in range(1,10))
print(type(a))  # 返回的是生成器对象
print(tuple(a)) # 使用 tuple() 函数，可以直接将生成器对象转换成元组
print('-'*50)
def fn(a):
    if a==1:
        return 1
    else:
        return a+fn(a-1)

if __name__=="__main__":
    print(fn(10))