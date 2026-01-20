import pandas as pd
import json

data = [
	{
	    "school_name": "ABC primary school",
	    "class": "Year 1",
	    "info": 
	    {
	      "president": "John Kasich",
	      "address": "ABC road, London, UK",
	      "contacts": 
	      {
	        "email": "admin@e.com",
	        "tel": "123456789"
	      }
	    },
	    "students": 
	    [
		    {
		        "id": "A001",
		        "name": "Tom",
		        "math": 60,
		        "physics": 66,
		        "chemistry": 61
		    },
		    {
		        "id": "A002",
		        "name": "James",
		        "math": 89,
		        "physics": 76,
		        "chemistry": 51
		    },
		    {
		        "id": "A003",
		        "name": "Jenny",
		        "math": 79,
		        "physics": 90,
		        "chemistry": 78
		    }
	    ]
	}
]

# 使用 Python JSON 模块载入数据
# with open('nested_list.json','r') as f:
#     data = json.loads(f.read())

# 展平数据
df_nested_list = pd.json_normalize(data, record_path =['students'])
print(df_nested_list)
print('-'*50)
# data = json.loads(f.read()) 使用 Python JSON 模块载入数据。
# json_normalize() 使用了参数 record_path 并设置为 ['students'] 用于展开内嵌的 JSON 数据 students。
#显示结果还没有包含 school_name 和 class 元素，如果需要展示出来可以使用 meta 参数来显示这些元数据：
df_nested_list = pd.json_normalize(data, record_path =['students'],meta=['school_name','class'])
print(df_nested_list)
print('-'*50)
df_nested_list = pd.json_normalize(data, record_path =['students'],meta=['class',['info', 'president'],
        ['info', 'contacts', 'email']])
print(df_nested_list)

# 我们只读取内嵌中的 math 字段：
from glom import glom

df = pd.DataFrame(data)

data_math = df['students'].apply(lambda row: glom(row, 'math')) #若还有(例如grade)层级:grade.math
print(data_math)