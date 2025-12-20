from odoo import models, fields, api
from datetime import date


class CmPatient(models.Model):
    _name = 'cm.patient'
    _description = 'Patient'
    _order = "name asc, age desc"       # Tri : nom ASC, puis âge DESC
    _rec_name = "display_name"          # Nom affiché dans les listes

    # -------------------------------------------------------------------------
    # CHAMPS DE BASE
    # -------------------------------------------------------------------------
    name = fields.Char('Nom complet', required=True)
    patient_ref = fields.Char('Référence Patient')

    date_of_birth = fields.Date("Date de naissance")

    gender = fields.Selection(
        [
            ('male', 'Homme'),
            ('female', 'Femme'),
            ('other', 'Autre')
        ],
        string='Sexe'
    )

    phone = fields.Char('Téléphone')
    email = fields.Char('Email')

    active = fields.Boolean('Actif', default=True)

    # -------------------------------------------------------------------------
    # PIÈCES JOINTES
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
    # CHAMPS CALCULÉS
    # -------------------------------------------------------------------------
    age = fields.Integer(
        string="Âge",
        compute="_compute_age",
        store=True
    )

    display_name = fields.Char(
        string="Nom complet affiché",
        compute="_compute_display_name",
        store=True
    )

    # -------------------------------------------------------------------------
    # RELATIONS
    # -------------------------------------------------------------------------
    appointment_ids = fields.One2many(
        comodel_name='cm.appointment',
        inverse_name='patient_id',
        string='Rendez-vous'
    )

    act_medical_ids = fields.One2many(
        comodel_name='cm.act.medical',
        inverse_name='patient_id',
        string='Actes médicaux'
    )

    # -------------------------------------------------------------------------
    # COMPUTE METHODS
    # -------------------------------------------------------------------------
    @api.depends('date_of_birth')
    def _compute_age(self):
        """Calcule l'âge automatiquement à partir de la date de naissance."""
        today = date.today()
        for rec in self:
            if rec.date_of_birth:
                rec.age = (
                    today.year - rec.date_of_birth.year
                    - ((today.month, today.day) < (rec.date_of_birth.month, rec.date_of_birth.day))
                )
            else:
                rec.age = 0

    @api.depends('name', 'age', 'patient_ref')
    def _compute_display_name(self):
        """Construit le nom affiché dans les listes (ex: Ahmed (30 ans) - REF01)."""
        for rec in self:
            parts = []
            if rec.name:
                parts.append(rec.name)
            if rec.age:
                parts.append(f"({rec.age} ans)")
            if rec.patient_ref:
                parts.append(f"- {rec.patient_ref}")

            rec.display_name = ' '.join(parts)

    # -------------------------------------------------------------------------
    # NAME_GET : Personnalise l'affichage dans les listes
    # -------------------------------------------------------------------------
    def name_get(self):
        res = []
        for rec in self:
            label = rec.display_name or rec.name or ''
            res.append((rec.id, label))
        return res
