from datetime import date

from fastapi import FastAPI, HTTPException
from sqlmodel import Field, Session, SQLModel, create_engine, select

class Expense(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    title: str
    amount: float
    category: str
    expense_date: date = Field(default_factory=date.today)

class ExpenseCreate(SQLModel):
    title: str
    amount: float
    category: str = "General"
    expense_date: date | None = None

class ExpenseUpdate(SQLModel):
    title: str | None = None
    amount: float | None = None
    category: str |None = None
    expense_date: date | None = None

class ExpensePublic(SQLModel):
    id: int
    title: str
    amount: float
    category: str
    expense_date: date

sqlite_url = "sqlite:///expenses.db"
engine = create_engine(sqlite_url)

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

app = FastAPI(on_startup=[create_db_and_tables])

@app.get("/")
def home():
    return{"message": "Expense API with SQlite"}

@app.post("/expenses", status_code=201, response_model=ExpensePublic)
def add_expense(expense_data: ExpenseCreate):
   with Session(engine) as session:
       data = expense_data.model_dump(exclude_none=True)
       new_expense = Expense.model_validate(data)
       session.add(new_expense)
       session.commit()
       session.refresh(new_expense)
       return new_expense

@app.get("/expenses", response_model=list[ExpensePublic])
def get_expenses(min_amount: float | None = None, category: str | None = None):
    with Session(engine) as session:
        query = select(Expense)
        if min_amount is not None:
            query = query.where(Expense.amount >= min_amount)
        if category is not None:
            query = query.where(Expense.category == category)
        expenses = session.exec(query).all()
        return expenses

@app.get("/expenses/summary")
def get_summary():
    with Session(engine) as session:
        expenses = session.exec(select(Expense)).all()
        total = sum(item.amount for item in expenses)
        return {"count": len(expenses), "total_spent": total}
   

@app.get("/expenses/{expense_id}", response_model=ExpensePublic)
def get_single_expense(expense_id: int):
    with Session(engine) as session:
        expense = session.get(Expense, expense_id)
        if not expense:
            raise HTTPException(status_code=404, detail="Expense not found")
        return expense

@app.put("/expenses/{expense_id}", response_model=ExpensePublic)
def update_expense(expense_id: int, update_data: ExpenseUpdate):
    with Session(engine) as session:
        expense = session.get(Expense, expense_id)
        if not expense:
            raise HTTPException(status_code=404, detail="Expense not found")
        if update_data.title is not None:
            expense.title = update_data.title
        if update_data.amount is not None:
            expense.amount = update_data.amount
        if update_data.category is not None:
            expense.category = update_data.category
        if update_data.expense_date is not None:
            expense.expense_date = update_data.expense_date
        session.add(expense)
        session.commit()
        session.refresh(expense)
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