from behave import given, when, then
from data.transfer.transfer_data import (SUCCESS_TRANSFER_USER,EMPTY_AMOUNT_TRANSFER_USER, TransferExpectedResults)

from data.login.login_data import LoginExpectedResults
from pages.login_page.actions import LoginActions
from pages.accounts_page.questions import AccountsQuestions
from pages.transfer_page.actions import TransferActions
from pages.transfer_page.questions import TransferQuestions


@given("I am logged into the system")
def step_login_to_system(context):
    context.user = SUCCESS_TRANSFER_USER

    context.login_actions = LoginActions(
        context.driver, context.timeout
    )

    context.accounts_questions = AccountsQuestions(
        context.driver, context.timeout
    )

    context.transfer_actions = TransferActions(
        context.driver, context.timeout
    )

    context.transfer_questions = TransferQuestions(
        context.driver, context.timeout
    )

    context.login_actions.open_login_page(context.base_url)

    context.login_actions.login(
        context.user.username,
        context.user.password
    )

    actual = context.accounts_questions.get_page_title()
    expected = LoginExpectedResults.ACCOUNT_OVERVIEW_TITLE

    assert actual == expected, (
        f"Expected: {expected}. Actual: {actual}."
    )

@when("I navigate to the transfer page")
def step_navigate_to_transfer_page(context):
    context.transfer_actions.open_transfer_page()


@when("I fill in the transfer form with valid data")
def step_fill_transfer_form(context):
    context.transfer_actions.fill_transfer_form(
        amount=context.user.amount,
        source_account=context.user.source_account,
        destination_account=context.user.destination_account
    )


@when("I submit the transfer form")
def step_submit_transfer_form(context):
    context.transfer_actions.submit_transfer_form()


@then("I should see a confirmation message indicating successful transfer")
def step_validate_transfer_confirmation(context):
    actual = context.transfer_questions.get_confirmation_message()

    expected = TransferExpectedResults.TRANSFER_SUCCESS_MESSAGE.format(
        amount=context.user.amount,
        source_account=context.user.source_account,
        destination_account=context.user.destination_account
    )

    assert actual == expected, (
        f"Expected: {expected}. Actual: {actual}."
    )

@when("I fill in the transfer form without an amount")
def step_fill_transfer_form_without_amount(context):
    context.user = EMPTY_AMOUNT_TRANSFER_USER

    context.transfer_actions.fill_transfer_form(
        amount=context.user.amount,
        source_account=context.user.source_account,
        destination_account=context.user.destination_account
    )


@then("I should see a transfer error message")
def step_validate_transfer_error_message(context):
    actual = context.transfer_questions.get_error_message()
    expected = TransferExpectedResults.EMPTY_AMOUNT_MESSAGE

    assert actual == expected, (
        f"Expected: {expected}. Actual: {actual}."
    )