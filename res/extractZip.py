import importlib
import zipfile
import os
import glob
import re
from openpyxl import load_workbook
from azure.storage.blob import BlobServiceClient, BlobClient, ContentSettings

import pandas as pd
import pyodbc
from sqlalchemy import create_engine

def extract_zip(zip_file, extract_dir):
    with zipfile.ZipFile(zip_file, 'r') as zip_ref:
        zip_ref.extractall(extract_dir)

def process_zip_files(folder):
    """遍历文件夹中的所有 zip 文件并进行解压"""
    for root, dirs, files in os.walk(folder):
        for file in files:
            if file.endswith('.zip'):
                # 找到后缀名为 .zip 的文件
                zip_file_path = os.path.join(root, file)
                extract_dir = zip_file_path.replace(".zip","")
                # 解压到指定目录
                print(f"解压文件 {zip_file_path} to {extract_dir}")
                extract_zip(zip_file_path, extract_dir)

def list_folders(root_folder):
    """列出指定文件夹下的所有文件夹"""
    folders = []
    for item in os.listdir(root_folder):
        item_path = os.path.join(root_folder, item)
        if os.path.isdir(item_path):
            folders.append(item_path)
    return folders

def process_folders(root_folder):
    """遍历每个文件夹并进行处理"""
    folders = list_folders(root_folder)
    for folder in folders:
        print("解压后文件目录:", folder)
        # 在这里添加对文件夹的处理逻辑
        extracted_folder = os.path.abspath(folder) #转为绝对路径
        process_files(extracted_folder)

# Azure 存储连接字符串
connection_string = ""
source_container_name = "data-dct"
target_container_name = "picture"
sas_token = "sv=2018-03-28&ss=bfqt&srt=sco&sp=rwdlacup&se=2024-04-29T01:47:01Z&spr=https&sig=xE5Jo%2Bh8ouVzx08U3YJXyGL7VXYGExQGSKlU2Pit%2FN4%3D"#替换AccountKey
def process_files(folder):
    for root, dirs, files in os.walk(folder):
        for file in files:
            file_path = os.path.join(root, file)
            # 条件判断
            if file == "download.cmd":
                print("提取AccountKey的值:", file_path)
                f=open(file_path,'r')
                str=f.readlines()
                f.close()

                mystr = ' '.join(str)
                # 使用正则表达式提取AccountKey的值
                global sas_token
                sas_token = re.search(r'SET AccountKey="(.*?)"', mystr).group(1)
                sas_token = sas_token.replace("%%","%")
                print("AccountKey:", sas_token)
            if file == "files.lst":
                # 执行您需要的代码
                print("这里执行图片上传:", file_path)
                #ImgUpload(connection_string,target_container_name,file_path)
            if file.endswith('.jar'):
                # 执行您需要的代码
                print("这是jar文件:", file_path)
            if file.find("EXP_MULTI_")!= -1:
                # 执行您需要的代码
                print("执行数据入库:", file_path)
                #insert_excel_data_to_database(file_path)
def ImgUpload(connection_string,target_container_name,lstFile):
    # 初始化 BlobServiceClient
    blob_service_client = BlobServiceClient.from_connection_string(connection_string)

    # 获取目标 Blob 容器
    target_container_client = blob_service_client.get_container_client(target_container_name)
    # 定义存储分割结果的列表
    first_strings = []

    # 打开文件并逐行读取
    with open(lstFile, 'r') as file: #替换上传照片链接的lst文件
        for line in file:
            # 去除行末的换行符并检查字符串是否为空
            line = line.strip()
            if line:
                # 使用逗号分割字符串，并将第一个字符串添加到列表中
                first_string = line.split(',')[0]
                first_strings.append(first_string)
    # 输出结果
    for i,url in enumerate(first_strings):

        full_uri = f"{url}?{sas_token}"
        try:
            print("-------华丽分割线--------")
            # 使用链接构建BlobClient
            source_blob_client = BlobClient.from_blob_url(full_uri)

            # 下载源 Blob
            downloaded_blob = source_blob_client.download_blob()
            image_data = downloaded_blob.readall()

            folder_name = "testFolder"  # 自定义文件夹名称
            image_name = folder_name + "/" + os.path.basename(url)
            # 上传图片到目标 Blob 容器
            target_blob_client = target_container_client.get_blob_client(image_name)
            target_blob_client.upload_blob(image_data, overwrite=True, content_settings=ContentSettings(content_type="image/jpeg"))
            
            print(str(i+1) + f" 图片 {image_name} 已成功上传到目标 Blob 容器。")
        except Exception as e:
            print(f"Error occurred while processing image {url}: {e}")
          
def insert_excel_data_to_database(excel_file):
    # 设置数据库连接信息
    server = '192.168.101.35'
    database = 'Sam_DB'
    username = 'sa'
    password = '123456'
    # 建立数据库连接
    conn = pyodbc.connect('DRIVER={ODBC Driver 17 for SQL Server};SERVER='+server+';DATABASE='+database+';UID='+username+';PWD='+ password)
    print("---数据录入开始---")    
    # 读取Excel文件
    df = pd.read_excel(excel_file)

    # 创建一个临时表名
    temp_table_name = 'temp_table'

    # 将数据插入到临时表中
    engine = create_engine('mssql+pyodbc://'+username+':'+password+'@'+server+'/'+database+'?driver=ODBC+Driver+17+for+SQL+Server')
    df.to_sql(temp_table_name, engine, index=False, if_exists='replace')

    # 获取临时表的列名
    columns = list(df.columns)
    #print(f"{', '.join([f'[{column}] NVARCHAR(MAX)' for column in columns])}")

    # 执行创建表的SQL语句
    cursor = conn.cursor()
    cursor.execute('SELECT [deliver header list] FROM [dbo].[MappingTable]')
    values = cursor.fetchall()
    list_data = [element for tup in values for element in tup]
    conn.commit()

    # 构建创建表的SQL语句
    create_table_query = f"if not exists(select * from sysobjects where name = 'snack2024') CREATE TABLE snack2024 ({', '.join([f'[{column}] NVARCHAR(MAX)' for column in list_data])})"
    cursor.execute(create_table_query)
    conn.commit()

    cursor.execute('SELECT [DCT list] FROM [dbo].[MappingTable]')
    values1 = cursor.fetchall()
    list_data1 = [element for tup in values1 for element in tup]
    conn.commit()

    # 将临时表中的数据插入到新创建的动态表中
    insert_query = f"INSERT INTO snack2024 SELECT {', '.join([f'[{col}]' for col in list_data1])} FROM {temp_table_name}  WHERE RESPONSE_ID not in (select id1 from snack2024)"
    print(insert_query)
    cursor.execute(insert_query)
    conn.commit()
    print("---数据录入结束---")
        
    # 关闭数据库连接
    conn.close
def check_and_install_dependency(package_name):
  try:
      importlib.import_module(package_name)
      print(f"{package_name} 已安装，跳过安装步骤")
  except ImportError:
      print(f"{package_name} 未安装，开始安装...")
      try:
          import subprocess
          subprocess.check_call(["pip", "install", package_name])
          print(f"{package_name} 安装成功")
      except Exception as e:
          print(f"安装 {package_name} 出现错误：{e}")
def end():
    print("声明:本代码由JasonWang提供，若有问题请联系：junxiang.wang.consultant@nielseniq.com")
    print("声明:本代码由JasonWang提供，若有问题请联系：junxiang.wang.consultant@nielseniq.com")
    print("声明:本代码由JasonWang提供，若有问题请联系：junxiang.wang.consultant@nielseniq.com")
    print("━━━.◆.━━━\r═▂▄▄▓▄▄▂\r◢◤ █▬████▄▄▄▄◢◤\r█▄▂█ █▄███----╬\r◥█████◤\r══╩══╩═\r╬═╬\r╬═╬\r╬═╬\r╬═╬ ●/ End Of Run,GoodBye.\r╬═╬/▌\r╬═╬/")
    

if __name__ == "__main__":
    print("声明:本代码由JasonWang提供，若有问题请联系：junxiang.wang.consultant@nielseniq.com")
    print("声明:本代码由JasonWang提供，若有问题请联系：junxiang.wang.consultant@nielseniq.com")
    print("声明:本代码由JasonWang提供，若有问题请联系：junxiang.wang.consultant@nielseniq.com")
    
    # 在这里列出你需要检测的依赖
    dependencies = ['zipfile', 'os', 'glob', 're', 'pandas', 'pyodbc']
    for dependency in dependencies:
        check_and_install_dependency(dependency)
    # 指定要遍历的文件夹路径
    folder_path = r'C:/zip'  # 请替换为您要遍历的文件夹路径
    
    # 开始遍历并解压 zip 文件
    process_zip_files(folder_path)

    # 开始遍历文件夹并处理
    process_folders(folder_path)

    #代码执行结束
    end()
    