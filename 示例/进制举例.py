# -*- coding: UTF-8 -*-

# Filename : 进制举例.py
# author by : Jasonwang

#进制转换
dec=10

print("十进制数为：", dec)
print("转换为二进制为：", bin(dec))
print("转换为八进制为：", oct(dec))
print("转换为十六进制为：", hex(dec))

c,a='王',22313
# ASCII码与字符相互转换
print( c + " 的ASCII 码为", ord(c))
print( a , " 对应的字符为", chr(a))

print(ord('王'))
print(ord('俊'))
print(ord('祥'))
print(chr(29579))
print(chr(20426))
print(chr(31077))