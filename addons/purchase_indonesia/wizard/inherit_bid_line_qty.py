# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from openerp import models, fields, api, exceptions
import openerp.addons.decimal_precision as dp

class bid_line_qty(models.TransientModel):
    _inherit = "bid.line.qty"
    _description = "Change Bid line quantity"

    @api.multi
    def change_qty(self):
        active_ids = self.env.context.get('active_ids', [])
        data = self[0]
        self.env['purchase.order.line'].browse(active_ids).write({'quantity_tendered': data.qty,
                                                                   'trigger_state': True})
        return {'type': 'ir.actions.act_window_close'}
