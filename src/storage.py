from pathlib import Path
import json
from uuid import UUID

from .models import Expense, ExpenseCreate


class ExpenseStorage:
    """
    Handles all expense persistence and business operations.
    """

    def __init__(self, file_path: str = "src/expenses.json"):
        self.file_path = Path(file_path)

        if not self.file_path.exists():
            self.file_path.write_text("[]", encoding="utf-8")

    def _load(self) -> list[Expense]:
        """Load expenses from the JSON file."""

        with open(self.file_path, "r", encoding="utf-8") as file:
            data = json.load(file)

        return [Expense.model_validate(item) for item in data]

    def _save(self, expenses: list[Expense]) -> None:
        """Save expenses to the JSON file."""

        with open(self.file_path, "w", encoding="utf-8") as file:
            json.dump(
                [expense.model_dump(mode="json") for expense in expenses],
                file,
                indent=4,
            )

    def get_all(self) -> list[Expense]:
        """Return all expenses."""
        return self._load()

    def add_expense(self, expense_data: ExpenseCreate) -> Expense:
        """Create and save a new expense."""

        expenses = self._load()

        expense = Expense(**expense_data.model_dump())

        expenses.append(expense)

        self._save(expenses)

        return expense

    def get_by_category(self, category: str) -> list[Expense]:
        """Return expenses for a category."""

        return [
            expense
            for expense in self._load()
            if expense.category.lower() == category.lower()
        ]

    def delete_expense(self, expense_id: UUID) -> bool:
        """
        Delete an expense by ID.

        Returns True if deleted,
        False if not found.
        """

        expenses = self._load()

        updated = [
            expense
            for expense in expenses
            if expense.id != expense_id
        ]

        if len(updated) == len(expenses):
            return False

        self._save(updated)

        return True

    def calculate_total(self, category: str | None = None) -> float:
        """Calculate total expenses."""

        expenses = self._load()

        if category:
            expenses = [
                expense
                for expense in expenses
                if expense.category.lower() == category.lower()
            ]

        return round(sum(expense.amount for expense in expenses), 2)