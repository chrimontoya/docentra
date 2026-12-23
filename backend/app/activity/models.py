from ..common.db import db
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, Integer, DateTime, ForeignKey, Boolean, LargeBinary, Uuid, Index, JSON
from datetime import datetime
from uuid import UUID, uuid4

class Activity(db.Model):
  __tablename__ = 'activity'
  id:Mapped[UUID] = mapped_column(Uuid(as_uuid=True),primary_key=True, nullable=False, default=uuid4)
  actor_user_id: Mapped[UUID | None] = mapped_column(Uuid(as_uuid=True), ForeignKey('user.id'), nullable=True)
  document_id: Mapped[UUID | None] = mapped_column(Uuid(as_uuid=True), ForeignKey('document.id', ondelete='SET NULL'), nullable=True)
  folder_id: Mapped[UUID | None] = mapped_column(Uuid(as_uuid=True), nullable=True)
  action: Mapped[str] = mapped_column(String(50), nullable=False)
  details: Mapped[dict | None] = mapped_column(JSON(), nullable=True)
  occurred_at: Mapped[datetime] = mapped_column(DateTime())

  __table_args__ = (
    Index(
      'document_id',
      'occurred_at'
    ),
    Index(
      'actor_user_id',
      'occurred_at'
    ),
  )
