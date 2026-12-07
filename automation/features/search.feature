@search
Feature: Public book search
  Rokomari search should remain usable for public catalogue enquiries.

  @smoke @SRCH-01
  Scenario: Search using an exact book title
    Given the public Rokomari search page
    When I search for the exact title "হিমু"
    Then relevant results matching "হিমু" should be displayed

  @SRCH-10
  Scenario: Search using a query with no matching results
    Given the public Rokomari search page
    When I search for "qzxvNoSuchRokomariBook_84721"
    Then an appropriate no-results or empty state should be displayed
