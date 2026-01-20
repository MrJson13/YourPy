# -*- coding: UTF-8 -*-

# Filename : 判断奇数偶数.py
# author by : Jasonwang


def judge_number(s):
	if s%2==0:
		print(f'{s}是偶数')
	else:
		print(f'{s}是奇数')
def salary(s):
	if s<=5000:
		print('工资不交税😂')
	elif 5000<s<=10000:
		print('工资交税10%😅')
	elif 10000<s<=20000:
		print('工资交税20%😋')
	else:
		print('工资交税30%😎')
def judge_Num(s):
	if s>0:
		print(f'{s}是正数')
	elif s<0:
		print(f'{s}是负数')
	else:
		print(f'{s}是零')
def main():
	print('1.fisrt game')
	print('2.second game')
	print('3.third game')
	choice=int(input('请选择游戏：'))
	if choice==1:
		s=eval(input('请输入一个数字：'))
		judge_number(s)
	elif choice==2:
		s=eval(input('请输入工资：'))
		salary(s)
	elif choice==3:
		s=eval(input('请输入一个数字：'))
		judge_Num(s)
	else:
		print('选择错误，请重新选择')
		main()

if __name__=='__main__':
	main()