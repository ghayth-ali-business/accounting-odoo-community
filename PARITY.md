# Accounting parity by upstream version

This inventory compares the Odoo Mates Accounting archives 17.0.2.2.8 and
20.0.1.7.8 with GHX Accounting 17 and 20. Feature presence reflects module
source and dependencies. Runtime results are tracked separately.

| Feature | Upstream 17 | GHX 17 | Upstream 20 | GHX 20 |
| --- | --- | --- | --- | --- |
| Accounting menus and workflows | Suite | Suite | Suite | Suite |
| Financial reporting and PDFs | PDF reports | PDF reports | PDF reports | PDF reports |
| Assets and depreciation | Asset | Asset | Asset | Asset |
| Budgets and actuals | Budget | Budget | Budget | Budget |
| Fiscal years and lock dates | Fiscal year | Fiscal year | Fiscal year | Fiscal year |
| Recurring payments | Recurring payments | Recurring payments | Recurring payments | Recurring payments |
| Day, cash and bank books | Daily reports | Daily reports | Daily reports | Daily reports |
| Statements and payment reminders | Follow-up | Follow-up | Follow-up | Follow-up |
| Bank statement import | Dedicated module | Dedicated module | Dedicated module | Dedicated module |
| Dedicated bank reconciliation UI | Dedicated module | Dedicated module | Dedicated module | Dedicated module |
| Cash forecast | Dedicated module | Dedicated module | Dedicated module | Dedicated module |
| Configurable cheque printing | Dedicated module | Dedicated module | Dedicated module | Dedicated module |
| Currency rate updates | Dedicated module | Dedicated module | Dedicated module | Dedicated module |
| Currency revaluation | Dedicated module | Dedicated module | Dedicated module | Dedicated module |
| Journal entry vouchers | Dedicated module | Dedicated module | Dedicated module | Dedicated module |
| Accounting spreadsheet dashboard | Dedicated module | Dedicated module | Dedicated module | Dedicated module |
| Asset spreadsheet dashboard | Dedicated module | Dedicated module | Dedicated module | Dedicated module |
| Budget spreadsheet dashboard | Dedicated module | Dedicated module | Dedicated module | Dedicated module |
| Follow-up spreadsheet dashboard | Dedicated module | Dedicated module | Dedicated module | Dedicated module |
| Vendor bill OCR | — | — | Dedicated module | Dedicated module |

GHX 17 preserves the eight technical names from the earlier upstream
17.0.2.0.2 baseline and adds the eleven services from upstream
17.0.2.2.8. Where both versions ship a service, each implementation uses
its corresponding Odoo Community API. Odoo 20 carries the additional OCR service.
