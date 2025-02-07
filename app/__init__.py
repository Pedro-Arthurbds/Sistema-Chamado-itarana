from flask import Flask
from config.db_config import DB_CONFIG
from app.routes import configure_routes

def create_app():
    app = Flask(__name__, 
                template_folder="../templates",
                static_folder="../static")
    app.secret_key = 'supersecretkey'

    configure_routes(app)

    return app
