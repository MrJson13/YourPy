# -*- coding: UTF-8 -*-

# Filename : 直播源检测.py
# author by : Jasonwang

from cmath import e
import requests
 
def is_tv_live_stream_available(url):
    try:
        response = requests.get(url, timeout=5)
        return response.status_code == 200
    except requests.exceptions.RequestException:
        return False
# 打开文件
with open(r'C:\Users\waju1001\Desktop\py\示例\ipvbj.txt', 'r',encoding='utf-8') as file:
    # 逐行读取文件内容
    for line in file:
        # 去除每行末尾的换行符
        line = line.strip()
        # 使用逗号分隔每行数据
        data = line.split(',')
        # 输出分隔后的数据
        #print(data)
        for index,url in enumerate(data,start=1):
            print(url if index == 1 else '',end=' ')
            if index==2:
                # 检测直播源是否可用
                is_available = is_tv_live_stream_available(url)
                print(url,f"{'可用' if is_available else '不可用'}")  


# 示例URL，应该替换为实际的电视直播源URL
tv_stream_url = "http://example.com/live.m3u8"

# 检测直播源是否可用
is_available = is_tv_live_stream_available(tv_stream_url)
print(tv_stream_url,f"{'可用' if is_available else '不可用'}")

try:
    pass
except:
    print('出错了')
