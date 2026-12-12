from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.engine import URL

class Base(DeclarativeBase):
  pass

db = SQLAlchemy(model_class=Base)

# url = URL.create(
#   "mssql+pymssql",
#   username="sa",
#   password="Angular.1234*",
#   host="localhost",
#   port=1433,
# )
#
# engine = create_engine(url)
