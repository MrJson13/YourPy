import requests
import json
 
# 将双色球的结果整理一下，类似彩票站的走势图。
def zhengli(original_string,num=34):
    #num是用来控制重复次数的，红球33个需要写成34，篮球16个需要写成17，测试出来的，不知道为什么
    numbers = list(map(int, original_string.split(',')))
    result = []
    for i in range(1, num):
        if i in numbers:
            result.append(i)
        else:
            result.append('')
    #为了省事用CSV文件格式整理的，进行分割
    result_string = ','.join(map(str, result))
    return result_string
 
#福彩官方网站的可以直接GET获取结果，参数也可以修改一次性获取全部，获取的结果是个JSON的
#先临时获取几条信息，可以通过返回信息的code字段，获取到所有记录的总数，然后一次将所有结果都获取到
lishi_num = 5
fucaiurl = f'https://www.cwl.gov.cn/cwl_admin/front/cwlkj/search/kjxx/findDrawNotice?name=ssq&pageNo=1&pageSize={lishi_num}&systemType=PC'
response = requests.get(fucaiurl)
data = json.loads(response.content)
lishi_num = data['total']
#通过获取到所有彩票信息条目重新获取数据
fucaiurl = f'https://www.cwl.gov.cn/cwl_admin/front/cwlkj/search/kjxx/findDrawNotice?name=ssq&pageNo=1&pageSize={lishi_num}&systemType=PC'
response = requests.get(fucaiurl)
lishi_shuju =response.text
#可选将结果保存到文本中
# with open(f'{lishi_num}.txt', 'w',encoding='utf8') as file:
#     file.write(lishi_shuju)
#将整理后的数据写入csv中，
with open('fucai_shuangseqiu.csv', 'w',encoding='utf8') as file1:
    data = json.loads(lishi_shuju)
    for result in data['result']:
        print(result['code']+','+ result['red'] +','+result['blue'])
        red1 = zhengli(result['red'])
        blue1 =zhengli(result['blue'],num=17)
        ff =result['code']+','+ red1 +','+blue1+'\n'
        file1.write(ff)