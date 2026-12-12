@Login @web
Feature: Customer Login 

    As a registered user
    I want to be able to access my bank account
    So that I can manage my finances

    @positive @smoke
    Scenario: Successful login
        Given I have a registered account
        When I log in valid credentials
        Then I should be able to see my Account Overview

    @negative
    Scenario: Unsuccessful Login with invalid credentials
        Given I have a registered account
        When I try to log in with a wrong password
        Then I should see the error message
