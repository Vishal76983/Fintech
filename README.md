# FinTech – AI-Powered Personal Finance & Wealth Management System

A robust, full-stack financial advisory and management platform designed to help users track expenses, set savings goals, and receive intelligent financial insights.

---

## 📝 Abstract
In today's fast-paced digital economy, managing personal finances is becoming increasingly complex. This project, **FinTech**, is a web-based application designed to bridge the gap between simple expense tracking and comprehensive wealth management. Built using the **Flask (Python)** framework and **PostgreSQL** database, the system provides a secure and scalable environment for users to log their financial activities. The application features user authentication, dynamic expense categorization, savings goal tracking, and an AI-powered advisory assistant to offer personalized financial guidance.

## 🚀 Introduction
Many individuals struggle with financial literacy and consistent tracking of their monthly expenditures. Traditional methods like notebooks or spreadsheets are often tedious and lack real-time insights.
**FinTech** is designed to solve this problem by providing a centralized, user-friendly interface to manage money. Its purpose is to empower users with data-driven insights into their spending habits, helping them save more and invest wisely.

## 🎯 Objectives
The primary objectives of this system are:
*   To provide a **secure authentication system** for multiple users.
*   To enable **real-time expense tracking** with categorization.
*   To facilitate **savings goal planning** with monthly target calculations.
*   To offer **interactive dashboard analytics** (Salary vs. Expenses vs. Savings).
*   To provide **AI-based financial advice** and tips for better money management.

## ✨ Features
### User-Side Features:
*   **Secure Authentication**: Register and login with encrypted passwords.
*   **Dynamic Dashboard**: Visual representation of total income, spending, and savings rate.
*   **Expense Management**: Add, view, and categorize expenses (Food, Transport, Bills, etc.).
*   **Savings Planner**: Create goals with specific target amounts and durations.
*   **AI Advisory Assistant**: Interactive chat interface for financial tips and 50/30/20 rule guidance.
*   **Profile Management**: Update salary and personal information in real-time.

### System-Side Features:
*   **Relational Database**: Persistent storage for all user data using PostgreSQL.
*   **RESTful APIs**: Modular backend routes for seamless communication.
*   **Bcrypt Security**: Industry-standard hashing for user data protection.
*   **Responsive Design**: A sleek, modern UI that works across various screen sizes.

## 🛠️ Tech Stack
*   **Frontend**: HTML5, CSS3 (Vanilla), JavaScript (ES6+)
*   **Backend**: Python 3.11, Flask (Web Framework)
*   **Database**: PostgreSQL (Relational Database Management)
*   **Libraries**: Flask-SQLAlchemy (ORM), Flask-Bcrypt (Security), Flask-Cors, Psycopg2-binary.

## 🏗️ System Architecture
The system follows a **Model-View-Controller (MVC)** inspired architecture:
1.  **Frontend (View)**: The browser-based interface where users interact with HTML/CSS/JS.
2.  **Backend (Controller)**: Flask Blueprints handle API requests, process logic, and interact with the database.
3.  **Database (Model)**: PostgreSQL stores structured data in tables (Users, Expenses, Goals).
4.  **Integration**: The frontend sends JSON data to the Flask backend via `fetch` API, and the backend responds with processed JSON data.

## 📂 Project Structure
```text
project/
├── app/
│   ├── __init__.py        # App factory & extension initialization
│   ├── database/          # Database models & configuration
│   │   └── models.py      # SQLAlchemy PostgreSQL models
│   └── routes/            # Modular API routes (Auth, Expenses, etc.)
├── templates/             # HTML template files for Flask rendering
├── static/                # Static assets (CSS, JS, Images)
├── .env                   # Environment variables (credentials)
├── app.py                 # Main server entry point
├── requirements.txt       # Python dependencies list
└── README.md              # Project documentation
```

## ⚙️ Installation & Setup (Windows)
Follow these steps to set up the project on your local machine:

1.  **Extract the project folder** to your preferred directory.
2.  **Open Command Prompt (CMD)** and navigate to the project root:
    ```cmd
    cd c:\path\to\your\project
    ```
3.  **Create a Virtual Environment** (Optional but recommended):
    ```cmd
    python -m venv venv
    venv\Scripts\activate
    ```
4.  **Install Dependencies**:
    ```cmd
    pip install -r requirements.txt
    ```

## 🔑 Environment Variables (.env)
Create a file named **`.env`** in the root directory and add the following configuration:
```ini
# Flask App Settings
SECRET_KEY=yoursecretkey_here

# PostgreSQL Database Configuration
# Format: postgresql://username:password@localhost:5432/database_name
DATABASE_URL=postgresql://postgres:your_password@localhost:5432/fintech_db

# Port to run the server
PORT=8089
```

## 💾 Database Setup (Postgres)
1.  Open **psql (SQL Shell)** or **pgAdmin 4**.
2.  Create the database by running:
    ```sql
    CREATE DATABASE fintech_db;
    ```
3.  The system will automatically create the required tables (`users`, `expenses`, `savings_goals`) when you start the server for the first time.

## 🚀 How to Run the Project
Ensure your PostgreSQL server is running, then execute:
```cmd
python app.py
```
> 💡 Once the server starts, open your browser and navigate to: **`http://localhost:8089`**

## 🌐 API Endpoints
| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/saveUser` | POST | User Registration (new account) |
| `/api/loginUser` | POST | User Authentication (login) |
| `/api/saveExpense`| POST | Store a new user expenditure |
| `/api/getExpenses`| GET | List all expenses for a specific email |
| `/api/updateUser` | POST | Update user salary and profile data |
| `/api/getGoals` | GET | Retrieve user-saved savings goals |

## 📸 Screenshots
*(Add your project screenshots here for visual presentation)*
> [Add Screenshot: Index / Login Page]
> [Add Screenshot: Dashboard Overview]
> [Add Screenshot: Expenses Tracking]
> [Add Screenshot: AI Advisory Chat]

## ✅ Advantages
*   **Security**: Passwords are never stored in plain text (Bcrypt hashing).
*   **Scalability**: PostgreSQL handles large volumes of data efficiently.
*   **Performance**: Modular Flask routes ensure fast response times.
*   **Automation**: Real-time savings and rate calculations.

## ⚠️ Limitations
*   Requires a local installation of PostgreSQL.
*   Does not currently support multi-currency (Default: INR ₹).
*   Real-time notifications (Email/SMS) are not yet implemented.

## 🔮 Future Scope
*   **Investment Tracking**: Integration with external APIs for stock/mutual fund tracking.
*   **Report Generation**: Export monthly financial reports in PDF or CSV format.
*   **Mobile App**: Porting the frontend to React Native or Flutter for mobile access.
*   **Advanced AI**: Using OpenAI API for more advanced, contextual financial advice.

## 🏁 Conclusion
The **FinTech** project successfully demonstrates a modern full-stack web application structure. By combining the power of Python's Flask framework with the reliability of PostgreSQL, it provides a stable and secure platform for personal wealth management. This system serves as a solid foundation for building more advanced financial technology solutions in the future.

## 📚 References
*   [Flask Documentation](https://flask.palletsprojects.com/)
*   [PostgreSQL Documentation](https://www.postgresql.org/docs/)
*   [MDN Web Docs (JavaScript)](https://developer.mozilla.org/)

## 📜 License
This project is licensed under the **MIT License**.
