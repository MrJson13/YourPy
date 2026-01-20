import os
from openpyxl import load_workbook
from azure.storage.blob import BlobServiceClient, BlobClient, ContentSettings
from urllib.parse import urlparse

# Azure 存储连接字符串
connection_string = ""
source_container_name = "data-dct"
target_container_name = "picture"
sas_token = "sv=2018-03-28&ss=bfqt&srt=sco&sp=rwdlacup&se=2024-08-01T00:18:14Z&spr=https&sig=gUXUZMVep0mOXbRgVb0kZqoGssaTJKhX%2BI2AsZdzdaE%3D"#替换AccountKey

# 初始化 BlobServiceClient
blob_service_client = BlobServiceClient.from_connection_string(connection_string)

# 获取目标 Blob 容器
target_container_client = blob_service_client.get_container_client(target_container_name)
# 定义存储分割结果的列表
first_strings = []

# 打开文件并逐行读取
with open(r'C:\Users\waju1001\Desktop\py\data\files.lst', 'r') as file: #替换上传照片链接的lst文件
    for line in file:
        # 去除行末的换行符并检查字符串是否为空
        line = line.strip()
        if line:
            # 使用逗号分割字符串，并将第一个字符串添加到列表中
            first_string = line.split(',')[0]
            first_strings.append(first_string)
# 输出结果
print("-------执行上传开始--------")
num = 0
for url in first_strings:
    full_uri = f"{url}?{sas_token}"

    # 解析URL
    parsed_url = urlparse(url)
    # 获取路径部分
    path = parsed_url.path
    # 分割路径，获取目录部分
    parts = path.split('/')
    folder_name = parts[6]

    #print("提取的文件夹名称:", folder_name)
    #folder_name = "testFolder"  # 自定义文件夹名称
    image_name = folder_name + "/" + os.path.basename(url)
    blob_client = target_container_client.get_blob_client(image_name)
    # 检查 Blob 是否存在
    blob_exists = blob_client.exists()
    if blob_exists:
        print(f"图片 {image_name} 在目标 Blob 容器已存在。")
    else:
        try:
            # 使用链接构建BlobClient
            source_blob_client = BlobClient.from_blob_url(full_uri)

            # 下载源 Blob
            downloaded_blob = source_blob_client.download_blob()
            image_data = downloaded_blob.readall()
            # 解析URL
            parsed_url = urlparse(url)
            # 获取路径部分
            path = parsed_url.path
            # 分割路径，获取目录部分
            parts = path.split('/')
            folder_name = parts[6]

            #print("提取的文件夹名称:", folder_name)
            #folder_name = "testFolder"  # 自定义文件夹名称
            image_name = folder_name + "/" + os.path.basename(url)
            # 上传图片到目标 Blob 容器
            target_blob_client = target_container_client.get_blob_client(image_name)
            
            target_blob_client.upload_blob(image_data, overwrite=True, content_settings=ContentSettings(content_type="image/jpeg"))
        
            print(f"图片 {image_name} 已成功上传到目标 Blob 容器。")
            num += 1
        except Exception as e:
            print(f"Error occurred while processing image {url}: {e}")
print("-------执行上传结束--------")
print(f"已全部上传完毕，共计{num}张")