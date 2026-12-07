@requires_authorization
Feature: Registration and login
  Account-changing scenarios remain blocked until staging and authorization are available.

  @manual_only @REG-07
  Scenario: Duplicate registration is prevented
    Given an already-registered email or phone number
    When I attempt to register
    Then the system should prevent duplicate registration
    And provide appropriate feedback

  @manual_only @LOG-01
  Scenario: Valid login is blocked without authorized test credentials
    Given a production Rokomari target
    Then login execution should be blocked
