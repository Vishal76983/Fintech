from flask import Blueprint, request, jsonify, session
from app.ai.assistant import get_ai_response

ai_bp = Blueprint('ai', __name__)

@ai_bp.route('/ai-assistant', methods=['POST'])
def ai_assistant():
    try:
        data = request.get_json()
        email = data.get('email')
        message = data.get('message')

        if not email or not message:
            return jsonify({'error': 'Email and message are required.'}), 400

        # Retrieve and update session-based conversation history
        if 'chat_history' not in session:
            session['chat_history'] = []
            
        history_text = "\n".join(session['chat_history'])
        
        # Fetch intelligent response based on context, query, and history
        ai_response = get_ai_response(email, message, history_text)

        # Update history with the last exchange
        session['chat_history'].append(f"User: {message}")
        session['chat_history'].append(f"AI: {ai_response}")
        session['chat_history'] = session['chat_history'][-10:] # Keep last 5 exchanges
        session.modified = True

        return jsonify({
            'success': True,
            'response': ai_response
        }), 200

    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e),
            'response': "I'm having trouble analyzing your data right now. Please try again."
        }), 500

@ai_bp.route('/ai/advice', methods=['GET'])
def ai_advice():
    try:
        email = request.args.get('email')
        if not email:
            return jsonify({'error': 'Email is required.'}), 400

        from app.database.models import User
        user = User.query.filter_by(email=email).first()
        if not user:
            return jsonify({'error': 'User data not found for analysis.'}), 404

        from app.ai.assistant import generate_advice
        advice_data = generate_advice(user.id)
        
        return jsonify({
            'success': True,
            **advice_data
        }), 200

    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500
