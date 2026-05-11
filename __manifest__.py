{
    'name': 'Secuencias AFIP Editables',
    'version': '1.0',
    'category': 'Accounting/Localizations/Argentina',
    'summary': 'Permite gestionar secuencias de facturas AFIP por tipo de documento desde el diario contable',
    'description': """
        En Odoo 18 la localización argentina ya no expone secuencias editables para facturas.
        Este módulo agrega secuencias por Diario + Tipo de Documento, visibles desde
        Ajustes > Técnico > Secuencias e identificadores > Secuencias.

        Características:
        - Botón en el diario para generar secuencias AFIP automáticamente.
        - Lista de secuencias por tipo de documento dentro del diario.
        - Al validar facturas, si existe secuencia configurada se usa en lugar del cálculo automático.
        - Posibilidad de editar el próximo número (number_next_actual) cuando hay desfasajes con AFIP.
    """,
    'author': 'Mundolimpio',
    'depends': ['account', 'l10n_ar', 'l10n_latam_invoice_document'],
    'data': [
        'security/ir.model.access.csv',
        'views/account_journal_views.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}
