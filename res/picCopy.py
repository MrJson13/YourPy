import os
from azure.storage.blob import BlobServiceClient, BlobClient, ContainerClient,ContentSettings
from urllib.parse import urlparse

# 目标存储账户信息
destination_connection_string = ""
destination_container_name = "202510"
sas_token = "sv=2018-03-28&ss=bfqt&srt=sco&sp=rwdlacup&se=2025-11-02T03:37:12Z&spr=https&sig=cd%2FE%2FkWwrWkdhyeBbzEVpmB5FZux%2B3Whv%2FeGh7H4L24%3D"#替换AccountKey

# 创建目标 BlobServiceClient
destination_blob_service_client = BlobServiceClient.from_connection_string(destination_connection_string)

# 获取目标 ContainerClient，如果不存在则创建
destination_container_client = destination_blob_service_client.get_container_client(destination_container_name)

# 定义存储分割结果的列表
first_strings = []

# 打开文件并逐行读取
with open(r'C:\PHOTO\2025110114\EXP_MULTI_641774_76b21a27-39ef-42ac-92b5-71fb8eb56321_20251101033153\files.lst', 'r') as file: #替换上传照片链接的lst文件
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
    #folder_name = parts[6]

    #print("提取的文件夹名称:", folder_name)
    #folder_name = "testFolder"  # 自定义文件夹名称
    #image_name = folder_name + "/" + os.path.basename(url)
    image_name = os.path.basename(url)
    blob_client = destination_container_client.get_blob_client(image_name)
    # 检查 Blob 是否存在
    blob_exists = blob_client.exists()
    if blob_exists:
        print(f"图片 {image_name} 在目标 Blob 容器已存在。")
    else:
        try:
            # 解析URL
            parsed_url = urlparse(url)
            # 获取路径部分
            path = parsed_url.path
            # 分割路径，获取目录部分
            parts = path.split('/')
            #folder_name = parts[6]

            #print("提取的文件夹名称:", folder_name)
            #folder_name = "testFolder"  # 自定义文件夹名称
            #image_name = folder_name + "/" + os.path.basename(url)
            image_name = os.path.basename(url)
            # 开始复制 Blob
            destination_blob_client = destination_container_client.get_blob_client(image_name)
            destination_blob_client.start_copy_from_url(full_uri)
        
            print(f"图片 {image_name} 已成功上传到目标 Blob 容器。")
            num += 1
        except Exception as e:
            print(f"Error occurred while processing image {url}: {e}")
print("-------执行上传结束--------")
print(f"已全部上传完毕，共计{num}张")

