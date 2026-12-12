from flask import Flask
from .common.config import DatabaseConfig
from .common.db import db

def create_app():
  app = Flask(__name__)
  app.config.from_object(DatabaseConfig)
  from .users.models import User
  db.init_app(app)
  with app.app_context():
    db.create_all()
  return app
