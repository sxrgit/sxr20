# -*- coding: utf-8 -*-

from odoo import models, fields, api


class AccountMove(models.Model):
    _inherit = 'account.move'

    amount_due_percent = fields.Float("% Due",default=0)

    @api.model
    def read_group(self, domain, fields, groupby, offset=0, limit=None, orderby=False, lazy=True):
        """
        This is a hack to allow us to correctly calculate the average price.
        """
        set_fields = set(fields)
        res = super().read_group(domain, list(set_fields), groupby, offset, limit, orderby, lazy)
        for data in res:
            data['amount_due_percent'] = (data['amount_residual_signed'] / data['amount_total_in_currency_signed'])*100
        return res


class AccountPaymentRegister(models.TransientModel):
    _inherit = 'account.payment.register'

    def action_create_payments(self):
        res = super().action_create_payments()
        move_id = self.line_ids.mapped("move_id")
        for move in move_id:
            move.amount_due_percent = (move.amount_residual / move.amount_total)*100
        return res

