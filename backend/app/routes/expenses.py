from flask import Blueprint, request, jsonify, send_file
from flask_jwt_extended import jwt_required, get_jwt_identity
from datetime import datetime, date
from app import db
from app.models.expense import Expense
from app.ml.categorizer import ExpenseCategorizer
from app.utils.csv_handler import CSVHandler
import io

bp = Blueprint('expenses', __name__, url_prefix='/api/expenses')
categorizer = ExpenseCategorizer()

@bp.route('', methods=['GET'])
@jwt_required()
def get_expenses():
    """Get all expenses for current user"""
    current_user_id = get_jwt_identity()

    # Query parameters for filtering
    category = request.args.get('category')
    start_date = request.args.get('start_date')
    end_date = request.args.get('end_date')
    limit = request.args.get('limit', type=int)

    query = Expense.query.filter_by(user_id=current_user_id)

    # Apply filters
    if category:
        query = query.filter_by(category=category)

    if start_date:
        try:
            start = datetime.strptime(start_date, '%Y-%m-%d').date()
            query = query.filter(Expense.date >= start)
        except ValueError:
            return jsonify({'error': 'Invalid start_date format. Use YYYY-MM-DD'}), 400

    if end_date:
        try:
            end = datetime.strptime(end_date, '%Y-%m-%d').date()
            query = query.filter(Expense.date <= end)
        except ValueError:
            return jsonify({'error': 'Invalid end_date format. Use YYYY-MM-DD'}), 400

    # Order by date descending
    query = query.order_by(Expense.date.desc())

    if limit:
        query = query.limit(limit)

    expenses = query.all()

    return jsonify({
        'expenses': [expense.to_dict() for expense in expenses],
        'count': len(expenses)
    }), 200

@bp.route('/<int:expense_id>', methods=['GET'])
@jwt_required()
def get_expense(expense_id):
    """Get a specific expense"""
    current_user_id = get_jwt_identity()
    expense = Expense.query.filter_by(id=expense_id, user_id=current_user_id).first()

    if not expense:
        return jsonify({'error': 'Expense not found'}), 404

    return jsonify({'expense': expense.to_dict()}), 200

@bp.route('', methods=['POST'])
@jwt_required()
def create_expense():
    """Create a new expense"""
    current_user_id = get_jwt_identity()
    data = request.get_json()

    if not data:
        return jsonify({'error': 'No data provided'}), 400

    # Validate required fields
    description = data.get('description')
    amount = data.get('amount')
    expense_date = data.get('date')

    if not description or amount is None or not expense_date:
        return jsonify({'error': 'Description, amount, and date are required'}), 400

    try:
        amount = float(amount)
        if amount <= 0:
            return jsonify({'error': 'Amount must be positive'}), 400
    except ValueError:
        return jsonify({'error': 'Invalid amount format'}), 400

    try:
        expense_date = datetime.strptime(expense_date, '%Y-%m-%d').date()
    except ValueError:
        return jsonify({'error': 'Invalid date format. Use YYYY-MM-DD'}), 400

    # Auto-categorize if category not provided
    category = data.get('category')
    if not category:
        category = categorizer.categorize(description, amount)

    # Create expense
    expense = Expense(
        user_id=current_user_id,
        description=description,
        amount=amount,
        category=category,
        date=expense_date,
        notes=data.get('notes'),
        is_recurring=data.get('is_recurring', False)
    )

    try:
        db.session.add(expense)
        db.session.commit()

        return jsonify({
            'message': 'Expense created successfully',
            'expense': expense.to_dict()
        }), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({'error': f'Failed to create expense: {str(e)}'}), 500

@bp.route('/<int:expense_id>', methods=['PUT'])
@jwt_required()
def update_expense(expense_id):
    """Update an existing expense"""
    current_user_id = get_jwt_identity()
    expense = Expense.query.filter_by(id=expense_id, user_id=current_user_id).first()

    if not expense:
        return jsonify({'error': 'Expense not found'}), 404

    data = request.get_json()
    if not data:
        return jsonify({'error': 'No data provided'}), 400

    # Update fields
    if 'description' in data:
        expense.description = data['description']

    if 'amount' in data:
        try:
            amount = float(data['amount'])
            if amount <= 0:
                return jsonify({'error': 'Amount must be positive'}), 400
            expense.amount = amount
        except ValueError:
            return jsonify({'error': 'Invalid amount format'}), 400

    if 'category' in data:
        expense.category = data['category']

    if 'date' in data:
        try:
            expense.date = datetime.strptime(data['date'], '%Y-%m-%d').date()
        except ValueError:
            return jsonify({'error': 'Invalid date format. Use YYYY-MM-DD'}), 400

    if 'notes' in data:
        expense.notes = data['notes']

    if 'is_recurring' in data:
        expense.is_recurring = bool(data['is_recurring'])

    try:
        db.session.commit()
        return jsonify({
            'message': 'Expense updated successfully',
            'expense': expense.to_dict()
        }), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({'error': f'Failed to update expense: {str(e)}'}), 500

@bp.route('/<int:expense_id>', methods=['DELETE'])
@jwt_required()
def delete_expense(expense_id):
    """Delete an expense"""
    current_user_id = get_jwt_identity()
    expense = Expense.query.filter_by(id=expense_id, user_id=current_user_id).first()

    if not expense:
        return jsonify({'error': 'Expense not found'}), 404

    try:
        db.session.delete(expense)
        db.session.commit()
        return jsonify({'message': 'Expense deleted successfully'}), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({'error': f'Failed to delete expense: {str(e)}'}), 500

@bp.route('/import/csv', methods=['POST'])
@jwt_required()
def import_csv():
    """Import expenses from CSV file"""
    current_user_id = get_jwt_identity()

    if 'file' not in request.files:
        return jsonify({'error': 'No file provided'}), 400

    file = request.files['file']

    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400

    if not file.filename.endswith('.csv'):
        return jsonify({'error': 'File must be a CSV'}), 400

    try:
        csv_content = file.read().decode('utf-8')
        expenses_data = CSVHandler.parse_csv(csv_content)

        created_expenses = []
        for expense_data in expenses_data:
            # Auto-categorize if not provided
            if not expense_data.get('category'):
                expense_data['category'] = categorizer.categorize(
                    expense_data['description'],
                    expense_data['amount']
                )

            expense = Expense(
                user_id=current_user_id,
                description=expense_data['description'],
                amount=expense_data['amount'],
                category=expense_data['category'],
                date=datetime.strptime(expense_data['date'], '%Y-%m-%d').date(),
                notes=expense_data.get('notes'),
                is_recurring=expense_data.get('is_recurring', False)
            )
            db.session.add(expense)
            created_expenses.append(expense)

        db.session.commit()

        return jsonify({
            'message': f'Successfully imported {len(created_expenses)} expenses',
            'count': len(created_expenses),
            'expenses': [exp.to_dict() for exp in created_expenses]
        }), 201

    except ValueError as e:
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': f'Import failed: {str(e)}'}), 500

@bp.route('/export/csv', methods=['GET'])
@jwt_required()
def export_csv():
    """Export expenses to CSV file"""
    current_user_id = get_jwt_identity()

    expenses = Expense.query.filter_by(user_id=current_user_id).order_by(Expense.date.desc()).all()

    if not expenses:
        return jsonify({'error': 'No expenses to export'}), 404

    expenses_data = [expense.to_dict() for expense in expenses]
    csv_content = CSVHandler.generate_csv(expenses_data)

    # Create file-like object
    csv_file = io.BytesIO(csv_content.encode('utf-8'))
    csv_file.seek(0)

    return send_file(
        csv_file,
        mimetype='text/csv',
        as_attachment=True,
        download_name=f'expenses_{datetime.now().strftime("%Y%m%d")}.csv'
    )

@bp.route('/categories', methods=['GET'])
@jwt_required()
def get_categories():
    """Get all unique categories for current user"""
    current_user_id = get_jwt_identity()

    categories = db.session.query(Expense.category).filter_by(
        user_id=current_user_id
    ).distinct().all()

    category_list = [cat[0] for cat in categories]

    return jsonify({'categories': category_list}), 200
