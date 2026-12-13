
import subprocess
import sys
import timeit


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


def main():
    """Измеряет время работы режимов программы."""
    modes = ["process", "analyze", "stats"]

    print("=== Время выполнения режимов CLI ===")

    for mode in modes:
        execution_time = timeit.timeit(
            lambda: run_cli(mode),
            number=5,
        )

        print(
            f"{mode}: {execution_time:.4f} секунд "
            f"(5 запусков)"
        )


if __name__ == "__main__":
    main()

