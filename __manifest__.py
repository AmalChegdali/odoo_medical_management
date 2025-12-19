# -*- coding: utf-8 -*-
{
    'name': "cm_medical",

    'summary': "Gestion des patients d’un cabinet médical",

    'description': """
        Module de gestion de patients — permet d’ajouter, modifier et afficher les informations des patients.
        Il inclut :
        - Champs calculés (âge, nom complet)
        - Tri par défaut par nom et date de naissance
        - Affichage personnalisé avec name_get
    """,

    'author': "Akram Benyacoub",
    'website': "http://www.yourcompany.com",

    'category': 'Medical Management',
    'version': '0.1',

    # 🔧 Dépendances nécessaires pour ce module
    'depends': ['base', 'contacts'],

    # 📂 Données et vues à charger
    'data': [
        'security/groups.xml',           # Groupes de sécurité
        'security/ir.model.access.csv',  # Droits d'accès aux modèles
        'views/patient_views.xml',       # Vues formulaire et liste
        'views/appointment_views.xml',   # Vues formulaire et liste des rendez-vous
        'views/menu.xml',                # Menu du module
        'views/act_medical_views.xml',  # Vues formulaire et liste des actes médicaux
        'views/cm.act_medical_type_views.xml',  # Vues formulaire et liste des types d'actes médicaux
    ],

    # 🧪 Données de démonstration (optionnel)
    'demo': [
        'demo/demo.xml',
    ],

    # ⚙️ Indique si le module est installable et visible
    'installable': True,
    'application': True,
    'auto_install': False,
}
