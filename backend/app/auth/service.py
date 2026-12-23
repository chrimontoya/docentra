from .dtos import CreateUserData
from ..common.exceptions import EmailAlreadyExists
from ..users.repository import UserRepository
from werkzeug.security import generate_password_hash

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
