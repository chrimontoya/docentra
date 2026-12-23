from ..common.db import db
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, DateTime, ForeignKey, Uuid, Index
from datetime import datetime
from uuid import UUID, uuid4

class Folder(db.Model):
  __tablename__ = 'folder'
  id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True, nullable=False, default=uuid4)
  owner_user_id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), ForeignKey('user.id'), nullable=False)
  parent_folder_id: Mapped[UUID | None] = mapped_column(Uuid(as_uuid=True), ForeignKey('folder.id'), nullable=True)
  name: Mapped[str] = mapped_column(String(60), nullable=True)
  name_key: Mapped[str] = mapped_column(String(60), nullable=True)
  created_at: Mapped[datetime] = mapped_column(DateTime)
  updated_at: Mapped[datetime] = mapped_column(DateTime)

  __table_args__ = (
    Index(
      'ix_folder_owner_key',
      'owner_user_id',
      'parent_folder_id',
      'name_key',
    ),
  )
