from odoo import models, fields


class Company(models.Model):
    _inherit = "res.company"

    pan_no = fields.Char()
    tan_no = fields.Char()
