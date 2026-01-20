import sqlite3
 
# 连接到数据库（如果不存在则创建）
conn = sqlite3.connect(r'C:\Work\DataBase\db\GFK.db') 
# 创建一个游标对象
cursor = conn.cursor()
 
# 执行SQL查询
cursor.execute("SELECT [Logic],'<'||[LogicNo]||'>'||[ErrorMsg] FROM GFKLOGIC")

conn.execute(f"update DataGFK set [error_message] =''")
try:
    # 获取一行数据
    row = cursor.fetchone()
    while row is not None:
        # 分别获取每个字段的值
        yuju = row[0]
        msg = row[1]

        # 在这里进行你的判断或处理
        # 示例：假设要打印每个字段的值
        #print(f"yuju: {yuju}, msg: {msg}")
        sql = f"update DataGFK set [error_message] = COALESCE([error_message],'') || '{msg}' from ({yuju}) as A where A.RESPONSE_ID=DataGFK.RESPONSE_ID"
        print(sql)
        conn.execute(sql)
        # 获取下一行数据
        row = cursor.fetchone()
except Exception as e:
    print(f"错误：{e}")    
# 关闭游标
cursor.close()
 
# 提交事务
conn.commit()
 
# 关闭连接
conn.close()
print("-------逻辑检查结束--------")