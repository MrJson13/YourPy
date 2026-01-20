# -*- coding: UTF-8 -*-

# Filename : 文件IO.py
# author by : Jasonwang

# 文件操作，包括 open，read，write
with open('test.txt','wt') as f:
	f.write('hello world, welcom to python')

with open('test.txt','rt') as f:
	txt = f.read()
print(txt)