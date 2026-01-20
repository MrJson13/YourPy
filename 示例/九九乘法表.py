# -*- coding: UTF-8 -*-

# Filename : 九九乘法表.py
# author by : Jasonwang 

#九九乘法表
print("打印九九乘法表")
for i in range(1,10):
	for j in range(1,i+1):
		print(str(j)+"*"+str(i)+"="+str(i*j),end="\t")
	print()

print("-"*70)

# 九九乘法表
for i in range(1, 10):
    for j in range(1, i+1):
        print('{}x{}={}\t'.format(j, i, i*j), end='')
    print()

print("-"*70)

#一句代码实现
print('\n'.join(["".join([f'{j}*{i}={i * j}\t' for j in range(1, i + 1)]) for i in range(1, 10)]))	