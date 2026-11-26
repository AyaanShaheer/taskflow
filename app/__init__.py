from flask import Flask
from sqlalchemy import text

from config import Config
from .extensions import db


def create_app(config_class=Config):

    app = Flask(__name__)

    app.config.from_object(config_class)

    db.init_app(app)

    from .routes import main
    app.register_blueprint(main)

    @app.get("/health")
    def health():

        try:
            db.session.execute(text("SELECT 1"))

            return {
                "status": "ok",
                "service": "taskflow",
                "database": "connected"
            }, 200

        except Exception:

            db.session.rollback()

            app.logger.exception(
                "Database connectivity check failed"
            )

            return {
                "status": "degraded",
                "service": "taskflow",
                "database": "unavailable"
            }, 503

    return app
