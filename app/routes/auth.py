from flask import Blueprint, request, jsonify
from app import db, bcrypt
from app.database.models import User

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/saveUser', methods=['POST'])
def register():
    try:
        data = request.get_json()
        name = data.get('name')
        email = data.get('email')
        password = data.get('password')
        salary = data.get('salary', 0.0)

        if not email or not password or not name:
            return jsonify({'error': 'All fields are required.'}), 400

        # Check if user already exists
        user_exists = User.query.filter_by(email=email).first()
        if user_exists:
            return jsonify({'error': 'Email address already in use.'}), 400

        # Hash password and create new user
        password_hash = bcrypt.generate_password_hash(password).decode('utf-8')
        new_user = User(
            name=name, 
            email=email, 
            password_hash=password_hash, 
            salary=salary
        )
        
        db.session.add(new_user)
        db.session.commit()

        return jsonify({
            'success': True,
            'user': new_user.to_dict()
        }), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@auth_bp.route('/loginUser', methods=['POST'])
def login():
    try:
        data = request.get_json()
        email = data.get('email')
        password = data.get('password')

        if not email or not password:
            return jsonify({'error': 'Email and password are required.'}), 400

        user = User.query.filter_by(email=email).first()
        if user and bcrypt.check_password_hash(user.password_hash, password):
            return jsonify({
                'success': True,
                'user': user.to_dict()
            }), 200
        else:
            return jsonify({'error': 'Invalid email or password.'}), 401

    except Exception as e:
        return jsonify({'error': str(e)}), 500
