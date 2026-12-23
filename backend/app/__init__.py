from flask import Flask
from flask_jwt_extended import JWTManager
from .common.config import DatabaseConfig, JWTConfig
from .common.db import db
from .auth.routes import bp_auth
from .common.error_handler import register_error_handlers
from flask_cors import CORS
from flask_migrate import Migrate

def create_app():
  app = Flask(__name__)
  CORS(app)
  migrate = Migrate(app, db)
  app.config.from_object(DatabaseConfig)
  app.config.from_object(JWTConfig)
  app.register_blueprint(bp_auth)
  register_error_handlers(app)
  jwt = JWTManager(app)
  from .users.models import User
  from .documents.models import Document, DocumentTag, DocumentFile
  from .folders.models import Folder
  from .tags.models import Tag
  from .activity.models import Activity

  db.init_app(app)
  with app.app_context():
    db.create_all()
  return app
