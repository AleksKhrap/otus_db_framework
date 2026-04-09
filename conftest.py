import pymysql
import pytest
from utils import build_customer_data
from db_lib.db import create_customer, delete_customer, get_customer_by_id


def pytest_addoption(parser) -> None:
    parser.addoption("--db-host", action="store", default="127.0.0.1", help="MariaDB host")
    parser.addoption("--db-port", action="store", default="3306", help="MariaDB port")
    parser.addoption("--db-name", action="store", required=True, help="Database name")
    parser.addoption("--db-user", action="store", required=True, help="Database user")
    parser.addoption("--db-password", action="store", default="", help="Database password")


@pytest.fixture(scope="session")
def connection(request: pytest.FixtureRequest):
    connection = pymysql.connect(
        host=request.config.getoption("--db-host"),
        port=int(request.config.getoption("--db-port")),
        user=request.config.getoption("--db-user"),
        password=request.config.getoption("--db-password"),
        database=request.config.getoption("--db-name"),
        charset="utf8mb4",
        cursorclass=pymysql.cursors.DictCursor,
        autocommit=False,
    )
    yield connection
    connection.close()


@pytest.fixture()
def customer_data() -> dict[str, str]:
    return build_customer_data()


@pytest.fixture()
def updated_customer_data() -> dict[str, str]:
    return build_customer_data()


@pytest.fixture()
def created_customer(connection, customer_data: dict[str, str]) -> int:
    customer_id = create_customer(connection, customer_data)
    yield customer_id

    customer = get_customer_by_id(connection, customer_id)
    if customer is not None:
        delete_customer(connection, customer_id)
