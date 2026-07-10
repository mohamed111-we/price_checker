# -*- coding: utf-8 -*-
from odoo import http
from odoo.http import request


class PriceCheckerController(http.Controller):

    @http.route('/price_checker/print_label/<int:wizard_id>', type='http', auth='user')
    def print_label(self, wizard_id, **kwargs):
        wizard = request.env['price.checker.wizard'].browse(wizard_id)
        if not wizard.exists():
            return request.not_found()

        html = request.env['ir.qweb']._render(
            'price_checker.label_html_template',
            {'doc': wizard}
        )
        return request.make_response(
            html,
            headers=[('Content-Type', 'text/html; charset=utf-8')]
        )
