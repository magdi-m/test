# Unit Testing Lab

Лабораторная работа по модульному тестированию.

## Запуск

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest
pytest --cov=src --cov-report=term-missing
```

## Отчёт о покрытии

Команда генерации отчётов:

```bash
pytest --cov=src --cov-report=term-missing --cov-report=html --cov-report=xml --cov-fail-under=85
```

Текущий процент покрытия: **100%** по строкам и **100%** по ветвям
(50 операторов, 24 ветви, 0 непокрытых; 28 тестов).

Скриншот HTML-отчёта: `screenshots/htmlcov.png`.

Непокрытых участков нет: все строки и обе ветви каждого условия
(`if/else`) модуля `src/inventory.py` выполнены тестами.
