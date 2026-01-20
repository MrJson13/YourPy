import requests
from lxml import etree
import datetime
import math
import os

import zhdate
from zhdate import ZhDate

def get_date():
    t=datetime.datetime.now()
    # 获取今天是星期几
    weekday = datetime.datetime.now().weekday()
    formatted_time = t.strftime("今天是%Y年%m月%d日")

    # 如果想要得到星期几的名称，可以使用以下映射
    weekdays = ['星期一', '星期二', '星期三', '星期四', '星期五', '星期六', '星期日']
    print(formatted_time,f"{weekdays[weekday]}")

    now = datetime.datetime.now()
    enumWeekend = {6: "日", 0: "一", 1: "二", 2: "三", 3: "四", 4: "五", 5: "六"}
    周末 = 5 - now.weekday()
    劳动节 = math.ceil((datetime.datetime(now.year, 5, 1).timestamp() - now.timestamp()) / 86400)
    中秋节 = ZhDate(now.year, 8, 15).to_datetime().toordinal() - now.toordinal()
    国庆节 = math.ceil((datetime.datetime(now.year, 10, 1).timestamp() - now.timestamp()) / 86400)
    元旦 = math.ceil((datetime.datetime(now.year + 1, 1, 1).timestamp() - now.timestamp()) / 86400)
    除夕 = ZhDate(now.year, 1, 1).to_datetime().toordinal() - now.toordinal()
    端午节 = ZhDate(now.year, 5, 5).to_datetime().toordinal() - now.toordinal()
    if 除夕 <= -3 :
        除夕 = ZhDate(now.year+1, 1, 1).to_datetime().toordinal() - now.toordinal()
    strBase = f"今天是{now.year}年{now.month}月{now.day}日，{zhdate.ZhDate.from_datetime(now)}，星期{enumWeekend[now.weekday()]}，大家"
    if now.hour < 9:
        strBase += """早上"""
    elif now.hour < 12:
        strBase += """上午"""
    elif now.hour < 13:
        strBase += """中午"""
    elif now.hour < 18:
        strBase += """下午"""
    elif now.hour < 24:
        strBase += """晚上"""

    strBase += f"""好，工作再累，一定不要忘记走动走动哦！有事没事起身去茶水间，去厕所，去廊道走走。别老在工位上坐着，身体是革命的本钱！"""
    print(strBase)
    # print(f"""距离周六还有""", 周末, "天")
    # print(f"""劳动节已经过了 {abs(劳动)} 天""" if 劳动 < 0 else f"距离劳动节还有 {劳动} 天")
    # print(f"""中秋已经过了 {abs(中秋)} 天""" if 中秋 < 0 else f"距离中秋节还有 {中秋} 天")
    # print(f"""国庆已经过了 {abs(国庆)} 天""" if 国庆 < 0 else f"距离国庆节还有 {国庆} 天")
    # print(f"""元旦已经过了 {abs(元旦)} 天""" if 元旦 < 0 else f"距离元旦还有 {元旦} 天")
    # print(f"""除夕已经过了 {abs(除夕)} 天""" if 除夕 < 0 else f"距离除夕还有 {除夕} 天")

    lst = {'周末': 周末,
           '劳动节': 劳动节,
           '中秋节': 中秋节,
           '国庆节': 国庆节,
           '元旦': 元旦,
           '端午节': 端午节,
           '除夕': 除夕}
    his = []
    for item in sorted(lst.items(), key=lambda s: s[1]):
        if item[1] >= 0:
            print(f"距离{item[0]}还有 {item[1]} 天")
        else:
            his.append(f"{item[0]}已经过了 {abs(item[1])} 天")
    for item in his:
        print(item)

    

def get_url():
    # 发送HTTP请求并获取HTML内容
    url = 'https://www.duitang.com/category/?cat=wallpaper&sub=%E6%83%85%E4%BE%A3%E5%A3%81%E7%BA%B8&sub2=%E5%8F%AF%E7%88%B1%E5%A3%81%E7%BA%B8&name=%E6%83%85%E4%BE%A3%E5%A3%81%E7%BA%B8'  # 替换为你要请求的网址
    response = requests.get(url)
    html_content = response.content

    # 解析HTML内容
    tree = etree.HTML(html_content)

    # 提取div文本
    div_text = tree.xpath("//div[@class='mbpho']/a/img/@data-rootid")
    print("Title:")
    for text in div_text:
        print(text)

    # 提取img的src地址
    img_src = tree.xpath("//div[@class='mbpho']/a/img/@src")
    print("Img的src地址:")
    for src in img_src:
        print(src)
def end():
    print("声明:本代码由JasonWang提供，若有问题请联系：junxiang.wang.consultant@nielseniq.com")
    print("声明:本代码由JasonWang提供，若有问题请联系：junxiang.wang.consultant@nielseniq.com")
    print("声明:本代码由JasonWang提供，若有问题请联系：junxiang.wang.consultant@nielseniq.com")
    print("━━━.◆.━━━\r═▂▄▄▓▄▄▂\r◢◤ █▬████▄▄▄▄◢◤\r█▄▂█ █▄███----╬\r◥█████◤\r══╩══╩═\r╬═╬\r╬═╬\r╬═╬\r╬═╬ ●/ End Of Run,GoodBye.\r╬═╬/▌\r╬═╬/")

if __name__=="__main__":

    #调用方法
    get_date()
    get_url()
    end()

    