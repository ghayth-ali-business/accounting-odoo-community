{'name': 'HEXolution Cash Forecast',
 'version': '17.0.1.0.4',
 'category': 'Accounting',
 'summary': 'Forecast the cash balance by week or month from the invoices, bills and expected payments',
 'description': '\n'
                'Cash forecast: starting from the bank and cash balance of today, the receipts and payments '
                'expected by week or\n'
                'by month from the due dates of the open customer invoices and vendor bills, the payments '
                'not yet in the bank,\n'
                'the recurring payments and the expected items entered by hand (salaries, rent, loans, '
                'taxes...).\n'
                '    ',
 'sequence': '1',
 'author': 'HEXolution DX',
 'maintainer': 'HEXolution DX',
 'license': 'LGPL-3',
 'support': 'support@hex-solution.com',
 'depends': ['account'],
 'data': ['security/ir.model.access.csv',
          'security/security.xml',
          'views/cash_forecast_item_views.xml',
          'wizard/cash_forecast_report_views.xml',
          'report/report_style.xml',
          'report/report_cash_forecast.xml'],
 'website': 'https://hex-solution.com/'}
