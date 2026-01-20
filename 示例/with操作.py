# -*- coding: UTF-8 -*-

# Filename : with操作.py
# author by : Jasonwang

#文件写入
def fun1():
	with open('test.txt','w',encoding='utf-8') as file:
		file.write('侠之大者，为国为民') 

#文件读取
def fun2():
	with open('test.txt','r',encoding='utf-8') as file:
		print(file.read())

#文件复制		
def copy(src_file,target_file):
	with open(src_file,'r',encoding='utf-8') as file:
		with open(target_file,'w',encoding='utf-8') as file2:
			file2.write(file.read())

if __name__ == '__main__':
	fun1()
	fun2()
	copy('test.txt','test2.txt')