Feature: Read a policy without being tracked
  In order to read policies privately
  As a site visitor
  I want policy pages to work without using my location or contacting other sites

  Scenario: BDD-004 a policy page does not ask for location or call other sites
    Given the policy site is available
    And the visitor has not saved a location
    When the visitor opens a policy page
    And the visitor opens the Policy Assistant
    Then the page does not ask the browser for the visitor's location
    And the page does not send a request to any other site
    And the visitor can type and save a location by hand
