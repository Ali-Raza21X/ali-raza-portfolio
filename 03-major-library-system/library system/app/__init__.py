from flask import Flask
import os
from .extensions import db, login_manager


def create_app():

    BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

    app = Flask(
        __name__,
        template_folder=os.path.join(BASE_DIR, "templates"),
        static_folder=os.path.join(BASE_DIR, "static")
    )

    # config
    app.config.from_object('config.Config')

    # extensions
    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'user.login'

    # blueprints
    from .routes.user_routes import user_bp
    from .routes.admin_routes import admin_bp

    app.register_blueprint(user_bp)
    app.register_blueprint(admin_bp)

    return app