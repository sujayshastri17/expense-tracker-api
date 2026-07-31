from datetime import date as ExpenseDate
from uuid import UUID, uuid4

from pydantic import BaseModel, ConfigDict, Field


class ExpenseCreate(BaseModel):
    """
    Request model for creating a new expense.
    The client provides all fields except the ID.
    """

    title: str = Field(
        ...,
        min_length=1,
        max_length=100,
        description="Expense title",
        examples=["Lunch"]
    )

    amount: float = Field(
        ...,
        gt=0,
        description="Expense amount",
        examples=[250.50]
    )

    category: str = Field(
        ...,
        min_length=1,
        max_length=50,
        description="Expense category",
        examples=["Food"]
    )

    date: ExpenseDate = Field(
        ...,
        description="Expense date",
        examples=["2026-08-01"]
    )


class Expense(ExpenseCreate):
    """
    Complete expense model stored in the system.
    """

    id: UUID = Field(
        default_factory=uuid4,
        description="Unique expense ID"
    )

    model_config = ConfigDict(
        from_attributes=True
    )


class ExpenseSummary(BaseModel):
    """
    Response model for summary endpoints.
    """

    total: float = Field(
        ...,
        ge=0,
        description="Total expense amount"
    )

    category: str | None = Field(
        default=None,
        description="Category name if filtered"
    )