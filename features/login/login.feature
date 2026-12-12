
@login @web
Feature: Customer Login

    As a registered user
    I want to be able to access my bank account
    So that I can manage my finances

    Background:
        Given I am on the login page

    @positive @smoke
    Scenario: Successful login
        Given I have a registered account
        When I log in with valid credentials
        Then I should see my Account Overview
        And I should see my customer name
        And I should see my bank account
        
    @negative
    Scenario: Unsuccessful login with an incorrect password
        Given I have a registered account
        When I try to log in with an incorrect password
        Then I should see an authentication error message

    @negative
    Scenario: Login with an unknown username
        Given I am an unregistered user
        When I try to log in with an unknown username
        Then I should see an authentication error message
