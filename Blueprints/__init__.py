from flask import Flask
from Blueprints.routes import blueprints

def create_app():
    app=Flask(__name__)

    for blueprint in blueprints:
        app.register_blueprint(blueprint)

    return app