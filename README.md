# Odoo ERP Learning Project

โปรเจกต์ฝึกการใช้งานระบบ ERP ด้วย Odoo 17 + Python

## Stack
- Odoo 17 (Docker)
- PostgreSQL 15
- Python 3.13
- pandas, psycopg2, xmlrpc

## Scripts
| ไฟล์ | คำอธิบาย |
|---|---|
| odoo_connect.py | เชื่อมต่อ Odoo ด้วย XML-RPC |
| odoo_data.py | ดึงข้อมูลสินค้า, Sales Order, สร้าง Customer |
| odoo_analysis.py | วิเคราะห์ข้อมูลด้วย Pandas |
| odoo_email_report.py | ส่ง Report ทาง Email อัตโนมัติ |
| odoo_sql.py | Query ตรงจาก PostgreSQL |

## Custom Module
- `addons/my_module` — โมดูลสินค้าแบบ Custom

## Setup
```bash
docker compose up -d
python -m venv venv_odoo
venv_odoo\Scripts\activate
pip install pandas openpyxl psycopg2-binary
```