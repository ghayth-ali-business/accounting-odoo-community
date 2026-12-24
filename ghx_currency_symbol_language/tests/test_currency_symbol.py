from odoo.tests import TransactionCase, tagged
from odoo.tools import format_amount


@tagged('post_install', '-at_install')
class TestCurrencySymbol(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.env['res.lang']._activate_lang('en_US')
        cls.env['res.lang']._activate_lang('ar_001')
        cls.env['res.lang']._activate_lang('fr_FR')
        cls.env['ir.module.module'].search([('name', '=', 'ghx_currency_symbol_language')])._update_translations(
            ['ar_001', 'fr_FR'])
        cls.syp = cls.env.ref('base.SYP')
        cls.usd = cls.env.ref('base.USD')
        (cls.syp + cls.usd).active = True

    def _web_symbol(self, currency, lang):
        """ The symbol the web client receives when a user of the language opens it """
        return self.env['res.currency'].with_context(lang=lang).get_all_currencies()[currency.id]['symbol']

    def test_syrian_pound_in_each_language(self):
        for lang, symbol in (('en_US', 'SYP'), ('ar_001', 'ل.س'), ('fr_FR', 'SYP'), (None, 'SYP')):
            with self.subTest(lang=lang):
                self.assertEqual(self.syp.with_context(lang=lang).symbol, symbol)
                self.assertEqual(self._web_symbol(self.syp, lang), symbol)
                self.assertEqual(self._web_symbol(self.usd, lang), '$')

    def test_printed_amounts(self):
        for lang, symbol in (('en_US', 'SYP'), ('ar_001', 'ل.س')):
            with self.subTest(lang=lang):
                env = self.env(context={'lang': lang})
                currency = self.syp.with_env(env)
                self.assertIn(symbol, format_amount(env, 1500, currency))
                self.assertIn(symbol, env['ir.qweb.field.monetary'].value_to_html(
                    1500, {'display_currency': currency}))

    def test_other_values_are_the_standard_ones(self):
        values = self.env['res.currency'].with_context(lang='ar_001').get_all_currencies()[self.syp.id]
        self.assertEqual(values, {
            'name': 'SYP', 'symbol': 'ل.س', 'position': self.syp.position, 'digits': [69, self.syp.decimal_places],
        })

    def test_a_changed_symbol_is_shown_at_once(self):
        self._web_symbol(self.usd, 'ar_001')
        self._web_symbol(self.usd, 'en_US')
        self.usd.with_context(lang='ar_001').symbol = 'د.أ'
        self.assertEqual(self._web_symbol(self.usd, 'ar_001'), 'د.أ')
        self.assertEqual(self._web_symbol(self.usd, 'en_US'), '$')
        self.usd.update_field_translations('symbol', {'ar_001': 'دولار'})
        self.assertEqual(self._web_symbol(self.usd, 'ar_001'), 'دولار')
        self.usd.with_context(lang='en_US').symbol = 'US$'
        self.assertEqual(self._web_symbol(self.usd, 'en_US'), 'US$')
        self.assertEqual(self._web_symbol(self.usd, 'ar_001'), 'دولار')
