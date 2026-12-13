import pytest

from financecli.factories.transformers import (
    create_amount_filter,
    create_category_filter,
    create_date_range_filter,
    create_pipeline,
)


@pytest.fixture
def transactions():
    return [
        {
            "amount": 100,
            "category": "Еда",
            "date": "2026-12-01",
            "type": "expense",
        },
        {
            "amount": 500,
            "category": "Зарплата",
            "date": "2026-12-02",
            "type": "income",
        },
        {
            "amount": 200,
            "category": "Транспорт",
            "date": "2026-12-03",
            "type": "expense",
        },
    ]


def test_category_filter(transactions):
    predicate = create_category_filter("еда")
    assert predicate(transactions[0])
    assert not predicate(transactions[1])


def test_amount_filter(transactions):
    predicate = create_amount_filter(200)
    assert not predicate(transactions[0])
    assert predicate(transactions[1])


def test_date_range_filter(transactions):
    predicate = create_date_range_filter(
        "2026-12-01",
        "2026-12-02",
    )
    assert predicate(transactions[0])
    assert predicate(transactions[1])
    assert not predicate(transactions[2])


def test_invalid_date_range():
    with pytest.raises(ValueError):
        create_date_range_filter(
            "2026-12-10",
            "2026-12-01",
        )


def test_pipeline(transactions):
    predicate = create_pipeline([
        create_amount_filter(100),
        create_category_filter("Еда"),
    ])

    assert predicate(transactions[0])
    assert not predicate(transactions[1])


def test_empty_pipeline(transactions):
    predicate = create_pipeline([])
    assert all(predicate(item) for item in transactions)