from flask import Blueprint, request, jsonify
from app import db
from app.database.models import Expense, User

expenses_bp = Blueprint('expenses', __name__)

@expenses_bp.route('/saveExpense', methods=['POST'])
def save_expense():
    try:
        data = request.get_json()
        email = data.get('email')
        description = data.get('description')
        category = data.get('category')
        amount = data.get('amount')
        date = data.get('date')

        if not email or not description or not category or not amount or not date:
            return jsonify({'error': 'All fields are required.'}), 400

        user = User.query.filter_by(email=email).first()
        if not user:
            return jsonify({'error': 'User not found.'}), 404

        new_expense = Expense(
            user_id=user.id,
            description=description,
            category=category,
            amount=amount,
            date=date
        )

        db.session.add(new_expense)
        db.session.commit()

        return jsonify({'success': True}), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@expenses_bp.route('/getExpenses', methods=['GET'])
def get_expenses():
    try:
        email = request.args.get('email')

        if not email:
            return jsonify([]), 200

        user = User.query.filter_by(email=email).first()
        if not user:
            return jsonify([]), 200

        # Return latest expenses first
        expenses = Expense.query.filter_by(user_id=user.id).order_by(Expense.id.desc()).all()
        return jsonify([e.to_dict() for e in expenses]), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500
