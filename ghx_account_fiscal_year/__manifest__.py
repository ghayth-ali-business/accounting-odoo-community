# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

{
    'name': 'HEXolution Fiscal Year & Lock Date',
    'version': '17.0.1.2',
    'category': 'Accounting',
    'summary': 'Fiscal year and accounting lock-date management for Odoo 17 Community.',
    'description': 'Fiscal Year Management provides fiscal-year and accounting lock-date management for Odoo 17 Community.',
    'live_test_url': 'https://hex-solution.com/',
    'sequence': '1',
    'website': 'https://hex-solution.com/',
    'author': 'HEXolution DX',
    'maintainer': 'HEXolution DX',
    'license': 'LGPL-3',
    'support': 'support@hex-solution.com',
    'contributors': ['HEXolution DX <support@hex-solution.com>'],
    'price': 0.0,
    'currency': 'USD',
    'depends': ['account'],
    'data': [
        'security/ir.model.access.csv',
        'security/account_security.xml',
        'wizard/change_lock_date.xml',
        'views/fiscal_year.xml',
        'views/settings.xml',
    ],
    'images': [],
}
