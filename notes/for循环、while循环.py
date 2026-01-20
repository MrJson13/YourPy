#-----------------------for 循环
#便利列表
numbers = [1, 2, 3, 4, 5]
for num in numbers:
    print(num)
for index,value in enumerate(numbers,1):#index:序号，可以自定义开始序号
	print(index,value)
#便利字典
student_scores = {'John': 90, 'Alice': 85, 'Bob': 95}
for name, score in student_scores.items():
    print(name, score)
#便利字符串
message = "Hello"
for char in message:
    print(char)
#便利范围
s=0
for num in range(1, 6):
    print(num)
    s+=num
print(s)
#嵌套循环
for i in range(1, 10):
    for j in range(1, i+1):
        print(str(j)+"*"+str(i)+"="+str(i*j),end="\t")
        #print("*",end="")
    print()    
#-----------------------while 循环
#条件循环
count = 0 				#初始化变量
while count < 5: 		#条件判断
    print(count)		#代码块
    count += 1			#改变变量
#无限循环
# while True:
#     answer = input("Do you want to continue? (yes/no): ")
#     if answer.lower() == 'no':
#         break
#     else:
#     	print("hello world")
#使用条件
num = 10
while num > 0:
    print(num)
    num -= 2
#结合条件语句
count = 0
while count < 5:
    if count == 3:
        break
    print(count)
    count += 1


