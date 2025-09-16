from faker import Faker
import random

fake = Faker()

def generate_user():
    return {
        "first_name": fake.first_name(),
        "last_name": fake.last_name(),
        "email": f"test_{random.randint(1000,9999)}@example.com",
        "password": fake.password(length=10),
        "phone": fake.msisdn()[:10],
        "address": fake.street_address(),
        "city": fake.city(),
        "state": fake.state(),
        "postcode": fake.postcode()
    }
