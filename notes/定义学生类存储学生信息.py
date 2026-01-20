class Student:
	#初始化对象
	def __init__(self,name,age,gender,score):
		self.name=name #实例属性
		self.age=age
		self.gender=gender
		self.score=score
	#实例方法
	def info(self):
		print(self.name,self.age,self.gender,self.score)

print("请输入5位学生信息：（姓名#年龄#性别#成绩）")
lst=[] #存储学生信息
for i in range(1,6):
	s=input(f"请输入第{i}位学生信息及成绩：")
	s_lst=s.split("#")
	#创建学生对象
	stu=Student(s_lst[0],s_lst[1],s_lst[2],s_lst[3])
	lst.append(stu)

for item in lst:
	item.info()