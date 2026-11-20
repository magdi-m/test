# Лабораторная работа: «Модульное тестирование»

**Тема:** Модульное тестирование. Написание, запуск тестов и измерение покрытия.

**ФИО:** ______________________________

**Группа:** ______________________________

**Ссылка на репозиторий:** ______________________________

---

## 1. Анализ модуля (Шаг 2)

Тестируемый модуль — `src/inventory.py`.

### Публичные функции, методы и свойства

| Элемент | Валидные входы | Граничные значения | Невалидные входы | Исключения | Ветвления |
|---|---|---|---|---|---|
| `Item(name, price, quantity=0)` | непустое имя, `price >= 0`, `quantity >= 0` | `price = 0`, `quantity = 0` | пустое имя, `price < 0`, `quantity < 0` | `ValueError` | 3 проверки в `__post_init__` |
| `Inventory.add(item, quantity=1)` | новая или существующая позиция, `quantity > 0` | `quantity = 1` | `quantity <= 0` | `ValueError` | позиция существует / не существует |
| `Inventory.remove(name, quantity=1)` | известная позиция, `0 < quantity <= остаток` | `quantity = 1`, `quantity = остаток` | `quantity <= 0`, неизвестное имя, `quantity > остатка` | `ValueError`, `UnknownItemError`, `OutOfStockError` | частичное списание / обнуление и удаление |
| `Inventory.find(name)` | известное имя | — | неизвестное имя | `UnknownItemError` | найдено / не найдено |
| `Inventory.total_value()` | пустой и непустой склад | пустой склад | — | — | пустая сумма / несколько позиций |
| `Inventory.low_stock(threshold=5)` | `threshold >= 0` | `threshold = 0`, `threshold = 5` | `threshold < 0` | `ValueError` | количество `<=` порога / `>` порога |
| `Inventory.apply_discount(percent)` | `0 <= percent <= 100` | `0`, `100` | `< 0`, `> 100` | `ValueError` | допустимый / недопустимый процент |

### Чек-лист проверок

| № | Проверка | Ожидаемое поведение | Тест |
|---|---|---|---|
| 1 | Создание `Item` без указания количества | `quantity == 0` | `test_item_default_quantity_is_zero` |
| 2 | Создание `Item` с пустым именем | `ValueError` | `test_item_empty_name_raises_value_error` |
| 3 | Создание `Item` с отрицательной ценой | `ValueError` | `test_item_negative_price_raises_value_error` |
| 4 | Создание `Item` с отрицательным количеством | `ValueError` | `test_item_negative_quantity_raises_value_error` |
| 5 | `add` новой позиции | позиция сохранена с заданным количеством | `test_add_new_item_stores_given_quantity` |
| 6 | `add` существующей позиции | количество увеличено | `test_add_existing_item_increases_quantity` |
| 7 | `add` с `quantity = 0` | `ValueError` | `test_add_non_positive_quantity_raises_value_error[0]` |
| 8 | `add` с `quantity = -1` | `ValueError` | `test_add_non_positive_quantity_raises_value_error[-1]` |
| 9 | Частичное списание | остаток уменьшен | `test_remove_partial_quantity_decreases_quantity` |
| 10 | Списание всего остатка | позиция удалена | `test_remove_whole_quantity_deletes_item` |
| 11 | Списание неизвестной позиции | `UnknownItemError` | `test_remove_unknown_item_raises` |
| 12 | Списание больше остатка | `OutOfStockError`, остаток не меняется | `test_remove_more_than_available_raises_out_of_stock_error` |
| 13 | `remove` с `quantity = 0` | `ValueError` | `test_remove_non_positive_quantity_raises_value_error[0]` |
| 14 | `remove` с `quantity = -1` | `ValueError` | `test_remove_non_positive_quantity_raises_value_error[-1]` |
| 15 | `find` существующей позиции | возвращает `Item` | `test_find_existing_item_returns_item` |
| 16 | `find` неизвестной позиции | `UnknownItemError` | `test_find_unknown_item_raises_unknown_item_error` |
| 17 | `total_value` на пустом складе | `0.0` | `test_total_value_empty_inventory_is_zero` |
| 18 | `total_value` с несколькими позициями | сумма стоимостей | `test_total_value_multiple_items` |
| 19 | `total_value` и дробные цены | округление до 2 знаков | `test_total_value_rounds_result_to_two_decimals` |
| 20 | `low_stock` с порогом по умолчанию | позиции с количеством `<= 5` | `test_low_stock_default_threshold_returns_items_at_or_below_five` |
| 21 | `low_stock` с явным порогом | позиции с количеством `<= 2` | `test_low_stock_explicit_threshold_returns_matching_items` |
| 22 | `low_stock` — порядок результата | имена отсортированы | `test_low_stock_returns_names_sorted_alphabetically` |
| 23 | `low_stock` с отрицательным порогом | `ValueError` | `test_low_stock_negative_threshold_raises_value_error` |
| 24 | `apply_discount` с `percent = 0`, `10`, `100` | `100.0`, `90.0`, `0.0` | `test_apply_discount_valid_percent` |
| 25 | `apply_discount` с `percent = -1` | `ValueError` | `test_apply_discount_negative_percent_raises_value_error` |
| 26 | `apply_discount` с `percent = 101` | `ValueError` | `test_apply_discount_above_hundred_raises_value_error` |

---

## 2. Код тестов

Тесты находятся в файле `tests/test_inventory.py`.

Использовано:

- 28 тестовых случаев (24 тестовые функции, `parametrize` расширяет число случаев);
- 2 фикстуры: `inventory` и `stocked_inventory`;
- `@pytest.mark.parametrize` для `add`, `remove` и `apply_discount`;
- `pytest.raises` для `ValueError`, `OutOfStockError`, `UnknownItemError`;
- `pytest.approx` для сравнения чисел с плавающей точкой.

---

## 3. Запуск тестов (Шаг 4)

Команда:

```bash
pytest
```

Результат: **28 passed**.

![Запуск pytest -v](screenshots/pytest-v.png)

Отдельный тест и группа по ключевому слову:

```bash
pytest -k "discount"
pytest tests/test_inventory.py::test_remove_unknown_item_raises -v
```

Результат: `5 passed, 23 deselected` и `1 passed` соответственно
(вывод сохранён в `screenshots/pytest-k-discount.txt` и
`screenshots/pytest-single.txt`).

---

## 4. Покрытие (Шаги 5–6)

Команда:

```bash
pytest --cov=src --cov-report=term-missing --cov-report=html --cov-report=xml --cov-fail-under=85
```

Консольный отчёт:

![Консольный отчёт о покрытии](screenshots/coverage-term.png)

| Файл | Операторов | Пропущено | Ветвей | Частично | Покрытие |
|---|---|---|---|---|---|
| `src/__init__.py` | 0 | 0 | 0 | 0 | 100% |
| `src/inventory.py` | 50 | 0 | 24 | 0 | 100% |
| **Итого** | **50** | **0** | **24** | **0** | **100%** |

HTML-отчёт:

![HTML-отчёт о покрытии](screenshots/htmlcov.png)

Непокрытых строк и ветвей нет, поэтому объяснять непокрытые участки
не требуется: все ветвления `if/else` модуля выполнены тестами.

---

## 5. Анализ результатов (Шаг 7)

**1. Какой процент покрытия достигнут (строки / ветви)?**

100% по строкам и 100% по ветвям: 50 операторов, 24 ветви, 0 пропущенных
и 0 частично покрытых.

**2. Какие строки не покрыты и почему?**

Непокрытых строк нет. Исключать код из покрытия не потребовалось.

**3. Какие тесты оказались наиболее ценными?**

Тесты исключений и ветвлений:

- `test_remove_more_than_available_raises_out_of_stock_error` — проверяет
  `OutOfStockError` и то, что остаток не изменился;
- `test_remove_whole_quantity_deletes_item` — единственный тест,
  покрывающий ветку удаления позиции при обнулении количества;
- `test_add_new_item_stores_given_quantity` и
  `test_add_existing_item_increases_quantity` — обе ветки `add`;
- `test_apply_discount_valid_percent` — границы `0` и `100` через
  `parametrize`;
- `test_low_stock_returns_names_sorted_alphabetically` — проверяет
  требование к порядку результата, а не только к составу.

**4. Какие дефекты модуля обнаружены?**

Дефектов, приводящих к падению тестов, не обнаружено, поэтому `xfail`
не использовался. Все 28 тестов проходят.

Отдельно отмечено поведение, не являющееся дефектом по условию задачи,
но ослабляющее инкапсуляцию: `find()` возвращает сам объект `Item`,
хранящийся на складе. Внешний код может изменить его `quantity`
напрямую в обход `add`/`remove`, например сделать отрицательным.

**5. Почему 100% покрытие не гарантирует отсутствие дефектов?**

Покрытие показывает, какие строки и ветви были выполнены, но не какие
комбинации состояний и значений проверены. Пример из этой работы:
все строки `find()` покрыты, однако ни один тест не изменяет объект,
возвращённый `find()`. Тест вида

```python
inventory.find("apple").quantity = -5
assert inventory.total_value() >= 0
```

не оставит непокрытых строк, но обнаружит нарушение инварианта склада.
То есть 100% покрытие подтверждает выполнение кода, а не отсутствие
логических ошибок.

---

## 6. Выводы

В ходе работы освоены написание модульных тестов на `pytest`,
подготовка состояния через фикстуры, параметризация проверок,
проверка исключений через `pytest.raises` и сравнение чисел с
плавающей точкой через `pytest.approx`. Измерено покрытие по строкам и
ветвям, сгенерированы консольный, HTML- и XML-отчёты. Достигнуто
покрытие 100% без исключения кода из анализа.

Основная сложность — несовпадение исходной структуры архива с
ожидаемой `pytest.ini` и импортом `from src.inventory`: файлы пришлось
разложить в `src/` и `tests/`, иначе тесты не обнаруживались.
