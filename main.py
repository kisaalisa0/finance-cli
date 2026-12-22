import argparse
import json
import logging
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))

from financecli.factories.transformers import (
    create_amount_filter,
    create_category_filter,
    create_date_range_filter,
    create_pipeline,
)
from financecli.logger import setup_logging
from financecli.pipeline.processor import FinanceTracker


def build_parser():
    """Создаёт аргументы командной строки."""
    parser = argparse.ArgumentParser(
        description="Персональный финансовый трекер"
    )

    parser.add_argument(
        "-i", "--input",
        required=True,
        help="Путь к исходному JSON или CSV файлу",
    )
    parser.add_argument(
        "-o", "--output",
        default="data/processed_transactions.json",
        help="Путь для сохранения результата",
    )
    parser.add_argument(
        "-m", "--mode",
        required=True,
        choices=["process", "analyze", "stats"],
        help="Режим работы программы",
    )
    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Включить подробное логирование",
    )
    parser.add_argument("--category", help="Фильтр по категории")
    parser.add_argument(
        "--min-amount",
        type=float,
        help="Минимальная сумма операции",
    )
    parser.add_argument("--start", "--start-date",
                        dest="start_date",
                        help="Начальная дата YYYY-MM-DD")

    parser.add_argument("--end", "--end-date",
                        dest="end_date",
                        help="Конечная дата YYYY-MM-DD")

    return parser


def load_tracker(input_path: str) -> FinanceTracker:
    """Загружает операции из JSON или CSV."""
    suffix = Path(input_path).suffix.lower()

    if suffix == ".json":
        return FinanceTracker.from_json(input_path)

    if suffix == ".csv":
        return FinanceTracker.from_csv(input_path)

    raise ValueError("Поддерживаются только файлы JSON и CSV")


def main() -> int:
    """Запускает приложение."""
    parser = build_parser()
    args = parser.parse_args()

    setup_logging(args.verbose)

    try:
        tracker = load_tracker(args.input)
        filters = []

        if args.category:
            filters.append(create_category_filter(args.category))

        if args.min_amount is not None:
            if args.min_amount < 0:
                raise ValueError("Минимальная сумма не может быть отрицательной")
            filters.append(create_amount_filter(args.min_amount))

        if args.start_date or args.end_date:
            if not args.start_date or not args.end_date:
                raise ValueError(
                    "Для фильтра по дате укажите обе даты"
                )
            filters.append(
                create_date_range_filter(
                    args.start_date,
                    args.end_date,
                )
            )

        predicate = create_pipeline(filters)
        filtered_tracker = tracker(predicate)

        if args.mode == "process":
            filtered_tracker.save_json(args.output)
            logging.info(
                "Результат сохранён: %s",
                args.output,
            )

        statistics = filtered_tracker.analyze()

        if args.mode in ("analyze", "stats", "process"):
            print(json.dumps(
                statistics,
                ensure_ascii=False,
                indent=4,
            ))

        logging.info(
            "Обработано операций: %s",
            len(filtered_tracker),
        )
        return 0

    except FileNotFoundError as error:
        logging.error("Файл не найден: %s", error)
        return 2
    except (ValueError, KeyError, json.JSONDecodeError) as error:
        logging.error("Ошибка данных: %s", error)
        return 3
    except OSError as error:
        logging.error("Ошибка файловой системы: %s", error)
        return 1


if __name__ == "__main__":
    sys.exit(main())