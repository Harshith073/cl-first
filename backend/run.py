#!/usr/bin/env python3
"""
Smart Budgeting App - Backend Server
Flask application with ML-powered expense categorization and predictions
"""

import os
from app import create_app

# Create Flask app
app = create_app(os.getenv('FLASK_ENV', 'development'))

if __name__ == '__main__':
    # Get port from environment or default to 5000
    port = int(os.getenv('PORT', 5000))

    # Run the app
    app.run(
        host='0.0.0.0',
        port=port,
        debug=app.config['DEBUG']
    )
