from flask import Flask
from .common.config import DatabaseConfig
from .common.db import db

def create_app():
  app = Flask(__name__)
  app.config.from_object(DatabaseConfig)
  from .users.models import User
  from .documents.models import Document, DocumentTag, DocumentFile
  from .folders.models import Folder
  from .tags.models import Tag
  from .activity.models import Activity

  db.init_app(app)
  with app.app_context():
    db.create_all()
  return app
