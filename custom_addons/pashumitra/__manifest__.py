
{
    'name': 'PashuMitra Pet Care',
    'version': '1.0.0',
    'category': 'Services',
    'summary': 'Pet care and veterinary clinic management',
    'description': 'Manage pet owners, pets, appointments, medical records, grooming and boarding.',
    'author': 'PashuMitra Team',
    'license': 'LGPL-3',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/pet_views.xml',
    ],
    'installable': True,
    'application': True,
}
