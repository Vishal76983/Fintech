from flask import Blueprint, request, jsonify
from app import db
from app.database.models import SavingGoal, User

goals_bp = Blueprint('goals', __name__)

@goals_bp.route('/goals', methods=['POST'])
def create_goal():
    try:
        data = request.get_json()
        email = data.get('email')
        name = data.get('goal_name', '').strip()
        target = float(data.get('target_amount', 0))
        saved = float(data.get('saved_amount', 0))
        months = int(data.get('months', 1))

        if not email or not name or target <= 0 or months <= 0 or saved < 0:
            return jsonify({'error': 'Invalid data. All fields required and amounts must be positive.'}), 400

        user = User.query.filter_by(email=email).first()
        if not user:
            return jsonify({'error': 'User not found.'}), 404

        new_goal = SavingGoal(
            user_id=user.id,
            goal_name=name,
            target_amount=target,
            saved_amount=saved,
            months=months
        )

        db.session.add(new_goal)
        db.session.commit()
        return jsonify({'success': True, 'goal': new_goal.to_dict()}), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@goals_bp.route('/goals', methods=['GET'])
def get_user_goals():
    try:
        email = request.args.get('email')
        if not email:
            return jsonify({'error': 'Email is required.'}), 400

        user = User.query.filter_by(email=email).first()
        if not user:
            return jsonify([]), 200

        goals = SavingGoal.query.filter_by(user_id=user.id).all()
        return jsonify([g.to_dict() for g in goals]), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@goals_bp.route('/goals/<int:goal_id>', methods=['PUT', 'PATCH'])
def update_goal(goal_id):
    try:
        data = request.get_json()
        goal = SavingGoal.query.get(goal_id)
        if not goal:
            return jsonify({'error': 'Goal not found.'}), 404

        if 'saved_amount' in data:
            saved = float(data.get('saved_amount'))
            if saved < 0:
                return jsonify({'error': 'Saved amount cannot be negative.'}), 400
            goal.saved_amount = saved
            
        if 'goal_name' in data:
            goal.goal_name = data.get('goal_name').strip()
            
        if 'target_amount' in data:
            goal.target_amount = float(data.get('target_amount'))
            
        db.session.commit()
        return jsonify({'success': True, 'goal': goal.to_dict()}), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@goals_bp.route('/goals/<int:goal_id>', methods=['DELETE'])
def remove_goal(goal_id):
    try:
        goal = SavingGoal.query.get(goal_id)
        if not goal:
            return jsonify({'error': 'Goal not found.'}), 404

        db.session.delete(goal)
        db.session.commit()
        return jsonify({'success': True}), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

# Legacy endpoints for compatibility if needed
@goals_bp.route('/saveGoal', methods=['POST'])
def save_goal_legacy():
    return create_goal()

@goals_bp.route('/getGoals', methods=['GET'])
def get_goals_legacy():
    return get_user_goals()

@goals_bp.route('/deleteGoal', methods=['DELETE'])
def delete_goal_legacy():
    goal_id = request.args.get('id')
    if not goal_id: return jsonify({'error': 'ID required'}), 400
    return remove_goal(int(goal_id))
