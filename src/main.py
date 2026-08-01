from fastapi import FastAPI,HTTPException
from src.schemas import Expense
from src.storage import load_expenses, save_expenses
from typing import Optional

app = FastAPI(title="Smart Expense Tracker API")


@app.get("/")
def home():
    return {"message": "Welcome to Smart Expense Tracker API"}


@app.post("/expenses")
def add_expense(expense: Expense):
    expenses = load_expenses()

    # Check for duplicate ID
    for exp in expenses:
        if exp["id"] == expense.id:
            raise HTTPException(
                status_code=400,
                detail="Expense ID already exists"
            )

    expenses.append(expense.model_dump(mode="json"))
    save_expenses(expenses)

    return {
        "message": "Expense added successfully",
        "expense": expense
    }


@app.get("/expenses")
def get_expenses(category: Optional[str] = None):
    expenses = load_expenses()

    if category:
        expenses = [
            expense for expense in expenses
            if expense["category"].lower() == category.lower()
        ]

    return expenses

@app.get("/expenses/total")
def get_total(category: Optional[str] = None):
    expenses = load_expenses()

    if category:
        expenses = [
            expense for expense in expenses
            if expense["category"].lower() == category.lower()
        ]

    total = sum(expense["amount"] for expense in expenses)

    return {
        "total": total
    }

@app.delete("/expenses/{expense_id}")
def delete_expense(expense_id: int):
    expenses = load_expenses()

    for expense in expenses:
        if expense["id"] == expense_id:
            expenses.remove(expense)
            save_expenses(expenses)
            return {"message": "Expense deleted successfully"}

    raise HTTPException(
        status_code=404,
        detail="Expense not found"
    )