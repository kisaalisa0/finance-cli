import logging
from pathlib import Path


def setup_logging(verbose: bool = False) -> None:
    """Настраивает вывод логов в консоль и файл."""
    level = logging.DEBUG if verbose else logging.INFO
    log_path = Path("finance.log")

    logging.basicConfig(
        level=level,
        format="%(asctime)s [%(levelname)s] %(message)s",
        handlers=[
            logging.StreamHandler(),
            logging.FileHandler(log_path, encoding="utf-8"),
        ],
        force=True,
    )