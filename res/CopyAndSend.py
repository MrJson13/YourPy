# -*- coding: UTF-8 -*-

# Filename : CopyAndSend.py
# author by : Jasonwang 
 
import pandas as pd
import pyperclip
import pyautogui
import time

# 读取Excel文件并模拟粘贴发送
def send_from_excel():
    # 读取Excel文件
    excel_file_path = 'hello.xlsx'
    time.sleep(5) #启动后等待五秒 选择窗口的时间，自设定
    df = pd.read_excel(excel_file_path)
    for index, row in df.iterrows():
        for cell in row:
            if pd.notna(cell):
                pyperclip.copy(str(cell))
                print("正在输入：", cell)
                # pyautogui.hotkey('ctrl', 'v')
                # pyautogui.press('enter') # 操作键盘根据实际情况添加修改
                time.sleep(1) # 输出速度可改
    print("全部输入完成")

# 模拟鼠标连续点击 
def continuesly_click():
    while True:
        pyautogui.click()  # 模拟鼠标点击
        time.sleep(1)  # 每隔1秒点击一次

if __name__ == "__main__":
    send_from_excel()