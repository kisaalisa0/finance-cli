
import cProfile
import io
import pstats
import subprocess
import sys
from pathlib import Path

sys.path.insert(
    0,
    str(Path(__file__).parent / "src"),
)
import timeit

from financecli.analyzers.analyzer import (
    total_income,
    total_expenses,
    calculate_balance,
    expenses_by_category,
    average_spending,
)
from financecli.pipeline.processor import FinanceTracker


def load_data():
    """Загружает тестовые финансовые операции."""
    return FinanceTracker.from_json("data/transactions.json")


def analyze_data():
    """Загружает и анализирует финансовые операции."""
    tracker = load_data()
    return tracker.analyze()


def run_cli(mode):
    """Запускает программу в выбранном режиме."""
    result = subprocess.run(
        [
            sys.executable,
            "main.py",
            "--input",
            "data/transactions.json",
            "--mode",
            mode,
        ],
        capture_output=True,
        text=True,
    )

    if result.returncode != 0:
        raise RuntimeError(result.stderr)


def profile_functions():
    """Показывает пять наиболее затратных функций."""
    profiler = cProfile.Profile()
    profiler.enable()
    analyze_data()
    profiler.disable()

    output = io.StringIO()
    stats = pstats.Stats(profiler, stream=output)
    stats.sort_stats("cumulative")
    stats.print_stats(5)

    print("\n=== cProfile: ТОП-5 функций ===")
    print(output.getvalue())


def benchmark_functions():
    """Измеряет скорость отдельных функций."""
    tracker = load_data()
    transactions = tracker.transactions

    functions = {
        "total_income": lambda: total_income(transactions),
        "total_expenses": lambda: total_expenses(transactions),
        "calculate_balance": lambda: calculate_balance(transactions),
        "expenses_by_category": lambda: expenses_by_category(transactions),
        "average_spending": lambda: average_spending(transactions),
    }

    print("\n=== timeit: отдельные функции ===")

    for name, function in functions.items():
        elapsed = timeit.timeit(function, number=1000)
        print(f"{name}: {elapsed:.6f} секунд (1000 запусков)")


def benchmark_modes():
    """Измеряет время работы режимов CLI."""
    modes = ["process", "analyze", "stats"]

    print("\n=== Время выполнения режимов CLI ===")

    for mode in modes:
        elapsed = timeit.timeit(
            lambda: run_cli(mode),
            number=5,
        )
        print(f"{mode}: {elapsed:.4f} секунд (5 запусков)")


def main():
    """Запускает все проверки производительности."""
    profile_functions()
    benchmark_functions()
    benchmark_modes()


if __name__ == "__main__":
    main()

