import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

# Outlook 邮箱设置
outlook_smtp_server = 'smtp-mail.outlook.com'
outlook_smtp_port = 587
sender_email = 'junxiang.wang.consultant@nielseniq.com'  # 替换为你的 Outlook 邮箱
sender_password = 'P@ssword202508721'  # 替换为你的邮箱密码

# 收件人和邮件内容
recipient_email = '1261887442@qq.com'  # 收件人邮箱
subject = 'Test Email from Python'
body = 'This is a test email sent from Python using Outlook SMTP.'

# 创建邮件内容
msg = MIMEMultipart()
msg['From'] = sender_email
msg['To'] = recipient_email
msg['Subject'] = subject

# 邮件正文内容
msg.attach(MIMEText(body, 'plain'))

# 发送邮件
try:
    # 连接到 Outlook SMTP 服务器
    server = smtplib.SMTP(outlook_smtp_server, outlook_smtp_port)
    server.starttls()  # 启动 TLS 加密
    server.login(sender_email, sender_password)  # 登录

    # 发送邮件
    text = msg.as_string()
    server.sendmail(sender_email, recipient_email, text)
    
    print("邮件发送成功！")

except Exception as e:
    print(f"发送邮件时发生错误: {e}")

finally:
    server.quit()  # 关闭连接
