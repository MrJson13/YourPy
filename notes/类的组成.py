class Student:
	#类属性，定义在类中，方法外的变量
	School="XXX小学"

	#初始化方法
	def __init__(self,name,age):#name age是方法的参数，是局部变量 作用域是整个init方法
		self._name=name
		self._age=age

	#定义在类中的函数称为方法，自带一个参数self
	def show(self):
		print(f"我叫{self._name},今年{self._age}岁了")

	#静态方法
	@staticmethod
	def run():
		print("静态方法run(),这是一个静态方法，不能调用实例属性和实例方法")

	@classmethod
	def eat(cls): #cls  class的简写
		print("类方法eat(),这是一个类方法，也不能调用实例属性和实例方法")

#创建类的对象
stu=Student("zhangsan",18)
#实例属性 使用对象名进行打点调用
print(stu._name,stu._age)
#类属性 使用类名进行打点调用
print(Student.School)

#实例方法 使用对象名进行打点调用
stu.show()

#类方法  使用类名打点调用
Student.eat()
#静态方法  使用类名打点调用
Student.run()

d = [1,2,3,4,5]
print(d)
for i,v in enumerate(d):
    print("打印d里面的第"+str(i)+"位元素")
    print(v)
    print("删除第"+str(i)+"位元素")
    d.remove(v)
    print("数组d变成了"+str(d))
 
print(d)


for i in range(1,5):
	print(i)

# 分片赋值
name = list('python')
name[2:] = 'wr'
print(name)