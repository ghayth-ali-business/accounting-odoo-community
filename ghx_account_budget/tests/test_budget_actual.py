from odoo import Command, fields
from odoo.addons.account.tests.common import AccountTestInvoicingCommon
from odoo.tests import tagged


@tagged('post_install', '-at_install')
class TestBudgetActual(AccountTestInvoicingCommon):
    def test_multi_plan_budget_actual(self):
        company = self.env.company
        plan_model = self.env['account.analytic.plan']
        primary_plan, _other_plans = plan_model._get_all_plans()
        secondary_plan = plan_model.create({'name': 'Program'})
        primary, secondary, remainder = self.env['account.analytic.account'].create([
            {'name': 'Main', 'plan_id': primary_plan.id, 'company_id': company.id},
            {'name': 'Program A', 'plan_id': secondary_plan.id, 'company_id': company.id},
            {'name': 'Program B', 'plan_id': secondary_plan.id, 'company_id': company.id},
        ])
        expense = self.company_data['default_account_expense']
        income = self.company_data['default_account_revenue']
        journal = self.company_data['default_journal_misc']
        date = fields.Date.today()
        position = self.env['account.budget.post'].create({
            'name': 'Expense',
            'account_ids': [Command.set(expense.ids)],
        })
        budget = self.env['crossovered.budget'].create({
            'name': 'Analytic plans',
            'date_from': date,
            'date_to': date,
            'crossovered_budget_line': [
                Command.create({
                    'analytic_account_id': analytic_account.id,
                    'general_budget_id': position.id,
                    'date_from': date,
                    'date_to': date,
                    'planned_amount': -100,
                })
                for analytic_account in (primary, secondary, remainder,
                                         self.env['account.analytic.account'])
            ],
        })
        move = self.env['account.move'].create({
            'journal_id': journal.id,
            'date': date,
            'line_ids': [
                Command.create({
                    'name': 'Expense',
                    'account_id': expense.id,
                    'debit': 100,
                    'analytic_distribution': {
                        f'{primary.id},{secondary.id}': 40,
                        f'{primary.id},{remainder.id}': 60,
                    },
                }),
                Command.create({
                    'name': 'Offset',
                    'account_id': income.id,
                    'credit': 100,
                }),
            ],
        })
        lines = budget.crossovered_budget_line
        self.assertEqual(lines.mapped('practical_amount'), [0.0] * 4)
        move.action_post()
        lines.invalidate_recordset(['practical_amount'])
        self.assertEqual(lines.mapped('practical_amount'), [-100.0, -40.0, -60.0, -100.0])
