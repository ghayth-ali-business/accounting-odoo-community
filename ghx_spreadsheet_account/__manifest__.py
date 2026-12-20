{'name': 'HEXolution Accounting Dashboards',
 'version': '17.0.1.0.8',
 'category': 'Accounting',
 'summary': 'Accounting dashboards in the Dashboards app of Odoo 17 Community: overview, profit and loss, '
            'balance sheet, receivables and payables, bank and cash',
 'description': '\n'
                'Spreadsheet dashboards for accounting in the Dashboards app of Odoo 17 Community Edition: '
                'the key figures of the\n'
                'year, the profit and loss by month, the balance sheet with its ratios, the receivables and '
                'payables by age and the\n'
                'bank and cash movements, all computed from the account types so that they work with any '
                'chart of accounts.\n'
                '    ',
 'sequence': 1,
 'author': 'HEXolution DX',
 'maintainer': 'HEXolution DX',
 'license': 'LGPL-3',
 'support': 'support@hex-solution.com',
 'depends': ['spreadsheet_dashboard_account'],
 'data': ['security/ir.model.access.csv', 'security/security.xml', 'data/dashboards.xml'],
 'assets': {'spreadsheet.o_spreadsheet': [('after',
                                           'spreadsheet/static/src/o_spreadsheet/o_spreadsheet.js',
                                           'ghx_spreadsheet_account/static/src/**/*.js')]},
 'website': 'https://hex-solution.com/'}
