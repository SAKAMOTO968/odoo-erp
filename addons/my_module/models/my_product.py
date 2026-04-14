from odoo import models, fields

class MyProduct(models.Model):
    _name        = "my.product"
    _description = "สินค้าของฉัน"

    name        = fields.Char(string="ชื่อสินค้า", required=True)
    price       = fields.Float(string="ราคา")
    quantity    = fields.Integer(string="จำนวน")
    description = fields.Text(string="รายละเอียด")
    active      = fields.Boolean(string="ใช้งาน", default=True)