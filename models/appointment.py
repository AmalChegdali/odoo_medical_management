from odoo import models, fields, api


class CmAppointment(models.Model):
    _name = 'cm.appointment'
    _description = 'Rendez-vous médical'

    # -------------------------------------------------------------------------
    # INFORMATIONS GÉNÉRALES
    # -------------------------------------------------------------------------
    name = fields.Char(
        string="Objet du rendez-vous",
        required=True,
        help="Exemples : Consultation générale, Suivi diabète, Contrôle annuel..."
    )

    patient_id = fields.Many2one(
        comodel_name='cm.patient',
        string='Patient',
        required=True,
        ondelete='cascade',
        help="Patient concerné par ce rendez-vous."
    )

    state = fields.Selection(
        [
            ('draft', 'Brouillon'),
            ('confirmed', 'Confirmé'),
            ('done', 'Terminé'),
            ('cancel', 'Annulé'),
        ],
        string='Statut',
        default='draft'
    )

    priority = fields.Selection(
        [
            ('0', 'Normal'),
            ('1', 'Important'),
            ('2', 'Urgent'),
        ],
        string="Priorité",
        default='0'
    )

    is_first_visit = fields.Boolean(
        string="Première visite ?",
        help="Activez si c'est la première consultation du patient."
    )

    # -------------------------------------------------------------------------
    # DATES DU RENDEZ-VOUS
    # -------------------------------------------------------------------------
    date_start = fields.Datetime(
        string="Début",
        help="Date et heure de début du rendez-vous."
    )

    date_end = fields.Datetime(
        string="Fin",
        help="Date et heure de fin du rendez-vous."
    )

    # -------------------------------------------------------------------------
    # NOTES ET DESCRIPTION
    # -------------------------------------------------------------------------
    notes_internal = fields.Text(
        string="Notes internes",
        help="Notes internes visibles uniquement par le personnel médical."
    )

    description_html = fields.Html(
        string="Description détaillée (HTML)",
        help="Compte-rendu détaillé ou description HTML du rendez-vous."
    )

    # -------------------------------------------------------------------------
    # FRAIS & DEVISE
    # -------------------------------------------------------------------------
    fee = fields.Monetary(
        string="Frais de consultation",
        currency_field='currency_id'
    )

    currency_id = fields.Many2one(
        'res.currency',
        string='Devise',
        default=lambda self: self.env.company.currency_id.id
    )

    # -------------------------------------------------------------------------
    # DOCUMENTS JOINTS
    # -------------------------------------------------------------------------
    document = fields.Binary(
        string="Document joint",
        help="Ordonnances, analyses, documents PDF, etc."
    )

    image = fields.Image(
        string="Image associée",
        help="Radio, photo médicale, scan, etc."
    )

    # -------------------------------------------------------------------------
    # RELATIONS
    # -------------------------------------------------------------------------
    act_medical_ids = fields.One2many(
        comodel_name='cm.act.medical',
        inverse_name='appointment_id',
        string='Actes médicaux'
    )

    # -------------------------------------------------------------------------
    # BUSINESS METHODS (ACTIONS BOUTONS)
    # -------------------------------------------------------------------------
    def action_confirm(self):
        """Passer le rendez-vous à l'état 'Confirmé'."""
        for rec in self:
            rec.state = 'confirmed'

    def action_done(self):
        """Marquer le rendez-vous comme terminé."""
        for rec in self:
            rec.state = 'done'

    def action_cancel(self):
        """Annuler le rendez-vous."""
        for rec in self:
            rec.state = 'cancel'
