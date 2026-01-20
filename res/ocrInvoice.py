import pyodbc
from tencentcloud.common import credential
from tencentcloud.common.profile.client_profile import ClientProfile
from tencentcloud.common.profile.http_profile import HttpProfile
from tencentcloud.ocr.v20181119 import ocr_client, models
import json
import time
import re
from datetime import datetime
 
def replace_url_prefix(url, old_prefix, new_prefix):
    pattern = re.compile(f'{re.escape(old_prefix)}(.*)')
    match = pattern.match(url)
    if match:
        return new_prefix + match.group(1)
    return url  # 如果没有匹配到，则返回原URL

# 配置 SQL Server 数据库连接
server = '47.109.191.47,1433'
user = 'sa'
password = 'Qwer1234,.'
database = 'SamDB'
conn = pyodbc.connect('DRIVER={ODBC Driver 17 for SQL Server};SERVER='+server+';DATABASE='+database+';UID='+user+';PWD='+ password)
cursor = conn.cursor()

# 配置腾讯云 API 凭证
secret_id = ''
secret_key = ''
cred = credential.Credential(secret_id, secret_key)
httpProfile = HttpProfile()
httpProfile.endpoint = "ocr.tencentcloudapi.com"
clientProfile = ClientProfile()
clientProfile.httpProfile = httpProfile
client = ocr_client.OcrClient(cred, "ap-guangzhou", clientProfile)

# 查询包含图片链接的列
query = "SELECT RESPONSE_ID, Belong, ImgUrl FROM Reimbursement_202502_all UNPIVOT (ImgUrl FOR Belong IN (发票1,发票2,发票3,发票4,发票5)) AS Unpvt where RESPONSE_ID='17783141';"
cursor.execute(query)
rows = cursor.fetchall()

# 记录已调用的次数和开始时间
call_count = 0
start_time = time.time()

for row in rows:
    id = row[0]
    image_url = replace_url_prefix(row[2],f"https://cdardctblobprodcn01.blob.core.chinacloudapi.cn/data-dct/prod4/SurveyResponses/156/641774/{id}/","https://nielseniqnso.blob.core.chinacloudapi.cn/202502/")

    try:
        # 检查是否达到调用频率限制
        if call_count >= 5:
            elapsed_time = time.time() - start_time
            if elapsed_time < 1:
                # 如果在 1 秒内调用了 5 次，等待剩余时间
                time.sleep(1 - elapsed_time)
            # 重置计数器和开始时间
            call_count = 0
            start_time = time.time()

        # 构造腾讯云票据识别请求
        req = models.RecognizeGeneralInvoiceRequest()
        params = {
            "ImageUrl": image_url
        }
        req.from_json_string(json.dumps(params))

        # 发送请求
        resp = client.RecognizeGeneralInvoice(req)
        result = json.loads(resp.to_json_string())

        # 定义所有可能的发票类型
        invoice_types = [
            #增值税
            'VatSpecialInvoice',
            'VatCommonInvoice',
            'VatElectronicCommonInvoice',
            'VatElectronicSpecialInvoice',
            'VatElectronicInvoiceBlockchain',
            'VatElectronicInvoiceToll',
            'VatSalesList',
            #电子发票
            'VatElectronicSpecialInvoiceFull',
            'VatElectronicInvoiceFull',
            'ElectronicFlightTicketFull',
            'ElectronicTrainTicketFull',
            #汽车票
            'BusInvoice',
            #火车票
            'TrainTicket',
            #定额发票
            'QuotaInvoice',
            #出租车
            'TaxiTicket'
        ]
        # 遍历 MixedInvoiceItems 中的每个发票项
        for invoice_item in result['MixedInvoiceItems']:
            # 提取所需的值
            type_value = invoice_item['Type']
            # 提取所需的值，这里假设需要提取发票号码,日期和金额，根据实际情况修改
            number_value=date_value=total_value= ""
            if type_value != -1: #其他发票
                for invoice_type in invoice_types:
                    # 从SingleInvoiceInfos字典中获取Invoice字典
                    invoice = invoice_item['SingleInvoiceInfos'][invoice_type]
                    if invoice:
                        number_value = invoice.get('Number', '')
                        date_value = invoice.get('Date', '')
                        if date_value!='':
                            date_value = datetime.strptime(date_value, '%Y年%m月%d日').strftime('%Y-%m-%d')
                        total_value = invoice.get('Total', '')


            # 构建创建表的SQL语句
            create_table_query = f"if not exists(select * from sysobjects where name = 'InvoiceInfo') CREATE TABLE InvoiceInfo (id varchar(50),invoice_type varchar(50),invoice_number varchar(50),ddate varchar(50),amount varchar(50))"

            # 执行创建表的SQL语句
            cursor = conn.cursor()
            cursor.execute(create_table_query)
            conn.commit()

            # 将识别结果更新到数据库中
            update_query = f"insert into InvoiceInfo(id,invoice_type,invoice_number,ddate,amount)VALUES('{id}','{type_value}','{number_value}','{date_value}','{total_value}')"
            cursor.execute(update_query)
            conn.commit()
            print(f"成功识别并更新 ID 为 {id} 的记录:{number_value},{date_value},{total_value}")

        # 增加调用次数
        call_count += 1

    except Exception as e:
        print(f"处理 ID 为 {id} 的记录时出错: {e}")

# 关闭数据库连接
cursor.close()
conn.close()

#增值税发票核验参数
# {
#   "InvoiceNo": "00480375",#发票号码，8位、20位（全电票）
#   "InvoiceDate": "2025-02-23",#开票日期（不支持当天发票查询，支持五年以内开具的发票），格式：“YYYY-MM-DD”，如：2019-12-20。
#   "InvoiceCode": null,#发票代码（10或12 位），全电发票为空。查验超过5次后当日无法再查。
#   "InvoiceKind": null,#票种类型 01:增值税专用发票， 02:货运运输业增值税专用发 票， 03:机动车销售统一发票， 04:增值税普通发票， 08:增值税电子专用发票(含全电)， 10:增值税电子普通发票(含全电)， 11:增值税普通发票(卷式)， 14:增值税电子(通行费)发 票， 15:二手车销售统一发票，16:财务发票， 32:深圳区块链发票(云南区块链因业务调整现已下线)
#   "CheckCode": "819948",#校验码后 6 位，增值税普通发票、增值税电子普通发票、增值税普通发票(卷式)、增值税电子普通发票(通行费)、全电纸质发票（增值税普通发票）、财政票据时【必填】
#   "Amount": "150",#不含税金额，增值税专用发票、增值税电子专用发票、机动车销售统一发票、二手车销售统一发票、区块链发票、财政发票时【必填】; 全电发票为价税合计(含税金额)
#   "RegionCode": null,#通用机打电子发票时【必填】
#   "SellerTaxCode": null,#销方税号，通用机打电子发票必填，区块链发票时【必填】
#   "EnableCommonElectronic": null,#是否开启通用机打电子发票，默认为关闭。
#   "EnableTodayInvoice": null#是否允许查验当日发票，默认值为false。请注意，发票从开具到录入税局需要一定的时间来更新和验证发票信息，打开后仅支持查验已成功录入到税局中的当日发票。
# }