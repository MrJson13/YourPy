import pandas as pd
import pandas as pd
import pyodbc
from sqlalchemy import create_engine

# 设置数据库连接信息
server = '192.168.101.35'
database = 'Sam_DB'
username = 'sa'
password = '123456'

# 建立数据库连接
conn = pyodbc.connect('DRIVER={ODBC Driver 17 for SQL Server};SERVER='+server+';DATABASE='+database+';UID='+username+';PWD='+ password)

# 读取Excel文件
excel_file = r'C:\Users\waju1001\Desktop\py\data\KPI-Details.xlsx'
df = pd.read_excel(excel_file)

# 创建一个临时表名
temp_table_name = 'temp_table'

# 将数据插入到临时表中
engine = create_engine('mssql+pyodbc://'+username+':'+password+'@'+server+'/'+database+'?driver=ODBC+Driver+17+for+SQL+Server')
df.to_sql(temp_table_name, engine, index=False, if_exists='replace')

# 获取临时表的列名
columns = list(df.columns)

# 构建创建表的SQL语句
create_table_query = f"CREATE TABLE dynamic_table ({', '.join([f'[{column}] NVARCHAR(MAX)' for column in columns])})"

# 执行创建表的SQL语句
cursor = conn.cursor()
print(create_table_query)
cursor.execute(create_table_query)
conn.commit()

# 将临时表中的数据插入到新创建的动态表中
insert_query = f"INSERT INTO dynamic_table SELECT * FROM {temp_table_name}"
cursor.execute(insert_query)
conn.commit()

# 关闭数据库连接
conn.close()