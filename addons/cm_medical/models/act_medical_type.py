from odoo import models, fields, api

class ActMedicalType(models.Model):
    _name = 'cm.act.medical.type'
    _description = 'Type d’acte médical'

    name = fields.Char(
        string="Type d'acte",
        required=True,
        help="Exemple : Consultation, Analyse, Radiologie"
    )

    code = fields.Char(
        string="Code (Abréviation)",
        help="Abréviation du type d'acte médical"
    )

    description = fields.Text(
        string="Description"
    )

    duration_minutes = fields.Integer(
        string="Durée de bilan (en minutes)",
        help="Durée estimée du bilan en minutes"
    )

    active = fields.Boolean(
        default=True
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

    act_ids = fields.One2many(
        'cm.act.medical',
        'type_id',
        string="Actes médicaux"
    )

    # -------------------------------------------------------------------------
    # BUSINESS METHODS (ACTIONS BOUTONS)
    # -------------------------------------------------------------------------
    def action_confirm(self):
        """Passer le type d'acte à l'état 'Confirmé'."""
        for rec in self:
            rec.state = 'confirmed'

    def action_done(self):
        """Marquer le type d'acte comme terminé."""
        for rec in self:
            rec.state = 'done'

    def action_cancel(self):
        """Annuler le type d'acte."""
        for rec in self:
            rec.state = 'cancel'

    # -------------------------------------------------------------------------
    # NAME_GET : Personnalise l'affichage dans les listes
    # -------------------------------------------------------------------------
    def name_get(self):
        """Affiche le code et le nom : 'CODE - Nom' ou juste 'Nom' si pas de code."""
        res = []
        for rec in self:
            if rec.code:
                name = f"{rec.code} - {rec.name}"
            else:
                name = rec.name
            res.append((rec.id, name))
        return res
