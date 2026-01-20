# -*- coding: UTF-8 -*-

# Filename : SMTP发送邮件.py
# author by : Jasonwang

import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

# 配置SMTP服务器和端口
smtp_server = 'smtp.163.com'  # 网易163邮箱SMTP服务器地址
smtp_port = 465  # SMTP端口号，通常是465或994用于SSL/TLS加密
smtp_user = 'jasonwang432363@163.com'  # 你的网易163邮箱地址
smtp_password = 'EMSMTCTYBBJMNMGW' #'432363jason'  # 你的网易163邮箱密码（或者是授权码:EMSMTCTYBBJMNMGW）

# 配置发件人、收件人和邮件主题
from_email = 'jasonwang432363@163.com'  # 发件人邮箱地址
to_email = ['1261887442@qq.com','junxiang.wang.consultant@nielseniq.com']  # 收件人邮箱地址

subject = 'Welcome to python,say Hello World'  # 邮件主题

# 创建邮件内容
body = '''
<table style="width: 100%; max-width: 600px; margin: auto; border-collapse: collapse;font-family:Microsoft Yahei;">
    <tr>
        <td style="background-color: #191970; color: white; padding: 20px; text-align: center;">
            <h1>Microsoft Azure 在线技术公开课：Fundamentals</h1>
        </td>
    </tr>
    <tr>
        <td style="padding: 20px; background-color: #f9f9f9;">
            <h2>尊敬的尼尔森用户，你好:</h2>
            <p>通过 Microsoft Learn 免费参加 Microsoft Azure 在线技术公开课，调整技能并掌握所需工具，以便在 AI 支持的世界中保持良好发展势头。参加我们举办的“Azure 基础知识”活动，培养对基础云概念的了解，并探索各种云模型、服务类型和责任共担。了解如何在 Azure 云生态系统以及本地、混合和多云环境中管理支出、优化成本、增强安全性并维护合规性。</p>
            <p>完成此培训后，你将有资格以 50% 的折扣参加“Microsoft Azure 基础知识”认证考试。</p>
            <p>你将有机会：</p>
            <ul>
                <li>深入了解一般云概念和 Azure 基础结构，最大限度地利用云服务。</li>
                <li>了解如何使用 Azure 核心服务（包括计算、存储和网络）为云基础结构奠定坚实基础。</li>
                <li>探索如何使用 Azure 管理功能来帮助保持控制力、增强安全性、优化成本并提高云运营的整体效率。</li>
                <li>与 Microsoft 专家聊天 - 就云模型和基础结构提出问题并获得解答。</li>
            </ul>
            <p>有关更多详细信息，请联系我.</p>
            <p>
            Best Regards <br/>
            <strong>Junxiang Wang, DA CN-ChengDu</strong><br/>
            Mobile: 158-8211-3635<br/>
            Email: junxiang.wang.consultant@nielseniq.com<br/>
            </p>
        </td>
    </tr>
    <tr>
        <td style="background-color: #191970; color: white; padding: 10px; text-align: center;">
            <p>欲买桂花同载酒，终不似，少年游</p>
        </td>
    </tr>
</table>
'''
# 不积跬步，无以至千里；不积小流，无以成江海。

# 创建MIME对象
msg = MIMEMultipart()
msg['From'] = from_email
#msg['To'] = to_email
msg['Subject'] = subject

# 添加邮件正文
msg.attach(MIMEText(body, 'html', 'utf-8'))

try:
    # 连接到SMTP服务器
    server = smtplib.SMTP_SSL(smtp_server, smtp_port)
    server.login(smtp_user, smtp_password)  # 登录SMTP服务器
    # 发送邮件
    server.sendmail(from_email, to_email, msg.as_string())
    print('Email sent successfully!')
except Exception as e:
    print(f'Failed to send email: {e}')
finally:
    server.quit()  # 关闭连接
