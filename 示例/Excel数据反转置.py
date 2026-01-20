# -*- coding: UTF-8 -*-

# Filename : EXCEL数据反转置.py
# author by : Jasonwang 
import pandas as pd

# 读取Excel文件
file_path = r'C:\Users\waju1001\Downloads\EXP_MULTI_644246_594586140724064125458_20240714064125\EXP_MULTI_644246_594586140724064125458_20240714064125_3.xlsx'  # 替换成你的Excel文件路径
df = pd.read_excel(file_path)

# 动态选择需要合并的列
def merge_data(df, group_cols, merge_col):
    # 构建groupby的键
    keys = list(group_cols)

    # 对数据进行分组并合并
    # df_merged = df.groupby(keys)[merge_col].agg(lambda x: ','.join(x)).reset_index()
    # return df_merged
    # 对数据进行分组并合并
    df_grouped = df.groupby(keys)
    
    # 获取除了RESPONSEID和merge_col之外的其他列的列名
    other_cols = [col for col in df.columns if col not in keys + [merge_col]]
    
    # 创建一个空的DataFrame来存储结果
    df_merged = pd.DataFrame(columns=keys + [merge_col] + other_cols)
    
    # 遍历每个分组，复制其他列的数据到对应RESPONSEID分组中
    for name, group in df_grouped:
        merged_row = group[keys + [merge_col]].iloc[0]  # 获取RESPONSEID和merge_col的数据
        for col in other_cols:
            merged_row[col] = group[col].iloc[0]  # 复制其他列的第一个非空值数据
        # df_merged = df_merged._append(merged_row, ignore_index=True)
        merged_row[merge_col] = ','.join(group[merge_col].astype(str).unique())  # 合并CATE列为逗号分隔的字符串
        df_merged = df_merged._append(merged_row, ignore_index=True)
    
    return df_merged


# 调用函数进行合并，选择需要的列进行合并
group_cols = ['RESPONSE_ID']
merge_col = 'CATE'
df_merged = merge_data(df, group_cols, merge_col)

# 将结果保存到Excel文件
output_file = 'merged_result.xlsx'
df_merged.to_excel(output_file, index=False)

print(f"合并后的结果已保存到文件: {output_file}")
