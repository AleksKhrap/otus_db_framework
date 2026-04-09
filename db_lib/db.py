from typing import Any
from schemas.customer_schemas import CUSTOMER_SCHEMA
from config import settings


def get_customer_columns(connection) -> dict[str, dict[str, Any]]:
    table_name = settings.CUSTOMER_TABLE
    with connection.cursor() as cursor:
        cursor.execute(f"DESCRIBE {table_name}")
        rows = cursor.fetchall()
    return {row["Field"]: row for row in rows}


def _build_customer_insert_payload(connection, customer_data: dict[str, Any]) -> dict[str, Any]:
    columns = get_customer_columns(connection)

    common_defaults = CUSTOMER_SCHEMA

    payload: dict[str, Any] = {}

    for field_name, column in columns.items():
        if field_name == "customer_id":
            continue

        if field_name in customer_data:
            payload[field_name] = customer_data[field_name]
            continue

        if field_name in common_defaults:
            payload[field_name] = common_defaults[field_name]
            continue

        is_nullable = column["Null"] == "YES"
        has_default = column["Default"] is not None
        is_auto_increment = "auto_increment" in str(column["Extra"]).lower()

        if is_auto_increment or is_nullable or has_default:
            continue

        raise KeyError(
            f"Обязательное поле '{field_name}' пропущено в customer_data"
        )

    return payload


def create_customer(connection, customer_data: dict[str, Any]) -> int:
    table_name = settings.CUSTOMER_TABLE
    payload = _build_customer_insert_payload(connection, customer_data)

    fields = ", ".join(f"`{field}`" for field in payload)
    placeholders = ", ".join(["%s"] * len(payload))
    query = f"INSERT INTO {table_name} ({fields}) VALUES ({placeholders})"

    try:
        with connection.cursor() as cursor:
            cursor.execute(query, list(payload.values()))
            customer_id = cursor.lastrowid
        connection.commit()
        return int(customer_id)
    except Exception:
        connection.rollback()
        raise


def get_customer_by_id(connection, customer_id: int) -> dict[str, Any] | None:
    table_name = settings.CUSTOMER_TABLE
    query = f"SELECT * FROM {table_name} WHERE customer_id = %s"

    with connection.cursor() as cursor:
        cursor.execute(query, (customer_id,))
        return cursor.fetchone()


def update_customer(connection, customer_id: int, customer_data: dict[str, Any]) -> int:
    table_name = settings.CUSTOMER_TABLE
    columns = get_customer_columns(connection)

    allowed_fields = {"firstname", "lastname", "email", "telephone"}
    update_fields = {
        field: value
        for field, value in customer_data.items()
        if field in allowed_fields and field in columns
    }

    if not update_fields:
        return 0

    set_clause = ", ".join(f"`{field}` = %s" for field in update_fields)
    params = list(update_fields.values()) + [customer_id]
    query = f"UPDATE {table_name} SET {set_clause} WHERE customer_id = %s"

    try:
        with connection.cursor() as cursor:
            cursor.execute(query, params)
            rowcount = cursor.rowcount
        connection.commit()
        return int(rowcount)
    except Exception:
        connection.rollback()
        raise


def delete_customer(connection, customer_id: int) -> int:
    table_name = settings.CUSTOMER_TABLE
    query = f"DELETE FROM {table_name} WHERE customer_id = %s"

    try:
        with connection.cursor() as cursor:
            cursor.execute(query, (customer_id,))
            rowcount = cursor.rowcount
        connection.commit()
        return int(rowcount)
    except Exception:
        connection.rollback()
        raise
