Feature: Browse policy library pages
  In order to review many policies without overload
  As a site visitor
  I want to navigate policy library pagination controls

  Scenario: BDD-003 visitor can move from page 1 to page 2 in the policy library
    Given the policy site is available
    When the visitor opens the policy library
    Then the first page of policy listings is shown
    When the visitor activates the next-page control
    Then the second page of policy listings is shown
    And the browser URL reflects the selected page


  Scenario: BDD-011 visitor can filter and sort the policy library
    Given the policy site is available
    When the visitor opens the policy library
    And the visitor filters by the extreme heat hazard
    Then only matching policies are shown
    And the browser URL contains hazard=extreme-heat
    When the visitor sorts by title Z-A
    Then the visible policies are in reverse title order
    When the visitor reloads the page
    Then the filter and sort are restored
    When the visitor clears the filters
    Then all policies are shown again and the URL has no filter parameters
