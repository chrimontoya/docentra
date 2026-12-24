CONFLICT_STATUS= 409
INVALID_CREDENTIALS_STATUS = 401

class EmailAlreadyExists(Exception):
  code = "EMAIL_ALREADY_EXISTS"
  message = "Email already exists"
  status = CONFLICT_STATUS
class UserAlreadyExists(Exception):
  code = "USER_ALREADY_EXISTS"
  message = "User already exists"
  status = CONFLICT_STATUS
class InvalidCredentials(Exception):
  code = "INVALID_CREDENTIALS"
  message = "Invalid credentials"
  status = INVALID_CREDENTIALS_STATUS
class AccountInactive(Exception):
  code = "ACCOUNT_INACTIVE"
  message = "Account is inactive"
  status = INVALID_CREDENTIALS_STATUS
class AccountNotFound(Exception):
  code = "ACCOUNT_NOT_FOUND"
  message = "Account not found"
  status = INVALID_CREDENTIALS_STATUS
