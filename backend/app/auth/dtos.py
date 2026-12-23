class CreateUserData:
  def __init__(self, email: str, display_name: str, password_hash: str, status: int):
    self.email = email
    self.display_name = display_name
    self.password_hash = password_hash
    self.status = status
