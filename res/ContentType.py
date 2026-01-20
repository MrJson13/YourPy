import os
from azure.storage.blob import BlobServiceClient, BlobClient, ContainerClient,ContentSettings
from urllib.parse import urlparse
import datetime
import pandas as pd

# 目标存储账户信息
destination_connection_string = ""
destination_container_name = "picture"
# 创建目标 BlobServiceClient
destination_blob_service_client = BlobServiceClient.from_connection_string(destination_connection_string)

def get_properties(blob_service_client: BlobServiceClient, container_name, blob_name):
    blob_client = blob_service_client.get_blob_client(container=container_name, blob = blob_name)

    properties = blob_client.get_blob_properties()

    # print(f"Blob type: {properties.blob_type}")
    # print(f"Blob size: {properties.size}")
    print(f"Content type: {properties.content_settings.content_type}")
    # print(f"Content language: {properties.content_settings.content_language}")
    return properties.content_settings.content_type

def set_properties(blob_service_client: BlobServiceClient, container_name, blob_name):
    blob_client = blob_service_client.get_blob_client(container=container_name, blob = blob_name)

    # Get the existing blob properties
    properties = blob_client.get_blob_properties()

    # Set the content_type and content_language headers, and populate the remaining headers from the existing properties
    blob_headers = ContentSettings(content_type="image/jpeg",
                                   content_encoding=properties.content_settings.content_encoding,
                                   content_disposition=properties.content_settings.content_disposition,
                                   cache_control=properties.content_settings.cache_control,
                                   content_md5=properties.content_settings.content_md5)
    
    blob_client.set_http_headers(blob_headers)
def get_bloblist(blob_service_client: BlobServiceClient, container_name, prefix):
    # 获取容器客户端
    container_client = blob_service_client.get_container_client(container_name)
    #prefix = "16143827"

    # 遍历容器中的所有 Blob
    print(f"Listing blobs in container: {container_name}")
    blob_list = container_client.list_blobs(name_starts_with=prefix)
    #blob_list = container_client.list_blobs()
    num = 0
    for blob in blob_list:
        #print('-'*30)
        #print(f"Blob name: {blob.name}")
        ctype = get_properties(destination_blob_service_client,destination_container_name,blob.name)
        if ctype!='image/jpeg':
            set_properties(destination_blob_service_client,destination_container_name,blob.name)
            num += 1
            print(num)
        #get_properties(destination_blob_service_client,destination_container_name,blob.name)
    print(f"---更新了{num}个图片类型---")
def end():
    print("声明:本代码由JasonWang提供，若有问题请联系：junxiang.wang.consultant@nielseniq.com")
    print("━━━.◆.━━━")
    print("═▂▄▄▓▄▄▂")
    print("◢◤ █▬████▄▄▄▄◢◤")
    print("█▄▂█ █▄███----╬")
    print("▜███████▛")
    print("══╩══╩═")
    print("╬═╬")
    print("╬═╬")
    print("╬═╬")
    print("╬═╬")
    print("╬═╬ ●/ End Of Run,GoodBye.")
    print("╬═╬/▌")
    print("╬═╬/")
    print("声明:本代码由JasonWang提供，若有问题请联系：junxiang.wang.consultant@nielseniq.com")
if __name__=="__main__":
    t=datetime.datetime.now()
    fmt_time = t.strftime("%Y-%m-%d %H:%M:%S")
    print(f"---Start!---{fmt_time}")
    excel_file_path = 'ResponseID.xlsx'
    df = pd.read_excel(excel_file_path)
    for index, row in df.iterrows():
        for cell in row:
            if pd.notna(cell):
                get_bloblist(destination_blob_service_client,destination_container_name,cell)
    t2=datetime.datetime.now()
    fmt_time = t2.strftime("%Y-%m-%d %H:%M:%S")
    print(f"---Complete!---{fmt_time}")
    #代码执行结束
    end()
