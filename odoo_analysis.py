import pandas as pd
import xmlrpc.client

url         = "http://localhost:8069"
db          = "myerp"
username    = "admin@example.com"
password    = "admin"

common  = xmlrpc.client.ServerProxy(f"{url}/xmlrpc/2/common")
uid     = common.authenticate(db, username, password, {})
models  = xmlrpc.client.ServerProxy(f"{url}/xmlrpc/2/object")

print("เชื่อมต่อสำเร็จ!\n")

# 1. ดึงข้อมูล Sales Orders
orders = models.execute_kw(
    db, uid, password,
    "sale.order",
    "search_read",
    [[]],
    {"fields": ["name", "partner_id", "amount_total", "state", "date_order"]}
)

df_orders = pd.DataFrame(orders)
df_orders["partner_name"] = df_orders["partner_id"].apply(lambda x: x[1])
df_orders = df_orders.drop(columns=["partner_id"])

print("ข้อมูล Sales Orders:")
print(df_orders[["name", "partner_name", "amount_total", "state"]])
print()

# 2. ยอดขายรวมทั้งหมด
total_sales = df_orders["amount_total"].sum()
print(f"ยอดขายรวมทั้งหมด : {total_sales:,.2f} ฿")

# 3. ยอดขายแยกตามลูกค้า
print("\n ยอดขายแยกตามลูกค้า")
df_by_customer = df_orders.groupby("partner_name")["amount_total"].sum().reset_index()
df_by_customer.columns = ["ลูกค้า", "ยอดขาย"]
print(df_by_customer)

# 4. ดึงข้อมูลสินค้า
products = models.execute_kw(
    db, uid, password,
    "product.product",
    "search_read",
    [[]],
    {"fields": ["name", "qty_available", "list_price"]}
)

df_products = pd.DataFrame(products)
print("\n สต็อกสินค้าทั้งหมด:")
print(df_products[["name", "qty_available", "list_price"]])

# 5. Export เป็น Excel
with pd.ExcelWriter("odoo_report.xlsx", engine="openpyxl") as writer:
    df_orders[["name", "partner_name", "amount_total", "state"]].to_excel(
        writer, sheet_name="Sales Orders", index=False
    )
    df_by_customer.to_excel(
        writer, sheet_name="ยอดขายตามลูกค้า", index=False
    )
    df_products[["name", "qty_available", "list_price"]].to_excel(
        writer, sheet_name="สินค้า", index=False
    )
    
print("\n Export เป็น Excel สำเร็จ! ไฟล์: odoo_report.xlsx")
print("\n วิเคราะห์ข้อมูลเสร็จสิ้น!")
