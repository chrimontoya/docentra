from datetime import datetime
from ..users.models import User
from dataclasses import dataclass

@dataclass
class CreateUserData:
  def __init__(self, email: str, display_name: str, password_hash: str, status: int):
    self.email = email
    self.display_name = display_name
    self.password_hash = password_hash
    self.status = status

@dataclass
class LoginUserData:
  def __init__(self, email: str, display_name: str, status: bool, last_login_at: datetime, access_token: str):
    self.email = email
    self.display_name = display_name
    self.status = status
    self.last_login_at = last_login_at
    self.access_token = access_token

@dataclass
class AuthResult:
  def __init__(self, user: User, access_token: str, expires_at: datetime):
    self.user = user
    self.access_token = access_token
    self.expires_at = expires_at
