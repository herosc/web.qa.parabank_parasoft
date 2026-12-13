@registration @web
Feature: Customer Registration

    As a new user
    I want to be able to register for a new account
    So that I can access the servicess provided by the bak

  Background:
    Given I am on the registration page

  @positive @smoke
  Scenario: Register a new customer
    When I fill in the registration form with valid data
    And I submit the registration form
    Then I should see a confirmation message indicating successful registration

  @negative
  Scenario: Register a customer with an existing username
    When I fill in the registration form with an existing username
    And I submit the registration form
    Then I should see a duplicate username error message