#!/usr/bin/env python
# coding: utf-8

# # 1. 函数的创建和调用及参数传递

# In[1]:


def calc(a, b):  # a,b为形式参数，形参，形参的位置是在函数的定义处
    c = a + b
    return c

result = calc(10, 20)  # 10,20是实际参数，实参，位置是在函数调用处
print(result)

res = calc(b=10, a=20)  # 标记了的参数，有变量名，等号左侧变量的名称称为关键字参数
print(res)


# # 2. 函数参数传递的内存分析

# In[2]:


# 形参和实参名字可以不痛
def fun(arg1, arg2):
    print('arg1=', arg1)
    print('arg2=', arg2)
    arg1 = 100
    arg2.append(10)
    print('arg1=', arg1)
    print('arg2=', arg2)
    # return


n1 = 11
n2 = [22, 33, 44]
print('n1=', n1)
print('n2=', n2)
fun(n1, n2)  # 位置传参，arg为形参，n为实参，实参形参可以不同
print('n1=', n1)
print('n2=', n2)

"""
在函数调用过程中，进行参数的传递
如果是不可变对象，在函数体的修改不会影响实参的值   arg1修改为100，不会影响n1的值
如果是可变对象，在函数体内的修改会影响实参的值   arg2的修改，增加10，会影响n2的值，列表是可变对象
"""


# # 3. 函数返回值

# In[3]:


# 函数返回多个值时，结果是元组
def fun(num):
    odd = []  # 存奇数
    even = []  # 存偶数
    for i in num:
        if i % 2:
            odd.append(i)
        else:
            even.append(i)
    return odd, even


# 函数的调用
print(fun([10, 29, 34, 23, 44, 53, 55]))

"""
函数的返回值：
1.如果函数没有返回值（函数执行完毕之后，不需要给调用处提供数据），return可以不写
2.函数的返回值，如果是1个，直接返回原类型
3.函数的返回值，如果是多个，返回结果是元组
"""


def fun1():
    print('hello')


fun1()


def fun2():
    return 'hello'


res = fun2()
print(res)


def fun3():
    return 'hello', 'world'


print(fun3())

"""
函数在定义时是否需要返回值，视情况而定
"""


# # 4. 函数的参数定义

# In[4]:


# 默认值参数
def fun1(a, b=10):  # b为默认值参数
    print(a, b)


fun1(100)  # 100给a，b用默认值
fun1(20, 30)  # 30将替换默认值10

print('hello', end='\t')  # 默认end是换行
print('hello')


# 个数可变的位置参数，只能定义一个*
def fun2(*args):  # *表示参数个数可变
    print(args)


fun2(10)
fun2(10, 20, 30)


# 个数可变的关键字形参，只能定义一个**
def fun3(**args):  # **表示关键字形参，不知道个数多少
    print(args)


fun3(a=10)
fun3(a=10, b=20, c=30)  # 结果为字典


print('hello', 'world', 'java')  # eg


# *和**可以各有一个，*必须在**之前


# # 5. 函数的参数总结

# In[5]:


def fun(a, b, c):  # abc在函数定义处，是形式参数
    print('a=', a)
    print('b=', b)
    print('c=', c)


# 函数的调用
fun(10, 20, 30)  # 函数调用时的参数传递，称为位置传参
lst = [11, 22, 33]
fun(*lst)  # 在函数调用时，将列表中的每个元素都转换为位置实参传入

fun(a=100, c=300, b=200)  # 函数的调用，关键字实参
dic = {'a': 111, 'b': 222, 'c': 333}
fun(**dic)  # 在函数调用时，将字典中的键值对都转换为关键字实参传入


def fun1(a, b=10):  # b是在函数的定义处，所以b是形参，而且进行了赋值，所以b称为默认值形参
    print('a=', a)
    print('b=', b)


def fun2(*args):  # 个数可变的位置形参
    print(args)


def fun3(**args):  # 个数可变的关键字形参
    print(args)


fun2(10, 20, 30)
fun3(a=11, b=22, c=33, d=44)


def fun4(a, b, c, d):
    print('a=', a)
    print('b=', b)
    print('c=', c)
    print('d=', d)


fun4(10, 20, 30, 40)  # 位置实参传递
fun4(a=10, b=20, c=30, d=40)  # 关键字实参传递
fun4(10, 20, c=30, d=40)  # 前两个参数使用位置实参传递，后两个参数使用关键字实参传递


# 需求，cd只能用关键字实参传递
# 从*之后的参数，在函数调用时，只能采用关键字参数传递
def fun5(a, b, *, c, d):
    print('a=', a)
    print('b=', b)
    print('c=', c)
    print('d=', d)


fun5(a=10, b=20, c=30, d=40)
fun5(10, 20, c=30, d=40)

"""
函数定义时的形参的顺序问题
"""


def fun6(a, b, *, c, d, **args):
    pass


def fun7(*args, **kwargs):
    pass


def fun8(a, b=10, *args, **kwargs):
    pass


# # 6. 变量的作用域

# In[6]:


def fun(a, b):
    c = a * b  # c为局部变量，因为c在函数体内进行定义的变量，ab为函数的形参，作用范围也是函数内部，相当于局部变量
    print(c)


# print(a, c)  # 因为a和c超出了起作用的范围（超出了作用域）


name = '杨老师'
print(name)


def fun2():
    print(name)


fun2()  # name的作用范围为函数的内部和外部都可以使用，称为全局变量


def fun3():
    global age  # 函数内部定义的变量，局部变量，局部变量可以使用global进行生命，这个变量实际上就变成了全局变量
    age = 20
    print(age)


fun3()
print(age)


# # 7. 递归函数

# In[7]:


def fac(n):
    if n == 1:
        return 1
    else:
        res = n * fac(n-1)
        return res


print(fac(6))


# # 8. 斐波那契数列

# In[8]:


def fib(n):
    if n == 1:
        return 1
    elif n == 2:
        return 1
    else:
        res = fib(n-1) + fib(n-2)
        return res


# 斐波那契数列第6位上的数字
print(fib(6))


# 输出这个数列前6位上的数字
for i in range(1, 7):
    print(fib(i))

