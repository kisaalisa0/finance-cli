import csv
import json
from pathlib import Path

from financecli.analyzers.analyzer import analyze_transactions


class FinanceTracker:
    """Хранит, фильтрует и анализирует финансовые операции."""

    def __init__(self, transactions: list[dict] | None = None):
        self.transactions = transactions or []

    @classmethod
    def from_json(cls, path: str | Path):
        """Загружает операции из JSON."""
        file_path = Path(path)

        with file_path.open("r", encoding="utf-8") as file:
            transactions = json.load(file)

        return cls(transactions)

    @classmethod
    def from_csv(cls, path: str | Path):
        """Загружает операции из CSV."""
        file_path = Path(path)

        with file_path.open(
            "r",
            encoding="utf-8-sig",
            newline="",
        ) as file:
            reader = csv.DictReader(file)
            transactions = []

            for row in reader:
                transactions.append({
                    "amount": float(row["amount"]),
                    "category": row["category"],
                    "date": row["date"],
                    "type": row["type"],
                })

        return cls(transactions)

    def save_json(self, path: str | Path) -> None:
        """Сохраняет операции в JSON."""
        file_path = Path(path)
        file_path.parent.mkdir(parents=True, exist_ok=True)

        with file_path.open("w", encoding="utf-8") as file:
            json.dump(
                self.transactions,
                file,
                ensure_ascii=False,
                indent=4,
            )

    def filter(self, predicate) -> "FinanceTracker":
        """Возвращает новый трекер с отфильтрованными операциями."""
        return FinanceTracker([
            item for item in self.transactions if predicate(item)
        ])

    def analyze(self) -> dict:
        """Выполняет анализ операций."""
        return analyze_transactions(self.transactions)

    def __len__(self) -> int:
        return len(self.transactions)

    def __str__(self) -> str:
        return f"FinanceTracker: {len(self)} операций"

    def __call__(self, predicate=None):
        """Позволяет фильтровать трекер вызовом объекта."""
        if predicate is None:
            return self

        return self.filter(predicate)

    def __iter__(self):
        return iter(self.transactions)