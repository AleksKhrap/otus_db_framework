# Работа с MariaDB

Набор pytest-тестов для проверки CRUD-операций над таблицей `oc_customer` в базе OpenCart с использованием `PyMySQL`.

## Что реализовано

- подключение к MariaDB через `PyMySQL`
- `pytest_addoption` для параметров БД
- session fixture `connection`
- функции для работы с БД в `db_lib/db.py`
- 5 тестовых сценариев:
  - создание клиента
  - обновление существующего клиента
  - негативное обновление несуществующего клиента
  - удаление существующего клиента
  - негативное удаление несуществующего клиента

## Установка

```bash
pip install pytest PyMySQL
```

## Запуск

```bash
pytest -v \
  --db-host=127.0.0.1 \
  --db-port=3306 \
  --db-name=bitnami_opencart \
  --db-user=bn_opencart \
  --db-password=""
```