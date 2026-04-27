import os
from dotenv import load_dotenv

from flask import Flask
from flask_restful import Api
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate


load_dotenv(".env.local")

db = SQLAlchemy()


def create_app():
    app = Flask(__name__)
    api = Api(app)

    app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv(
        "DATABASE_URL",
        "sqlite:///demo.db"
    )
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)
    migrate = Migrate(app, db)

    # 注意：這些 import 要放在 db 建好之後，避免 circular import
    from restdemo.resource.hello import HelloWorld
    from restdemo.resource.user import User, UserList

    # 讓 Flask-Migrate 能知道有哪些 model
    from restdemo.model.user import User as UserModel
    from restdemo.model.demo import Demo

    api.add_resource(HelloWorld, "/")
    api.add_resource(User, "/user/<string:username>")
    api.add_resource(UserList, "/users")

    return app