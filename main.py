import os
from dotenv import load_dotenv
from flask import Flask
from db import db
from routes import routes

def create_app():
    app = Flask(__name__)

    load_dotenv()
    SQLITE = os.getenv("SQLITE")
    SECRET_KEY = os.getenv("SECRET_KEY")

    app.config['SQLALCHEMY_DATABASE_URI'] = SQLITE
    app.config['SECRET_KEY'] = SECRET_KEY

    db.init_app(app)
    app.register_blueprint(routes)

    with app.app_context():
        db.create_all()

    return app


if __name__ == '__main__':
    app = create_app()
    app.run()
