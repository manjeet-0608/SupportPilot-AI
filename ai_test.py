
import os
from dotenv import load_dotenv
from google import genai

# API key load karna
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("API key nahi mili!")
    exit()

# Gemini connection
client = genai.Client(api_key=api_key)

# Customer complaint
complaint = "My payment was deducted but my order was not placed."

# AI analysis
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=f"""
    You are SupportPilot AI, a customer support assistant.

    Analyse this customer complaint:

    {complaint}

    Tell me:
    1. Complaint Category
    2. Priority (High, Medium or Low)
    3. Problem Summary
    4. Suggested Reply to Customer
    """
)

print("\n===== SupportPilot AI Analysis =====")
print(response.text)
