from flask import Blueprint, request, jsonify
from backend.utils.tokeniser import tokenise
from backend.utils.evaluator import infix_to_postfix, evaluate_postfix
from backend.utils import history_service

calculate_bp = Blueprint('calculate', __name__)

@calculate_bp.route('/calculate', methods=['POST'])
def calculate():
    data = request.get_json(force=True)
    expression = data.get('expression', '').strip()
    if not expression:
        return jsonify({'error': 'Expression is required'}), 400
    try:
        tokens = tokenise(expression)
        postfix = infix_to_postfix(tokens)
        postfix_str = ' '.join(postfix)
        result = evaluate_postfix(postfix)
        history_service.add_entry(expression, result, postfix_str)
        return jsonify({
            'result': result,
            'steps': {
                'infix': expression,
                'tokens': tokens,
                'postfix': postfix_str,
                'evaluation': 'Step by step evaluation completed',
            },
            'dsa_used': ['Stack', 'Queue', 'Array', 'Hash Table', 'Linked List (History)'],
        })
    except ZeroDivisionError as e:
        return jsonify({'error': str(e)}), 400
    except ValueError as e:
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        return jsonify({'error': f'Unexpected error: {str(e)}'}), 500