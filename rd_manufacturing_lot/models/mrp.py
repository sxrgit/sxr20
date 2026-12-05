from odoo import models, fields


class MrpProduction(models.Model):
    _inherit = "mrp.production"

    def print_barcode(self):
        xml_id = 'rd_manufacturing_lot.action_report_mrp_lot_barcode'
        docids = self.ids
        report_action = self.env.ref(xml_id).report_action(docids, config=False)
        return report_action

