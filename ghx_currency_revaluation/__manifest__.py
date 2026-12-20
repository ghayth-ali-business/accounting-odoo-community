{'name': 'HEXolution Currency Revaluation',
 'version': '17.0.1.0.5',
 'category': 'Accounting',
 'summary': 'Revalue the open foreign currency balances at the closing rate, with unrealized gains and '
            'losses',
 'description': '\n'
                'Restate what is open in a foreign currency at the rate of a chosen date: the unpaid '
                'customer invoices, the unpaid\n'
                'vendor bills and the balances of the accounts held in a foreign currency, such as the bank '
                'accounts.\n'
                '\n'
                'The difference with the amounts in the books is posted as one adjustment entry, on an '
                'unrealized gain account and an\n'
                'unrealized loss account, and reversed at the start of the next period: nothing is gained or '
                'lost until the invoices\n'
                'are paid. Required by IAS 21 and by most local rules at the closing of a period.\n'
                '    ',
 'sequence': '1',
 'author': 'HEXolution DX',
 'maintainer': 'HEXolution DX',
 'license': 'LGPL-3',
 'support': 'support@hex-solution.com',
 'depends': ['account', 'ghx_account_fiscal_year'],
 'data': ['security/ir.model.access.csv',
          'views/res_config_settings_views.xml',
          'wizard/currency_revaluation_views.xml',
          'views/account_move_views.xml'],
 'website': 'https://hex-solution.com/'}
