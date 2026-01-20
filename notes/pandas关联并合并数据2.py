import tkinter as tk
from tkinter import LEFT, filedialog
import ttkbootstrap as ttk
from ttkbootstrap.constants import *
import pandas as pd


def select_file1():
    global file1_path
    file1_path = filedialog.askopenfilename(filetypes=[("Excel Files", "*.xlsx;*.xls")])
    file1_text.delete(0, ttk.END)
    file1_text.insert(0, file1_path)


def select_file2():
    global file2_path
    file2_path = filedialog.askopenfilename(filetypes=[("Excel Files", "*.xlsx;*.xls")])
    file2_text.delete(0, ttk.END)
    file2_text.insert(0, file2_path)


def merge_files():
    global file1_path, file2_path
    if file1_path and file2_path:
        key_column = "RESPONSE_ID"
        df1 = pd.read_excel(file1_path)
        df2 = pd.read_excel(file2_path)
        merged_df = pd.merge(df1, df2, on=key_column,how=LEFT)
        merged_df.to_excel("merged_file3.xlsx", index = False)
        tk.messagebox.showinfo("提示", "合并完成！")
    else:
        tk.messagebox.showwarning("提示", "请先选择两个Excel文件！")


root = tk.Tk()
root.title("关联并合并数据")
x = int(root.winfo_screenwidth()/3 - root.winfo_reqwidth()/2)
y = int(root.winfo_screenheight()/3 - root.winfo_reqheight()/2)
root.geometry(f"300x150+{x}+{y}")

# 选择第一个Excel文件的按钮和文本框
file1_path = ""
label1 = ttk.Label(root, text="第一个Excel:")
label1.grid(row=0,column=0)
file1_text = ttk.Entry(root)
file1_text.grid(row=0,column=1,padx=10,pady=5)
select_file1_button = ttk.Button(root, text="选择",bootstyle=INFO, command=select_file1)
select_file1_button.grid(row=0,column=2,pady=5)


# 选择第二个Excel文件的按钮和文本框
file2_path = ""
label2 = ttk.Label(root, text="第二个Excel:")
label2.grid(row=1,column=0)
file2_text = ttk.Entry(root)
file2_text.grid(row=1,column=1,padx=10,pady=5)
select_file2_button = ttk.Button(root, text="选择",bootstyle=INFO,  command=select_file2)
select_file2_button.grid(row=1,column=2,pady=5)


# 合并文件的按钮
merge_button = ttk.Button(root, text="合并文件", command=merge_files)
merge_button.grid(row=3,column=0,columnspan=3)

root.mainloop()