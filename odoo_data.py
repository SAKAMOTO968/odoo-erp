import xmlrpc.client
import csv

# ข้อมูลการเชื่อมต่อ
url      = "http://localhost:8069"
db       = "myerp"
username = "admin@example.com"
password = "admin"

# เชื่อมต่อ
common  = xmlrpc.client.ServerProxy(f"{url}/xmlrpc/2/common")
uid     = common.authenticate(db, username, password, {})
if not uid:
    print("Login ไม่สำเร็จ กรุณาเช็ค username/password")
    exit()
    
print("เชื่อมต่อสำเร็จ!\n")

models  = xmlrpc.client.ServerProxy(f"{url}/xmlrpc/2/object")


# 1. ดึงข้อมูลสินค้าและสต็อก
print("รายการสินค้าและสต็อก:")
print("-" * 50)

products = models.execute_kw(
    db, uid, password,
    "product.product",
    "search_read",
    [[]],
    {"fields": ["name", "qty_available", "list_price"]}
)

for p in products:
    print(f"สินค้า : {p['name']}")
    print(f"สต็อก : {p['qty_available']} ชิ้น")
    print(f"ราคา : {p['list_price']} ฿")
    print("-" * 50)
    
# 2. ดึงข้อมูล Sales Order
print("\n รายการ Sales Order:")
print("-" * 50)

orders = models.execute_kw(
    db, uid, password,
    "sale.order",
    "search_read",
    [[]],
    {"fields": ["name", "partner_id", "amount_total", "state"]}
)

for o in orders:
    print(f"Order : {o['name']}")
    print(f"ลูกค้า : {o['partner_id'][1]}")
    print(f"ยอด : {o['amount_total']} ฿")
    print("-" * 50)
    
# 3. สร้าง Customer ใหม่ผ่าน Python
print("\n สร้าง Customer ใหม่...")

new_customer_id = models.execute_kw(
    db, uid, password,
    "res.partner",
    "create",
    [{
        "name"          : "ATLAS Co., Ltd.",
        "email"         : "ATLAS@atlas.co.th",
        "phone"         : "0807236864",
        "customer_rank" : 1
    }]
)

print(f"สร้าง Customer สำเร็จ ID: {new_customer_id}")

# 4. Export ข้อมูลสินค้าเป็น CSV
print("\n Export ข้อมูลเป็น CSV...")

with open("product_export.csv", "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(["ชื่อสินค้า", "สต็อกคงเหลือ", "ราคาขาย"])
        for p in products:
            writer.writerow([p["name"], p["qty_available"], p["list_price"]])
            
print("Export สำเร็จ! ไฟล์: products_export.csv")

print("\n เสร็จสิ้นทั้งหมด!")
