import os
from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt
from flask_cors import CORS
from dotenv import load_dotenv

# Initialize Extensions
load_dotenv()
db = SQLAlchemy()
bcrypt = Bcrypt()

def create_app():
    # Initialize professional Flask app
    app = Flask(__name__, 
                template_folder='../templates', 
                static_folder='../static', 
                static_url_path='/static')
    
    # App Config
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'default-secret-key')
    app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    # Init extensions with app
    db.init_app(app)
    bcrypt.init_app(app)
    CORS(app)
    
    # Register core blueprints
    from app.routes.auth import auth_bp
    from app.routes.expenses import expenses_bp
    from app.routes.goals import goals_bp
    from app.routes.profile import profile_bp
    from app.routes.ai import ai_bp
    
    app.register_blueprint(auth_bp, url_prefix='/api')
    app.register_blueprint(expenses_bp, url_prefix='/api')
    app.register_blueprint(goals_bp, url_prefix='/api')
    app.register_blueprint(profile_bp, url_prefix='/api')
    app.register_blueprint(ai_bp, url_prefix='/api')
    
    # Main Static Routes
    @app.route('/')
    def index():
        return render_template('index.html')

    @app.route('/<path:filename>')
    def serve_html(filename):
        if filename.endswith('.html'):
            return render_template(filename)
        return app.send_static_file(filename)

    return app
