from datetime import datetime

CUSTOMER_SCHEMA = {
        "customer_group_id": 1,
        "store_id": 0,
        "language_id": 1,
        "firstname": "Test",
        "lastname": "User",
        "email": "test@example.com",
        "telephone": "+70000000000",
        "password": "test_password",
        "custom_field": "{}",
        "newsletter": 0,
        "ip": "127.0.0.1",
        "status": 1,
        "safe": 0,
        "token": "",
        "code": "",
        "date_added": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
}
