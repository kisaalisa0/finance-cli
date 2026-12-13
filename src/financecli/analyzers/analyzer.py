from collections import defaultdict

from financecli.decorators.tools import log_calls, count_calls, measure_time


@log_calls
@count_calls
@measure_time
def total_income(transactions: list[dict]) -> float:
    """Возвращает общую сумму доходов."""
    return sum(
        item["amount"]
        for item in transactions
        if item["type"] == "income"
    )


@log_calls
@count_calls
@measure_time
def total_expenses(transactions: list[dict]) -> float:
    """Возвращает общую сумму расходов."""
    return sum(
        item["amount"]
        for item in transactions
        if item["type"] == "expense"
    )


def calculate_balance(transactions: list[dict]) -> float:
    """Рассчитывает баланс."""
    return total_income(transactions) - total_expenses(transactions)


def expenses_by_category(transactions: list[dict]) -> dict:
    """Группирует расходы по категориям."""
    result = defaultdict(float)

    for item in transactions:
        if item["type"] == "expense":
            result[item["category"]] += item["amount"]

    return dict(result)


def average_spending(transactions: list[dict]) -> float:
    """Рассчитывает средний расход."""
    expenses = [
        item["amount"]
        for item in transactions
        if item["type"] == "expense"
    ]

    if not expenses:
        return 0.0

    return sum(expenses) / len(expenses)


def analyze_transactions(transactions: list[dict]) -> dict:
    """Возвращает сводную финансовую статистику."""
    return {
        "total_income": total_income(transactions),
        "total_expenses": total_expenses(transactions),
        "balance": calculate_balance(transactions),
        "expenses_by_category": expenses_by_category(transactions),
        "average_spending": average_spending(transactions),
    }