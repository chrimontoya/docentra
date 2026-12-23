CONFLICT_STATUS= 409

class EmailAlreadyExists(Exception):
  code = "EMAIL_ALREADY_EXISTS"
  message = "Email already exists"
  status = CONFLICT_STATUS
class UserAlreadyExists(Exception):
  code = "USER_ALREADY_EXISTS"
  message = "User already exists"
  status = CONFLICT_STATUS
