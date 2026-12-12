from ..common.db import db
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, Boolean, DateTime, ForeignKey
from datetime import datetime

class User(db.Model):
  __tablename__ = 'users'

  id:Mapped[int] = mapped_column(primary_key=True)
  email:Mapped[str] = mapped_column(String(128), unique=True)
  display_name:Mapped[str] = mapped_column(String(128))
  password_hash:Mapped[str] = mapped_column(String(128))
  status:Mapped[int] = mapped_column(Boolean())
  created_at:Mapped[datetime] = mapped_column(DateTime())
  last_login_at:Mapped[datetime] = mapped_column(DateTime(), nullable=True)
