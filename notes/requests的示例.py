import requests
import re

def get_html():
	url="http://www.weather.com.cn/forecast/" #网页地址
	resp=requests.get(url)
	#设置编码格式
	resp.encoding="utf-8"
	return resp.text
	#print(resp.text)

def get_parsehtml(html):
	city=re.findall('<span class="name">([\u4e00-\u9fa5]*)</span>',html)
	weather=re.findall('<span class="weather">([\u4e00-\u9fa5]*)</span>',html)
	wd=re.findall('<span class="wd">(.*)</span>',html)
	zs=re.findall('<span class="zs">([\u4e00-\u9fa5]*)</span>',html)

	lst=[]

	for a,b,c,d in zip(city,weather,wd,zs):
		lst.append([a,b,c,d])
	
	return lst

#操作excel的openpyxl模块
import openpyxl

#保存excel
def save_workbook():
	html=get_html()
	lst=get_parsehtml(html)

	#创建要给新的Excel表
	workbook=openpyxl.Workbook() #创建对象
	#添加表单
	sheet=workbook.create_sheet("景区天气")
	for item in lst:
		sheet.append(item) #一次添加一行 以列表形式

	#保存Excel
	workbook.save("景区天气.xlsx")


#读取excel
#打开工作薄
def read_workbook():
	workbook = openpyxl.load_workbook("景区天气.xlsx")
	lst=[]
	#选择表单
	sheet = workbook['景区天气']
	#表格数据是二维列表，先便利行 后便利列
	for row in sheet.rows:
		sublst=[]
		for cell in row:
			sublst.append(cell.value)
		lst.append(sublst)

	for item in lst:
		print(item)

if __name__=="__main__":
	read_workbook()