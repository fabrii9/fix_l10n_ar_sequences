from odoo import api, fields, models, _
from odoo.exceptions import UserError


class AccountJournal(models.Model):
    _inherit = 'account.journal'

    l10n_ar_sequence_ids = fields.One2many(
        'l10n_ar.journal.sequence',
        'journal_id',
        string='Secuencias AFIP',
        help='Secuencias por tipo de documento para comprobantes de venta argentinos.',
    )

    def action_create_afip_sequences(self):
        """Genera secuencias para todos los tipos de documento argentinos disponibles en este diario.
        Detecta el último número usado en Odoo para arrancar desde ahí."""
        self.ensure_one()
        if not self.l10n_latam_use_documents or self.company_id.account_fiscal_country_id.code != 'AR':
            raise UserError(_('Este diario no usa documentos o no es de Argentina.'))

        # Regex que permite capturar correctamente el número final en formatos tipo "FA-A 00003-00001860"
        # Usamos .* greedy para que prefix1 tome todo hasta el último grupo de dígitos.
        if not self.sequence_override_regex:
            self.sequence_override_regex = r'^(?P<prefix1>.*)(?P<seq>\d+)$'

        # Obtener tipos de documento de venta argentinos
        doc_types = self.env['l10n_latam.document.type'].search([
            '|', ('country_id.code', '=', 'AR'), ('country_id', '=', False),
        ])

        created = 0
        for doc_type in doc_types:
            # Verificar si ya existe
            existing = self.l10n_ar_sequence_ids.filtered(lambda s: s.document_type_id == doc_type)
            if existing:
                continue

            prefix = f"{doc_type.doc_code_prefix} {self.l10n_ar_afip_pos_number:05d}-"

            # Detectar último número usado en Odoo para este diario + tipo de documento
            last_move = self.env['account.move'].search([
                ('journal_id', '=', self.id),
                ('l10n_latam_document_type_id', '=', doc_type.id),
                ('move_type', 'in', ['out_invoice', 'out_refund']),
                ('name', '!=', '/'),
            ], order='sequence_number desc', limit=1)

            next_number = last_move.sequence_number + 1 if last_move else 1

            seq_vals = {
                'name': f'{doc_type.name} - {self.name} (PV {self.l10n_ar_afip_pos_number:05d})',
                'implementation': 'no_gap',
                'prefix': prefix,
                'padding': 8,
                'number_increment': 1,
                'number_next_actual': next_number,
                'company_id': self.company_id.id,
            }
            sequence = self.env['ir.sequence'].create(seq_vals)

            self.env['l10n_ar.journal.sequence'].create({
                'journal_id': self.id,
                'document_type_id': doc_type.id,
                'sequence_id': sequence.id,
            })
            created += 1

        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': _('Secuencias creadas'),
                'message': _('Se crearon %s secuencias nuevas.', created),
                'sticky': False,
                'type': 'success',
            }
        }
