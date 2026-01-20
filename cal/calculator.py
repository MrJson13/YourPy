def add(a,b) :
   return a+b

def reduce(a,b) :
   return a-b

def multiply(a,b) :
   return a*b

def divide(a,b) :
   return a/b

def calBMI():
   weight = float(input("请输入体重（kg）："))

   height = float(input("请输入身高（cm）："))

   bmi = weight / ((height/100) ** 2)

   print(f'bmi指数为：{bmi:.2f}')

   if bmi < 18.5:

       print('过轻')

   elif bmi >= 18.5 and bmi < 25:

       print('正常')

   elif bmi >= 25 and bmi < 28:

       print('过重')

   elif bmi >= 28 and bmi < 32:

       print('肥胖')

   else:

       print('严重肥胖')

import math
def area_of_circle():
   r=float(input("请输入圆的半径："))
   pi=math.pi
   if r>0:
      print("圆的面积是：{:.2f}".format(pi*r*r))
   else:
      print("输入不合法，请重新输入")
      return area_of_circle()

'''
#转换短链接
from selenium import webdriver
 
key_word = input("请输入转换地址：")
 
# 驱动并自动打开chrome浏览器
browser = webdriver.Chrome()
browser.get('https://tinyurl.com/create.php')
 
# 定位输入框
browser.find_element_by_id("url").send_keys(key_word)
# 定义点击按钮，并点击
browser.find_element_by_xpath('//*[@id="f"]/input[3]').click()
 
# 查找元素
short_url = browser.find_element_by_xpath('//*[@id="contentcontainer"]/div[2]/b').text
print(short_url)
'''

#短链接还原
import requests
from openpyxl import load_workbook

def urlChange():
   # 读取 Excel 文件
   excel_file_path = "C:/Users/waju1001/Desktop/py/data/url.xlsx"#替换补照片链接的Excel文件
   workbook = load_workbook(filename=excel_file_path)
   worksheet = workbook.active

   for row in worksheet.iter_rows(min_row=2, max_row=worksheet.max_row, min_col=1, max_col=1, values_only=True):
      url = row[0]
      res = requests.head(url)
      print(res.headers.get('location'))

if __name__=="__main__":
   #urlChange()
   #area_of_circle()
   calBMI()

