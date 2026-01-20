import os
import tkinter as tk
from tkinter import filedialog
from ttkbootstrap import Style
from ttkbootstrap.constants import *
import json
import requests
import time
import uuid
from typing import Optional

# Automated Batch Image Recognition 自动批量图片识别

# api-key sk-yaksxbpwnqtjtfqlfmnswzxiyqyqruzqtglrhqxnwbiyfcme
# image-url https://youke1.picui.cn/s1/2025/07/21/687dbad6c65c2.jpg
class SiliconFlowClient:
    def __init__(self, model_name: str = "deepseek-ai/deepseek-vl2"):
        self.api_key = "sk-yaksxbpwnqtjtfqlfmnswzxiyqyqruzqtglrhqxnwbiyfcme"
        self.model_name = model_name
        self.api_url = "https://api.siliconflow.cn/v1/chat/completions"
        self.headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer sk-yaksxbpwnqtjtfqlfmnswzxiyqyqruzqtglrhqxnwbiyfcme"
        }
    
    def recognize_image(self, image_url: str) -> Optional[str]:
        """使用硅基流动API识别图片中的文字"""
        try:
            payload = {
                "model": self.model_name,
                "messages": [
                    {
                        "role": "user",
                        "content": [
                            {"type": "text", "text": "请帮我提取图片中的文字，仅回复您提取的文本信息，不要回复其他内容及重复内容"},
                            {"type": "image_url", "image_url": {"url": image_url}}
                        ]
                    }
                ],
                "temperature": 0.2
            }
            # 添加 verify=False 跳过SSL验证
            response = requests.post(self.api_url, headers=self.headers, json=payload, verify=False)
            response.raise_for_status()  # 检查请求是否成功
            
            result = response.json()
            # 提取识别的文本内容
            if "choices" in result and len(result["choices"]) > 0:
                text_content = result["choices"][0]["message"]["content"]
                return text_content
            else:
                print(f"API返回异常: {result}")
                return None
                
        except Exception as e:
            print(f"识别图片时出错: {str(e)}")
            return None

def process_image(image_url: str) -> None:
    """处理单个图片并打印结果"""
    client = SiliconFlowClient()
    result_id = str(uuid.uuid4())[:8]  # 生成8位随机ID
    
    try:
        text_content = client.recognize_image(image_url)
    
        if text_content:
            output_text.insert(tk.END, f"图片识别完成: \n")
            output_text.insert(tk.END, f"ID：{result_id}\n")
            output_text.insert(tk.END, f"URL：{image_url}\n")
            output_text.insert(tk.END, f"TEXT：{text_content}\n")
            return True
        else:
            output_text.insert(tk.END, f"图片 {image_url} 识别失败\n")
            return False
    except Exception as e:
        output_text.insert(tk.END, f"处理图片时发生错误: {str(e)}\n")
        return False
    
def process_batch(image_urls: list, delay: float = 1.0) -> None:
    """批量处理图片并打印结果"""
    success_count = 0
    total_count = len(image_urls)
    
    output_text.insert(tk.END,f"开始批量处理 {total_count} 张图片\n")
    
    for i, url in enumerate(image_urls, 1):
        output_text.insert(tk.END,f"\n图片 {i}/{total_count}:\n")
        try:
            success = process_image(url)
            if success:
                success_count += 1
            time.sleep(delay)  # 避免API请求过于频繁
        except Exception as e:
            output_text.insert(tk.END,f"处理图片 {url} 时发生错误: {str(e)}\n")
            continue
    
    output_text.insert(tk.END,f"\n批量处理完成: 成功 {success_count}/{total_count}\n")   

def select_text_file(entry):
    """选择文本文件并将路径加载到文本框"""
    file_path = filedialog.askopenfilename(
        title="选择文本文件",
        filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
    )
    if file_path:
        entry.delete(0, tk.END)
        entry.insert(0, file_path)

def recognize(delay: float = 1.0):
    """模拟识别操作并显示执行消息"""
    image_path = image_entry.get()
    text_file_path = text_file_entry.get()

    if not image_path and not text_file_path:
        output_text.insert(tk.END, "请至少选择一张图片或一个文本文件！\n")
        return

    if image_path:
        output_text.insert(tk.END, f"正在识别图片: {image_path}\n")
        process_image(image_path)
        

    if text_file_path:
        output_text.insert(tk.END, f"正在处理文本文件: {text_file_path}\n")
        # 模拟处理文本文件
        if os.path.exists(text_file_path):
            with open(text_file_path, 'r') as f:
                urls = [line.strip() for line in f if line.strip()]
                
                process_batch(urls)
        else:
            output_text.insert(tk.END, f"文本文件不存在: {text_file_path}\n")

    output_text.insert(tk.END, "-" * 50 + "\n")

# 创建主窗口
style = Style(theme="cosmo")  # 使用 ttkbootstrap 的主题
root = style.master
root.title("图片识别工具")
root.geometry("600x700")

# 第一行：图片选择
frame1 = tk.Frame(root)
frame1.pack(pady=10, fill=tk.X, padx=10)

image_label = tk.Label(frame1, text="图片URL:", anchor="w", width=10)
image_label.pack(side=tk.LEFT, padx=5)

image_entry = tk.Entry(frame1)
image_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)

# 第二行：文本文件选择
frame2 = tk.Frame(root)
frame2.pack(pady=10, fill=tk.X, padx=10)

text_file_label = tk.Label(frame2, text="文本文件:", anchor="w", width=10)
text_file_label.pack(side=tk.LEFT, padx=5)

text_file_entry = tk.Entry(frame2)
text_file_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)

text_file_button = tk.Button(frame2, text="选择文件", command=lambda: select_text_file(text_file_entry))
text_file_button.pack(side=tk.LEFT, padx=5)

# 第三行：识别按钮
frame3 = tk.Frame(root)
frame3.pack(pady=20)

recognize_button = tk.Button(frame3, text="识别", command=recognize, width=10)
recognize_button.pack()

# 第四行：富文本框显示执行消息
frame4 = tk.Frame(root)
frame4.pack(pady=10, fill=tk.BOTH, expand=True, padx=10)

output_text = tk.Text(frame4, wrap=tk.WORD, height=10)
output_text.pack(fill=tk.BOTH, expand=True)

# 启动主循环
root.mainloop()