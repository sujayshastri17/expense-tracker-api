from uuid import UUID

from fastapi import APIRouter, HTTPException, Query

from .models import Expense, ExpenseCreate, ExpenseSummary
from .storage import ExpenseStorage

router = APIRouter(prefix="/expenses", tags=["Expenses"])

storage = ExpenseStorage()


@router.post("", response_model=Expense, status_code=201)
def add_expense(expense: ExpenseCreate):
    return storage.add_expense(expense)


@router.get("", response_model=list[Expense])
def get_expenses(category: str | None = Query(default=None)):
    if category:
        return storage.get_by_category(category)

    return storage.get_all()


@router.get("/summary", response_model=ExpenseSummary)
def get_summary(category: str | None = Query(default=None)):
    return ExpenseSummary(
        total=storage.calculate_total(category),
        category=category
    )


@router.delete("/{expense_id}")
def delete_expense(expense_id: UUID):
    deleted = storage.delete_expense(expense_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )

    return {"message": "Expense deleted successfully"}