import pandas as pd


def merge_excel_files(file1, file2, key_column):
    # 读取第一个Excel文件
    df1 = pd.read_excel(file1)
    # 读取第二个Excel文件
    df2 = pd.read_excel(file2)
    # 根据指定的键列进行合并
    merged_df = pd.merge(df1, df2, on=key_column)
    return merged_df


if __name__ == "__main__":
    file1 = r"notes\ato\o1031.xlsx"  # 第一个Excel文件路径
    file2 = r"notes\ato\o1031.xlsx"  # 第二个Excel文件路径
    key_column = "RESPONSE_ID"
    merged_data = merge_excel_files(file1, file2, key_column)
    #print(merged_data)
    merged_data.to_excel("merged_file.xlsx", index = False)
    print("!!!ok!!!")