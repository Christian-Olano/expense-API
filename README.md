# 💸 Expense Tracker API

A lightweight RESTful backend API built with **Python**, **FastAPI**, and **SQLite** (via **SQLModel**) to record, view, summarize, and manage personal expenses.

## ✨ Features
- **Add Expenses (`POST /expenses`)**: Validate and store new expenses in SQLite.
- **View All Expenses (`GET /expenses`)**: Retrieve all saved expense records.
- **Expense Summary (`GET /expenses/summary`)**: Calculate total expense count and total amount spent.
- **Get Single Expense (`GET /expenses/{expense_id}`)**: Fetch a specific expense by ID with `404` error handling.
- **Delete Expense (`DELETE /expenses/{expense_id}`)**: Remove an expense record from the database.
- **Interactive API Docs**: Built-in Swagger UI available at `/docs`.

## 🛠️ Tech Stack
- **Language:** Python 3
- **Framework:** FastAPI & Uvicorn
- **Database & ORM:** SQLite + SQLModel

## 🚀 How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd expense-api
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   # Windows:
   venv\Scripts\activate
   # Mac/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Start the development server:**
   ```bash
   python -c "import uvicorn; uvicorn.run('main:app', reload=True)"
   ```

5. **Open the interactive API docs in your browser:**
   ```text
   http://127.0.0
   ```
