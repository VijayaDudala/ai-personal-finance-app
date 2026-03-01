# AI Personal Finance Web Application

A full-stack financial management tool with AI-powered insights. Built with Django and React.

## Features
- **User Authentication**: Secure Login/Signup with JWT.
- **Dashboard**: Financial overview with Recharts visualisations.
- **Transactions Management**: Full CRUD operations for income and expenses.
- **AI Insights**: Personalized financial analysis, saving tips, and overspending detection using OpenAI GPT.

## Tech Stack
- **Backend**: Python, Django, Django REST Framework, SimpleJWT
- **Frontend**: React, Tailwind CSS, Recharts, Axios
- **AI**: OpenAI Chat Completions API
- **Database**: SQLite (default)

## Prerequisites
- Python 3.8+
- Node.js 16+
- OpenAI API Key (optional for testing UI, required for AI insights)

## Installation

### 1. Backend Setup
    cd backend
    python -m venv venv
    
    # Windows
    venv\Scripts\activate
    # Mac/Linux
    source venv/bin/activate
    
    pip install -r requirements.txt

Create a `.env` file in the `backend/` directory:
    DJANGO_SECRET_KEY=your_secret_key
    OPENAI_API_KEY=your_openai_api_key

Run migrations and start the server:
    python manage.py migrate
    python manage.py runserver

### 2. Frontend Setup
    cd frontend
    npm install
    npm start

The app will be running at `http://localhost:3000`.

## How to use
1. Register a new account.
2. Login to access the dashboard.
3. Navigate to **Transactions** and add some income and several expense entries (e.g., Food, Travel).
4. Go to **Dashboard** to see your balance and charts.
5. Click **AI Insights** to generate a financial report based on your data.

## Troubleshooting
- **CORS Error**: Ensure `django-cors-headers` is installed and configured in `settings.py`.
- **AI Key**: If you don't have an OpenAI key, the AI Insight feature will display a fallback message.
- **Login Issues**: Ensure the backend server is running on `http://localhost:8000`.
