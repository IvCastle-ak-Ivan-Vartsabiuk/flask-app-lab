from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
import os
from dotenv import load_dotenv
from .config import config_map

load_dotenv()

db = SQLAlchemy()
migrate = Migrate()

def create_app(config_name=None):
    if config_name is None:
        config_name = os.environ.get("FLASK_CONFIG", "dev")

    app = Flask(__name__)
    app.config.from_object(config_map[config_name])

    db.init_app(app)
    migrate.init_app(app, db)

    # Імпорт і реєстрація маршрутів (views)
    from . import views

    # 404 обробник
    @app.errorhandler(404)
    def page_not_found(error):
        return render_template("404.html"), 404

    # shell context
    @app.shell_context_processor
    def make_shell_context():
        return {'db': db}

    # для тестів — вивід маршрутів
    if config_name == "test":
        print("Registered routes:")
        for rule in app.url_map.iter_rules():
            print(rule)

    return app
