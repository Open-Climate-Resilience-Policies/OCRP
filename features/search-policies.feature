Feature: Search policies
  In order to discover relevant climate policy content quickly
  As a site visitor
  I want to use the search page to query the policy library

  Scenario: BDD-001 visitor can perform a policy search from the search page
    Given the policy site is available
    When the visitor opens the search page
    Then the search interface is visible
    And the visitor can submit a query
    And the visitor receives search results for matching policies

  Scenario: BDD-001 visitor can share a search URL and restore the query
    Given the policy site is available
    When the visitor opens /search/?q=climate
    Then the search input contains "climate"
    And the visitor receives search results for matching policies

  Scenario: BDD-001 typing a query updates the URL and clearing removes it
    Given the policy site is available
    When the visitor opens the search page
    And the visitor types "solar"
    Then the browser URL contains q=solar
    When the visitor clears the search
    Then the browser URL does not contain q=

  Scenario: BDD-001 search results are limited to policy pages
    Given the policy site is available
    When the visitor searches for "climate"
    Then every result links to a policy page
    And the result excerpts do not include site navigation text

  Scenario: BDD-008 search results are readable in light and dark mode
    Given the policy site is available
    When the visitor searches for "climate" in light mode
    Then the search result text has sufficient contrast
    When the visitor searches for "climate" in dark mode
    Then the search result text has sufficient contrast
