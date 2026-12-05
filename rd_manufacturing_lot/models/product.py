from odoo import models, fields


class Product(models.Model):
    _inherit = "product.product"

    pcs_in_box = fields.Char()
    pcs_in_packet = fields.Char()