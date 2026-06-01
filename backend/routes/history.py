from flask import Blueprint, jsonify
from backend.utils import history_service

history_bp = Blueprint('history', __name__)

@history_bp.route('/history', methods=['GET'])
def get_history():
    return jsonify({'history': history_service.get_all()})

@history_bp.route('/history', methods=['DELETE'])
def clear_history():
    history_service.clear()
    return jsonify({'message': 'History cleared successfully'})