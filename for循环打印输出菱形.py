#row =  eval(input("请输入菱形的行数："))
#while row%2==0:
#	print("行数不能为偶数，请重新输入")
#	row = eval(input("请输入菱形的行数："))
row = 17
#输出正方形
print("输出正方形")
for i in range(1,8):
	for k in range(1,5):
		print(" ",end="")
	#for j in range(1,4+i):
	print("★"*9,end="")
	print()
print("输出倒三角形")
for i in range(1,8):
	for j in range(1,8-i):
		print("*",end="")
	print()
print("输出正三角形")	
for i in range(1,8):
	for j in range(1,i+1):
		print("*",end="")
	print()
print("输出四边形")	
for i in range(1,8):
	for j in range(1,8-i):
		print(" ",end="")
	for k in range(1,i*2):
		print("*",end="")
	print()
for i in range(1,8):
	for j in range(1,i+1):
		print(" ",end="")
	for k in range(1,(8-i)*2):
		print("*",end="")
	print()		
for i in range(1,8):
	for j in range(1,8-i):
		print(" ",end="")
	for k in range(1,i):
		print("*",end="")
	print()
print("输出梯形")
for i in range(1,8):
	for j in range(1,8-i):
		print(" ",end="")
	for k in range(1,i):
		print("*",end="")
	for l in range(1,8-i):
		print("*",end="")	
	for m in range(1,i+1):
		print("*",end="")
	print()					
#输出菱形
print("输出菱形")
top_row=(row+1)//2
#上半部分
for i in range(1,top_row+1):
	for j in range(1,top_row+1-i):
		print(" ",end="")
	for k in range(1,i*2):
		if k==1 or k==i*2-1:
			print("*",end="")
		else:
			print(" ",end="")
	for l in range(1,top_row+1-i):
		print(" ",end="")
	for m in range(1,top_row+1-i):
		print(" ",end="")
	for n in range(1,i*2):
		if n==1 or n==i*2-1:
			print("*",end="")
		else:
			print("*",end="")
	for o in range(1,top_row+1-i):
		print(" ",end="")
	for p in range(1,top_row+1-i):
		print(" ",end="")
	for q in range(1,i*2):
		if q==1 or q==i*2-1:
			print("*",end="")
		else:
			print(" ",end="")
	for r in range(1,top_row+1-i):
		print(" ",end="")				
	print()
#下半部分
bottom_row=top_row-1
for i in range(1,bottom_row+1):
	for j in range(1,i+1):
		print(" ",end="")
	for k in range(1,2*bottom_row-2*i+2):
		if k==1 or k==2*bottom_row-2*i+2-1:
			print("*",end="")
		else:
			print("*",end="")
	for l in range(1,i+1):
		print(" ",end="")
	for j in range(1,i+1):
		print(" ",end="")
	for k in range(1,2*bottom_row-2*i+2):
		if k==1 or k==2*bottom_row-2*i+2-1:
			print("*",end="")
		else:
			print(" ",end="")
	for l in range(1,i+1):
		print(" ",end="")
	for j in range(1,i+1):
		print(" ",end="")
	for k in range(1,2*bottom_row-2*i+2):
		if k==1 or k==2*bottom_row-2*i+2-1:
			print("*",end="")
		else:
			print("*",end="")
	for l in range(1,i+1):
		print(" ",end="")					
	print()
#九九乘法表
print("打印九九乘法表")
for i in range(1,10):
	for j in range(1,i+1):
		print(str(j)+"*"+str(i)+"="+str(i*j),end="\t")
	print()			