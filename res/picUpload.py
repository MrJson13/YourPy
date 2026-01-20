import os
import requests
from openpyxl import load_workbook
from azure.storage.blob import BlobServiceClient, BlobClient, ContentSettings

# Azure 存储连接字符串
connection_string = ""
source_container_name = "data-dct"
target_container_name = "picture"
sas_token = "sv=2018-03-28&ss=bfqt&srt=sco&sp=rwdlacup&se=2024-04-29T01:47:01Z&spr=https&sig=xE5Jo%2Bh8ouVzx08U3YJXyGL7VXYGExQGSKlU2Pit%2FN4%3D"#替换AccountKey

# 初始化 BlobServiceClient
blob_service_client = BlobServiceClient.from_connection_string(connection_string)

# 获取目标 Blob 容器
target_container_client = blob_service_client.get_container_client(target_container_name)

# 读取 Excel 文件
excel_file_path = "C:/Users/waju1001/Desktop/py/data/picURL.xlsx"#替换补照片链接的Excel文件
workbook = load_workbook(filename=excel_file_path)
worksheet = workbook.active

# 遍历 Excel 中的每个链接并上传图片
for row in worksheet.iter_rows(min_row=2, max_row=worksheet.max_row, min_col=1, max_col=1, values_only=True):
    image_url = row[0]
    full_uri = f"{image_url}?{sas_token}"
    try:
        print("-------华丽分割线--------")
        # 使用链接构建BlobClient
        source_blob_client = BlobClient.from_blob_url(full_uri)

        # 下载源 Blob
        downloaded_blob = source_blob_client.download_blob()
        image_data = downloaded_blob.readall()

        folder_name = "testFolder"  # 自定义文件夹名称
        image_name = folder_name + "/" + os.path.basename(image_url)
        # 上传图片到目标 Blob 容器
        target_blob_client = target_container_client.get_blob_client(image_name)
        target_blob_client.upload_blob(image_data, overwrite=True, content_settings=ContentSettings(content_type="image/jpeg"))
        
        print(f"图片 {image_name} 已成功上传到目标 Blob 容器。")
    except Exception as e:
        print(f"Error occurred while processing image {image_url}: {e}")