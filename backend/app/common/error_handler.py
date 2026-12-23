from flask import jsonify
from .exceptions import EmailAlreadyExists, UserAlreadyExists

def register_error_handlers(app):
  @app.errorhandler(EmailAlreadyExists)
  def handle_email_already_exists(error):
    return jsonify({
      "code": EmailAlreadyExists.code,
      "message": EmailAlreadyExists.message,
      "status": EmailAlreadyExists.status
    }), EmailAlreadyExists.code
