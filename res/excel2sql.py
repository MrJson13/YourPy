import os
import glob
import pandas as pd
import pyodbc
import datetime
import re
from sqlalchemy import create_engine
import config  # 导入存储数据库连接信息的config.py文件

# 从config.py文件中获取数据库连接信息
server = config.server
database = config.database
username = config.username
password = config.password
# 建立数据库连接
conn = pyodbc.connect('DRIVER={ODBC Driver 17 for SQL Server};SERVER='+server+';DATABASE='+database+';UID='+username+';PWD='+ password)
def insert_excel_data_to_database():    
    # 指定包含Excel文件的文件夹路径
    folder_path = r'C:/Users/waju1001/Desktop/py/data/EXP_MULTI_641774_2529728261223113644650_20231226113645'

    # 在指定文件夹中查找文件名包含"EXP_MULTI"且后缀名为.xlsx的文件
    excel_files = glob.glob(os.path.join(folder_path, '*EXP_MULTI*.xlsx'))
    print("数据开始录入，请稍后...")
    for excel_file in excel_files:
        # 读取Excel文件
        df = pd.read_excel(excel_file)

        # 创建一个临时表名
        temp_table_name = 'temp_table'

        # 将数据插入到临时表中
        engine = create_engine('mssql+pyodbc://'+username+':'+password+'@'+server+'/'+database+'?driver=ODBC+Driver+17+for+SQL+Server')
        df.to_sql(temp_table_name, engine, index=False, if_exists='replace')

        # 获取临时表的列名
        columns = list(df.columns)

        # 构建创建表的SQL语句
        create_table_query = f"if not exists(select * from sysobjects where name = 'Data_table') CREATE TABLE Data_table ({', '.join([f'[{column}] NVARCHAR(MAX)' for column in columns])})"

        # 执行创建表的SQL语句
        cursor = conn.cursor()
        cursor.execute(create_table_query)
        conn.commit()

        # 将临时表中的数据插入到新创建的动态表中
        insert_query = f"INSERT INTO Data_table SELECT * FROM {temp_table_name}  WHERE RESPONSE_ID not in (select RESPONSE_ID from Data_table)"
        cursor.execute(insert_query)
        conn.commit()
    print("---数据录入结束---")
    # 关闭数据库连接
    conn.close
def insert_kv_data_to_database():
    print("执行KV值插入...")
    t=datetime.datetime.now()
    formatted_time = t.strftime("%Y%m%d%H%M")

    f=open(r"C:/Users/waju1001/Desktop/py/data/EXP_MULTI_641774_2529728261223113644650_20231226113645/download.cmd",'r')
    str=f.readlines()
    f.close()

    mystr = ' '.join(str)
    # 使用正则表达式提取AccountName和AccountKey的值
    container_name = re.search(r'SET ContainerName="(.*?)"', mystr).group(1)
    account_name = re.search(r'SET AccountName="(.*?)"', mystr).group(1)
    account_key = re.search(r'SET AccountKey="(.*?)"', mystr).group(1)
    # 使用正则表达式提取sig的值
    sig = re.search(r'sig=([^&"]+)', mystr).group(1)

    insert_query = f"INSERT INTO KV (Batch,ContainerName,AccountName,AccountKey)VALUES('{formatted_time}','{container_name}','{account_name}','{account_key}') "
    cursor = conn.cursor()
    cursor.execute(insert_query)
    conn.commit()
    print("---执行结束---")
    # 关闭数据库连接
    conn.close
# 调用方法插入Excel数据到数据库
#insert_excel_data_to_database()
insert_kv_data_to_database()
