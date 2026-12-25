from odoo import Command
from odoo.exceptions import UserError
from odoo.tests import new_test_user, tagged

from odoo.addons.account.tests.common import AccountTestInvoicingCommon


@tagged('post_install', '-at_install')
class TestCurrencyRevaluation(AccountTestInvoicingCommon):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.company = cls.env.company
        cls.foreign = cls.setup_other_currency('EUR', rates=[('2026-01-01', 2.0), ('2026-01-30', 1.6)])
        cls.gain_account = cls.env['account.account'].create({
            'name': 'Unrealized Gain', 'code': 'REVGAIN', 'account_type': 'income_other',
        })
        cls.loss_account = cls.env['account.account'].create({
            'name': 'Unrealized Loss', 'code': 'REVLOSS', 'account_type': 'expense',
        })
        cls.company.write({
            'currency_reval_journal_id': cls.company_data['default_journal_misc'].id,
            'currency_reval_gain_account_id': cls.gain_account.id,
            'currency_reval_loss_account_id': cls.loss_account.id,
        })
        cls.receivable = cls.company_data['default_account_receivable']

    def _wizard(self, date='2026-01-31', **values):
        return self.env['currency.revaluation'].create({'date': date, **values})

    def _invoice(self, amount=1000.0, date='2026-01-01', move_type='out_invoice', partner=None):
        invoice = self.init_invoice(move_type, partner=partner or self.partner_a, invoice_date=date, amounts=[amount],
                                    currency=self.foreign, post=True)
        return invoice

    def _adjustment_of(self, move, account):
        return sum(move.line_ids.filtered(lambda line: line.account_id == account).mapped('balance'))

    def test_open_invoice_is_revalued_at_the_closing_rate(self):
        # 1000 EUR booked at a rate of 2.0 is worth 500, and 625 at the closing rate of 1.6
        invoice = self._invoice()
        self.assertEqual(self._adjustment_of(invoice, self.receivable), 500.0)

        wizard = self._wizard(date='2026-01-30')
        self.assertEqual(wizard.line_ids.mapped('amount_currency'), [1000.0])
        self.assertEqual(wizard.line_ids.balance, 500.0)
        self.assertEqual(wizard.line_ids.revalued, 625.0)
        self.assertEqual(wizard.adjustment, 125.0)
        self.assertEqual(wizard.line_ids.partner_id, self.partner_a)

        action = wizard.action_revalue()
        move = self.env['account.move'].browse(action['res_id'])
        self.assertEqual(move.state, 'posted')
        self.assertEqual(move.currency_reval_date, wizard.date)
        self.assertEqual(move.journal_id, self.company_data['default_journal_misc'])
        # the receivable is worth 125 more, against the unrealized gain account
        self.assertEqual(self._adjustment_of(move, self.receivable), 125.0)
        self.assertEqual(self._adjustment_of(move, self.gain_account), -125.0)
        self.assertFalse(self._adjustment_of(move, self.loss_account))
        # the adjustment is in the currency of the company: the amounts in the foreign currency do not change
        self.assertEqual(move.line_ids.mapped('currency_id'), self.company.currency_id | self.company.currency_id)
        self.assertEqual(sorted(move.line_ids.mapped('amount_currency')), [-125.0, 125.0])
        self.assertEqual(sum(move.line_ids.mapped('balance')), 0.0)

        reversal = move.reversal_move_ids
        self.assertEqual(reversal.state, 'posted')
        self.assertEqual(str(reversal.date), '2026-01-31')
        self.assertEqual(self._adjustment_of(reversal, self.receivable), -125.0)

    def test_a_bill_worth_more_at_the_closing_rate_is_a_loss(self):
        # the foreign currency gains on the company one: what is owed in it costs more
        foreign = self.setup_other_currency('GBP', rates=[('2026-01-01', 2.0), ('2026-01-30', 1.6)])
        bill = self.init_invoice('in_invoice', partner=self.partner_a, invoice_date='2026-01-01',
                                 amounts=[1000.0], currency=foreign, post=True)
        self.assertEqual(bill.amount_total_signed, -500.0)

        # 1000 GBP owed is worth 625 at the closing rate instead of the 500 in the books
        wizard = self._wizard(currency_ids=[Command.set(foreign.ids)])
        self.assertEqual(wizard.adjustment, -125.0)
        move = self.env['account.move'].browse(wizard.action_revalue()['res_id'])
        payable = self.company_data['default_account_payable']
        self.assertEqual(self._adjustment_of(move, payable), -125.0)
        self.assertEqual(self._adjustment_of(move, self.loss_account), 125.0)
        self.assertFalse(self._adjustment_of(move, self.gain_account))

    def test_paid_invoices_and_future_transactions_are_left_out(self):
        paid = self._invoice()
        self.env['account.payment.register'].with_context(
            active_model='account.move', active_ids=paid.ids,
        ).create({'payment_date': '2026-01-15', 'currency_id': self.foreign.id})._create_payments()
        # ghx_account_accountant keeps an invoice 'in payment' until the payment is matched with a statement
        self.assertFalse(paid.line_ids.filtered(
            lambda line: line.account_type == 'asset_receivable' and not line.reconciled))
        # another customer: its receivable would be a line of its own
        later = self._invoice(date='2026-02-05', partner=self.partner_b)
        open_invoice = self._invoice(amount=500.0)

        wizard = self._wizard()
        # the invoice paid before the date and the one posted after it are not revalued
        self.assertEqual(wizard.line_ids.mapped('amount_currency'), [500.0])
        self.assertFalse(wizard.line_ids.filtered(lambda line: line.partner_id == later.partner_id))

        # a payment after the revaluation date does not change what was open on that date
        self.env['account.payment.register'].with_context(
            active_model='account.move', active_ids=open_invoice.ids,
        ).create({'payment_date': '2026-02-10', 'currency_id': self.foreign.id})._create_payments()
        self.assertEqual(self._wizard().line_ids.mapped('amount_currency'), [500.0])

    def test_a_partly_paid_invoice_is_revalued_for_what_is_left(self):
        """ Only what is still owed on the date is revalued, at the closing rate, and the reversal on the next day
        gives it back: nothing is adjusted twice, and a locked period is never written into. """
        invoice = self._invoice(1000.0)
        # 400 paid on the 15th at a rate of 1.8: an exchange difference is booked on the part paid, the 600 left
        # are worth 300 in the books and 375 at the closing rate of 1.6
        self.env['res.currency.rate'].create({
            'currency_id': self.foreign.id, 'name': '2026-01-10', 'rate': 1.8, 'company_id': self.company.id})
        self.env['account.payment.register'].with_context(
            active_model='account.move', active_ids=invoice.ids,
        ).create({'payment_date': '2026-01-15', 'currency_id': self.foreign.id, 'amount': 400.0})._create_payments()
        self.assertEqual(invoice.payment_state, 'partial')
        wizard = self._wizard(currency_ids=[Command.set(self.foreign.ids)])
        line = wizard.line_ids.filtered(lambda line: line.account_id == self.receivable)
        self.assertEqual((line.amount_currency, line.balance, line.revalued, line.adjustment),
                         (600.0, 300.0, 375.0, 75.0))
        self.assertEqual(wizard.adjustment, 75.0)

        # a revaluation inside a locked period is refused, nothing is posted
        self.company.fiscalyear_lock_date = '2026-01-31'
        with self.assertRaises(UserError):
            wizard.action_revalue()
        self.assertFalse(self.env['account.move'].search([('currency_reval_date', '=', '2026-01-31')]))
        self.company.fiscalyear_lock_date = False

        wizard = self._wizard(currency_ids=[Command.set(self.foreign.ids)])
        move = self.env['account.move'].browse(wizard.action_revalue()['res_id'])
        self.assertEqual(self._adjustment_of(move, self.receivable), 75.0)
        reversal = move.reversal_move_ids
        self.assertEqual(reversal.state, 'posted')
        self.assertEqual(str(reversal.date), '2026-02-01')
        self.assertEqual(self._adjustment_of(move + reversal, self.receivable), 0.0)
        self.assertEqual(self._adjustment_of(move + reversal, self.gain_account), 0.0)
        # the period is locked afterwards: the next revaluation starts from what the books hold, the reversed
        # adjustment not counted again
        self.company.fiscalyear_lock_date = '2026-01-31'
        line = self._wizard(date='2026-02-28', currency_ids=[Command.set(self.foreign.ids)]).line_ids.filtered(
            lambda line: line.account_id == self.receivable)
        self.assertEqual((line.amount_currency, line.balance, line.adjustment), (600.0, 300.0, 75.0))

    def test_a_bank_account_in_a_foreign_currency_is_revalued(self):
        journal = self.env['account.journal'].create({
            'name': 'Foreign Bank', 'type': 'bank', 'code': 'FBNK', 'currency_id': self.foreign.id,
        })
        statement = self.env['account.bank.statement'].create({
            'name': 'Opening', 'line_ids': [Command.create({
                'journal_id': journal.id, 'date': '2026-01-02', 'payment_ref': 'Transfer',
                'amount': 800.0, 'foreign_currency_id': False,
            })],
        })
        self.assertEqual(statement.line_ids.move_id.state, 'posted')
        bank_account = journal.default_account_id
        self.assertEqual(bank_account.currency_id, self.foreign)

        wizard = self._wizard()
        bank_line = wizard.line_ids.filtered(lambda line: line.account_id == bank_account)
        # 800 EUR booked at 2.0 is worth 400, and 500 at the closing rate
        self.assertEqual(bank_line.amount_currency, 800.0)
        self.assertEqual(bank_line.balance, 400.0)
        self.assertEqual(bank_line.adjustment, 100.0)
        self.assertFalse(bank_line.partner_id)

        move = self.env['account.move'].browse(wizard.action_revalue()['res_id'])
        adjustment_line = move.line_ids.filtered(lambda line: line.account_id == bank_account)
        self.assertEqual(adjustment_line.balance, 100.0)
        # the balance of the bank account in its own currency stays the same
        self.assertEqual(adjustment_line.amount_currency, 0.0)
        self.assertEqual(adjustment_line.currency_id, self.foreign)

    def _mixed_account(self, foreign=((800.0, 400.0),), company=250.0, account_type='asset_cash'):
        """ An account without a currency of its own: amounts in the foreign one, and one in that of the company """
        account = self.env['account.account'].create({
            'name': 'Cash Box', 'code': 'REVBOX', 'account_type': account_type})
        other = self.company_data['default_account_revenue']
        lines = [(self.foreign, amount, balance) for amount, balance in foreign]
        lines.append((self.company.currency_id, company, company))
        for currency, amount, balance in lines:
            self.env['account.move'].create({
                'move_type': 'entry', 'date': '2026-01-02',
                'line_ids': [Command.create({
                    'account_id': target.id, 'currency_id': currency.id,
                    'amount_currency': sign * amount, 'balance': sign * balance,
                }) for target, sign in ((account, 1), (other, -1))],
            }).action_post()
        return account

    def test_an_account_in_several_currencies_is_revalued_when_chosen(self):
        box = self._mixed_account()
        self.assertFalse(self._wizard().line_ids, "it is left out until it is chosen")

        self.company.currency_reval_account_ids = box
        wizard = self._wizard()
        self.assertEqual(wizard.account_ids, box)
        line = wizard.line_ids
        # only the 800 EUR: 400 in the books, 500 at the closing rate; the 250 of the company currency do not count
        self.assertEqual((line.account_id, line.currency_id, line.amount_currency, line.balance, line.adjustment),
                         (box, self.foreign, 800.0, 400.0, 100.0))
        self.assertFalse(line.partner_id)

        move = self.env['account.move'].browse(wizard.action_revalue()['res_id'])
        adjustment = move.line_ids.filtered(lambda line: line.account_id == box)
        self.assertEqual((adjustment.balance, adjustment.amount_currency, adjustment.currency_id),
                         (100.0, 0.0, self.foreign))
        self.assertEqual(self._adjustment_of(move, self.gain_account), -100.0)
        self.assertEqual(self._adjustment_of(move + move.reversal_move_ids, box), 0.0)
        # after the reversal, the next revaluation starts again from the 400 in the books
        line = self._wizard(date='2026-02-28').line_ids
        self.assertEqual((line.balance, line.adjustment), (400.0, 100.0))

    def test_a_chosen_debt_worth_more_is_a_loss(self):
        debt = self._mixed_account(foreign=((-800.0, -400.0),), account_type='liability_current')
        # chosen for this revaluation only
        wizard = self._wizard(account_ids=[Command.set(debt.ids)])
        self.assertEqual(wizard.adjustment, -100.0)
        self.assertFalse(self.company.currency_reval_account_ids)
        move = self.env['account.move'].browse(wizard.action_revalue()['res_id'])
        self.assertEqual(self._adjustment_of(move, debt), -100.0)
        self.assertEqual(self._adjustment_of(move, self.loss_account), 100.0)

    def test_a_balance_is_not_adjusted_twice_without_a_reversal(self):
        self.company.currency_reval_account_ids = self._mixed_account()
        self.company.currency_reval_reverse = False
        self._wizard().action_revalue()
        # the 100 are in the books and the rate did not change
        self.assertFalse(self._wizard(date='2026-02-28').line_ids)

    def test_an_emptied_account_keeps_no_foreign_balance(self):
        # 800 EUR came in at 400 and went out at 500: nothing is left in the currency, -100 in the books
        box = self._mixed_account(foreign=((800.0, 400.0), (-800.0, -500.0)))
        line = self._wizard(account_ids=[Command.set(box.ids)]).line_ids
        self.assertEqual((line.amount_currency, line.balance, line.revalued, line.adjustment),
                         (0.0, -100.0, 0.0, 100.0))

    def test_the_same_date_is_not_revalued_twice(self):
        self._invoice()
        self._wizard().action_revalue()
        with self.assertRaises(UserError):
            self._wizard().action_revalue()
        # another date is fine
        self.assertTrue(self._wizard(date='2026-02-28').action_revalue())

    def test_nothing_to_revalue(self):
        self.init_invoice('out_invoice', partner=self.partner_a, invoice_date='2026-01-01',
                          amounts=[100.0], post=True)
        wizard = self._wizard()
        self.assertFalse(wizard.line_ids)
        with self.assertRaises(UserError):
            wizard.action_revalue()

    def test_only_the_managers_post_a_revaluation(self):
        self._invoice()
        accountant = new_test_user(self.env, login='reval_accountant',
                                   groups='base.group_user,account.group_account_user',
                                   company_id=self.company.id)
        wizard = self.env['currency.revaluation'].with_user(accountant).create({'date': '2026-01-31'})
        self.assertTrue(wizard.line_ids)
        with self.assertRaises(UserError):
            wizard.action_revalue()
