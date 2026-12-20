# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

{
    'name': 'HEXolution Budget Management',
    'author': 'HEXolution DX',
    'category': 'Accounting',
    'version': '17.0.1.1',
    'description': """Account Budgets provides budget management features for Odoo 17 Community accounting.""",
    'summary': 'Budget management features for Odoo 17 Community accounting.',
    'sequence': 10,
    'website': 'https://hex-solution.com/',
    'maintainer': 'HEXolution DX',
    'support': 'support@hex-solution.com',
    'contributors': ['HEXolution DX <support@hex-solution.com>'],
    'depends': ['account'],
    'license': 'LGPL-3',
    'price': 0.0,
    'currency': 'USD',
    'data': [
        'security/ir.model.access.csv',
        'security/account_budget_security.xml',
        'views/account_analytic_account_views.xml',
        'views/account_budget_views.xml',
        'views/res_config_settings_views.xml',
    ],
    "images": [],
    'demo': [],
}
