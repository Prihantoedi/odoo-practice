from odoo import models, fields, api
from odoo.exceptions import AccessError, UserError

class PurchaseRequest(models.Model):
    _name = 'purchase.request'
    _description = 'Employee Purchase Request'

    name = fields.Char(
        string='Request Reference',
        required=True,
        default='New'
    )

    employee_id = fields.Many2one(
        'hr.employee',
        string='Employee'
    )

    # product_name = fields.Char(
    #     string='Product Name',
    #     required=True
    # )

    # quantity = fields.Float(
    #     string='Quantity',
    #     default=1.0
    # )

    # estimated_price = fields.Float(
    #     string='Estimated Price'
    # )

    reason = fields.Text(
        string='Reason'
    )

    state = fields.Selection(
        [
            ('draft', 'Draft'),
            ('submitted', 'Submitted'),
            ('approved', 'Approved'),
            ('rejected', 'Rejected')
        ],
        string='Status',
        default='draft',
        required=True
    )

    # product_id = fields.Many2one(
    #     'product.product',
    #     string="Product",
    #     required=True
    # )

    vendor_id = fields.Many2one(
        'res.partner',
        string='Vendor',
        domain=[('supplier_rank', '>', 0)]
    )

    purchase_order_id = fields.Many2one(
        'purchase.order',
        string='Request for Quotation',
        readonly=True
    )

    line_ids = fields.One2many(
        'purchase.request.line',
        'request_id',
        string='Products'
    )

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if not vals.get('name') or vals.get('name') == 'New':
                vals['name'] = self.env['ir.sequence'].next_by_code(
                    'purchase.request'
                )


        return super().create(vals_list)


    def action_submit(self):
        for record in self:
            if record.state == 'draft':
                record.state = 'submitted'

    def action_reject(self):
        if not self.env.user.has_group(
        'employee_purchase_request.group_purchase_request_manager'
        ):
            raise AccessError(
                'Only Purchase Request Manager can reject requests.'
            )

        for record in self:
            if record.state == 'submitted':
                record.state = 'rejected'

    # def action_approve(self):
    #     if not self.env.user.has_group(
    #         'employee_purchase_request.group_purchase_request_manager'
    #     ):
    #         raise AccessError(
    #             'Only Purchase Request Manager can approve requests.'
    #         )

    #     for record in self:
    #         if record.state != 'submitted':
    #             continue

    #         if not record.vendor_id:
    #             raise UserError(
    #                 'Please select a vendor before approving this request.'
    #             )

    #         # Prevent duplicate RFQ creation
    #         if not record.purchase_order_id:

    #             purchase_order = self.env['purchase.order'].create({
    #                 'partner_id': record.vendor_id.id,
    #                 'origin': record.name,
    #                 'order_line': [
    #                     (0, 0, {
    #                         'product_id': record.product_id.id,
    #                         'name': record.product_id.display_name,
    #                         'product_qty': record.quantity,
    #                         'product_uom_id': record.product_id.uom_id.id,
    #                         'price_unit': record.estimated_price,
    #                         'date_planned': fields.Datetime.now(),
    #                     })
    #                 ]
    #             })

    #             record.purchase_order_id = purchase_order.id

    #         record.state = 'approved'

    def action_approve(self):
        if not self.env.user.has_group(
            'employee_purchase_request.group_purchase_request_manager'
        ):
            raise AccessError(
                'Only Purchase Request Manager can approve requests.'
            )

        for record in self:
            if record.state != 'submitted':
                continue

            if not record.vendor_id:
                raise UserError(
                    'Please select a vendor before approving this request.'
                )

            if not record.line_ids:
                raise UserError(
                    'Please add at least one product before approving this request.'
                )

            if not record.purchase_order_id:

                order_lines = []

                for line in record.line_ids:
                    if line.quantity <= 0:
                        raise UserError(
                            'Product quantity must be greater than zero.'
                        )

                    order_lines.append((0, 0, {
                        'product_id': line.product_id.id,
                        'name': line.product_id.display_name,
                        'product_qty': line.quantity,
                        'product_uom_id': line.product_id.uom_id.id,
                        'price_unit': line.estimated_price,
                        'date_planned': fields.Datetime.now(),
                    }))

                purchase_order = self.env['purchase.order'].create({
                    'partner_id': record.vendor_id.id,
                    'origin': record.name,
                    'order_line': order_lines,
                })

                record.purchase_order_id = purchase_order.id

            record.state = 'approved'


    def action_view_purchase_order(self):
        self.ensure_one()

        return {
            'type': 'ir.actions.act_window',
            'name': 'Request for Quotation',
            'res_model': 'purchase.order',
            'view_mode': 'form',
            'res_id': self.purchase_order_id.id,
            'target': 'current',
        }