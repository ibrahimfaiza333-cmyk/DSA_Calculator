from flask import Flask
from flask_cors import CORS
from backend.routes import calculate_bp, history_bp, health_bp


def create_app():
    app = Flask(__name__)
    CORS(app)

    app.register_blueprint(calculate_bp, url_prefix='/api')
    app.register_blueprint(history_bp,   url_prefix='/api')
    app.register_blueprint(health_bp,    url_prefix='/api')

    return app