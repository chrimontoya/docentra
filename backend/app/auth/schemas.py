from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime

class RegisterRequest(BaseModel):
  email: str
  display_name: str = Field(validation_alias="displayName")
  password: str

class UserResponse(BaseModel):
  model_config = ConfigDict(from_attributes=True)

  email: str
  display_name: str = Field(serialization_alias='displayName')
  status: bool
  created_at: datetime = Field(serialization_alias='createdAt')
  last_login_at: datetime = Field(serialization_alias='lastLoginAt')

class LoginUserRequest(BaseModel):
  username: str
  password: str

class LoginUserResponse(BaseModel):
  model_config = ConfigDict(from_attributes=True)

  access_token: str = Field(serialization_alias='accessToken')
  token_type: str = Field(default='Bearer', serialization_alias='tokenType')
  user: UserResponse
  expires_at: datetime = Field(serialization_alias='expiresAt')
