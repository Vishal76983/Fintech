import os
import json
import warnings
import google.generativeai as genai
from sqlalchemy import func
from app import db
from app.database.models import User, Expense, SavingGoal

# Ignore specific framework warnings
warnings.filterwarnings("ignore", category=FutureWarning)

def get_user_financial_data(user_id):
    """Fetch and aggregate user financial data using SQL."""
    user = User.query.get(user_id)
    if not user:
        return None

    # Database-level aggregation
    category_expenses = db.session.query(
        Expense.category, 
        func.sum(Expense.amount).label('total')
    ).filter(Expense.user_id == user_id).group_by(Expense.category).all()

    total_expenses = db.session.query(func.sum(Expense.amount)).filter(Expense.user_id == user_id).scalar() or 0.0

    # Summary data structures
    expenses_summary = {
        "total": float(total_expenses),
        "breakdown": {cat: float(total) for cat, total in category_expenses},
        "highest_cat": max(category_expenses, key=lambda x: x[1])[0] if category_expenses else "None"
    }

    goals = SavingGoal.query.filter_by(user_id=user_id).all()
    goals_summary = [
        {
            "name": g.goal_name,
            "target": g.target_amount,
            "saved": g.saved_amount,
            "months": g.months,
            "progress": (g.saved_amount / g.target_amount * 100) if g.target_amount > 0 else 0
        } for g in goals
    ]

    return {
        "user_name": user.name,
        "salary": user.salary,
        "expenses": expenses_summary,
        "goals": goals_summary
    }

def format_data(expenses, goals):
    """Format numerical data into a readable summary for AI context."""
    total_spent = expenses['total']
    summary = f"Total Spending: ₹{total_spent:.2f}\n"
    
    if expenses['breakdown']:
        summary += "Breakdown:\n"
        for cat, amt in expenses['breakdown'].items():
            pct = (amt / total_spent * 100) if total_spent > 0 else 0
            summary += f"- {cat}: ₹{amt:.2f} ({pct:.1f}%)\n"
        summary += f"Highest Spending: {expenses['highest_cat']}\n"
    
    if goals:
        summary += "Goals Progress:\n"
        for goal in goals:
            summary += f"- {goal['name']}: ₹{goal['saved']:.2f}/₹{goal['target']:.2f} ({goal['progress']:.1f}%). Target: {goal['months']} months.\n"
    
    return summary

def build_prompt(summary, user_name, salary, user_query=None):
    """Construct the system and user prompt for the generative model."""
    prompt = f"User: {user_name}, Salary: ₹{salary:.2f}\nData:\n{summary}\n"
    prompt += f"""
    Role: Senior Financial Advisor.
    Instructions:
    1. Start your response by greeting the user {user_name} personally.
    2. Refer to their salary (₹{salary:.2f}) and total spending to make the advice feel personal.
    3. Suggest at least one specific actionable step to reduce spending or save for their goals.
    4. Maintain a friendly and encouraging tone.
    5. Always base your advice on the provided data.
    """
    
    if user_query:
        prompt += f"\nUser Question: {user_query}\n"
    else:
        prompt += "\nAnalysis: Provide 3 insights and 2 suggestions."
    
    return prompt

def get_ai_response(user_email, user_query, history=None):
    """Main chatbot endpoint logic with smart fallback support."""
    user = User.query.filter_by(email=user_email).first()
    if not user: return "Please login."

    data = get_user_financial_data(user.id)
    if not data or (data['expenses']['total'] == 0 and not data['goals']):
        return "No data available. Start adding expenses or goals!"

    api_key = os.getenv('GEMINI_API_KEY')
    if api_key:
        try:
            genai.configure(api_key=api_key)
            model = genai.GenerativeModel('gemini-flash-latest')
            summary = format_data(data['expenses'], data['goals'])
            prompt = build_prompt(summary, data['user_name'], data['salary'], user_query)
            context_prompt = f"System: You are an interactive financial assistant. Address the user by name. Use their data to give specific advice.\nHistory:\n{history}\n\n{prompt}" if history else prompt
            response = model.generate_content(context_prompt, generation_config={"temperature": 0.7})
            return response.text.strip()
        except Exception as e:
            print(f"Gemini API Error in get_ai_response: {e}")
            return get_smart_fallback(data, user_query)
    
    return get_smart_fallback(data, user_query)

def get_smart_fallback(data, query=""):
    """Logical rule-based fallback when AI is unavailable."""
    query = query.lower()
    name, spent, salary, highest = data['user_name'], data['expenses']['total'], data['salary'], data['expenses']['highest_cat']
    amt, savings = data['expenses']['breakdown'].get(highest, 0), salary - spent
    
    if any(k in query for k in ["save", "reduce", "cut", "spending"]):
        return f"Hi {name}, your biggest expense is {highest} (₹{amt:.2f}). Reducing it by 20% would save you ₹{amt*0.2:.2f} monthly!"
    
    if any(k in query for k in ["buy", "car", "goal", "target"]):
        if data['goals']:
            g = data['goals'][0]
            needed = g['target'] - g['saved']
            months = needed / (savings if savings > 0 else 1)
            return f"To buy '{g['name']}', you need ₹{needed:.2f}. At your savings rate, expect to achieve it in ~{int(months)} months."
        return "Set a 'Saving Goal' in the planner so I can help calculate your target timeline!"

    return f"Hi {name}, you've spent ₹{spent:.2f} ({ (spent/salary*100) if salary > 0 else 0 :.1f}% of income). Top category: {highest}."

def generate_advice(user_id):
    """Structured advisory endpoint logic."""
    data = get_user_financial_data(user_id)
    if not data: return {"advice": "No data available."}

    summary = format_data(data['expenses'], data['goals'])
    api_key = os.getenv('GEMINI_API_KEY')
    
    if api_key:
        try:
            genai.configure(api_key=api_key)
            model = genai.GenerativeModel('gemini-flash-latest')
            prompt = build_prompt(summary, data['user_name'], data['salary']) + "\nOutput JSON with keys: advice (str), insights (list), suggestions (list)."
            res = model.generate_content(prompt, generation_config={"temperature": 0.6}).text.strip()
            if "```" in res: res = res.split("```")[1].replace("json", "").strip()
            return json.loads(res)
        except Exception as e:
            print(f"Gemini API Error in generate_advice: {e}")
            return get_structured_fallback(data)
    
    return get_structured_fallback(data)

def get_structured_fallback(data):
    """Static structured fallback data."""
    salary, spent, savings = data['salary'], data['expenses']['total'], data['salary'] - data['expenses']['total']
    highest, amt = data['expenses']['highest_cat'], data['expenses']['breakdown'].get(data['expenses']['highest_cat'], 0)
    
    return {
        "advice": f"You are saving {((savings/salary)*100) if salary > 0 else 0:.1f}% of your income.",
        "insights": [f"Total spend: ₹{spent:.2f}", f"Highest expense: {highest}"],
        "suggestions": [f"Reduce {highest} by 15% to save ₹{amt*0.15:.2f}.", "Keep tracking your daily expenses."]
    }
