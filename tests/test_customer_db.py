from db_lib.db import create_customer, delete_customer, get_customer_by_id, update_customer

class TestCustomer:
    def test_create_customer(self, connection, customer_data: dict[str, str]):
        customer_id = create_customer(connection, customer_data)

        try:
            customer = get_customer_by_id(connection, customer_id)

            assert customer is not None
            assert customer["customer_id"] == customer_id
            assert customer["firstname"] == customer_data["firstname"]
            assert customer["lastname"] == customer_data["lastname"]
            assert customer["email"] == customer_data["email"]
            assert customer["telephone"] == customer_data["telephone"]
        finally:
            delete_customer(connection, customer_id)

    def test_update_existing_customer(self, connection, created_customer: int, updated_customer_data: dict[str, str]):
        customer_id = created_customer
        updated_data = updated_customer_data

        affected_rows = update_customer(connection, customer_id, updated_data)
        customer = get_customer_by_id(connection, customer_id)

        assert affected_rows == 1
        assert customer is not None
        assert customer["firstname"] == updated_data["firstname"]
        assert customer["lastname"] == updated_data["lastname"]
        assert customer["email"] == updated_data["email"]
        assert customer["telephone"] == updated_data["telephone"]

    def test_update_non_existing_customer(self, connection, updated_customer_data: dict[str, str]):
        updated_data = updated_customer_data

        affected_rows = update_customer(connection, 999999999, updated_data)

        assert affected_rows == 0

    def test_delete_existing_customer(self, connection, created_customer: int):
        affected_rows = delete_customer(connection, created_customer)
        customer = get_customer_by_id(connection, created_customer)

        assert affected_rows == 1
        assert customer is None

    def test_delete_non_existing_customer(self, connection):
        affected_rows = delete_customer(connection, 999999999)

        assert affected_rows == 0
