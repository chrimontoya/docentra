from ..common.db import db
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, DateTime, ForeignKey, Boolean, LargeBinary, Uuid, Integer, UniqueConstraint, Index
from datetime import datetime
from uuid import UUID, uuid4

class Document(db.Model):
  __tablename__ = 'document'
  id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True, nullable=False, default=uuid4)
  owner_user_id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), ForeignKey('user.id'), nullable=False)
  folder_id: Mapped[UUID | None] = mapped_column(Uuid(as_uuid=True), ForeignKey('folder.id'), nullable=True)
  title: Mapped[str] = mapped_column(String(255))
  description: Mapped[str] = mapped_column(String(255), nullable=True)
  document_type: Mapped[str] = mapped_column(String(80), nullable=True)
  status: Mapped[int] = mapped_column(Boolean(), nullable=True)
  created_at: Mapped[datetime] = mapped_column(DateTime())
  updated_at: Mapped[datetime] = mapped_column(DateTime())
  deleted_at: Mapped[datetime] = mapped_column(DateTime(), nullable=True)

  __table_args__ = (
    Index(
      "ix_documents_owner_status_updated",
      "owner_user_id",
      "status",
      "updated_at",
    ),
    Index(
      "ix_documents_owner_folder_status",
      "owner_user_id",
      "folder_id",
      "status",
    ),
  )

class DocumentFile(db.Model):
  __tablename__ = 'document_file'
  id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True, nullable=False, default=uuid4)
  document_id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), ForeignKey('document.id'), unique=True, nullable=False)
  storage_key: Mapped[str] = mapped_column(String(255), unique=True)
  original_filename: Mapped[str] = mapped_column(String(255))
  extension: Mapped[str] = mapped_column(String(3))
  mime_type: Mapped[str] = mapped_column(String(255))
  size_bytes: Mapped[int] = mapped_column(Integer())
  checksum: Mapped[bytes] = mapped_column(LargeBinary(32), nullable=True)
  uploaded_at: Mapped[datetime] = mapped_column(DateTime())

  __table_args__ = (
    Index(
      'ix_documents_storage_key_updated',
      'storage_key'
    ),
    Index(
      'ix_documents_id',
      'document_id'
    )
  )

class DocumentTag(db.Model):
  __tablename__ = 'document_tag'
  id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True, nullable=False, default=uuid4)
  document_id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), ForeignKey('document.id'), unique=True, nullable=False)
  tag_id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), ForeignKey('tag.id'), unique=True, nullable=False)
  assigned_at: Mapped[datetime] = mapped_column(DateTime())
  assigned_by_user_id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), ForeignKey('user.id'), nullable=False)
