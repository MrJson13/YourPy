#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import importlib
# 导入包
from cal import calculator
# 使用包的模块的方法
#print("3 * 6 = {}".format(calculator.multiply(3,6)))
#print("99 + 33 = {}".format(calculator.add(99,33)))
#计算BMI
#calculator.calBMI()
#计算圆的半径
#calculator.area_of_circle()
def sum():
	sum = 0
	a = " "
	list1 = list(range(101))
	list1=list1[1:]
	print(list1)

	for x in list1:
	    sum = sum + x
	    if int(x) < 100 :
	      a+="{} + ".format(x)
	    else:
	      a+= "{} =".format(x)
	print(a , sum)
def sum2():
	sum = 0
	a = " "
	r = range(1,101)
	print(r)

	for x in r:
	    sum = sum + x
	    if int(x) < 100 :
	      a+="{} + ".format(x)
	    else:
	      a+= "{} =".format(x)
	print(a , sum)	
def fib(n):
	a,b=0,1
	while a<n:
		print(a,end=" ")
		a,b=b,a+b
	print("\nEnd...")
def study_expression_deduction():
	list1 = [i for i in range(10)]   #115、利用该语句推导出列表
	list2 = [x for x in range(20) if x%2==0]  #116、语句中增加if，满足if后表达式的才会是列表
	print(list1,'<list1--------------list2>',list2)

	list3 = [['_'] * 3 for i in range(3)]
	print(list3)

	fruits = ['Apple','Banana','Pear','Orange','Peach']
	colors = ['Red','Yellow','Green']
	suitcolor = [(color,fruit) for color,fruit in zip(colors,fruits)] #118、两个列表合并
	print(suitcolor)

	cartesian = [(color,fruit) for color in colors for fruit in fruits] #119、两个列表的笛卡尔积
	print(cartesian)

def check_and_install_dependency(package_name):
  try:
      importlib.import_module(package_name)
      print(f"{package_name} 已安装，跳过安装步骤")
  except ImportError:
      print(f"{package_name} 未安装，开始安装...")
      try:
          import subprocess
          subprocess.check_call(["pip", "install", package_name])
          print(f"{package_name} 安装成功")
      except Exception as e:
          print(f"安装 {package_name} 出现错误：{e}")

def study_files():
  print("C:/Users/waju1001/Desktop/test.txt")
  filepath = input('请输入你的文件路径（输入quit退出）:')
  if filepath=='quit':
    return True
  try:
    file = open(filepath,'w') #121、打开文件，'w'为写格式打开
    words = input('键入你想写入的内容:')
    file.write(words)  #122、向文件写入字符串
    file.close()  #123、关闭文件
    file = open(filepath,'r')  #122、以'r'读格式打开
    print('从文件中读出的内容：\n',file.read())  #123、read()函数可以得到文件内容
  except FileNotFoundError:
    print('文件未找见请重新输入')
    study_files()  #124、这就是上面所说的递归调用
  except:
    print('出现错误,请重新输入路径')
    study_files()
class Users():  #125、面向对象编程，python中创建类class，类包含有属性与方法，包括有私有变量，共有变量等等
  def __init__(self,name,height,weight):  #126、类的构造方法，创建实例时自动调用
    self.name = name
    self.height = height
    self.weight = weight
    self.yanzhi = 100

  def display(self): #127、类方法
    print('大家好，我是{},身高{},体重{},颜值超高{}'.format(self.name,self.height,self.weight,self.yanzhi))
    file=open("test.txt",'w',encoding='utf-8')
    print("大家好，我是张三,身高179cm,体重60kg,颜值超高100",file=file)
    file.close()
    file = open("test.txt",'r',encoding='utf-8')  #122、以'r'读格式打开
    print('从文件中读出的内容：\n',file.read())  #123、read()函数可以得到文件内容

if __name__=="__main__":  #128、无论之前有什么，程序都会从这里开始运行

	study_expression_deduction()
	print("hello world")
	# name = input("请输入你的姓名：")
	# height = eval(input("请输入你的身高："))
	# weight = eval(input("请输入你的体重："))
	# user = Users(name,height,weight)
	# user.display()
	# 在这里列出你需要检测的依赖
	dependencies = ['requests', 'numpy', 'pandas', 'lxml', 'zhdate']
	for dependency in dependencies:
  		check_and_install_dependency(dependency)
