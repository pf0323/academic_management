{
    'name': "Academic Management",
    'category': 'Education',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/menu.xml',
        'views/academic_assignment_views.xml',
        'views/academic_attachment_views.xml',
        'views/academic_submission_views.xml',
        'views/academic_submission_py_views.xml'
    ],
    'installable': True,
    'application': True,
}
