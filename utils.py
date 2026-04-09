from uuid import uuid4
import random
import string
from config import settings


def get_random_string(length: int = 10) -> str:
    return "".join([random.choice(string.ascii_letters) for _ in range(length)])


def get_random_uuid(slice_count: int = 10) -> str:
    return uuid4().hex[:slice_count]


def get_random_email() -> str:
    return f'{get_random_uuid()}@{random.choice(settings.EMAIL_DOMAINS)}'


def get_random_phone() -> str:
    return "+79" + "".join(random.choice(string.digits) for _ in range(9))


def build_customer_data() -> dict[str, str]:
    firstname = get_random_string()
    lastname = get_random_string()
    email = get_random_email()
    phone_number = get_random_phone()
    return {
        "firstname": firstname,
        "lastname": lastname,
        "email": email,
        "telephone": phone_number,
    }
