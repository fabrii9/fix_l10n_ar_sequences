from odoo import api, fields, models


class L10nArJournalSequence(models.Model):
    _name = 'l10n_ar.journal.sequence'
    _description = 'Secuencia AFIP por Diario y Tipo de Documento'
    _order = 'journal_id, document_type_id'

    journal_id = fields.Many2one(
        'account.journal',
        string='Diario',
        required=True,
        ondelete='cascade',
    )
    document_type_id = fields.Many2one(
        'l10n_latam.document.type',
        string='Tipo de Documento',
        required=True,
        domain="[('country_id.code', '=', 'AR')]",
    )
    sequence_id = fields.Many2one(
        'ir.sequence',
        string='Secuencia',
        required=True,
        ondelete='restrict',
    )

    _sql_constraints = [
        (
            'unique_journal_doc_type',
            'UNIQUE(journal_id, document_type_id)',
            'Solo puede existir una secuencia por diario y tipo de documento.',
        ),
    ]
