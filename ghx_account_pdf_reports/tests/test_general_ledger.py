from odoo.tests import tagged

from odoo.addons.account.tests.common import AccountTestInvoicingCommon


@tagged('post_install', '-at_install')
class TestGeneralLedger(AccountTestInvoicingCommon):

    def _ledger(self, **vals):
        wizard = self.env['account.report.general.ledger'].create(vals)
        wizard_context = dict(active_model=wizard._name, active_id=wizard.id, active_ids=wizard.ids)
        action = wizard.with_context(**wizard_context).check_report()
        context = dict(wizard_context, **(action.get('context') or {}))
        values = self.env['report.' + action['report_name']].with_context(**context)._get_report_values(
            context.get('active_ids'), action['data'])
        return {account['code']: account for account in values['Accounts']}

    def test_running_balance(self):
        for date, amount in (('2025-01-10', 100.0), ('2025-02-05', 200.0), ('2025-02-20', 50.0)):
            self.init_invoice('out_invoice', partner=self.partner_a, amounts=[amount], taxes=[],
                              invoice_date=date, post=True)
        receivable = self.partner_a.property_account_receivable_id

        ledger = self._ledger(date_from='2025-02-01', date_to='2025-02-28', initial_balance=True)
        account = ledger[receivable.code]
        self.assertEqual([line['lname'] for line in account['move_lines']][0], 'Initial Balance')
        # each line carries the balance of the account after it, from the initial balance on
        self.assertEqual([line['balance'] for line in account['move_lines']], [100.0, 300.0, 350.0])
        self.assertEqual((account['debit'], account['credit'], account['balance']), (350.0, 0.0, 350.0))

        ledger = self._ledger(date_from='2025-02-01', date_to='2025-02-28', initial_balance=False)
        self.assertEqual([line['balance'] for line in ledger[receivable.code]['move_lines']], [200.0, 250.0])

    def test_currency_symbol_of_the_language(self):
        """ The symbol of a currency can be translated: the ledger shows the one of the language it is printed in """
        self.env['res.lang']._activate_lang('ar_001')
        currency = self.env['res.currency'].create({'name': 'XSY', 'symbol': 'XSY'})
        currency.with_context(lang='ar_001').symbol = 'ل.س'
        self.env['res.currency.rate'].create({'currency_id': currency.id, 'name': '2025-01-01', 'rate': 150.0})
        self.init_invoice('out_invoice', partner=self.partner_a, amounts=[1500.0], taxes=[],
                          invoice_date='2025-02-05', post=True, currency=currency)
        receivable = self.partner_a.property_account_receivable_id
        for lang in ('en_US', 'ar_001'):
            with self.subTest(lang=lang):
                self.env = self.env(context=dict(self.env.context, lang=lang))
                account = self._ledger(date_from='2025-02-01', date_to='2025-02-28')[receivable.code]
                self.assertEqual({line['currency_code'] for line in account['move_lines'] if line['amount_currency']},
                                 {currency.with_context(lang=lang).symbol})
