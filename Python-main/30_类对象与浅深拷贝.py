#!/usr/bin/env python
# coding: utf-8

# # 1. 类的创建

# In[1]:


class Student:  # Student为类名，由一个或者多个单词组成，要求每个单词首字母大写，其余小写
    native_place = '吉林'  # 直接写在类中的变量，称为类属性

    # 初始化方法
    def __init__(self, name, age):
        self.name = name  # self.name为实例属性，进行了赋值操作，将局部变量name的值赋值给实体属性
        self.age = age

    # 实例方法（在类之外定义的是函数，在类之内定义的是方法）
    def eat(self):
        print('学生在吃饭')

    # 静态方法
    @staticmethod
    def method():  # 不写self
        print('我使用了静态方法')

    # 类方法
    @classmethod
    def cm(cls):
        print('我使用了类方法')


# python中一切皆对象，student是对象吗？有开空间吗
print(id(Student))
print(type(Student))
print(Student)


# 函数
def drink():
    print('喝水')


# # 2. 对象的创建

# In[2]:


class Student:  # Student为类名，由一个或者多个单词组成，要求每个单词首字母大写，其余小写
    native_place = '吉林'  # 直接写在类中的变量，称为类属性

    # 初始化方法
    def __init__(self, name, age):
        self.name = name  # self.name为实例属性，进行了赋值操作，将局部变量name的值赋值给实体属性
        self.age = age

    # 实例方法（在类之外定义的是函数，在类之内定义的是方法）
    def eat(self):
        print('学生在吃饭')

    # 静态方法
    @staticmethod
    def method():  # 不写self
        print('我使用了静态方法')

    # 类方法
    @classmethod
    def cm(cls):
        print('我使用了类方法')


stu1 = Student('jack', 20)
print(id(stu1))  # 实例对象
print(type(stu1))
print(stu1)
print('------------')
print(id(Student))  # 类对象
print(type(Student))
print(Student)

# 调用实例对象的方法
stu1.eat()  # 对象名.方法名()
print(stu1.name)
print(stu1.age)

# 类名.方法名(类的对象)-->实际上就是方法定义处的self
Student.eat(stu1)  # 与36行代码功能相同，都是调用Student中的eat方法


# # 3. 类属性、类方法、静态方法

# In[3]:


class Student:  # Student为类名，由一个或者多个单词组成，要求每个单词首字母大写，其余小写
    native_place = '吉林'  # 直接写在类中的变量，称为类属性

    # 初始化方法
    def __init__(self, name, age):
        self.name = name  # self.name为实例属性，进行了赋值操作，将局部变量name的值赋值给实体属性
        self.age = age

    # 实例方法（在类之外定义的是函数，在类之内定义的是方法）
    def eat(self):
        print('学生在吃饭')

    # 静态方法
    @staticmethod
    def method():  # 不写self
        print('我使用了静态方法')

    # 类方法
    @classmethod
    def cm(cls):
        print('我使用了类方法')


# 类属性的使用方式
print(Student.native_place)
stu1 = Student('张三', 20)
stu2 = Student('李四', 30)
print(stu1.native_place)
print(stu2.native_place)

Student.native_place = '天津'
print(stu1.native_place)
print(stu2.native_place)

# 类方法的使用方式
Student.cm()

# 静态方法的使用方式
Student.method()


# # 4. 动态绑定属性和方法

# In[4]:


class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def eat(self):
        print(self.name + '在吃饭')


stu1 = Student('张三', 20)
stu2 = Student('李四', 30)
print(id(stu1))
print(id(stu2))


# 动态绑定性别属性
stu2.gender = '女'
print(stu1.name, stu1.age)  # stu1没有
print(stu2.name, stu2.age, stu2.gender)


# 使用类中的方法
stu1.eat()
stu2.eat()


# 动态绑定方法
def show():
    print('定义在类之外的，称为函数')


stu1.show = show
stu1.show()


# stu2.show()  # TypeError: 'NoneType' object is not callable  未绑定


# # 5. 封装

# In[5]:


class Car:
    def __init__(self, brand):
        self.brand = brand

    def start(self):
        print('汽车已经启动')


car = Car('宝马')
car.start()
print(car.brand)


class Student:
    def __init__(self, name, age):
        self.name = name
        self.__age = age  # age不希望在类的外部使用，所以加了两个__

    def show(self):
        print(self.name, self.__age)


stu = Student('张三', 20)
stu.show()
# 在类的外部使用name与age
print(stu.name)
# print(stu.__age)  # AttributeError
# 怎么在外部使用age
print(dir(stu))  # 打印出来再找
print(stu._Student__age)  # 在类的外部可以通过_Student__age进行访问


# # 6. 继承

# In[6]:


class Person(object):
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def info(self):
        print(self.name, self.age)


class Student(Person):
    def __init__(self, name, age, stu_no):
        super().__init__(name, age)
        self.stu_no = stu_no


class Teacher(Person):
    def __init__(self, name, age, teach_year):
        super().__init__(name, age)
        self.teach_year = teach_year


stu = Student('张三', 20, '1001')
teacher = Teacher('李四', 34, 10)

stu.info()
teacher.info()


# 多继承
class A(object):
    pass


class B(object):
    pass


class C(B, A):  # 两个父类，多继承
    pass


# # 7. 方法重写

# In[7]:


class Person(object):
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def info(self):
        print(self.name, self.age)


class Student(Person):
    def __init__(self, name, age, stu_no):
        super().__init__(name, age)
        self.stu_no = stu_no

    def info(self):
        super().info()
        print(self.stu_no)


class Teacher(Person):
    def __init__(self, name, age, teach_year):
        super().__init__(name, age)
        self.teach_year = teach_year

    def info(self):
        super().info()
        print(self.teach_year)


stu = Student('张三', 20, '1001')
teacher = Teacher('李四', 34, 10)

stu.info()
teacher.info()


# # 8. object类

# In[8]:


class Student:  # 默认继承object类
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return '我的名字是{0}，今年{1}岁'.format(self.name, self.age)


stu = Student('张三', 20)
print(dir(stu))
print(stu)  # 不输出内存地址了，默认调用__str__方法
print(type(stu))


# # 9. 多态

# In[9]:


class Animal(object):
    def eat(self):
        print('动物会吃')


class Dog(Animal):
    def eat(self):
        print('狗吃肉')


class Cat(Animal):
    def eat(self):
        print('猫吃鱼')


class Person(object):
    def eat(self):
        print('人吃五谷杂粮')


def fun(obj):
    obj.eat()


fun(Cat())
fun(Dog())
fun(Animal())
# 不存在继承关系，只关心对象的行为，不关心对象是什么类型
fun(Person())

"""、
静态语言和动态语言关于多态的区别
继承
方法重写
父类引用指向子类对象
"""


# # 10. 特殊属性

# In[10]:


# print(dir(object))
class A:
    pass


class B:
    pass


class C(A, B):
    def __init__(self, name, age):
        self.name = name
        self.age = age


x = C('Jack', 20)  # x是C的实例对象
print(x.__dict__)  # 以字典的形式展示实例对象的属性和值
print(C.__dict__)  # 以字典的形式，展示类对象的属性和方法字典
print(x.__class__)  # 输出实例对象所属的类型  <class '__main__.C'>
print(C.__bases__)  # 输出类对象的父类类型的元组  (<class '__main__.A'>, <class '__main__.B'>)
print(C.__base__)  # 输出最近一个父类（基类）
print(C.__mro__)  # 类的层次结构 (<class '__main__.C'>, <class '__main__.A'>, <class '__main__.B'>, <class 'object'>)
print(A.__subclasses__())  # 子类列表，输出类对象的子类


# # 11. 特殊方法

# In[11]:


a = 20
b = 100
c = a + b  # 两个整数类型的相加操作
d = a.__add__(b)

print(c)
print(d)


class Student:
    def __init__(self, name):
        self.name = name

    def __add__(self, other):
        return self.name + other.name

    def __len__(self):
        return len(self.name)


stu1 = Student('Jack')
stu2 = Student('Mike')

print(stu1 + stu2)  # 实现了两个对象的加法运算，因为在类中编写了__add__()特殊方法

s = stu1.__add__(stu2)
print(s)  # 同上

# __len__()
lst = [11, 22, 33, 44]
print(len(lst))  # len是内置函数len
print(lst.__len__())  # 同上

print(len(stu1))  # __len__()


# # 12. new和init

# In[12]:


class Person:
    def __new__(cls, *args, **kwargs):
        print('__new__被调用执行了，cls的id值为{0}'.format(id(cls)))
        obj = super().__new__(cls)
        print('创建的对象的id为{0}'.format(id(obj)))
        return obj

    def __init__(self, name, age):
        print('__init__被调用执行了，self的id值为{0}'.format(id(self)))
        self.name = name
        self.age = age


print('object这个类对象的id为：{0}'.format(id(object)))
print('Person这个类对象的id为：{0}'.format(id(Person)))

# 创建Person类的实例对象
p1 = Person('张三', 20)
print('p1这个Person类的实例对象的id为：{0}'.format(id(p1)))


# # 13. 类的赋值与浅深拷贝

# In[13]:


class CPU:
    pass


class Disk:
    pass


class Computer:
    def __init__(self, cpu, disk):
        self.cpu = cpu
        self.disk = disk


# 变量的赋值
cpu1 = CPU()
cpu2 = cpu1
print(cpu1, id(cpu1))
print(cpu2, id(cpu2))  # 内存地址相同，同一个对象，放到两个地址中存储，形成两个变量

# 浅拷贝：一般都是浅拷贝，拷贝时，对象包含的子对象内容不拷贝，因此源对象与拷贝对象会引用同一个子对象
disk1 = Disk()
computer = Computer(cpu1, disk1)

import copy
computer2 = copy.copy(computer)
print(computer, computer.cpu, computer.disk)
print(computer2, computer2.cpu, computer2.disk)

# 深拷贝：使用copy模块的deepcopy函数，递归拷贝对象中包含的子对象，源对象和拷贝对象所有的子对象也不相同
computer3 = copy.deepcopy(computer)
print(computer, computer.cpu, computer.disk)
print(computer3, computer3.cpu, computer3.disk)

