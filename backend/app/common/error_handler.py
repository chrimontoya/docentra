from flask import jsonify
from .exceptions import EmailAlreadyExists, UserAlreadyExists, InvalidCredentials, AccountInactive, AccountNotFound


def register_error_handlers(app):
  @app.errorhandler(EmailAlreadyExists)
  def handle_email_already_exists(error):
    return jsonify({
      "code": EmailAlreadyExists.code,
      "message": EmailAlreadyExists.message,
      "status": EmailAlreadyExists.status
    }), EmailAlreadyExists.status

  @app.errorhandler(InvalidCredentials)
  def handle_email_already_exists(error):
    return jsonify({
      "code": InvalidCredentials.code,
      "message": InvalidCredentials.message,
      "status": InvalidCredentials.status
    }), InvalidCredentials.status

  @app.errorhandler(AccountInactive)
  def handle_account_inactive(error):
    return jsonify({
      "code": AccountInactive.code,
      "message": AccountInactive.message,
      "status": AccountInactive.status
    })

  @app.errorhandler(AccountNotFound)
  def handle_account_not_found(error):
    return jsonify({
      "code": AccountNotFound.code,
      "message": AccountNotFound.message,
      "status": AccountNotFound.status
    })
