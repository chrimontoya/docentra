from .dtos import CreateUserData, AuthResult
from ..common.exceptions import EmailAlreadyExists, InvalidCredentials, AccountInactive, AccountNotFound
from ..users.repository import UserRepository
from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import create_access_token, decode_token
from ..common.config import JWTConfig
from datetime import datetime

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

    if user is None or not check_password_hash(user.password_hash, request_data.password):
      raise InvalidCredentials()

    if user.status != 1:
      raise AccountInactive()

    access_token = create_access_token(identity=str(user.id), expires_delta=JWTConfig.JWT_EXPIRATION_TIME)
    decode = decode_token(access_token)
    exp_timestamp = decode['exp']

    user.last_login_at = datetime.utcnow()
    self.user_repository.save(user)

    return AuthResult(user=user, access_token=access_token, expires_at=exp_timestamp)

  def find_user_by_uuid(self, uuid):
    user = self.user_repository.find_user_by_uuid(uuid)
    if user is None:
      raise AccountNotFound()
    return user
