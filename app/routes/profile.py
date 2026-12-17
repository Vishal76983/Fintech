from flask import Blueprint, request, jsonify
from app import db
from app.database.models import User

profile_bp = Blueprint('profile', __name__)

@profile_bp.route('/updateUser', methods=['POST'])
def update_user():
    try:
        data = request.get_json()
        email = data.get('email')
        salary = data.get('salary')

        if not email:
            return jsonify({'error': 'Email is required.'}), 400

        user = User.query.filter_by(email=email).first()
        if not user:
            return jsonify({'error': 'User not found.'}), 404

        # In the simple implementation, only salary is updated.
        # But we could extend this to update other profile info.
        if salary is not None:
            user.salary = float(salary)
            
        db.session.commit()

        return jsonify({
            'success': True,
            'user': user.to_dict()
        }), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@profile_bp.route('/resetUser', methods=['POST'])
def reset_user():
    try:
        data = request.get_json()
        email = data.get('email')

        if not email:
            return jsonify({'error': 'Email is required.'}), 400

        user = User.query.filter_by(email=email).first()
        if not user:
            return jsonify({'error': 'User not found.'}), 404

        # Delete all expenses and goals associated with this user
        from app.database.models import Expense, SavingGoal
        Expense.query.filter_by(user_id=user.id).delete()
        SavingGoal.query.filter_by(user_id=user.id).delete()
        
        db.session.commit()

        return jsonify({'success': True, 'message': 'User data reset successfully.'}), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500
