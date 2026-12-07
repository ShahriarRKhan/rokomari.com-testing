@filter
Feature: Public author and publisher filters
  The public book catalogue exposes author and publisher controls.

  @FIL-01
  Scenario: Apply a valid author filter
    Given the public Rokomari book catalogue
    When I apply the author "আগাথা ক্রিস্টি"
    Then the author filter should remain selected
    And the result set should update

  @FIL-14
  Scenario: Apply filters after performing a search
    Given public search results for "হিমু"
    When I apply the author "হুমায়ূন আহমেদ"
    Then the search and author filter should remain active

  @FIL-15
  Scenario: Navigate between result pages while filters are active
    Given the public Rokomari book catalogue
    And the author "আগাথা ক্রিস্টি" is selected
    When I navigate to the next result page
    Then the selected filters should remain applied