from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# -----------------------------
# Sample Spending Data
# -----------------------------
expenses = {
    "food": 12000,
    "shopping": 8000,
    "transport": 5000,
    "entertainment": 3000
}

# -----------------------------
# Budget Function
# -----------------------------
def create_budget(income):

    savings = income * 0.20
    needs = income * 0.50
    wants = income * 0.30

    return {
        "Needs": needs,
        "Wants": wants,
        "Savings": savings
    }

# -----------------------------
# Investment Advice
# -----------------------------
def investment_advice(amount):

    if amount < 5000:
        return "Start with a savings account."

    elif amount < 50000:
        return "Consider mutual funds."

    else:
        return "Diversify into stocks and real estate."

# -----------------------------
# Spending Analysis
# -----------------------------
def analyze_spending():

    highest = max(expenses, key=expenses.get)

    return f"You spend most on {highest}."

# -----------------------------
# Saving Tips
# -----------------------------
def saving_tips():

    tips = [
        "Track daily expenses.",
        "Avoid unnecessary shopping.",
        "Cook meals at home.",
        "Set monthly saving goals."
    ]

    return tips

# -----------------------------
# Homepage
# -----------------------------
@app.route("/")
def home():
    return render_template("index.html")

# -----------------------------
# Chatbot API
# -----------------------------
@app.route("/chat", methods=["POST"])
def chat():

    user_message = request.json["message"].lower()

    response = ""

    if "budget" in user_message:

        income = 50000
        budget = create_budget(income)

        response = f"""
Budget Plan:
Needs: {budget['Needs']}
Wants: {budget['Wants']}
Savings: {budget['Savings']}
"""

    elif "investment" in user_message:

        response = investment_advice(20000)

    elif "spending" in user_message:

        response = analyze_spending()

    elif "saving" in user_message:

        response = "\\n".join(saving_tips())

    else:

        response = "Please ask about budget, investment, spending, or saving tips."

    return jsonify({"reply": response})

# -----------------------------
# Run App
# -----------------------------
if __name__ == "__main__":
    app.run(debug=True)
