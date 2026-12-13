@transfer @web
Feature: Customer Transfer Between Accounts

    As a registered user
    I want to be able to transfer funds between my accounts
    So that I can manage my finances effectively

    Background:
        Given I am logged into the system

    @positive
    Scenario: Transfer funds between accounts
        When I navigate to the transfer page
        And I fill in the transfer form with valid data
        And I submit the transfer form
        Then I should see a confirmation message indicating successful transfer
    
    @negative
    Scenario: Transfer funds without specifying an amount
        When I navigate to the transfer page
        And I fill in the transfer form without an amount
        And I submit the transfer form
        Then I should see a transfer error message