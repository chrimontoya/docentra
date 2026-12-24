from os import getenv
from dotenv import load_dotenv
from datetime import timedelta

load_dotenv()

class DatabaseConfig:
  def __init__(self):
    pass
  DATABASE_USER = getenv('DATABASE_USER', None)
  DATABASE_PASSWORD = getenv('DATABASE_PASSWORD', None)
  DATABASE_HOST = getenv('DATABASE_HOST', None)
  DATABASE_PORT = getenv('DATABASE_PORT', None)
  DATABASE_NAME = getenv('DATABASE_NAME', None)

  SQLALCHEMY_DATABASE_URI = f'mssql+pymssql://{DATABASE_USER}:{DATABASE_PASSWORD}@{DATABASE_HOST}:{DATABASE_PORT}/{DATABASE_NAME}'

class JWTConfig:
  def __init__(self):
    pass
  JWT_SECRET_KEY = getenv('JWT_SECRET_KEY', 'SECRET.KEY.1234')
  JWT_EXPIRATION_TIME = timedelta(seconds=120)
