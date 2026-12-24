{
    'name': 'HEXolution Currency Symbol by Language',
    'version': '20.0.1.0.0',
    'category': 'Accounting',
    'summary': 'One currency symbol per language: SYP in English and ل.س in Arabic for the Syrian pound',
    'description': """
Odoo has one symbol per currency for all the languages. This module makes the symbol translatable, so each user, and
each printed document, shows the symbol of its own language.

The Syrian pound comes ready: SYP in every language, ل.س in Arabic. The symbol of any other currency can be translated
from the currency form, with the language button of the symbol. A currency without a translation keeps its symbol.
    """,
    'author': 'HEXolution DX',
    'maintainer': 'HEXolution DX',
    'website': 'https://hex-solution.com/',
    'support': 'support@hex-solution.com',
    'license': 'LGPL-3',
    'depends': ['base'],
    'post_init_hook': 'post_init_hook',
    'uninstall_hook': 'uninstall_hook',
}
