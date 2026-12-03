
{
    'name': 'Employee Purchase Request',
    'version': '1.0',
    'summary': 'Employee Purchase Request Management',
    'description': 'Module for managing employee purchase requests.',
    'category': 'Human Resources',
    'author': 'Your Name',
    'license': 'LGPL-3',
    'depends': [
        'base',
        'hr',
        'purchase'
    ],
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'data/sequence.xml',
        'views/purchase_request_views.xml',
    ],
    'installable': True,
    'application': True,
}