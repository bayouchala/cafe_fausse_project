from flask import Flask, request, jsonify
from flask_cors import CORS
from config import Config
from models import db, Customer, Reservation
from datetime import datetime
import re # For email validation

def create_app():
    """
    Factory function to create and configure the Flask application.
    """
    app = Flask(__name__)
    app.config.from_object(Config)

    # Initialize extensions
    db.init_app(app)
    CORS(app) # Enable CORS for all routes

    with app.app_context():
        # Create database tables if they don't exist
        db.create_all()

    # Import and register routes
    from routes import register_routes
    register_routes(app, db)

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True) # Run in debug mode for development