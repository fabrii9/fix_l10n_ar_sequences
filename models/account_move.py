from odoo import models


class AccountMove(models.Model):
    _inherit = 'account.move'

    def _set_next_sequence(self):
        """Override para usar secuencias configuradas en el diario cuando están disponibles."""
        if (
            self.company_id.account_fiscal_country_id.code == 'AR'
            and self.journal_id.l10n_latam_use_documents
            and self.l10n_latam_document_type_id
            and self.journal_id.l10n_ar_sequence_ids
        ):
            seq_config = self.journal_id.l10n_ar_sequence_ids.filtered(
                lambda s: s.document_type_id == self.l10n_latam_document_type_id
            )
            if seq_config.sequence_id:
                # Consumimos el siguiente número de la secuencia configurada
                next_name = seq_config.sequence_id.next_by_id()
                self.name = next_name
                # Forzamos recomputación de los campos técnicos de secuencia
                self._compute_split_sequence()
                return
        # Si no hay secuencia configurada, comportamiento nativo de Odoo 18
        return super()._set_next_sequence()
