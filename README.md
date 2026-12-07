# КТ5. Allure и Pydantic для тестов Petstore

**Автор:** Бавин Степан, группа 3П3.24 (.NET)

Задание: подключить Allure к тестам petstore.swagger.io из прошлой работы, применить Pydantic для проверки и генерации json, приложить HTML-отчёт с результатами.

## Что внутри

| Файл | Назначение |
|---|---|
| `api/models.py` | модели Pydantic: Pet, Order, Category, Tag |
| `api/base_request.py` | базовый класс запросов, шаги и вложения Allure |
| `api/pet_api.py` | четыре запроса по питомцам |
| `api/store_api.py` | четыре запроса по магазину |
| `tests/base_test.py` | подготовка данных и уборка после теста |
| `tests/test_pet.py`, `tests/test_store.py` | восемь тестов |
| `allure-report.html` | готовый отчёт одним файлом |
| `flow.py` | прогон запросов без pytest |

## Зачем Pydantic

Проверяет ответ сервера по модели, собирает тело запроса через `model_dump` и фиксирует контракт: статусы ограничены перечислениями, обязательные поля помечены.

## Зачем Allure

Показывает шаги запроса, тело запроса и ответа, важность теста и разбивку по файлам. В консоли pytest этого не видно.

## Запуск

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
pytest
```

Сборка отчёта:

```
allure awesome ./allure-results --single-file -o ./tmp-report
```

Или как в задании: `allure generate -c --single-file allure-results`.

Результат: 8 тестов проходят за 10 секунд, отчёт `allure-report.html` весит 1.46 МБ и открывается без сервера.

## Ограничение

Без VPN petstore.swagger.io отдаёт 403 на любой запрос. Это сеть, а не код.
