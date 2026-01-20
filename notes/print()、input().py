#------------------------print() 输出函数
#输出字符串
print("Hello, World!")
#输出变量值
name = "Alice"
print("Hello, " + name)
#格式化输出
age = 30
print(f"I am {name}")
print("I am %s" % name)
print("I am {} years old.".format(age))
#多个参数输出
a = 10
b = 20
print("The values are:", a, b)
print(f"The values are: {a}, {b}")
#设置分隔符和结束符
print("a", "b", "c", sep=", ", end=" ！ ")
print("d", "e")
#-----------------------input() 输入函数
#接收用户输入
name = input("Enter your name: ")
#将输入转为整数
age = int(input("Enter your age: "))
age = eval(input("Enter your age: "))
#处理用户输入
num = float(input("Enter a number: "))
result = num * 2
print("Twice the number is:", result)
#结合条件语句
answer = input("Do you want to continue? (yes/no): ")
if answer.lower() == 'yes':
    print("Continuing...")
else:
    print("Exiting...")
#使用输入函数构建交互式程序
name = input("Enter your name: ")
age = input("Enter your age: ")
print("Hello, {}! You are {} years old.".format(name, age))



