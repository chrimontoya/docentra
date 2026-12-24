from ..common.db import db
from sqlalchemy.exc import IntegrityError
from sqlalchemy import select

from ..common.exceptions import EmailAlreadyExists
from ..users.models import User

class UserRepository:

  def get_by_email(self, email):
    return db.session.scalar(
      select(User).where(User.email == email)
    )

  def register(self, user):
    user = User(
      email=user.email,
      display_name=user.display_name,
      password_hash=user.password_hash,
      status=user.status
    )
    db.session.add(user)

    try:
      db.session.commit()
    except IntegrityError as error:
      db.session.rollback()

      if self.get_by_email(user.email):
        raise EmailAlreadyExists() from error
      raise
    return user

  def save(self, user):
    db.session.add(user)
    try:
      db.session.commit()
    except IntegrityError as error:
      db.session.rollback()
      raise
    return user

  def find_user_by_uuid(self, uuid):
    return db.session.scalar(select(User).where(User.id == uuid))
