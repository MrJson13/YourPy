# -*- coding: utf-8 -*-
#   @Time    : 2025/08/14 10:33
#   @Author  : JasonWang
#   @FileName: imageCompress.py
#   @Software: VsCode
#   @Description: 图片压缩工具，使用Pillow库压缩图片
from PIL import Image
import os

def compress_image(input_path: str, output_path: str, quality: int = 85) -> None:
    """压缩图片并保存到指定路径"""
    try:
        with Image.open(input_path) as img:
            img.save(output_path, "PNG", quality=quality)
            print(f"图片已压缩并保存到 {output_path}")
    except Exception as e:
        print(f"压缩图片时发生错误: {str(e)}")

def compress_images_in_directory(directory: str, output_directory: str, quality: int = 85) -> None:
    """压缩目录中的所有图片并保存到指定输出目录"""
    
    if not os.path.exists(output_directory):
        os.makedirs(output_directory)
    
    for filename in os.listdir(directory):
        if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp', '.gif')):
            input_path = os.path.join(directory, filename)
            output_path = os.path.join(output_directory, filename)
            compress_image(input_path, output_path, quality)
        else:
            print(f"跳过非图片文件: {filename}")

def main():
    import argparse
    
    parser = argparse.ArgumentParser(description="图片压缩工具")
    parser.add_argument("input_path", help="输入图片路径或目录")
    parser.add_argument("output_path", help="输出图片路径或目录")
    parser.add_argument("--quality", type=int, default=85, help="压缩质量 (1-100, 默认85)")
    
    args = parser.parse_args()
    
    if os.path.isdir(args.input_path):
        compress_images_in_directory(args.input_path, args.output_path, args.quality)
    else:
        compress_image(args.input_path, args.output_path, args.quality)

if __name__ == "__main__":
    main()
