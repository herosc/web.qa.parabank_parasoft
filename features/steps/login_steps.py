
from behave import given, when, then

from data.login.login_data import (
    SUCCESS_LOGIN_USER,
    WRONG_PASSWORD_USER,
    UNKNOWN_LOGIN_USER,
    LoginExpectedResults
)

from pages.login_page.actions import LoginActions
from pages.login_page.questions import LoginQuestions
from pages.accounts_page.questions import AccountsQuestions


@given("I am on the login page")
def step_open_login_page(context):
    context.login_actions = LoginActions(
        context.driver, context.timeout
    )

    context.login_questions = LoginQuestions(
        context.driver, context.timeout
    )

    context.accounts_questions = AccountsQuestions(
        context.driver, context.timeout
    )

    context.login_actions.open_login_page(context.base_url)


@given("I have a registered account")
def step_registered_account(context):
    context.registered_users = {
        "success": SUCCESS_LOGIN_USER,
        "wrong_password": WRONG_PASSWORD_USER
    }


@given("I am an unregistered user")
def step_unregistered_user(context):
    context.user = UNKNOWN_LOGIN_USER


@when("I log in with valid credentials")
def step_login_with_valid_credentials(context):
    context.user = context.registered_users["success"]

    context.login_actions.login(
        context.user.username,
        context.user.password
    )


@when("I try to log in with an incorrect password")
def step_login_with_incorrect_password(context):
    context.user = context.registered_users["wrong_password"]

    context.login_actions.login(
        context.user.username,
        context.user.password
    )


@when("I try to log in with an unknown username")
def step_login_with_unknown_username(context):
    context.login_actions.login(
        context.user.username,
        context.user.password
    )


@then("I should see my Account Overview")
def step_validate_account_overview(context):
    actual = context.accounts_questions.get_page_title()
    expected = LoginExpectedResults.ACCOUNT_OVERVIEW_TITLE

    assert actual == expected, (
        f"Expected: {expected}. Actual: {actual}."
    )


@then("I should see my customer name")
def step_validate_customer_name(context):
    actual = context.accounts_questions.get_customer_name()
    expected = context.user.name

    assert actual == expected, (
        f"Expected: {expected}. Actual: {actual}."
    )


@then("I should see my bank account")
def step_validate_bank_account(context):
    actual = context.accounts_questions.get_account_id()
    expected = context.user.account_id

    assert actual == expected, (
        f"Expected: {expected}. Actual: {actual}."
    )


@then("I should see an authentication error message")
def step_validate_authentication_error(context):
    actual = context.login_questions.get_error_message()
    expected = LoginExpectedResults.INVALID_CREDENTIALS_MESSAGE

    assert actual == expected, (
        f"Expected: {expected}. Actual: {actual}."
    )
