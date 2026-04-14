import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

import psycopg2
import pandas as pd

# เชื่อมต่อ PostgreSQL
conn = psycopg2.connect(
    host     = "127.0.0.1",
    port     = 5433,
    database = "myerp",
    user     = "odoo",
    password = "odoo"
)

print("✅ เชื่อมต่อ PostgreSQL สำเร็จ!\n")

cursor = conn.cursor()

# 1. ดูตารางทั้งหมดใน Database
cursor.execute("""
    SELECT table_name
    FROM information_schema.tables
    WHERE table_schema = 'public'
    ORDER BY table_name
""")

tables = cursor.fetchall()
print(f"จำนวนตารางทั้งหมด: {len(tables)} ตาราง")
print("ตัวอย่างตาราง:")
for t in tables[:10]:
    print(f"  - {t[0]}")

# 2. ดึงข้อมูล Sales Orders
cursor.execute("""
    SELECT
        so.name         AS order_name,
        rp.name         AS customer,
        so.amount_total AS total,
        so.state        AS status,
        so.date_order   AS order_date
    FROM sale_order so
    JOIN res_partner rp ON so.partner_id = rp.id
    ORDER BY so.date_order DESC
""")

orders = cursor.fetchall()
df_orders = pd.DataFrame(orders, columns=[
    "Order", "ลูกค้า", "ยอดรวม", "สถานะ", "วันที่"
])
print("\n📋 Sales Orders:")
print(df_orders)

# 3. ดึงข้อมูลสต็อกสินค้า
cursor.execute("""
    SELECT
        pt.name         AS product_name,
        sq.quantity     AS stock,
        pt.list_price   AS price
    FROM stock_quant sq
    JOIN product_product pp ON sq.product_id = pp.id
    JOIN product_template pt ON pp.product_tmpl_id = pt.id
    WHERE sq.location_id IN (
        SELECT id FROM stock_location
        WHERE usage = 'internal'
    )
""")

products = cursor.fetchall()
df_products = pd.DataFrame(products, columns=[
    "สินค้า", "สต็อก", "ราคา"
])
print("\n📦 สต็อกสินค้า:")
print(df_products)

# 4. ยอดขายรวมแยกตามลูกค้า
cursor.execute("""
    SELECT
        rp.name              AS customer,
        COUNT(so.id)         AS total_orders,
        SUM(so.amount_total) AS total_amount
    FROM sale_order so
    JOIN res_partner rp ON so.partner_id = rp.id
    GROUP BY rp.name
    ORDER BY total_amount DESC
""")

summary = cursor.fetchall()
df_summary = pd.DataFrame(summary, columns=[
    "ลูกค้า", "จำนวน Orders", "ยอดรวม"
])
print("\n💰 ยอดขายแยกตามลูกค้า:")
print(df_summary)

# 5. Export ทั้งหมดเป็น Excel
with pd.ExcelWriter("odoo_sql_report.xlsx", engine="openpyxl") as writer:
    df_orders.to_excel(writer, sheet_name="Sales Orders", index=False)
    df_products.to_excel(writer, sheet_name="สต็อกสินค้า", index=False)
    df_summary.to_excel(writer, sheet_name="ยอดขายตามลูกค้า", index=False)

print("\n✅ Export Excel สำเร็จ! ไฟล์: odoo_sql_report.xlsx")
print("\n🎉 เสร็จสิ้นทั้งหมด!")

cursor.close()
conn.close()