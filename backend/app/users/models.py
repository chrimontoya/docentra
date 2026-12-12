from ..common.db import db
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, Boolean, DateTime, ForeignKey, Uuid
from datetime import datetime
from uuid import UUID

class User(db.Model):
  __tablename__ = 'user'

  id:Mapped[UUID | None] = mapped_column(Uuid(as_uuid=True), primary_key=True)
  email:Mapped[str] = mapped_column(String(128), unique=True)
  display_name:Mapped[str] = mapped_column(String(128))
  password_hash:Mapped[str] = mapped_column(String(128))
  status:Mapped[int] = mapped_column(Boolean())
  created_at:Mapped[datetime] = mapped_column(DateTime())
  last_login_at:Mapped[datetime] = mapped_column(DateTime(), nullable=True)
