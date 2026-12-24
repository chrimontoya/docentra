from flask import Blueprint, jsonify, request
from flask_jwt_extended import create_access_token, get_jwt_identity, jwt_required

from .schemas import RegisterRequest, UserResponse, LoginUserRequest, LoginUserResponse
from ..auth.service import AuthService

bp_auth = Blueprint('auth', __name__, url_prefix='/auth')

@bp_auth.route('/register', methods=['POST'])
def register():
  auth_service = AuthService()
  user = auth_service.register(RegisterRequest(**request.get_json()))
  response = UserResponse.model_validate(user)
  return jsonify(response.model_dump(mode="json", by_alias=True)), 201

@bp_auth.route('/login', methods=['POST'])
def login():
  auth_service = AuthService()
  auth_user = auth_service.authenticate(LoginUserRequest(**request.get_json()))
  response = LoginUserResponse.model_validate(auth_user)
  return jsonify(response.model_dump(mode="json", by_alias=True)), 200

@bp_auth.route('/logout', methods=['POST'])
def logout():
  pass

@bp_auth.route('/me', methods=['GET'])
@jwt_required()
def me():
  current_user = get_jwt_identity()
  auth_service = AuthService()
  user = auth_service.find_user_by_uuid(current_user)

  response = UserResponse.model_validate(user)
  return jsonify(response.model_dump(mode="json", by_alias=True)), 200
