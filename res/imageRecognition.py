import os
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
                            # {"type": "text", "text": "请帮我提取图片中的文字，仅回复您提取的文本信息，不要回复其他内容"},
                            {"type": "text", "text": "请帮我提取图片中的商品信息，包括商品名称，价格，规格等"},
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
    
    print(f"正在处理图片: {image_url}")
    try:
        text_content = client.recognize_image(image_url)
    
        if text_content:
            print("\n识别结果:")
            print(f"ID: {result_id}")
            print(f"识别URL: {image_url}")
            print(f"识别结果: {text_content}")
            print("-" * 50)
            return True
        else:
            print(f"图片 {image_url} 识别失败")
            return False
    except Exception as e:
        print(f"处理图片时发生错误: {str(e)}")
        return False

def process_batch(image_urls: list, delay: float = 1.0) -> None:
    """批量处理图片并打印结果"""
    success_count = 0
    total_count = len(image_urls)
    
    print(f"开始批量处理 {total_count} 张图片")
    
    for i, url in enumerate(image_urls, 1):
        print(f"\n图片 {i}/{total_count}:")
        try:
            success = process_image(url)
            if success:
                success_count += 1
            time.sleep(delay)  # 避免API请求过于频繁
        except Exception as e:
            print(f"处理图片 {url} 时发生错误: {str(e)}")
            continue
    
    print(f"\n批量处理完成: 成功 {success_count}/{total_count}")

def main():
    import argparse
    
    parser = argparse.ArgumentParser(description="硅基流动图片识别工具")
    parser.add_argument("--image-url", help="单个图片URL")
    parser.add_argument("--image-file", help="包含多个图片URL的文本文件，每行一个URL")
    
    args = parser.parse_args()
    
    if not args.image_url and not args.image_file:
        print("请提供--image-url或--image-file参数")
        return
    
    if args.image_url:
        # 处理单个图片
        process_image(args.image_url)
    
    if args.image_file:
        # 处理多个图片
        if not os.path.exists(args.image_file):
            print(f"文件不存在: {args.image_file}")
            return
        
        with open(args.image_file, 'r') as f:
            image_urls = [line.strip() for line in f if line.strip()]
        
        process_batch(image_urls)



if __name__ == "__main__":
    main()