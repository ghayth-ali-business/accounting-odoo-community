# HEXolution Accounting Suite

GHX Accounting for Odoo 20 Community includes financial statements and daily books, bank import and reconciliation, asset depreciation, budgets, fiscal closing, payment reminders, recurring payments, currency tools, cheque printing, local vendor bill OCR and spreadsheet dashboards.

## Install

1. Add the repository root to the Odoo 20 Community add-ons path.
2. Ensure `openpyxl`, `pypdf` and `xlsxwriter` are available in Odoo's Python environment. Tesseract and its language packs enable scans and photos. Poppler (`pdftotext`, `pdftoppm`) improves extraction from text PDFs and enables OCR on scanned PDFs.
3. Configure the Odoo PDF engine and RTL assets for the languages you use.
4. Install **HEXolution Accounting Suite** (`ghx_account_accountant`). Its dependencies install the 19 other GHX add-ons.
5. Set up the company's chart of accounts, fiscal localization, journals and payment accounts. Assign the accounting roles before granting access to the app.

The suite targets fresh Odoo 20 Community databases and updates of the installed Odoo 20 suite. Data migration from Odoo 17 is outside this release's scope.

See [the parity matrix](PARITY.md) for all 20 module identities, the reference coverage and the verification results. See [attribution](ATTRIBUTION.md) for license scope and upstream credits.

## Currency symbol by language

`ghx_currency_symbol_language` is optional and is installed on its own, not by the umbrella. It makes the symbol of a currency translatable: each user sees the symbol of their language, and a printed document uses its own language. The Syrian pound comes as SYP, and ل.س in Arabic. Other symbols are translated on the currency form.

- Update `ghx_account_daily_reports` and `ghx_account_pdf_reports` to at least 20.0.1.0.9 and 20.0.2.2.12 with it. Earlier versions read the symbol in SQL and print all its translations.
- The module turns the `symbol` column of `res_currency` into a translated column. Custom SQL must not read it directly. Uninstalling restores one symbol, the English one.
- An imported file whose amounts carry a symbol is matched with the symbol of the user's language.

Maintained by HEXolution DX. Contact [support@hex-solution.com](mailto:support@hex-solution.com).
