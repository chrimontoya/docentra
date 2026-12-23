from ..common.db import db
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, Boolean, DateTime, ForeignKey, Uuid
from datetime import datetime
from uuid import UUID, uuid4

class User(db.Model):
  __tablename__ = 'user'

  id:Mapped[UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True, nullable=False, default=uuid4)
  email:Mapped[str] = mapped_column(String(128), unique=True)
  display_name:Mapped[str] = mapped_column(String(128))
  password_hash:Mapped[str] = mapped_column(String(256))
  status:Mapped[int] = mapped_column(Boolean())
  created_at:Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, default=datetime.now())
  last_login_at:Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, default=datetime.now())
