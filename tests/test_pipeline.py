import csv
import json

from financecli.pipeline.processor import FinanceTracker


def sample_transactions():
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
    ]


def test_from_json(tmp_path):
    path = tmp_path / "transactions.json"
    path.write_text(
        json.dumps(sample_transactions()),
        encoding="utf-8",
    )

    tracker = FinanceTracker.from_json(path)

    assert len(tracker) == 2


def test_from_csv(tmp_path):
    path = tmp_path / "transactions.csv"

    with path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["amount", "category", "date", "type"],
        )
        writer.writeheader()
        writer.writerow({
            "amount": "150",
            "category": "Еда",
            "date": "2026-12-01",
            "type": "expense",
        })

    tracker = FinanceTracker.from_csv(path)

    assert len(tracker) == 1
    assert tracker.transactions[0]["amount"] == 150.0


def test_save_json(tmp_path):
    path = tmp_path / "result.json"
    tracker = FinanceTracker(sample_transactions())

    tracker.save_json(path)

    saved = json.loads(path.read_text(encoding="utf-8"))
    assert len(saved) == 2


def test_len_and_str():
    tracker = FinanceTracker(sample_transactions())

    assert len(tracker) == 2
    assert str(tracker) == "FinanceTracker: 2 операций"


def test_iteration():
    tracker = FinanceTracker(sample_transactions())

    assert len(list(tracker)) == 2


def test_call_without_filter():
    tracker = FinanceTracker(sample_transactions())

    result = tracker()

    assert result is tracker


def test_call_with_filter():
    tracker = FinanceTracker(sample_transactions())

    result = tracker(
        lambda item: item["type"] == "expense"
    )

    assert len(result) == 1
    assert result.transactions[0]["category"] == "Еда"


def test_analyze():
    tracker = FinanceTracker(sample_transactions())

    result = tracker.analyze()

    assert result["total_income"] == 1000
    assert result["total_expenses"] == 200
    assert result["balance"] == 800