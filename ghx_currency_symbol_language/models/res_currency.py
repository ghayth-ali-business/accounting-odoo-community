from odoo import api, fields, models
from odoo.tools import frozendict


class ResCurrency(models.Model):
    _inherit = 'res.currency'

    symbol = fields.Char(translate=True)

    @api.model
    @api.ormcache('self.env.lang', cache='stable')
    def get_all_currencies(self):
        """ The web client formats the amounts with these symbols, and the standard method keeps one answer for all the
        languages. """
        return frozendict({
            currency_id: dict(values, symbol=self.sudo().browse(currency_id).symbol)
            for currency_id, values in super().get_all_currencies().items()
        })
