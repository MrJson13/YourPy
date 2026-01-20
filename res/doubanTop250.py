import re
import requests     # 发请求
from lxml import etree  # 解析html
import pandas as pd  # 存取csv
from urllib.parse import urljoin    # url处理

page_url='https://movie.douban.com/top250' #https://movie.douban.com/top250?start=25&filter=
headers= {
    'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9',
    'accept-language': 'zh-CN,zh;q=0.9,en;q=0.8',
    'pragma': 'no-cache',
    'cache-control': 'no-cache',
    'upgrade-insecure-requests': '1',
    'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 13_2_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/13.0.3 Mobile/15E148 Safari/604.1',
}

page_source = requests.get(page_url, headers=headers).text

tree = etree.HTML(page_source)
# 获得数据所在的标签
lis = tree.xpath("//ol[@class='grid_view']/li")

movie_names=[]
urls=[]
scores=[]
star_people_nums=[]
directors=[]
actors=[]
years=[]
countrys=[]
types=[]
one_evaluates=[]
def get_movie_info():
    # 循环标签获得电影信息
    for li in lis:
        url = extract_first(page_source,".//div[@class='hd']/a/@href").strip()    # 链接
        urls.append(url)

        movie_name = "".join(li.xpath(".//div[@class='hd']/a//text()"))  # 电影名字
        movie_name = re.sub("\s+", "", movie_name)
        movie_names.append(movie_name)

        score = extract_first(page_source,".//span[@class='rating_num']/text()").strip()  # 评分
        scores.append(score)

        star_people_num = extract_first(page_source,".//div[@class='star']/span[4]/text()").strip()   # 评价人数
        star_people_num = re.search("\d+", star_people_num).group()
        star_people_nums.append(star_people_num)

        one_evaluate = extract_first(page_source,".//p[@class='quote']/span/text()").strip()  # 一句话评价
        one_evaluates.append(one_evaluate)

        info = "".join(li.xpath(".//div[@class='bd']/p/text()")).strip()   # 电影信息：导演、主演、年份、国家、类型
        infos = info.split("\n")
        director = infos[0].split("\xa0\xa0\xa0")[0]  # 导演
        actor = None
        try:
            actor = infos[0].split("\xa0\xa0\xa0")[1]   # 主演
        except:
            # 只有导演，没有主演的（比如 第3页 窃听风暴）
            pass
        actors.append(actor)
        directors.append(director)

        info_sub = re.sub("\s+", "", infos[1])
        info_subs = info_sub.split("/")
        if len(info_subs) == 3:
            year = info_subs[0]     # 年份
            country = info_subs[1]      # 国家
            type = info_subs[2]     # 类型

            years.append(year)
            countrys.append(country)
            types.append(type)
        elif len(info_subs) == 4:
            year = str(info_subs[0]) + "/" + str(info_subs[1])  # 年份
            country = info_subs[2]  # 国家
            type = info_subs[3]  # 类型

            years.append(year)
            countrys.append(country)
            types.append(type)
        else:
            print(f"!!!!未匹配上规则!!!! 电影名称={movie_name}", infos)
def extract_first(html_content, xpath_expression):
    from lxml import etree
    tree = etree.HTML(html_content)
    elements = tree.xpath(xpath_expression)
    if elements:
        return elements[0].strip()
    else:
        return None
def save_to_csv(csv_name):
    """
    数据保存到csv
    @param csv_name: csv文件名字
    @return:
    """
    df = pd.DataFrame()  # 初始化一个DataFrame对象

    df['电影名字'] = movie_names
    df['电影链接'] = urls
    df['评分'] = scores
    df['评分人数'] = star_people_nums
    df['导演'] = directors
    df['主演'] = actors
    df['年份'] = years
    df['国家'] = countrys
    df['类型'] = types
    df['一句话评价'] = one_evaluates
    df.to_csv(csv_name, encoding='utf8', index=False)  # 将数据保存到csv文件
    print("保存文件成功", csv_name)


if __name__=="__main__":
    get_movie_info()
    print('*'*50)
    for m in movie_names:
        print(m)
    save_to_csv('dbtop25.csv')    


