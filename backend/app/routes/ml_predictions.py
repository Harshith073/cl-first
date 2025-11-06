from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.models.expense import Expense
from app.ml.predictor import SpendingPredictor
from app.ml.categorizer import ExpenseCategorizer

bp = Blueprint('ml_predictions', __name__, url_prefix='/api/ml')
predictor = SpendingPredictor()
categorizer = ExpenseCategorizer()

@bp.route('/predict/next-month', methods=['GET'])
@jwt_required()
def predict_next_month():
    """Predict spending for next month"""
    current_user_id = get_jwt_identity()

    expenses = Expense.query.filter_by(user_id=current_user_id).all()

    if not expenses:
        return jsonify({'error': 'No expenses found for prediction'}), 404

    expenses_data = [expense.to_dict() for expense in expenses]
    prediction = predictor.predict_next_month(expenses_data)

    return jsonify(prediction), 200

@bp.route('/predict/category/<category>', methods=['GET'])
@jwt_required()
def predict_category_trend(category):
    """Predict trend for a specific category"""
    current_user_id = get_jwt_identity()
    months = request.args.get('months', default=3, type=int)

    if months < 1 or months > 12:
        return jsonify({'error': 'Months must be between 1 and 12'}), 400

    expenses = Expense.query.filter_by(user_id=current_user_id).all()

    if not expenses:
        return jsonify({'error': 'No expenses found for prediction'}), 404

    expenses_data = [expense.to_dict() for expense in expenses]
    trend = predictor.predict_category_trend(expenses_data, category, months)

    return jsonify(trend), 200

@bp.route('/anomalies', methods=['GET'])
@jwt_required()
def detect_anomalies():
    """Detect unusual spending patterns"""
    current_user_id = get_jwt_identity()
    threshold = request.args.get('threshold', default=2.0, type=float)

    if threshold < 1.0 or threshold > 5.0:
        return jsonify({'error': 'Threshold must be between 1.0 and 5.0'}), 400

    expenses = Expense.query.filter_by(user_id=current_user_id).all()

    if not expenses:
        return jsonify({'error': 'No expenses found'}), 404

    expenses_data = [expense.to_dict() for expense in expenses]
    anomalies = predictor.identify_anomalies(expenses_data, threshold)

    return jsonify({
        'anomalies': anomalies,
        'count': len(anomalies)
    }), 200

@bp.route('/categorize', methods=['POST'])
@jwt_required()
def categorize_expense():
    """Categorize an expense description"""
    data = request.get_json()

    if not data or 'description' not in data:
        return jsonify({'error': 'Description is required'}), 400

    description = data['description']
    amount = data.get('amount')

    category = categorizer.categorize(description, amount)
    confidence = categorizer.get_category_confidence(description)

    return jsonify({
        'category': category,
        'confidence_scores': confidence
    }), 200

@bp.route('/categorize/batch', methods=['POST'])
@jwt_required()
def categorize_batch():
    """Categorize multiple expenses at once"""
    data = request.get_json()

    if not data or 'expenses' not in data:
        return jsonify({'error': 'Expenses array is required'}), 400

    expenses = data['expenses']

    if not isinstance(expenses, list):
        return jsonify({'error': 'Expenses must be an array'}), 400

    categorized = categorizer.categorize_batch(expenses)

    return jsonify({
        'expenses': categorized,
        'count': len(categorized)
    }), 200
