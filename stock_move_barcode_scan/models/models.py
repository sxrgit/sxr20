# -*- coding: utf-8 -*-

from odoo import models, api,_,fields
from odoo.exceptions import ValidationError

# class StockPackageLevel(models.Model):
#     _inherit = 'stock.package_level'
#
#     def action_print_package(self):
#         return self.env.ref('stock_move_barcode_scan.action_report_print_product_package_custom').report_action(self)
#
#     @api.onchange('package_id')
#     def get_check_done(self):
#         if self.package_id:
#             self.is_done = True
#
#     @api.depends('move_ids', 'move_ids.state', 'move_line_ids', 'move_line_ids.state')
#     def _compute_state(self):
#         for package_level in self:
#             if not package_level.move_ids and not package_level.move_line_ids:
#                 package_level.state = 'assigned'
#             elif not package_level.move_line_ids and package_level.move_ids.filtered(
#                     lambda m: m.state not in ('done', 'cancel')):
#                 package_level.state = 'confirmed'
#             elif package_level.move_line_ids and not package_level.move_line_ids.filtered(
#                     lambda ml: ml.state in ('done', 'cancel')):
#                 if package_level.is_fresh_package:
#                     package_level.state = 'new'
#                 elif package_level._check_move_lines_map_quant_package(package_level.package_id):
#                     package_level.state = 'assigned'
#                 else:
#                     package_level.state = 'confirmed'
#             elif package_level.move_line_ids.filtered(lambda ml: ml.state == 'done'):
#                 package_level.state = 'done'
#             elif package_level.move_line_ids.filtered(
#                     lambda ml: ml.state == 'cancel') or package_level.move_ids.filtered(lambda m: m.state == 'cancel'):
#                 package_level.state = 'cancel'
#             else:
#                 package_level.state = 'assigned'
#
#     @api.constrains('package_id')
#     def _check_duplicate_package(self):
#         for line in self:
#             parent = line.picking_id
#             packages = parent.package_level_ids.filtered_domain([("id",'!=',line.id),('package_id', '=', line.package_id.id)])
#             if packages:
#                 raise ValidationError(
#                     _("Package '%s' is already added.") % line.package_id.display_name
#                 )

class StockMove(models.Model):
    _inherit = 'stock.move'

    def action_print_label(self):
        return self.env.ref('stock_move_barcode_scan.action_report_print_product_lebel_custom').report_action(self)

    def get_package_bundle(self,qty):
        bundle = ''
        if self.product_packaging_id:
            bundle = "("+str(self.product_packaging_id.qty) + " X "+str(qty / self.product_packaging_id.qty)+")"
        return bundle


class StockPicking(models.Model):
    _inherit = 'stock.picking'

    responsible_user = fields.Many2one('res.users', string='User')