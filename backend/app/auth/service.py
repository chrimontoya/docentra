from .dtos import CreateUserData, AuthResult
from ..common.exceptions import EmailAlreadyExists, InvalidCredentials
from ..users.repository import UserRepository
from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import create_access_token

class AuthService:

  def __init__(self):
    self.user_repository = UserRepository()

  def register(self, request_data):
    email = request_data.email.strip().lower()

    if self.user_repository.get_by_email(email):
      raise EmailAlreadyExists()

    data = CreateUserData(
      email=email,
      display_name=request_data.display_name,
      password_hash=generate_password_hash(request_data.password),
      status=1,
    )
    return self.user_repository.register(data)

  def authenticate(self, request_data):
    user = self.user_repository.get_by_email(request_data.username)
    from flask import current_app
    current_app.logger.debug(f"user: {user} --- {check_password_hash(request_data.password, user.password_hash)}")
    if user is None or not check_password_hash(user.password_hash, request_data.password):
      raise InvalidCredentials()

    access_token = create_access_token(identity=user.email)
    return AuthResult(user=user, access_token=access_token)
