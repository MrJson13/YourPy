# -*- coding: UTF-8 -*-

# Filename : EXCEL数据转置.py
# author by : Jasonwang 
import pandas as pd

# 读取Excel文件
file_path = r'C:\Work\MyProject\GFK\bin\Debug\reports\原始格式导出结果_240712113547.xlsx'  # 替换成你的Excel文件路径
df = pd.read_excel(file_path)

# 处理CATE列的拆分
def split_cate_and_expand(df):
    # 分割CATE列
    df['CATE'] = df['CATE'].str.split(',')

    # 扩展行
    df = df.explode('CATE').reset_index(drop=True)

    return df

# 调用函数处理数据
df_processed = split_cate_and_expand(df)

# 输出处理后的数据
#print(df_processed)
# 将结果保存到Excel文件
output_file = 'processed_result.xlsx'
df_processed.to_excel(output_file, index=False)

print(f"拆分后的结果已保存到文件: {output_file}")