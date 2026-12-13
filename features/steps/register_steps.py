from behave import given, when, then
from data.register.register_data import (generate_registration_user, generate_duplicate_registration_user, RegistrationExpectedResults)
from pages.register_page.actions import RegistrationActions
from pages.register_page.questions import RegistrationQuestions


def fill_registration_form(context):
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


@given("I am on the registration page")
def step_open_registration_page(context):
    context.registration_actions = RegistrationActions(
        context.driver, context.timeout
    )

    context.registration_questions = RegistrationQuestions(
        context.driver, context.timeout
    )

    context.registration_actions.open_registration_page(
        context.registration_url
    )


@when("I fill in the registration form with valid data")
def step_fill_registration_form(context):
    context.user = generate_registration_user()
    fill_registration_form(context)


@when("I fill in the registration form with an existing username")
def step_fill_registration_form_with_existing_username(context):
    context.user = generate_duplicate_registration_user()
    fill_registration_form(context)

@when("I submit the registration form")
def step_submit_registration_form(context):
    context.registration_actions.submit_registration_form()

@then("I should see a duplicate username error message")
def step_validate_duplicate_username_error(context):
    actual = context.registration_questions.get_duplicate_username_error()
    expected = RegistrationExpectedResults.DUPLICATE_USERNAME_MESSAGE

    assert actual == expected, (
        f"Expected: {expected}. Actual: {actual}."
    )

@then("I should see a confirmation message indicating successful registration")
def step_validate_successful_registration(context):
    actual = context.registration_questions.get_welcome_message()

    expected = RegistrationExpectedResults.WELCOME_MESSAGE.format(
        username=context.user.username
    )

    assert actual == expected, (
        f"Expected: {expected}. Actual: {actual}."
    )