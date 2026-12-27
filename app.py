
from flask import Flask, render_template, request, redirect
import sqlite3
import os
from dotenv import load_dotenv
from google import genai

# Flask App
app = Flask(__name__)

# Gemini API Setup
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key) if api_key else None


# Database mein AI result column add karna
connection = sqlite3.connect("supportpilot.db")
cursor = connection.cursor()

cursor.execute("PRAGMA table_info(complaints)")
columns = [column[1] for column in cursor.fetchall()]

if columns and "ai_result" not in columns:
    cursor.execute(
        "ALTER TABLE complaints ADD COLUMN ai_result TEXT"
    )

connection.commit()
connection.close()


# Home Page
@app.route("/")
def home():
    return render_template("index.html")


# Submit Complaint
@app.route("/submit", methods=["POST"])
def submit():

    name = request.form["name"]
    complaint = request.form["complaint"]

    # Gemini AI Analysis
    ai_result = "AI is temporarily unavailable. Please try again later."

    if client:
        try:
            response = client.models.generate_content(
                model="gemini-3.8-flash",
                contents=f"""
                You are SupportPilot AI, a customer support assistant.

                Analyse this customer complaint:
                {complaint}

                Give:
                1. Complaint Category
                2. Priority (High, Medium or Low)
                3. Problem Summary
                4. Suggested Reply to Customer
                """
            )

            ai_result = response.text or "AI could not generate a response."

        except Exception as e:
            print("Gemini AI Error:", e)

    # Category Detection
    if "payment" in complaint.lower():
        category = "Payment Issue"

    elif "order" in complaint.lower():
        category = "Order Issue"

    else:
        category = "General Issue"

    # Priority Detection
    if "urgent" in complaint.lower() or "immediately" in complaint.lower():
        priority = "High"

    elif "late" in complaint.lower() or "delay" in complaint.lower():
        priority = "Medium"

    else:
        priority = "Low"

    status = "Pending"

    # Save Complaint in Database
    connection = sqlite3.connect("supportpilot.db")
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO complaints
        (name, complaint, category, priority, status, ai_result)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (name, complaint, category, priority, status, ai_result))

    connection.commit()
    connection.close()

    return "Complaint saved successfully!"


# Admin Dashboard
@app.route("/dashboard")
def dashboard():

    connection = sqlite3.connect("supportpilot.db")
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM complaints")
    records = cursor.fetchall()

    # Total Complaints
    total = len(records)

    # Pending Complaints
    pending = sum(
        1 for complaint in records
        if complaint[5] == "Pending"
    )

    # High Priority Complaints
    high_priority = sum(
        1 for complaint in records
        if complaint[4] == "High"
    )

    # Resolved Complaints
    resolved = sum(
        1 for complaint in records
        if complaint[5] == "Resolved"
    )

    # Complaint Category Analytics
    cursor.execute("""
        SELECT category, COUNT(*)
        FROM complaints
        GROUP BY category
    """)
    category_data = cursor.fetchall()

    # Priority Distribution
    cursor.execute("""
        SELECT priority, COUNT(*)
        FROM complaints
        GROUP BY priority
    """)
    priority_data = cursor.fetchall()

    # Support Performance
    performance = round(
        (resolved / total) * 100, 1
    ) if total > 0 else 0

    connection.close()

    return render_template(
        "dashboard.html",
        complaints=records,
        total=total,
        pending=pending,
        high_priority=high_priority,
        resolved=resolved,
        category_data=category_data,
        priority_data=priority_data,
        performance=performance
    )


# Resolve Complaint
@app.route("/resolve/<int:complaint_id>", methods=["POST"])
def resolve(complaint_id):

    connection = sqlite3.connect("supportpilot.db")
    cursor = connection.cursor()

    cursor.execute(
        "UPDATE complaints SET status = ? WHERE id = ?",
        ("Resolved", complaint_id)
    )

    connection.commit()
    connection.close()

    return redirect("/dashboard")


# Run Flask App
if __name__ == "__main__":
    app.run(debug=True)
