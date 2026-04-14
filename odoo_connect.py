import xmlrpc.client

# ข้อมูลการเชื่อมต่อ
url      = "http://localhost:8069"
db       = "myerp"
username = "admin@example.com"
password = "admin"

# เชื่อมต่อ
common = xmlrpc.client.ServerProxy(f"{url}/xmlrpc/2/common")
uid    = common.authenticate(db, username, password, {})

models = xmlrpc.client.ServerProxy(f"{url}/xmlrpc/2/object")

print(f"✅ เชื่อมต่อสำเร็จ! User ID: {uid}")