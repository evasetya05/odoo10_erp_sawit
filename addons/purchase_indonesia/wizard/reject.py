# -*- coding: utf-8 -*-
##############################################################################
#
#    OpenERP, Open Source Management Solution
#    Copyright (C) 2013 CodUP (<http://codup.com>).
#
#    This program is free software: you can redistribute it and/or modify
#    it under the terms of the GNU Affero General Public License as
#    published by the Free Software Foundation, either version 3 of the
#    License, or (at your option) any later version.
#
#    This program is distributed in the hope that it will be useful,
#    but WITHOUT ANY WARRANTY; without even the implied warranty of
#    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#    GNU Affero General Public License for more details.
#
#    You should have received a copy of the GNU Affero General Public License
#    along with this program.  If not, see <http://www.gnu.org/licenses/>.
#
##############################################################################

from openerp import models, fields, api, netsvc

class QuotationComparisonForm(models.TransientModel):

    _name = 'quotation.comparison.form.reject'
    _description = 'Reject Request'

    reject_reason = fields.Text('Reject Reason', required=True)

    @api.multi
    def reject_request(self):
        if self.env.context.get('active_id'):
            reject_reason = self.reject_reason
            self.env['quotation.comparison.form'].browse(self.env.context['active_id']).write({'reject_reason': reject_reason})
            qcf = self.env['quotation.comparison.form']
            qcf.browse(self.env.context['active_id']).action_reject()
        return {'type': 'ir.actions.act_window_close'}

class PurchaseRequestReject(models.TransientModel):

    _name = 'purchase.request.reject'
    _description = 'Reject Request'

    reject_reason = fields.Text('Reject Reason', required=True)

    @api.multi
    def reject_request(self):
        if self.env.context.get('active_id'):
            reject_reason = self.reject_reason
            self.env['purchase.request'].browse(self.env.context['active_id']).write({'reject_reason': reject_reason})
            purchase_request = self.env['purchase.request']
            purchase_request.browse(self.env.context['active_id']).button_rejected()
        return {'type': 'ir.actions.act_window_close'}