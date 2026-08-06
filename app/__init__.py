"""Init module"""
import os

from flask import Flask


def create_app():
    """
        Initialize Flask app
    """
    app = Flask(__name__)

    app.config.from_object(
        os.environ.get('CONFIG') or 'app.config.ProdConfiguration'
    )

    # Initialize extensions
    from app.extensions import redis

    # The client class comes from the REDIS_PROVIDER config value. This adds
    # the ability to use different providers if required and simplifies
    # testing. By default it is redis.Redis.
    redis.init_app(app)

    # Register blueprints
    from app.views.api import api_routes
    from app.views.app import app_routes

    app.register_blueprint(app_routes)
    app.register_blueprint(api_routes, url_prefix='/api')

    return app
