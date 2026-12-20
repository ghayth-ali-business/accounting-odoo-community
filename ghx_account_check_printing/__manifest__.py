{'name': 'HEXolution Cheque Printing',
 'version': '17.0.1.1.3',
 'category': 'Accounting',
 'summary': 'Configurable cheque formats for printing the cheques of any bank in Odoo 17 Community',
 'description': '\n'
                'Print vendor payments on the cheques of your bank: each bank journal has its cheque format, '
                'with the paper\n'
                'size and the position of the date, payee, amount, amount in words and the other fields in '
                'millimetres,\n'
                'optional payment stubs and a test print to calibrate the positions on a real cheque.\n'
                '    ',
 'sequence': '1',
 'author': 'HEXolution DX',
 'maintainer': 'HEXolution DX',
 'license': 'LGPL-3',
 'support': 'support@hex-solution.com',
 'depends': ['account_check_printing'],
 'data': ['security/ir.model.access.csv',
          'security/security.xml',
          'report/report_check.xml',
          'data/check_format_data.xml',
          'views/check_format_views.xml',
          'views/account_journal_views.xml',
          'views/res_partner_bank_views.xml'],
 'website': 'https://hex-solution.com/'}
