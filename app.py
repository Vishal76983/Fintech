import os
import warnings
# Suppress unnecessary framework warnings to keep terminal clean
warnings.filterwarnings("ignore", category=FutureWarning)
from app import create_app, db

app = create_app()

# Initialize the database on startup if it doesn't exist
with app.app_context():
    from app.database.models import User, Expense, SavingGoal
    try:
        db.create_all()
        print("✅ Database tables created successfully.")
    except Exception as e:
        print(f"❌ Error creating database tables: {e}")

if __name__ == '__main__':
    # Using 8089 to avoid port conflicts
    app.run(host='127.0.0.1', port=8089, debug=True) 
