from ..common.db import db
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, DateTime, ForeignKey, Index, Uuid
from datetime import datetime
from uuid import UUID, uuid4

class Tag(db.Model):
  __tablename__ = 'tag'

  id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True, nullable=False, default=uuid4)
  owner_user_id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), ForeignKey('user.id'), nullable=False)
  name: Mapped[str] = mapped_column(String(128))
  name_key: Mapped[str] = mapped_column(String(128))
  color: Mapped[str] = mapped_column(String(7), nullable=True)
  created_at: Mapped[datetime] = mapped_column(DateTime())

  __table_args__ = (
    Index(
      'owner_user_id',
      'name_key'
    ),
  )
