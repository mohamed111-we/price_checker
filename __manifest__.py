# -*- coding: utf-8 -*-
{
    'name': 'Price Checker & Label Printer',
    'version': '18.0.1.0.0',
    'summary': 'Scan a barcode, check the price, and print a thermal price label (Zebra/ZPL compatible)',
    'description': """
Price Checker & Label Printer
==============================
- Scan or type a product barcode to look up its price.
- Choose between "Special Offer" or "Discount" label types.
- Print a label sized exactly for 50x30mm thermal printers (e.g. Zebra),
  using a dedicated HTML print page (window.print()) so the browser
  sends the correct paper size to the printer instead of an A4 PDF.
- A qweb-pdf report is also kept as a fallback/export option.
""",
    'category': 'Inventory/Inventory',
    'author': 'Your Company',
    'depends': ['base', 'product', 'web'],
    'data': [
        'security/ir.model.access.csv',
        'views/label_html_template.xml',
        'wizard/price_checker_wizard_views.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
