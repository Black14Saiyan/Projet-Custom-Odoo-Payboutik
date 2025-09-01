{
    'name': 'Blue Custom Theme',
    'version': '17.0.1.0.0',
    'category': 'Theme/Creative',
    'summary': 'Custom blue theme replacing Odoo purple with blue #1667c6',
    'description': '''
Blue Custom Theme
=================
This module replaces the default Odoo purple color (#71639e) with a custom blue (#1667c6) 
throughout the entire interface including:
- Primary buttons and actions
- Links and interactive elements
- Form field focus states
- Progress bars and visual indicators
- Kanban columns and UI highlights
    ''',
    'author': 'Your Company',
    'website': 'https://www.yourcompany.com',
    'depends': ['web', 'point_of_sale'],
    'data': [],
    'assets': {
        'web.assets_backend': [
            'theme_blue_custom/static/src/scss/variables.scss',
            'theme_blue_custom/static/src/scss/components/interactive.scss',
            'theme_blue_custom/static/src/scss/components/forms.scss',
            'theme_blue_custom/static/src/scss/components/interface.scss',
            'theme_blue_custom/static/src/scss/components/pos.scss',
            'theme_blue_custom/static/src/scss/theme.scss',
        ],
        'web.assets_frontend': [
            'theme_blue_custom/static/src/scss/variables.scss',
            'theme_blue_custom/static/src/scss/components/interactive.scss',
            'theme_blue_custom/static/src/scss/components/forms.scss',
            'theme_blue_custom/static/src/scss/components/interface.scss',
            'theme_blue_custom/static/src/scss/components/pos.scss',
            'theme_blue_custom/static/src/scss/theme.scss',
        ],
        'point_of_sale._assets_pos': [
            'theme_blue_custom/static/src/scss/variables.scss',
            'theme_blue_custom/static/src/scss/components/pos.scss',
            'theme_blue_custom/static/src/scss/theme.scss',
        ],
        'point_of_sale.assets_prod': [
            'theme_blue_custom/static/src/scss/variables.scss',
            'theme_blue_custom/static/src/scss/components/pos.scss',
            'theme_blue_custom/static/src/scss/theme.scss',
        ],
    },
    'installable': True,
    'auto_install': False,
    'application': False,
    'license': 'LGPL-3',
}