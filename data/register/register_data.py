from attr import dataclass
from faker import Faker
from dataclasses import dataclass, replace
from data.login.login_data import SUCCESS_LOGIN_USER

fake = Faker("en_US")

@dataclass(frozen=True)
class RegistrationUser:
    first_name: str
    last_name: str
    address: str
    city: str
    state: str
    zip_code: str
    phone_number: str
    ssn: str
    username: str
    password: str
    password_confirmation: str

class RegistrationExpectedResults:
    WELCOME_MESSAGE = "Welcome {username}"
    DUPLICATE_USERNAME_MESSAGE = "This username already exists."

def generate_registration_user() -> RegistrationUser:
    return RegistrationUser(
        first_name="Topaz",
        last_name=fake.last_name(),
        address=fake.street_address(),
        city=fake.city(),
        state=fake.state(),
        zip_code=fake.zipcode(),
        phone_number=fake.phone_number(),
        ssn=fake.ssn(),
        username=f"topaz.{fake.user_name()}",
        password="123456",
        password_confirmation="123456"
    )

def generate_duplicate_registration_user() -> RegistrationUser:
    return replace(
        generate_registration_user(),
        username=SUCCESS_LOGIN_USER.username
    )