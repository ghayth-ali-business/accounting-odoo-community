{'name': 'HEXolution Bank Statement Import',
 'version': '17.0.2.1.1',
 'category': 'Accounting',
 'summary': 'Import the bank statements of your bank: CAMT, MT940, OFX, QIF, CSV and Excel',
 'description': '\n'
                'Import the statements your bank gives you, in the format it offers: CAMT.053 (ISO 20022), '
                'MT940 (SWIFT), OFX or\n'
                'QFX, QIF, and CSV or Excel with a map of the columns of your bank, which is kept for the '
                'next import.\n'
                '\n'
                'The journal is recognised from the account number in the file, the transactions already '
                'imported are skipped, and\n'
                'the file stays attached to the statement. The statements are then reconciled as usual.\n'
                '    ',
 'sequence': 1,
 'author': 'HEXolution DX',
 'maintainer': 'HEXolution DX',
 'license': 'LGPL-3',
 'support': 'support@hex-solution.com',
 'depends': ['account'],
 'data': ['security/ir.model.access.csv',
          'security/security.xml',
          'data/statement_import_map_data.xml',
          'views/account_statement_import_map_views.xml',
          'wizard/account_statement_import_views.xml',
          'views/account_bank_statement_views.xml',
          'views/account_journal_views.xml'],
 'website': 'https://hex-solution.com/',
 'external_dependencies': {'python': ['openpyxl']}}
