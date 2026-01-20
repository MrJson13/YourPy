# -*- coding: UTF-8 -*-

# Filename : break使用.py
# author by : Jasonwang 


def demo():
    for n in range(2, 10):
        for x in range(2, n):
            if n % x == 0:
                print(n, 'equals', x, '*', n//x)
                break
            else:
                print(n, 'is a prime number')
def demo2():
    for num in range(2, 10):
        if num%2==0:
            print(num,'is even number')
            continue
        print(num,'is number')    
def show():
    lst=["zhangsan","lisi","wangwu","zhaoliu"]
    for index,item in enumerate(lst,start=1):
        print(item)

def fib(n):
    a,b=0,1
    while a<n:
        print(a,end=',')
        a,b=b,a+b
    print()

if __name__=='__main__':
    fib(100)

