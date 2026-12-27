# SupportPilot AI 🤖

### AI-Powered Customer Complaint Management System

SupportPilot AI is a smart customer support platform designed to simplify complaint management using Artificial Intelligence.

It allows customers to submit complaints and helps administrators manage, track, prioritize, and resolve customer issues through a professional dashboard.

## &#x20;Key Features

- **Customer Portal:** Easy complaint submission.
- **AI-Powered Analysis:** AI-assisted complaint analysis.
- **Smart Prioritization:** Categorizes complaints by priority.
- **Admin Dashboard:** Centralized complaint management.
- **Search & Filters:** Find complaints by status and priority.
- **Complaint Resolution:** Update complaints as resolved.
- **Analytics Dashboard:** Visual insights into complaint data.

## &#x20;Technologies Used

- Python
- Flask
- SQLite
- HTML5
- CSS3
- Bootstrap 5
- JavaScript
- Google Gemini AI

## 📂 Project Structure

```text
SupportPilot-AI/
│
├── app.py
├── ai_test.py
├── D1.py
├── d2.py
├── .gitignore
│
└── templates/
    ├── index.html
    └── dashboard.html
```

## ⚙️ How to Run the Project

1. Clone the repository:

```bash
git clone https://github.com/manjeet-0608/SupportPilot-AI.git
```

2. Open the project folder:

```bash
cd SupportPilot-AI
```

3. Install required packages:

```bash
pip install flask python-dotenv google-genai
```

4. Create a `.env` file in the project folder and add your Gemini API key:

```text
GEMINI_API_KEY=your_api_key_here
```

5. Start the Flask application:

```bash
python app.py
```

6. Open the application in your browser:

- Customer Portal: `http://127.0.0.1:5000/`
- Admin Dashboard: `http://127.0.0.1:5000/dashboard`

## 👨‍💻 Developer

**Manjeet**

GitHub: [@manjeet-0608](https://github.com/manjeet-0608)


## 📸 Project Screenshots

### Customer Portal
![Customer Portal](screenshots/customer-portal.webp)

### Admin Dashboard
![Admin Dashboard](screenshots/admin-dashboard.webp)

🎯 Project Goal

To make customer support faster, smarter, and more efficient through AI-powered complaint management.
