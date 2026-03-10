{
    'name': 'Biblioteca',
    'version': '1.0',
    'summary': 'Modulo basico para gestionar libros',
    'description': 'Primer modulo de practica en Odoo para gestionar libros.',
    'author': 'Gonzo',
    'category': 'Tools',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/libro_views.xml',
    ],
    'installable': True,
    'application': True,
}