MOVED_XMLIDS = ('report_journal_entries', 'action_report_journal_entries')


def pre_init_hook(env):
    """Install the new report on the existing records and retain their old IDs."""
    model_data = env['ir.model.data']
    legacy = model_data.search([
        ('module', '=', 'ghx_account_pdf_reports'), ('name', 'in', MOVED_XMLIDS),
    ])
    aliases = []
    for entry in legacy:
        record = env[entry.model].browse(entry.res_id).exists()
        if record:
            aliases.append({
                'xml_id': f'ghx_print_journal_entry.{entry.name}',
                'record': record,
                'noupdate': False,
            })
    model_data._update_xmlids(aliases)
    # Keep lookups by the old module prefix after its next data-file cleanup.
    legacy.write({'noupdate': True})
