from datetime import datetime
from typing import Callable


def create_category_filter(category: str) -> Callable:
    """Создаёт фильтр финансовых операций по категории."""
    return lambda transaction: (
        transaction["category"].lower() == category.lower()
    )


def create_amount_filter(min_amount: float) -> Callable:
    """Создаёт фильтр операций по минимальной сумме."""
    return lambda transaction: (
        transaction["amount"] >= min_amount
    )


def create_date_range_filter(
    start: str,
    end: str
) -> Callable:
    """Создаёт фильтр операций по диапазону дат."""
    start_date = datetime.strptime(start, "%Y-%m-%d").date()
    end_date = datetime.strptime(end, "%Y-%m-%d").date()

    if start_date > end_date:
        raise ValueError("Начальная дата не может быть позже конечной")

    def date_filter(transaction: dict) -> bool:
        transaction_date = datetime.strptime(
            transaction["date"], "%Y-%m-%d"
        ).date()

        return start_date <= transaction_date <= end_date

    return date_filter


def create_pipeline(
    filters: list[Callable]
) -> Callable:
    """Объединяет несколько фильтров в один."""
    def pipeline(transaction: dict) -> bool:
        return all(filter_func(transaction) for filter_func in filters)

    return pipeline