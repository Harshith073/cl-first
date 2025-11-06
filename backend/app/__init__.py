from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from config import config

db = SQLAlchemy()
migrate = Migrate()
jwt = JWTManager()

def create_app(config_name='development'):
    """Application factory pattern"""
    app = Flask(__name__)
    app.config.from_object(config[config_name])

    # Initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)
    CORS(app)
    jwt.init_app(app)

    # Register blueprints
    from app.routes import expenses, auth, insights, ml_predictions
    app.register_blueprint(expenses.bp)
    app.register_blueprint(auth.bp)
    app.register_blueprint(insights.bp)
    app.register_blueprint(ml_predictions.bp)

    # Create tables
    with app.app_context():
        db.create_all()

    return app
