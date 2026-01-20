import os
import zipfile
import shutil
import pandas as pd
import tkinter as tk
from tkinter import filedialog
from ttkbootstrap import Style
from ttkbootstrap.constants import *

def process_zip(zip_path, output_zip, keyword="EXP_MULTI_641774"):
    """
    处理单个 ZIP 文件：解压、修改 Excel 文件、重新压缩
    :param zip_path: ZIP 文件路径
    :param output_zip: 输出的 ZIP 文件路径
    :param keyword: Excel 文件名中包含的关键字
    """
    # 创建临时目录
    temp_dir = "temp_extracted"
    if os.path.exists(temp_dir):
        shutil.rmtree(temp_dir)
    os.makedirs(temp_dir)

    # 解压 ZIP 文件
    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        zip_ref.extractall(temp_dir)

    # 遍历解压后的文件夹
    for root, dirs, files in os.walk(temp_dir):
        for file in files:
            if keyword in file and file.endswith(".xlsx"):
                file_path = os.path.join(root, file)
                
                # 生成新 Excel 文件名
                file_name, file_ext = os.path.splitext(file)
                new_excel_name = f"{file_name}_copy{file_ext}"
                new_excel_path = os.path.join(root, new_excel_name)
                
                # 读取含“XXX”的 Excel 文件数据
                data = pd.read_excel(file_path)
                
                # 写入新 Excel 文件
                data.to_excel(new_excel_path, sheet_name="Data", index=False)
                
                # 删除含“XXX”的 Excel 文件
                os.remove(file_path)

    # 重新压缩文件夹
    with zipfile.ZipFile(output_zip, 'w', zipfile.ZIP_DEFLATED) as zip_ref:
        for root, dirs, files in os.walk(temp_dir):
            for file in files:
                file_path = os.path.join(root, file)
                arcname = os.path.relpath(file_path, temp_dir)
                zip_ref.write(file_path, arcname)

    # 删除临时目录
    shutil.rmtree(temp_dir)
    # 删掉原始 ZIP 文件
    os.remove(zip_path)

def process_multiple_zips(input_dir, output_dir, keyword="EXP_MULTI_641774"):
    """
    处理目录中的多个 ZIP 文件
    :param input_dir: 包含 ZIP 文件的目录
    :param output_dir: 输出目录
    :param keyword: Excel 文件名中包含的关键字
    """
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    for file_name in os.listdir(input_dir):
        if file_name.endswith(".zip"):
            zip_path = os.path.join(input_dir, file_name)
            output_zip = os.path.join(output_dir, file_name)
            process_zip(zip_path, output_zip, keyword)

# 创建主窗口
def main():
    style = Style(theme="cosmo")
    root = style.master
    root.title("批量处理 ZIP 文件")
    root.geometry("600x400")

    # 选择输入目录
    def select_input_dir():
        input_dir = filedialog.askdirectory(title="选择包含 ZIP 文件的目录")
        if input_dir:
            input_dir_entry.delete(0, tk.END)
            input_dir_entry.insert(0, input_dir)

    # 选择输出目录
    def select_output_dir():
        output_dir = filedialog.askdirectory(title="选择输出目录")
        if output_dir:
            output_dir_entry.delete(0, tk.END)
            output_dir_entry.insert(0, output_dir)

    # 执行批量处理
    def execute_processing():
        input_dir = input_dir_entry.get()
        output_dir = output_dir_entry.get()
        keyword = keyword_entry.get()

        if not input_dir or not output_dir:
            output_text.insert(tk.END, "请先选择输入目录和输出目录！\n")
            return

        output_text.insert(tk.END, f"开始处理目录: {input_dir}\n")
        process_multiple_zips(input_dir, output_dir, keyword)
        output_text.insert(tk.END, f"处理完成，结果保存在: {output_dir}\n")

    # 输入目录
    frame1 = tk.Frame(root)
    frame1.pack(pady=10, fill=tk.X, padx=10)

    input_dir_label = tk.Label(frame1, text="输入目录:", anchor="w", width=10)
    input_dir_label.pack(side=tk.LEFT, padx=5)

    input_dir_entry = tk.Entry(frame1)
    input_dir_entry.insert(0, "C:\zip")
    input_dir_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)

    input_dir_button = tk.Button(frame1, text="选择目录", command=select_input_dir)
    input_dir_button.pack(side=tk.LEFT, padx=5)

    # 输出目录
    frame2 = tk.Frame(root)
    frame2.pack(pady=10, fill=tk.X, padx=10)

    output_dir_label = tk.Label(frame2, text="输出目录:", anchor="w", width=10)
    output_dir_label.pack(side=tk.LEFT, padx=5)

    output_dir_entry = tk.Entry(frame2)
    output_dir_entry.insert(0, "C:\DCT")
    output_dir_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)

    output_dir_button = tk.Button(frame2, text="选择目录", command=select_output_dir)
    output_dir_button.pack(side=tk.LEFT, padx=5)

    # 关键字输入
    frame3 = tk.Frame(root)
    frame3.pack(pady=10, fill=tk.X, padx=10)

    keyword_label = tk.Label(frame3, text="关键字:", anchor="w", width=10)
    keyword_label.pack(side=tk.LEFT, padx=5)

    keyword_entry = tk.Entry(frame3)
    keyword_entry.insert(0, "EXP_MULTI_641774")  # 默认关键字
    keyword_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)


    # 执行按钮
    frame5 = tk.Frame(root)
    frame5.pack(pady=20)

    execute_button = tk.Button(frame5, text="执行", command=execute_processing, width=10)
    execute_button.pack()

    # 输出文本框
    frame6 = tk.Frame(root)
    frame6.pack(pady=10, fill=tk.BOTH, expand=True, padx=10)

    output_text = tk.Text(frame6, wrap=tk.WORD, height=10)
    output_text.pack(fill=tk.BOTH, expand=True)

    # 启动主循环
    root.mainloop()

if __name__ == "__main__":
    main()