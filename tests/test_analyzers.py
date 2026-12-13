import pytest

from financecli.analyzers.analyzer import (
    total_income,
    total_expenses,
    calculate_balance,
    expenses_by_category,
    average_spending,
)


@pytest.fixture
def transactions():
    return [
        {
            "amount": 1000,
            "category": "Зарплата",
            "date": "2026-12-01",
            "type": "income",
        },
        {
            "amount": 200,
            "category": "Еда",
            "date": "2026-12-02",
            "type": "expense",
        },
        {
            "amount": 100,
            "category": "Еда",
            "date": "2026-12-03",
            "type": "expense",
        },
        {
            "amount": 300,
            "category": "Подработка",
            "date": "2026-12-04",
            "type": "income",
        },
    ]


def test_total_income(transactions):
    assert total_income(transactions) == 1300


def test_total_expenses(transactions):
    assert total_expenses(transactions) == 300


def test_balance(transactions):
    assert calculate_balance(transactions) == 1000


def test_expenses_by_category(transactions):
    assert expenses_by_category(transactions) == {"Еда": 300}


def test_average_spending(transactions):
    assert average_spending(transactions) == 150


def test_empty_transactions():
    assert total_income([]) == 0
    assert total_expenses([]) == 0
    assert calculate_balance([]) == 0
    assert expenses_by_category([]) == {}
    assert average_spending([]) == 0