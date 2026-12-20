# Personal Finance Tracker

Консольное приложение на Python для учёта личных финансов. Программа позволяет загружать операции, фильтровать их, анализировать доходы и расходы и сохранять результаты.

**Автор:** Филиппова Алиса  
**Группа:** ИТ2

## Возможности

- Загрузка финансовых операций из JSON и CSV.
- Фильтрация по категории.
- Фильтрация по минимальной сумме.
- Фильтрация по диапазону дат.
- Подсчёт общего дохода и расходов.
- Расчёт баланса.
- Анализ расходов по категориям.
- Расчёт среднего расхода.
- Сохранение обработанных данных в JSON.
- Журналирование работы приложения.
- Подробный режим запуска `--verbose`.

## Структура проекта

```text
alisa-finance-cli/
├── main.py
├── profile_project.py
├── README.md
├── REPORT.md
├── requirements.txt
├── src/
│   └── financecli/
│       ├── logger.py
│       ├── factories/
│       ├── decorators/
│       ├── analyzers/
│       └── pipeline/
├── tests/
└── data/
    └── transactions.json
```

## Установка

Создание виртуального окружения:

```powershell
python -m venv .venv
```

Активация в Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Установка зависимостей:

```powershell
pip install -r requirements.txt
```

## Запуск приложения

Базовый запуск анализа:

```powershell
python main.py --input data/transactions.json --mode analyze
```

Обработка данных с сохранением результата:

```powershell
python main.py --input data/transactions.json --output data/processed_transactions.json --mode process
```

Фильтрация операций по категории:

```powershell
python main.py --input data/transactions.json --mode analyze --category Еда
```

Фильтрация по минимальной сумме:

```powershell
python main.py --input data/transactions.json --mode analyze --min-amount 100
```

Фильтрация по диапазону дат:

```powershell
python main.py --input data/transactions.json --mode analyze --start-date 2026-12-01 --end-date 2026-12-06
```

Подробное журналирование:

```powershell
python main.py --input data/transactions.json --mode analyze --verbose
```

Просмотр справки:

```powershell
python main.py --help
```

## Аргументы командной строки

| Аргумент | Назначение |
|---|---|
| `--input` | Путь к входному файлу JSON или CSV |
| `--output` | Путь для сохранения результата |
| `--mode` | Режим работы: `process`, `analyze` или `stats` |
| `--category` | Фильтр по категории |
| `--min-amount` | Минимальная сумма операции |
| `--start-date` | Начальная дата фильтрации |
| `--end-date` | Конечная дата фильтрации |
| `--verbose` | Включение подробного журналирования |
| `--help` | Вывод справки |

## Формат входных данных

Пример файла `transactions.json`:

```json
[
    {
        "amount": 1500,
        "category": "Зарплата",
        "date": "2026-12-01",
        "type": "income"
    },
    {
        "amount": 250,
        "category": "Еда",
        "date": "2026-12-02",
        "type": "expense"
    }
]
```

Каждая операция содержит четыре поля:

- `amount` — сумма операции;
- `category` — категория;
- `date` — дата в формате `YYYY-MM-DD`;
- `type` — тип операции: `income` или `expense`.

## Аналитика

Приложение рассчитывает:

- общий доход;
- общие расходы;
- текущий баланс;
- расходы по категориям;
- средний расход.

## Тестирование

Запуск всех автоматических тестов:

```powershell
python -m pytest -v
```
Без подробного режима:

.\.venv\Scripts\python.exe main.py --input data/transactions.json --mode analyze

С подробным режимом:

.\.venv\Scripts\python.exe main.py --input data/transactions.json --mode analyze --ver

Проверка покрытия кода:

```powershell
python -m pytest --cov=src/financecli --cov-report=term-missing
```

В ходе разработки успешно пройдены 20 тестов. Полученное покрытие кода составило 95%.

## Профилирование производительности

Для запуска анализа производительности используется команда:

```powershell
python profile_project.py
```

В проекте применяются инструменты `cProfile` и `timeit`. Они позволяют исследовать время выполнения функций и режимов CLI.

Подробные результаты измерений приведены в файле `REPORT.md`.

## Журналирование

Программа записывает сообщения о работе в консоль и файл `finance.log`.

По умолчанию используется уровень INFO. При запуске с параметром `--verbose` включается уровень DEBUG.

## Обработка ошибок

Приложение обрабатывает ошибки чтения файлов, некорректные данные и ошибки файловых операций. Для разных ситуаций предусмотрены коды завершения.

Код	Ситуация
0	Успешная работа  
1	Ошибка файловой системы
2	Файл не найден
3	Некорректные данные