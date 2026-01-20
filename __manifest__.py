{
    'name': 'Aircraft Management System',
    'version': '1.0.0',
    'category': 'Transportation',
    'summary': 'Manage aircraft details, routes, and flight schedules',
    'description': """
    Aircraft Management System
    =========================
    
    This module provides:
    * Aircraft database with detailed specifications
    * Route management (departure/arrival airports)
    * Flight scheduling system
    * Real-time flight status tracking
    * AI Chat interface for flight queries
    """,
    'author': 'Your Company',
    'license': 'LGPL-3',
    'depends': ['base', 'web'],
    'external_dependencies': {
        'python': ['requests'],
    },
    'data': [
        'security/ir.model.access.csv',
        'views/aircraft_views.xml',
        'views/route_views.xml', 
        'views/flight_schedule_views.xml',
        'views/menu_views.xml',
    ],
    'demo': [
        'data/demo_data.xml',
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
}