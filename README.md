# GHX Accounting 17

GHX Accounting is maintained by HEXolution DX for Odoo 17 Community. The
suite provides general ledger and financial PDFs, asset depreciation,
budgets, recurring payments, fiscal-year tools, bank and cash books,
and customer follow-up. It includes bank statement imports and reconciliation,
cash forecasting, cheque printing, currency rate updates and revaluation,
PDF journal vouchers, and accounting spreadsheet dashboards.

## Install

1. Add this checkout to the addons path of an Odoo 17 Community instance.
2. Install the `openpyxl` Python dependency in the Odoo environment.
3. Restart Odoo and update the Apps list.
4. Install GHX Accounting, technical name `ghx_account_accountant`.
   It installs the eighteen supporting GHX accounting modules.
5. Configure the company's chart, fiscal settings, journals and
   accounting permissions before entering or importing transactions.

Review scheduled actions and outgoing mail settings before enabling
recurring payments and customer reminders. Currency updates use manual
mode by default. Review company-specific provider and fallback settings
before enabling scheduled updates.

## Upgrade

Back up the database and filestore together, update the checkout, and
test the update with the matching Odoo 17 Community revision in a copy
of the database. Upgrade through the GHX Accounting umbrella and update
all installed GHX modules in that run. Install the journal voucher module
as part of the same suite upgrade so it can transfer the two legacy report
XML IDs before Odoo cleans up omitted data. Verify report bindings and
customizations against the upgraded copy before rolling out.

## Scope

Vendor bill OCR is available in the Accounting 20 product. Country-specific
accounting setup remains an administrator responsibility.

See [ATTRIBUTION.md](ATTRIBUTION.md) and [NOTICE](NOTICE) for license
scope. Report suspected security issues privately to support@hex-solution.com.
