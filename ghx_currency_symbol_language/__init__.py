from . import models

from odoo.tools import sql


def post_init_hook(env):
    """ Odoo ships the Syrian pound with the symbol of the pound sterling. A symbol set by the user is kept. """
    syp = env.ref('base.SYP', raise_if_not_found=False)
    if syp and syp.with_context(lang='en_US').symbol == '£':
        syp.with_context(lang='en_US').symbol = 'SYP'


def uninstall_hook(env):
    """ Without this module the symbol is one text again: keep the English one. Odoo would keep the column translated,
    and the web client would then show everybody the symbol of the first user's language. """
    env.flush_all()
    sql.convert_column_translatable(env.cr, 'res_currency', 'symbol', 'varchar')
