# Part of Odoo. See LICENSE file for full copyright and licensing details.

{
    'name': 'Academy Portal',
    'version': '19.0.1.0.0',
    'category': 'Website/Website',
    'summary': 'Portal for academy courses and learning materials',
    'description': """
Academy Portal Module
======================
Replicates the design of academy.tharwah.net.

Features:
* Custom Hero Banner
* Course Card Design with dynamic data
* Accreditors Section
* Course browsing and enrollment
* Student portal access
    """,
    'author': 'Your Company',
    'website': 'https://www.yourcompany.com',
    'depends': ['base', 'website', 'portal'],
    'data': [
        'security/ir.model.access.csv',
        'views/academy_menus.xml',
        'views/homepage_template.xml',
        'views/course_list_template.xml',
        'views/course_detail_template.xml',
        'views/snippets.xml',
    ],
    'demo': [
        'demo/academy_course_demo.xml',
    ],
    'assets': {
        'web.assets_frontend': [
            'academy_portal/static/src/scss/academy_theme.scss',
            'academy_portal/static/src/js/academy_animations.js',
        ],
    },
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}
