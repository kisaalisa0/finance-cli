import functools
import logging
import time


def log_calls(func):
    """Записывает вызовы функции в журнал."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        logging.info("Вызвана функция %s", func.__name__)
        return func(*args, **kwargs)

    return wrapper


def count_calls(func):
    """Считает количество вызовов функции."""
    func.call_count = 0

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.call_count += 1
        return func(*args, **kwargs)

    wrapper.call_count = 0
    return wrapper


def measure_time(func):
    """Измеряет время выполнения функции."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        logging.info(
            "%s выполнена за %.6f секунд",
            func.__name__,
            elapsed,
        )
        return result

    return wrapper