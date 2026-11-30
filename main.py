from fastapi import FastAPI, HTTPException
from sqlmodel import Field, Session, SQLModel, create_engine, select


class Expense(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    title: str
    amount: float

sqlite_url = "sqlite:///expenses.db"
engine = create_engine(sqlite_url)

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

app = FastAPI(on_startup=[create_db_and_tables])

@app.get("/")
def home():
    return{"message": "Expense API with SQlite"}

@app.post("/expenses")
def add_expense(expense: Expense):
   with Session(engine) as session:
       session.add(expense)
       session.commit()
       session.refresh(expense)
       return expense

@app.get("/expenses")
def get_expenses():
    with Session(engine) as session:
        expenses = session.exec(select(Expense)).all()
        return expenses

@app.get("/expenses/summary")
def get_summary():
    with Session(engine) as session:
        expenses = session.exec(select(Expense)).all()
        total = sum(item.amount for item in expenses)
        return {"count": len(expenses), "total_spent": total}
   

@app.get("/expenses/{expense_id}")
def get_single_expense(expense_id: int):
    with Session(engine) as session:
        expense = session.get(Expense, expense_id)
        if not expense:
            raise HTTPException(status_code=404, detail="Expense not found")
    return expense

@app.delete("/expenses/{expense_id}")
def delete_expense(expense_id: int):
    with Session(engine) as session:
        expense = session.get(Expense, expense_id)
        if not expense:
            raise HTTPException(status_code=404, detail="Expense not found")
        session.delete(expense)
        session.commit()
        return {"status": "Deleted!", "removed": expense}