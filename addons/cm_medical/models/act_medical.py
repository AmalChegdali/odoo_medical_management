from odoo import models, fields

class ActMedical(models.Model):
    _name = 'cm.act.medical'
    _description = 'Acte médical'

    name = fields.Char(
        string="Acte médical",
        required=True,
        help="Nom de l'acte médical"
    )

    type_id = fields.Many2one(
        'cm.act.medical.type',
        string="Type d’acte",
        required=True
    )

    patient_id = fields.Many2one(
        'cm.patient',
        string="Patient",
        required=True
    )

    appointment_id = fields.Many2one(
        'cm.appointment',
        string="Rendez-vous",
        ondelete='set null',
        help="Rendez-vous associé à cet acte médical"
    )

    date_act = fields.Datetime(
        string="Date de l’acte",
        default=fields.Datetime.now
    )

    price = fields.Monetary(
        string="Coût",
        currency_field='currency_id'
    )

    currency_id = fields.Many2one(
        'res.currency',
        default=lambda self: self.env.company.currency_id.id
    )

    notes = fields.Text(
        string="Notes médicales"
    )

    state = fields.Selection(
        [
            ('draft', 'Brouillon'),
            ('done', 'Réalisé'),
            ('cancel', 'Annulé')
        ],
        default='draft',
        string="Statut"
    )