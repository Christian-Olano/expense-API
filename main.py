from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class Expense(BaseModel):
    title: str
    amount: float

expenses = []

@app.get("/")
def home():
    return{"message": "First API"}

@app.post("/expenses")
def add_expense(expense: Expense):
    expenses.append(expense)
    return{"status": "Added", "data": expense}

@app.get("/expenses")
def get_expenses():
    total = sum(item.amount for item in expenses)
    return {"count": len(expenses), "total_spent": total}

@app.get("/expenses/{index}")
def get_single_expenses(index: int):
    if index < 0 or index >= len(expenses):
        raise HTTPException(status_code=404, detail="Expense not found")
    return expenses[index]

@app.delete("/expenses/{index}")
def delete_index(index: int):
    if index < 0 or index >= len(expenses):
        raise HTTPException(status_code=404, detail="Expense not found")
    removed = expenses.pop(index)
    return {"status": "Deleted!", "removed": removed}