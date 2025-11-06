from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from datetime import datetime, timedelta
from app.models.expense import Expense
from app.ml.predictor import SpendingPredictor

bp = Blueprint('insights', __name__, url_prefix='/api/insights')
predictor = SpendingPredictor()

@bp.route('/overview', methods=['GET'])
@jwt_required()
def get_overview():
    """Get comprehensive spending insights"""
    current_user_id = get_jwt_identity()

    expenses = Expense.query.filter_by(user_id=current_user_id).all()

    if not expenses:
        return jsonify({'message': 'No expenses found'}), 404

    expenses_data = [expense.to_dict() for expense in expenses]
    insights = predictor.get_spending_insights(expenses_data)

    return jsonify(insights), 200

@bp.route('/monthly', methods=['GET'])
@jwt_required()
def get_monthly_summary():
    """Get monthly spending summary"""
    current_user_id = get_jwt_identity()

    # Get month and year from query params or use current month
    month = request.args.get('month', type=int)
    year = request.args.get('year', type=int)

    if not month or not year:
        now = datetime.now()
        month = now.month
        year = now.year

    # Validate month and year
    if month < 1 or month > 12:
        return jsonify({'error': 'Month must be between 1 and 12'}), 400

    if year < 2000 or year > 2100:
        return jsonify({'error': 'Invalid year'}), 400

    # Get expenses for the month
    start_date = datetime(year, month, 1).date()
    if month == 12:
        end_date = datetime(year + 1, 1, 1).date()
    else:
        end_date = datetime(year, month + 1, 1).date()

    expenses = Expense.query.filter(
        Expense.user_id == current_user_id,
        Expense.date >= start_date,
        Expense.date < end_date
    ).all()

    if not expenses:
        return jsonify({
            'month': month,
            'year': year,
            'total': 0,
            'count': 0,
            'by_category': {},
            'message': 'No expenses for this month'
        }), 200

    # Calculate totals
    total = sum(exp.amount for exp in expenses)
    by_category = {}

    for expense in expenses:
        category = expense.category
        if category not in by_category:
            by_category[category] = {
                'total': 0,
                'count': 0,
                'expenses': []
            }

        by_category[category]['total'] += expense.amount
        by_category[category]['count'] += 1
        by_category[category]['expenses'].append(expense.to_dict())

    # Round totals
    for category in by_category:
        by_category[category]['total'] = round(by_category[category]['total'], 2)

    return jsonify({
        'month': month,
        'year': year,
        'total': round(total, 2),
        'count': len(expenses),
        'by_category': by_category,
        'average_per_day': round(total / (end_date - start_date).days, 2)
    }), 200

@bp.route('/comparison', methods=['GET'])
@jwt_required()
def get_comparison():
    """Compare current month with previous months"""
    current_user_id = get_jwt_identity()
    months_back = request.args.get('months', default=3, type=int)

    if months_back < 1 or months_back > 12:
        return jsonify({'error': 'Months must be between 1 and 12'}), 400

    now = datetime.now()
    comparison_data = []

    for i in range(months_back):
        # Calculate month
        month = now.month - i
        year = now.year

        while month < 1:
            month += 12
            year -= 1

        # Get expenses for the month
        start_date = datetime(year, month, 1).date()
        if month == 12:
            end_date = datetime(year + 1, 1, 1).date()
        else:
            end_date = datetime(year, month + 1, 1).date()

        expenses = Expense.query.filter(
            Expense.user_id == current_user_id,
            Expense.date >= start_date,
            Expense.date < end_date
        ).all()

        total = sum(exp.amount for exp in expenses) if expenses else 0

        comparison_data.append({
            'month': month,
            'year': year,
            'month_name': datetime(year, month, 1).strftime('%B'),
            'total': round(total, 2),
            'count': len(expenses)
        })

    # Calculate trend
    if len(comparison_data) >= 2:
        current_total = comparison_data[0]['total']
        previous_total = comparison_data[1]['total']

        if previous_total > 0:
            change_percent = ((current_total - previous_total) / previous_total) * 100
        else:
            change_percent = 0
    else:
        change_percent = 0

    return jsonify({
        'comparison': comparison_data,
        'trend': 'increasing' if change_percent > 5 else 'decreasing' if change_percent < -5 else 'stable',
        'change_percent': round(change_percent, 2)
    }), 200

@bp.route('/category/<category>', methods=['GET'])
@jwt_required()
def get_category_insights(category):
    """Get detailed insights for a specific category"""
    current_user_id = get_jwt_identity()

    expenses = Expense.query.filter_by(
        user_id=current_user_id,
        category=category
    ).all()

    if not expenses:
        return jsonify({'error': f'No expenses found for category: {category}'}), 404

    total = sum(exp.amount for exp in expenses)
    average = total / len(expenses)

    # Get date range
    dates = [exp.date for exp in expenses]
    min_date = min(dates)
    max_date = max(dates)

    # Get trend
    expenses_data = [exp.to_dict() for exp in expenses]
    trend = predictor.predict_category_trend(expenses_data, category, months=3)

    return jsonify({
        'category': category,
        'total': round(total, 2),
        'count': len(expenses),
        'average': round(average, 2),
        'min_amount': round(min(exp.amount for exp in expenses), 2),
        'max_amount': round(max(exp.amount for exp in expenses), 2),
        'date_range': {
            'start': min_date.isoformat(),
            'end': max_date.isoformat()
        },
        'trend': trend,
        'recent_expenses': [exp.to_dict() for exp in sorted(expenses, key=lambda x: x.date, reverse=True)[:10]]
    }), 200

@bp.route('/recommendations', methods=['GET'])
@jwt_required()
def get_recommendations():
    """Get actionable recommendations based on spending patterns"""
    current_user_id = get_jwt_identity()

    expenses = Expense.query.filter_by(user_id=current_user_id).all()

    if not expenses:
        return jsonify({'message': 'No expenses found'}), 404

    expenses_data = [expense.to_dict() for expense in expenses]
    insights = predictor.get_spending_insights(expenses_data)
    anomalies = predictor.identify_anomalies(expenses_data)

    recommendations = []

    # Recommendation based on top category
    top_category = insights.get('top_category')
    top_percentage = insights.get('category_percentages', {}).get(top_category, 0)

    if top_percentage > 40:
        recommendations.append({
            'type': 'warning',
            'title': f'High spending in {top_category}',
            'message': f'{top_category} accounts for {top_percentage}% of your total spending. Consider reviewing expenses in this category.',
            'priority': 'high'
        })

    # Recommendation based on trend
    if insights.get('monthly_trend') == 'increasing':
        recommendations.append({
            'type': 'info',
            'title': 'Spending is increasing',
            'message': 'Your spending has increased compared to the previous month. Review your recent expenses to identify areas for potential savings.',
            'priority': 'medium'
        })

    # Recommendation based on anomalies
    if len(anomalies) > 0:
        recommendations.append({
            'type': 'alert',
            'title': f'{len(anomalies)} unusual expenses detected',
            'message': f'We found {len(anomalies)} expenses that are significantly different from your usual pattern. Review these to ensure accuracy.',
            'priority': 'medium',
            'details': anomalies[:3]
        })

    # General recommendations
    if insights.get('number_of_transactions', 0) < 10:
        recommendations.append({
            'type': 'tip',
            'title': 'Track more expenses',
            'message': 'The more expenses you track, the better insights and predictions we can provide.',
            'priority': 'low'
        })

    if not recommendations:
        recommendations.append({
            'type': 'success',
            'title': 'Great job!',
            'message': 'Your spending patterns look healthy. Keep tracking your expenses consistently.',
            'priority': 'low'
        })

    return jsonify({
        'recommendations': recommendations,
        'count': len(recommendations)
    }), 200
