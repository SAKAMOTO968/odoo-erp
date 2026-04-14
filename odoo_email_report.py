import pandas as pd
import xmlrpc.client
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders

# ตั้งค่า Email
EMAIL_SENDER    = "monthontham123@gmail.com"
EMAIL_PASSWORD  = "pacu ufxj hinr scdw"
EMAIL_RECEIVER  = "sosider45@gmail.com"

# เชื่อมต่อ Odoo
url         = "http://localhost:8069"
db          = "myerp"
username    = "admin@example.com"
password    = "admin"

common = xmlrpc.client.ServerProxy(f"{url}/xmlrpc/2/common")
uid    = common.authenticate(db, username, password, {})
models = xmlrpc.client.ServerProxy(f"{url}/xmlrpc/2/object")

print("เชื่อมต่อ Odoo สำเร็จ!\n")

# ดึงข้อมูลและสร้าง Report
orders = models.execute_kw(
    db, uid, password,
    "sale.order",
    "search_read",
    [[]],
    {"fields": ["name", "partner_id", "amount_total", "state"]}
)

df_orders = pd.DataFrame(orders)
df_orders["partner_name"] = df_orders["partner_id"].apply(lambda x: x[1])

total_sales = df_orders["amount_total"].sum()

# Export Excel
df_orders[["name", "partner_name", "amount_total", "state"]].to_excel(
    "report.xlsx", index=False
)

print("สร้าง Report สำเร็จ!\n")

# ส่ง Email
msg = MIMEMultipart()
msg["From"]     = EMAIL_SENDER
msg["To"]       = EMAIL_RECEIVER
msg["Subject"]  = "Odoo Sales Report"

body = f""" 
สวัสดีครับ

รายงานยอดขายประจำวัน:
- จำนวน Orders : {len(df_orders)} รายการ
- ยอดขายรวม    : {total_sales:,.2f} ฿

กรุณาดูรายละเอียดในไฟล์แนบนะครับ
"""

msg.attach(MIMEText(body, "plain"))

# แนบไฟล์ Excel
with open("report.xlsx", "rb") as f:
    attachment = MIMEBase("application", "octet-stream")
    attachment.set_payload(f.read())
    encoders.encode_base64(attachment)
    attachment.add_header(
        "Content-Disposition",
        "attachment; filename=report.xlsx"
    )
    msg.attach(attachment)
    
# ส่ง Email ผ่าน Gmail
try:
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(EMAIL_SENDER, EMAIL_PASSWORD)
        server.sendmail(EMAIL_SENDER, EMAIL_RECEIVER, msg.as_string())
    print(f"ส่ง Email ไปที่ {EMAIL_RECEIVER} สำเร็จ!")
except Exception as e:
    print(f"ส่ง Email ไม่สำเร็จ: {e}")
