from flask import Blueprint

bp_documents = Blueprint('documents', __name__, url_prefix='/documents')

@bp_documents.route('/', methods=['POST'])
def create_documents():
    pass

@bp_documents.route('/', methods=['GET'])
def get_documents():
    pass

@bp_documents.route('/<document_id>', methods=['GET'])
def get_document(document_id):
    pass

@bp_documents.route('/<document_id>', methods=['PATCH'])
def update_document(document_id):
    pass

@bp_documents.route('/<document_id>', methods=['DELETE'])
def delete_document(document_id):
    pass

@bp_documents.route('/<document_id>/preview', methods=['GET'])
def get_document_preview(document_id):
    pass

@bp_documents.route('/<document_id>/download', methods=['GET'])
def get_document_download(document_id):
    pass

@bp_documents.route('/<document_id>/activity', methods=['GET'])
def get_document_activity(document_id):
    pass
