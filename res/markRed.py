import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import PatternFill

# 函数：在 sheet2 中标记匹配的商品
def mark_matching_items(excel_path, sheet1_name, sheet2_name, item_column):
    # 读取 Excel 文件中的两个 sheet
    df_sheet1 = pd.read_excel(excel_path, sheet_name=sheet1_name)
    df_sheet2 = pd.read_excel(excel_path, sheet_name=sheet2_name)

    # 提取 sheet1 中的商品清单
    item_list = df_sheet1[item_column].dropna().unique()

    # 加载 Excel 文件
    wb = load_workbook(excel_path)
    sheet2 = wb[sheet2_name]

    # 定义红色填充样式
    red_fill = PatternFill(start_color="FF0000", end_color="FF0000", fill_type="solid")

    # 遍历 sheet2 中的每一行
    seen_items = set()  # 用于记录已经标记的项
    for row in sheet2.iter_rows(min_row=2, min_col=1, max_col=sheet2.max_column):
        cell = row[11]  # 唯一列
        if cell.value in item_list and cell.value not in seen_items:
            # 标记第一个匹配的项
            cell.fill = red_fill
            seen_items.add(cell.value)

    # 保存修改后的 Excel 文件
    wb.save('marked_' + excel_path)

# 示例用法
excel_path = '华润7月彩页数据汇总-APPstore整理版0828-2.xlsx'  # Excel 文件路径
sheet1_name = 'Sheet1'         # 清单信息
sheet2_name = 'Sheet2'         # 全量数据
item_column = '唯一'       # 唯一列

if __name__ == "__main__":
    mark_matching_items(excel_path, sheet1_name, sheet2_name, item_column)
    print(" ●/ End Of Run,GoodBye.")
