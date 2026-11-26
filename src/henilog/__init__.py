import logging
import os
from pathlib import Path

from dotenv import load_dotenv
from flask import Flask

from .config import CONFIG_BY_NAME
from .extensions import csrf, db


def create_app(config_name: str | None = None, test_config: dict | None = None) -> Flask:
    load_dotenv()
    environment = config_name or os.getenv("APP_ENV", "development")
    if environment not in CONFIG_BY_NAME:
        raise RuntimeError(f"APP_ENV inconnu : {environment}")

    instance_path = os.getenv("HENILOG_INSTANCE_PATH")
    if instance_path:
        instance_path = str(Path(instance_path).resolve())
    app = Flask(__name__, instance_relative_config=True, instance_path=instance_path)
    app.config.from_object(CONFIG_BY_NAME[environment])
    if environment != "testing":
        app.config.update(
            SECRET_KEY=os.getenv("SECRET_KEY") or app.config["SECRET_KEY"],
            SQLALCHEMY_DATABASE_URI=os.getenv("DATABASE_URL", app.config["SQLALCHEMY_DATABASE_URI"]),
            LOG_LEVEL=os.getenv("LOG_LEVEL", app.config["LOG_LEVEL"]),
        )
    if test_config is not None:
        app.config.update(test_config)
    if environment == "production":
        secret = app.config["SECRET_KEY"]
        if not secret or len(secret.strip()) < 32:
            raise RuntimeError("SECRET_KEY doit contenir au moins 32 caractères en production.")

    if not app.testing:
        Path(app.instance_path).mkdir(parents=True, exist_ok=True)
    db.init_app(app)
    csrf.init_app(app)

    from .routes import main

    app.register_blueprint(main)

    with app.app_context():
        db.create_all()

    logging.basicConfig(level=app.config["LOG_LEVEL"])
    return app
