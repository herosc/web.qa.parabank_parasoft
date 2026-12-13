from behave import given, when, then
from data.register.register_data import RegistrationExpectedResults, generate_registration_user
from pages.register_page.actions import RegistrationActions
from pages.register_page.questions import RegistrationQuestions

@given("I am on the registration page")
def step_open_registration_page(context):
    context.registration_actions = RegistrationActions(
        context.driver, context.timeout
    )

    context.registration_questions = RegistrationQuestions(
        context.driver, context.timeout
    )

    context.registration_actions.open_registration_page(context.registration_url)

@when("I fill in the registration form with valid data")
def step_fill_registration_form(context):
    context.user = generate_registration_user()

    context.registration_actions.fill_registration_form(
        first_name=context.user.first_name,
        last_name=context.user.last_name,
        address=context.user.address,
        city=context.user.city,
        state=context.user.state,
        zip_code=context.user.zip_code,
        phone_number=context.user.phone_number,
        ssn=context.user.ssn,
        username=context.user.username,
        password=context.user.password,
        password_confirmation=context.user.password_confirmation
    )

@when("I submit the registration form")
def step_submit_registration_form(context):
    context.registration_actions.submit_registration_form()

@then("I should see a confirmation message indicating successful registration")
def step_validate_welcome_message(context):
    actual = context.registration_questions.get_welcome_message()
    expected = RegistrationExpectedResults.WELCOME_MESSAGE.format(
        username=context.user.username
    )

    assert actual == expected, (
        f"Expected: {expected}. Actual: {actual}."
    )