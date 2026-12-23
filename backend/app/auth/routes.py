from flask import Blueprint, jsonify, request
from flask_jwt_extended import create_access_token, get_jwt_identity, jwt_required

from .schemas import RegisterRequest, UserResponse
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
  auth_service.register(request.get_json())

  username = request.json.get("username", None)
  password = request.json.get("password", None)
  if username != "test" or password != "test":
    return jsonify({"msg": "Bad username or password"}), 401

  access_token = create_access_token(identity=username)
  return jsonify(access_token=access_token)

@bp_auth.route('/logout', methods=['POST'])
def logout():
  pass

@bp_auth.route('/me', methods=['GET'])
@jwt_required()
def me():
  current_user = get_jwt_identity()
  return jsonify(logged_in_as=current_user), 200
