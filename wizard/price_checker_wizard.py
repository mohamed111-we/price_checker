# -*- coding: utf-8 -*-
from odoo import models, fields, api


class PriceCheckerWizard(models.TransientModel):
    _name = 'price.checker.wizard'
    _description = 'Price Checker Wizard'

    barcode = fields.Char(string="Barcode", required=True)

    product_tmpl_id = fields.Many2one(
        'product.template', string='Product Name',
        compute='_compute_product_data', store=True, readonly=True
    )
    list_price = fields.Float(
        string='Sales Price',
        compute='_compute_product_data', store=True, readonly=True
    )
    is_invisible = fields.Boolean(
        compute='_compute_product_data', store=True
    )

    label_type = fields.Selection([
        ('special_offer', 'Special Offer'),
        ('discount', 'Discount'),
    ], string='Label Type', default='special_offer')

    discount_percentage = fields.Float(string='Discount %')

    new_price = fields.Float(
        string='New Price', compute='_compute_new_price', store=True
    )

    @api.depends('barcode')
    def _compute_product_data(self):
        for rec in self:
            product = False
            if rec.barcode:
                product = self.env['product.product'].search(
                    [('barcode', '=', rec.barcode)], limit=1
                )
            if product:
                rec.is_invisible = True
                rec.product_tmpl_id = product.product_tmpl_id.id
                rec.list_price = product.list_price
            else:
                rec.is_invisible = False
                rec.product_tmpl_id = False
                rec.list_price = 0.0

    @api.depends('list_price', 'discount_percentage', 'label_type')
    def _compute_new_price(self):
        for rec in self:
            if rec.label_type == 'discount' and rec.discount_percentage > 0:
                rec.new_price = rec.list_price - (
                    rec.list_price * rec.discount_percentage / 100
                )
            else:
                rec.new_price = rec.list_price

    def action_print_label(self):
        """Open a dedicated HTML page sized to the label and trigger the
        browser's print dialog directly (window.print()), instead of
        generating an A4 PDF through wkhtmltopdf. This is what lets
        thermal label printers (e.g. Zebra) receive the correct paper
        size (50x30mm)."""
        self.ensure_one()
        return {
            'type': 'ir.actions.act_url',
            'url': '/price_checker/print_label/%s' % self.id,
            'target': 'new',
        }

